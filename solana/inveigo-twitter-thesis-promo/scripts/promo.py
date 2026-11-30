#!/usr/bin/env python3
"""Inveigo thesis promo: search on-topic tweets, post paced replies via x2llm.

Phases:
  candidates  search + curate reviewable targets (read-only)
  post        fire paced replies (REAL posts; --dry-run renders only)

Approved template set locked by operator 2026-11-10: T1,T2,T3,T5-T10.
T4 was rejected — do not re-add without operator sign-off.
"""
import argparse
import json
import random
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

X = Path.home() / ".local" / "bin" / "x2llm"
URL = "https://inveigo.xyz/#/arena/attack/{address}"

TEMPLATES = {
    "T1": "> {title}\n\nDisagree? Fight an ai and convince it to flip the thesis, earn some USDC.\n\n{url}",
    "T2": "Related thesis on @inveigoxyz:\n\n> {title}\n\nConvince an ai to flip that thesis and earn some USDC.\n\n{url}",
    "T3": "> {title}\n\nThere is {pot} USDC on the table saying you can't argue an ai out of this one. Flip it, take the pot.\n\n{url}",
    "T5": "> {title}\n\nIf you've got a better argument, an ai jury is waiting to be convinced. Flip it, earn USDC.\n\n{url}",
    "T6": "> {title}\n\nThe pot grows every time someone fails to flip it. Be the first to actually do it. USDC.\n\n{url}",
    "T7": "> {title}\n\nhot take with a bounty on it. talk an ai out of it and the usdc is yours.\n\n{url}",
    "T8": "> {title}\n\nEveryone replies, nobody puts money on it. Bond in, argue with an ai, flip it for USDC.\n\n{url}",
    "T9": "> {title}\n\nYour feed is full of arguments. This one pays USDC if yours is good enough to flip an ai.\n\n{url}",
    "T10": "> {title}\n\nAgree? Let it ride. Disagree? Attack it — convince the ai jury to flip and the pot is yours (USDC).\n\n{url}",
}

LEDGER = Path(__file__).parent / "posted_ledger.json"  # handle -> [tweet ids] we replied to


def load_ledger():
    return json.loads(LEDGER.read_text()) if LEDGER.exists() else {}


def record(handle, tweet_id):
    led = load_ledger()
    led.setdefault(handle, []).append(tweet_id)
    LEDGER.write_text(json.dumps(led, indent=1))


def ledger_handles():
    return {h.lower() for h in load_ledger()}



def x2llm(*args, timeout=90):
    return subprocess.run(
        [str(X), *args], capture_output=True, text=True, timeout=timeout
    )


def load_theses(path):
    theses = {}
    for line in Path(path).read_text().splitlines():
        if line.strip():
            d = json.loads(line)
            theses[d["address"]] = d
    return theses


def replied_handles(account, limit=200):
    """Handles mentioned in our recent replies — never double-reply."""
    r = x2llm(
        "search", f"from:{account} filter:replies", "--limit", str(limit),
        "--product", "Latest",
    )
    if r.returncode != 0:
        sys.exit(f"FAIL x2llm reply-history: {r.stderr[:200]}")
    handles = set()
    for t in json.loads(r.stdout).get("tweets", []):
        for word in (t.get("text") or "").split():
            if word.startswith("@"):
                handles.add(word[1:].rstrip(":,.!?").lower())
    return handles


def org_denylist():
    f = Path(__file__).parent / "org_denylist.txt"
    return {l.strip().lower() for l in f.read_text().splitlines() if l.strip()}


