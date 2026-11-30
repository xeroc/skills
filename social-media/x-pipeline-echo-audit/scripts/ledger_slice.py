#!/usr/bin/env python3
"""Ledger slicing for the X tweet pipelines (see SKILL.md) - no hand-rolled /tmp slicers.

The ledger (fabian-writing-style/references/cron-tweet-pipeline.md, located by the
same category glob as echo_scan.py) runs NEWEST-FIRST and is too long to read
whole. Every run used to hand-roll a different /tmp slicer; these are the
canonical shapes:

  ledger_slice.py headers [--pipeline NAME] [--limit N] [--pending]
      `## ` headers in file order (= newest first), with each entry's line range.
      --pipeline  case-insensitive substring on the header, e.g. "Riprap run"
      --pending   ALSO print the # ACCOUNT STATE stamps of the pending files
                  (newest first) - the cross-run calibration set, so ordering
                  comes from content stamps, never from clock arithmetic

  ledger_slice.py lines START END [--cap N]
      Non-empty lines START..END (1-indexed).

  ledger_slice.py grep REGEX [-i] [--window N] [--max N] [--cap N]
      Contextual regex over the WHOLE ledger (bank notes, Fresh-left lines, hold
      qualifiers, ACCOUNT STATE prose). Each hit prints its owning `## ` header,
      or INTRO when it sits above the first header (early-era unposted examples).
      Inspect hits line by line: prose hits are not draft text.

  ledger_slice.py pending [--lines N]
      The pending files' state stamps, newest first, plus duplicate-stamp check.

Layer law (SKILL.md): draft TEXT is echo_scan.py's job; this tool sees the other
layers. A zero from echo_scan.py never clears a hold note that `grep` would find.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
LEDGER_RELPATH = os.path.join("references", "cron-tweet-pipeline.md")
DEFAULT_PENDING = os.path.join(os.path.expanduser("~"), ".hermes", "*_pending_tweet.md")


def default_ledger():
    hits = sorted(glob.glob(os.path.join(SKILLS_ROOT, "*", "fabian-writing-style", LEDGER_RELPATH)))
    if hits:
        return hits[0]
    top = os.path.join(SKILLS_ROOT, "fabian-writing-style", LEDGER_RELPATH)
    return top if os.path.exists(top) else ""


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def headers_of(lines):
    return [(i, l) for i, l in enumerate(lines) if l.startswith("## ")]


def owner(headers, idx):
    h = None
    for i, l in headers:
        if i < idx:
            h = l
        else:
            break
    return h[3:150] if h else "INTRO (above first ## header: early-era examples)"


def pending_stamps():
    rows = []
    for p in sorted(glob.glob(DEFAULT_PENDING)):
        try:
            lines = read_lines(p)
        except OSError as e:
            print("note: unreadable %s: %s" % (p, e), file=sys.stderr)
            continue
        stamps = [l.split(" ", 3)[3] for l in lines if l.startswith("# ACCOUNT STATE")]
        dupes = sorted({s for s in stamps if stamps.count(s) > 1})
        for s in stamps:
            rows.append((s, os.path.basename(p)))
        if dupes:
            print("WARNING duplicate state stamps in %s: %s" % (p, dupes), file=sys.stderr)
    return rows


def cmd_headers(a):
    lines = read_lines(a.ledger)
    hd = headers_of(lines)
    print("ledger: %s" % a.ledger)
    print("total lines %d | headers %d" % (len(lines), len(hd)))
    shown = 0
    for i, l in hd:
        if a.pipeline and a.pipeline.lower() not in l.lower():
            continue
        end = next((j for j, _ in hd if j > i), len(lines))
        print("%d-%d | %s" % (i + 1, end, l[3:][: a.cap]))
        shown += 1
        if a.limit and shown >= a.limit:
            break
    if a.pending:
        print("\npending # ACCOUNT STATE stamps (newest first per stamp):")
        for s, name in sorted(pending_stamps(), reverse=True)[: a.pending]:
            print("  %s  %s" % (s[: a.pending], name))


def cmd_lines(a):
    lines = read_lines(a.ledger)
    for k in range(a.start - 1, min(a.end, len(lines))):
        if lines[k].strip():
            print("L%d: %s\n" % (k + 1, lines[k][: a.cap]))


def cmd_grep(a):
    lines = read_lines(a.ledger)
    hd = headers_of(lines)
    rx = re.compile(a.regex, re.I if a.ignore_case else 0)
    hits = [i for i, l in enumerate(lines) if rx.search(l)]
    print("hits: %d" % len(hits))
    cap = a.cap or 400
    for i in hits[: a.max]:
        print("\nL%d [%s]" % (i + 1, owner(hd, i)))
        for j in range(max(0, i - a.window), min(len(lines), i + a.window + 1)):
            if j == i:
                pos = rx.search(lines[j]).start()
                print(">> L%d: ...%s..." % (j + 1, lines[j][max(0, pos - 200): pos + cap]))
            else:
                print("   L%d: %s" % (j + 1, lines[j][:cap]))
    if len(hits) > a.max:
        print("\n(cap reached: %d more hits not shown)" % (len(hits) - a.max))


def cmd_pending(a):
    rows = sorted(pending_stamps(), reverse=True)
    print("pending state stamps: %d" % len(rows))
    for s, name in rows[: a.lines]:
        print("  %s  %s" % (s[: a.chars], name))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ledger", default=default_ledger())
    sub = ap.add_subparsers(dest="cmd", required=True)
    h = sub.add_parser("headers")
    h.add_argument("--pipeline")
    h.add_argument("--limit", type=int, default=0)
    h.add_argument("--cap", type=int, default=150)
    h.add_argument("--pending", type=int, default=0, metavar="N",
                   help="also list the N newest pending ACCOUNT STATE stamps")
    ln = sub.add_parser("lines")
    ln.add_argument("start", type=int)
    ln.add_argument("end", type=int)
    ln.add_argument("--cap", type=int, default=10 ** 9)
    g = sub.add_parser("grep")
    g.add_argument("regex")
    g.add_argument("-i", dest="ignore_case", action="store_true")
    g.add_argument("--window", type=int, default=2)
    g.add_argument("--max", type=int, default=12)
    g.add_argument("--cap", type=int, default=400)
    p = sub.add_parser("pending")
    p.add_argument("--lines", type=int, default=12)
    p.add_argument("--chars", type=int, default=110)
    a = ap.parse_args(argv)
    if not a.ledger or not os.path.exists(a.ledger):
        print("ERROR: ledger not found (pass --ledger PATH)", file=sys.stderr)
        return 2
    {"headers": cmd_headers, "lines": cmd_lines, "grep": cmd_grep, "pending": cmd_pending}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
