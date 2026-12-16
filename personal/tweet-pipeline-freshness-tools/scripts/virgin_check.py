#!/usr/bin/env python3
"""Examined-set re-derivation for an angle mine (examined-set law).

Ranks every file of a mine by how often the pipeline ledger names it
(like source_census.py), THEN, for the low-mention candidates, greps each
file's distinctive tokens against the ledger + the owning skill's
SKILL.md + the pending files so a "virgin" label can be confirmed or
refuted from draft-text hits rather than inherited from a predecessor's
list.

    python3 scripts/virgin_check.py \
        --ledger ~/.hermes/skills/personal/fabian-writing-style/references/cron-tweet-pipeline.md \
        --skill ~/.hermes/skills/personal/tributary/SKILL.md \
        --tokens 0022:realloc="no account ever calls"="length prefix"=squads \
                 0009:sentinel="externally stored"="composable hooks" \
        apps/docs/adr

- First positional: the mine directory. Files named NNNN-*.md get the
  key ADR-NNNN; others use the stem.
- --tokens KEY:tok1=tok2=tok3 ... (repeatable). Tokens are plain
  strings, case-insensitive. A file with no --tokens entry still gets
  its mention count.
- Per token prints: total hits, DRAFT hits, PROSE hits, and the ledger
  header (## ...) of each hit so the hit can be dated. DRAFT = the hit
  sits inside a quoted draft shape (between double quotes on a
  "Draft:" / "- Draft" line, or inside a TWEET: block in a pending
  file); PROSE = rationale, bank notes, source-verify lines. Only the
  line-by-line read decides -- this script only sorts the hits.
- Verdict per file: 0 draft hits across all tokens = CONFIRMED virgin
  (still needs cluster adjacency + payoff-collision screen); any draft
  hit = NOT virgin, read that entry.
"""
import argparse
import os
import re
import sys

DEFAULT_PENDING = [
    "~/.hermes/accord_pending_tweet.md",
    "~/.hermes/riprap_pending_tweet.md",
    "~/.hermes/tributary_pending_tweet.md",
]


def load(path):
    p = os.path.expanduser(path)
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def key_for(fname):
    m = re.match(r"^(\d{4})-", fname)
    return f"ADR-{m.group(1)}" if m else os.path.splitext(fname)[0]


def ledger_headers(text):
    return [(m.start(), m.group(0)) for m in re.finditer(r"^## .*$", text, flags=re.M)]


def header_at(hdrs, pos):
    prev = [h for h in hdrs if h[0] <= pos]
    return prev[-1][1] if prev else "(intro)"


def is_draft_line(line):
    l = line.lstrip()
    if l.startswith("TWEET:"):
        return True
    low = l.lower()
    if ("draft:" in low or low.startswith("- draft") or "draft (spent" in low
            or "drafted as" in low or "drafted \"" in low):
        return True
    # a pending-file TWEET block line (no prefix, inside the block) is
    # handled by the caller via block tracking
    return False


def classify(lines, idx, in_tweet_block):
    if in_tweet_block:
        return True
    return is_draft_line(lines[idx])


def scan(text, lines, tok, hdrs, tweet_block_idx, source, window=70):
    hits = []
    for m in re.finditer(re.escape(tok), text, flags=re.I):
        line_no = text.count("\n", 0, m.start())
        draft = classify(lines, line_no, line_no in tweet_block_idx)
        s = max(0, m.start() - window)
        e = min(len(text), m.end() + window)
        ctx = text[s:e].replace("\n", "⏎")
        hdr = header_at(hdrs, m.start()) if hdrs else ""
        hits.append((draft, hdr, ctx, source))
    return hits


def tweet_block_lines(pending_text):
    idx = set()
    inside = False
    for i, l in enumerate(pending_text.split("\n")):
        if l.startswith("TWEET:"):
            inside = True
            continue
        if re.match(r"^(REPLY_TO|RATIONALE|POST):", l):
            inside = False
            continue
        if inside:
            idx.add(i)
    return idx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mine")
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--skill", default=None)
    ap.add_argument("--pending", nargs="*", default=DEFAULT_PENDING)
    ap.add_argument("--tokens", action="append", default=[],
                    help="KEY:tok=tok=tok (repeatable)")
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--window", type=int, default=70)
    a = ap.parse_args()

    ledger = load(a.ledger)
    if ledger is None:
        sys.exit(f"ledger not found: {a.ledger}")
    hdrs = ledger_headers(ledger)
    ledger_lines = ledger.split("\n")

    sources = []  # (label, text, lines, hdrs, tweet_block_idx)
    for p in a.pending:
        t = load(p)
        if t is not None:
            sources.append((os.path.basename(p)[:5].upper(), t, t.split("\n"), [], tweet_block_lines(t)))
    if a.skill:
        t = load(a.skill)
        if t is not None:
            sources.append(("SKILL", t, t.split("\n"), [], set()))

    tokmap = {}
    for spec in a.tokens:
        if ":" not in spec:
            sys.exit(f"bad --tokens {spec!r}, want KEY:tok=tok")
        k, rest = spec.split(":", 1)
        tokmap[k.upper()] = [t for t in rest.split("=") if t]

    files = sorted(f for f in os.listdir(os.path.expanduser(a.mine))
                   if not f.startswith("index."))
    rows = []
    for f in files:
        k = key_for(f)
        mentions = len(re.findall(re.escape(k), ledger))
        rows.append((mentions, k, f))
    rows.sort()
    print("== mine census (ascending by ledger mentions) ==")
    for mentions, k, f in rows[: a.top]:
        print(f"{mentions:5d}  {k:14s} {f}")

    print("\n== token verdicts ==")
    for mentions, k, f in rows:
        toks = tokmap.get(k.upper())
        if not toks:
            continue
        total_draft = 0
        print(f"\n### {k}  ({f})  mentions={mentions}")
        for tok in toks:
            hits = scan(ledger, ledger_lines, tok, hdrs, set(), "LEDGER", a.window)
            for label, t, lines, h, tb in sources:
                hits += scan(t, lines, tok, h, tb, label, a.window)
            d = [h for h in hits if h[0]]
            total_draft += len(d)
            print(f"  - {tok!r}: total={len(hits)} draft={len(d)}")
            for draft, hdr, ctx, src in hits:
                tag = "DRAFT" if draft else "prose"
                print(f"      [{tag}][{src}] {hdr[:70]}")
                print(f"        …{ctx}…")
        verdict = "CONFIRMED virgin (adjacency + payoff screen still owed)" if total_draft == 0 \
            else f"NOT virgin -- {total_draft} draft hit(s), read those entries"
        print(f"  => {k}: {verdict}")


if __name__ == "__main__":
    main()
