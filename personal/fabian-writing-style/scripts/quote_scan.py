#!/usr/bin/env python3
"""Ever-run carrier scan for the cron-tweet-pipeline ledger.

Implements the 2026-11-10 quote-fragment law (fabian-writing-style,
references/x-pipeline-addenda.md): draft text lives inside double-quoted
fragments of Draft-shape bullets, so scanning quoted spans separates
draft-text hits from surrounding rationale prose — and each hit is DATED
by its owning ^## header (the ledger runs newest first), never by era
guess. The window finds the hits, the quote-scan classifies them, the
header-capture dates them.

Usage:
    quote_scan.py TOKEN [TOKEN ...]               # window grep + quote layer
    quote_scan.py --quotes TOKEN [TOKEN ...]      # draft-text layer only
    quote_scan.py --window 140 TOKEN [TOKEN ...]  # wider context
    quote_scan.py --ledger /path/ledger.md TOKEN [TOKEN ...]

Default ledger: this skill's references/cron-tweet-pipeline.md.
Tokens are lowercase-matched as substrings — substring-inside-common-word
is a false-positive family (the 11-08 "fault" inside "default" law):
inspect every printed context line-by-line and dismiss container families
before reading any count as fresh.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LEDGER = os.path.normpath(
    os.path.join(HERE, "..", "references", "cron-tweet-pipeline.md")
)
INTRO = "(intro notes - above the first entry; restable past the rotation window)"


def main():
    args = sys.argv[1:]
    mode = "both"
    window = 110
    tokens = []
    ledger = os.environ.get("LEDGER", DEFAULT_LEDGER)
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--quotes":
            mode = "quotes"
        elif a == "--window":
            i += 1
            window = int(args[i])
        elif a == "--ledger":
            i += 1
            ledger = args[i]
        else:
            tokens.append(a)
        i += 1
    if not tokens:
        sys.exit(__doc__)

    lines = open(ledger, encoding="utf-8").read().splitlines()
    quoted = {}   # (line_idx, token) -> quoted draft-text span
    windows = {}  # (line_idx, token) -> raw-line context window
    headers = {}  # (line_idx, token) -> owning entry header
    header = INTRO
    for idx, line in enumerate(lines):
        if line.startswith("## "):
            header = line.strip()
        low = line.lower()
        for t in tokens:
            key = (idx, t)
            headers.setdefault(key, header)
            if mode in ("both", "quotes"):
                for q in re.finditer(r'"([^"]{8,400})"', line):
                    if t.lower() in q.group(1).lower():
                        quoted[key] = q.group(1)
                        break
            if mode == "both" and key not in windows:
                m = re.search(re.escape(t.lower()), low)
                if m:
                    s, e = m.span()
                    windows[key] = line[max(0, s - window): min(len(line), e + window)]

    for key in sorted(set(quoted) | set(windows)):
        idx, t = key
        print("=== L%d [%s] in: %s" % (idx + 1, t, headers[key]))
        if key in quoted:
            print('   QUOTED: "%s"' % quoted[key])
        if key in windows and key not in quoted:
            print("   window: %s" % windows[key])
        print()


if __name__ == "__main__":
    main()