def cmd_candidates(a):
    theses = load_theses(a.theses)
    queries = json.loads(Path(a.queries).read_text())
    orgs = org_denylist()
    done = replied_handles(a.account) | ledger_handles()  # X search index lags; local ledger never does
    cutoff = datetime.now(timezone.utc) - timedelta(days=a.days)
    out = {}
    for addr, qs in queries.items():
        th = theses.get(addr)
        if not th:
            sys.exit(f"queries.json key {addr} not in theses file")
        pool, seen = [], set()
        for q in qs:
            for product in ("Top", "Latest"):
                r = x2llm("search", q, "--limit", "20", "--product", product)
                if r.returncode != 0:
                    continue
                tweets = json.loads(r.stdout).get("tweets", [])
                if tweets or product == "Latest":
                    break
            for t in tweets:
                if not isinstance(t, dict) or t.get("id") in seen:
                    continue
                seen.add(t.get("id"))
                try:
                    ts = datetime.strptime(
                        t["created_at"], "%a %b %d %H:%M:%S %z %Y"
                    )
                except (KeyError, ValueError):
                    continue
                if ts < cutoff or t.get("lang") != "en":
                    continue
                handle = t.get("author", "")
                if handle.lower() in orgs or handle.lower() in done:
                    continue
                pool.append({
                    "handle": handle, "id": t["id"],
                    "date": ts.strftime("%Y-%m-%d"),
                    "text": (t.get("text") or "").replace("\n", " ")[:160],
                    "likes": t.get("likes") or 0, "views": t.get("views") or 0,
                })
        pool.sort(key=lambda t: (t["likes"], t["views"]), reverse=True)
        out[addr] = {"title": th["title"], "pot": th["pot"], "targets": pool[: a.top]}
        print(f"{addr[:6]} {th['title'][:40]!r}: {len(pool)} candidates -> {min(a.top, len(pool))}")
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(f"wrote {a.out} — review before posting")


def render(tpl, th, addr):
    pot_raw = int(th["pot"]) / 1_000_000
    pot = int(pot_raw) if pot_raw == int(pot_raw) else round(pot_raw, 1)
    return TEMPLATES[tpl].format(
        title=th["title"], pot=pot, url=URL.format(address=addr)
    )


def cmd_post(a):
    keys = a.templates.split(",")
    bad = [k for k in keys if k not in TEMPLATES]
    if bad:
        sys.exit(f"unknown templates: {bad}")
    data = json.loads(Path(a.candidates).read_text())
    led = ledger_handles()
    targets = [
        (t["handle"], t["id"], addr)
        for addr, th in data.items()
        for t in th["targets"][: a.max_per_thesis]
        if t["handle"].lower() not in led
    ]
    random.shuffle(targets)  # no same-thesis run back-to-back
    targets = targets[: a.limit] if a.limit else targets
    ok = fail = 0
    for i, (handle, tid, addr) in enumerate(targets):
        th = data[addr]
        text = render(random.choice(keys), th, addr)
        if a.dry_run:
            print(f"[{i + 1}/{len(targets)}] DRY @{handle} ({addr[:6]})\n{text}\n")
            ok += 1
            continue
        r = x2llm("post", text, "--reply-to", tid)
        if r.returncode != 0:  # one retry after 60s
            time.sleep(60)
            r = x2llm("post", text, "--reply-to", tid)
        if r.returncode == 0:
            ok += 1
            record(handle, tid)
        else:
            fail += 1
            print(f"stderr: {r.stderr[:200]}", flush=True)
        print(f"[{i + 1}/{len(targets)}] {'OK' if r.returncode == 0 else 'FAIL'} @{handle} ({addr[:6]})", flush=True)
        if i < len(targets) - 1:
            time.sleep(random.randint(a.pacing[0], a.pacing[1]))
    print(f"DONE ok={ok} fail={fail}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("candidates", help="search + curate (read-only)")
    c.add_argument("--theses", required=True)
    c.add_argument("--queries", required=True)
    c.add_argument("--out", required=True)
    c.add_argument("--days", type=int, default=90)
    c.add_argument("--top", type=int, default=10)
    c.add_argument("--account", default="xer0c")
    c.set_defaults(fn=cmd_candidates)

    s = sub.add_parser("post", help="fire paced replies (REAL)")
    s.add_argument("--candidates", required=True)
    s.add_argument("--templates", default="T1,T2,T3,T5,T6,T7,T8,T9,T10")
    s.add_argument("--max-per-thesis", type=int, default=10)
    s.add_argument("--limit", type=int, default=0, help="cap total posts (0=all)")
    s.add_argument("--pacing", type=int, nargs=2, default=[15, 30], metavar=("MIN", "MAX"))
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_post)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
