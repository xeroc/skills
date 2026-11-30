#!/usr/bin/env python3
"""token_probe.py — ever-run freshness grep for X pipeline draft candidates.

Two layers, printed separately so a bank-note mention never reads as a
draft hit:
  1. quoted spans in the ledger  ( Draft: "..." lines )  -> DRAFT TEXT hits
  2. TWEET bodies of the pending files (tributary/riprap/accord)   -> pending hits
  3. ledger prose lines still containing the token after removing quoted
     spans on that line                                         -> prose mentions (not spent)

Usage:
  python3 token_probe.py TOKEN [TOKEN ...]
  python3 token_probe.py --regex 'reads? as' 'end date'

Default: tokens are literal, case-insensitive, word-bounded.
--regex treats each argument as a regex alternation branch.

Exit 0 always; read the JSON lines. Samples are printed so a dismissal
(source-comment quote, list marker, substring-in-identifier) is a
judgment made on inspection, never a count alone.
"""
import re
import sys
import json
import os

HOME = os.path.expanduser("~")
LEDGER = os.path.join(
    HOME, ".hermes/skills/personal/fabian-writing-style/references/cron-tweet-pipeline.md"
)
PEND = [
    os.path.join(HOME, ".hermes/tributary_pending_tweet.md"),
    os.path.join(HOME, ".hermes/riprap_pending_tweet.md"),
    os.path.join(HOME, ".hermes/accord_pending_tweet.md"),
]


def quoted_spans(text):
    return re.findall(r'"([^"\n]{4,400})"', text)


def pending_bodies():
    bodies = []
    for p in PEND:
        if not os.path.exists(p):
            continue
        t = open(p, encoding="utf-8", errors="replace").read()
        m = re.search(r"^TWEET:\n(.*?)\n\nREPLY_TO:", t, re.S | re.M)
        if m:
            bodies.append((os.path.basename(p), m.group(1)))
    return bodies


def main():
    args = sys.argv[1:]
    as_regex = False
    if args and args[0] == "--regex":
        as_regex = True
        args = args[1:]
    if not args:
        sys.exit(__doc__)

    ledger = open(LEDGER, encoding="utf-8", errors="replace").read()
    ledger_lines = ledger.splitlines()
    lq = quoted_spans(ledger)
    bodies = pending_bodies()

    for tok in args:
        branch = tok if as_regex else re.escape(tok)
        rx = re.compile(r"\b(?:" + branch + r")\b", re.I)

        draft_hits = [s for s in lq if rx.search(s)]
        pend_hits = [(n, b[:80].replace("\n", " / ")) for n, b in bodies if rx.search(b)]
        prose = 0
        for line in ledger_lines:
            if not rx.search(line):
                continue
            stripped = line
            for s in quoted_spans(line):
                stripped = stripped.replace('"' + s + '"', "")
            if rx.search(stripped):
                prose += 1

        print(
            json.dumps(
                {
                    "tok": tok,
                    "draft_text_hits": len(draft_hits),
                    "pending_hits": len(pend_hits),
                    "prose_mentions": prose,
                    "sample_draft": [s[:120] for s in draft_hits[:4]],
                    "sample_pending": [b for _, b in pend_hits[:2]],
                },
                ensure_ascii=False,
            )
        )


if __name__ == "__main__":
    main()
