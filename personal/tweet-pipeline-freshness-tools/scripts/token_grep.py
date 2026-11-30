#!/usr/bin/env python3
"""Contextual ever-run grep over the pipeline ledger + pending files.

The fabian-writing-style freshness check: every candidate carrier is
grepped as a string over RAW TEXT with a CONTEXT WINDOW on each hit, and
the hits are inspected line by line (prose / menu / source-quote hits
dismissed by eye). A structured draft-block parse returns 0 for every
token and reads as a false-clean -- this script never parses blocks.

Usage:
    token_grep.py TOKEN [TOKEN ...] [--ledger PATH] [--pending PATH ...]
                       [--before 110] [--after 130] [--max 14] [--case]

Default ledger: fabian-writing-style's references/cron-tweet-pipeline.md.
Default pending: ~/.hermes/{accord,riprap,tributary}_pending_tweet.md.
Match is case-insensitive unless --case. Output per token: the hit count,
then up to --max windows tagged [ledger]/[acc]/[rip]/[trib], the token
wrapped in << >>. "0 hits" for every load-bearing token is the pass
signal; many PROSE hits with 0 draft-text hits is also a pass -- only
the inspection decides.
"""
import argparse
import glob
import os
import re
import sys

DEFAULT_PENDING = sorted(glob.glob(os.path.expanduser("~/.hermes/*_pending_tweet.md")))


def find_ledger():
    hits = sorted(glob.glob(os.path.expanduser("~/.hermes/skills/*/fabian-writing-style/references/cron-tweet-pipeline.md")))
    return hits[0] if hits else None


def tag(path):
    base = os.path.basename(path)
    stem = os.path.splitext(base)[0]
    for p, t in (("accord", "acc"), ("riprap", "rip"), ("tributary", "trib")):
        if stem.startswith(p):
            return t
    return stem[:12]


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("tokens", nargs="+")
    ap.add_argument("--ledger", default=None, help="ledger path (default: located via the skills category glob)")
    ap.add_argument("--pending", nargs="*", default=None, help="pending files (default: ~/.hermes/*_pending_tweet.md)")
    ap.add_argument("--before", type=int, default=110)
    ap.add_argument("--after", type=int, default=130)
    ap.add_argument("--max", type=int, default=14)
    ap.add_argument("--case", action="store_true")
    a = ap.parse_args()

    ledger = a.ledger or find_ledger()
    paths = []
    if ledger and os.path.exists(ledger):
        paths.append(ledger)
    paths += [p for p in (a.pending if a.pending is not None else DEFAULT_PENDING) if os.path.exists(p)]
    if not paths:
        print("no readable sources (ledger not found; pass --ledger)", file=sys.stderr)
        return 1

    sources = []
    for p in paths:
        with open(p, encoding="utf-8", errors="replace") as fh:
            sources.append((p, fh.read()))

    flags = 0 if a.case else re.I
    for tok in a.tokens:
        rx = re.compile(re.escape(tok), flags)
        hits = []
        for path, text in sources:
            for m in rx.finditer(text):
                hits.append((path, text, m.start(), m.end()))
        print(f"\n##### {tok!r}: {len(hits)} hits")
        for path, text, s, e in hits[: a.max]:
            lo, hi = max(0, s - a.before), min(len(text), e + a.after)
            window = text[lo:s] + "<<" + text[s:e] + ">>" + text[e:hi]
            print(f"  [{tag(path)}] ...{window.replace(chr(10), ' ')}...")
        if len(hits) > a.max:
            print(f"  ... ({len(hits) - a.max} more)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
