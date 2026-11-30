#!/usr/bin/env python3
"""Report which ledger bullet prefixes carry quoted draft spans (see SKILL.md).

echo_scan.py reads quoted spans ONLY from lines starting with "- Draft". This
probe shows what that prefix set covers versus what the ledger holds, so a run
can tell a shrunken corpus from a complete one.

    corpus_census.py [--ledger PATH] [--min-len 12] [--show N]

Prints, per bullet prefix (first two words after "- "): the line count, how many
lines carry a 12+ char quoted span, and the span count - sorted by span count.
Then the totals: lines the shipped scanner would read vs all bullet lines with
spans. A large gap means draft text lives outside the "- Draft" set.
"""
import argparse
import glob
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
LEDGER_RELPATH = os.path.join("references", "cron-tweet-pipeline.md")
QUOTE_SPAN = re.compile(r'"([^"]{12,})"')


def default_ledger():
    hits = sorted(glob.glob(os.path.join(SKILLS_ROOT, "*", "fabian-writing-style", LEDGER_RELPATH)))
    if hits:
        return hits[0]
    top = os.path.join(SKILLS_ROOT, "fabian-writing-style", LEDGER_RELPATH)
    return top if os.path.exists(top) else ""


def prefix_of(line):
    body = line[2:].strip()
    words = body.split()
    return " ".join(words[:2]) if words else "(empty)"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Census of quoted draft spans by bullet prefix.")
    ap.add_argument("--ledger", default=default_ledger())
    ap.add_argument("--min-len", type=int, default=12)
    ap.add_argument("--show", type=int, default=12)
    args = ap.parse_args(argv)
    if not args.ledger or not os.path.exists(args.ledger):
        print(f"ERROR: ledger not found ({args.ledger or 'unresolved'}); pass --ledger PATH", file=sys.stderr)
        return 2

    rx = re.compile(r'"([^"]{%d,})"' % args.min_len)
    lines = Counter()
    spans = Counter()
    carried = Counter()
    with open(args.ledger, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("- "):
                continue
            p = prefix_of(line)
            n = len(rx.findall(line))
            if n:
                carried[p] += 1
                spans[p] += n
            lines[p] += 1

    total = sum(spans.values())
    print(f"ledger: {args.ledger}")
    print(f"bullet lines with a {args.min_len}+ char quoted span: {sum(carried.values())} | spans: {total}")
    print(f"{'prefix':<34}{'lines':>7}{'w/ span':>9}{'spans':>7}")
    for p, n in spans.most_common(args.show):
        print(f"{p:<34}{lines[p]:>7}{carried[p]:>9}{n:>7}")
    shipped = spans.get("Draft", 0) + spans.get("Draft shape", 0) + spans.get("Draft-shape that", 0)
    other = sorted(((n, p) for p, n in spans.items() if p not in ("Draft", "Draft shape", "Draft-shape that")), reverse=True)
    print(f"\nread by echo_scan.py ('- Draft' prefix): {shipped} spans")
    print(f"outside that prefix set: {total - shipped} spans")
    for n, p in other[:8]:
        print(f"   {n:>4}  {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
