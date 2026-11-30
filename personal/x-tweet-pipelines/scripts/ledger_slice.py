#!/usr/bin/env python3
"""Slice the big cron-tweet-pipeline ledger (newest-first) without reading it whole.

Usage:
    ledger_slice.py head <lo> <hi> [LEDGER_PATH]   # print entries lo..hi inclusive (1 = newest)
    ledger_slice.py grep <regex> [LEDGER_PATH]     # context windows per hit, with entry index + header
    ledger_slice.py headers [N] [LEDGER_PATH]      # list the first N headers (default 10)

Entry 0 is the intro block above the first `## ` header (early-era notes).
Draft text lives as quoted fragments inside bullets — grep contextually
and inspect hits line by line; a TWEET-block parser finds nothing.
Default LEDGER_PATH resolves the fabian-writing-style skill by category
glob (skill placements move between category subdirs).
"""
import glob
import re
import sys

def resolve():
    hits = glob.glob('/home/xeroc/.hermes/skills/*/fabian-writing-style/references/cron-tweet-pipeline.md')
    if not hits:
        sys.exit('ledger not found via category glob ~/.hermes/skills/*/fabian-writing-style/references/')
    return hits[0]

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    mode = argv[1]
    ledger = resolve()
    for a in argv[2:]:
        if a.endswith('.md') and '/' in a:
            ledger = a
    text = open(ledger, encoding='utf-8').read()
    parts = re.split(r'(?m)^(?=## )', text)
    if mode == 'head':
        lo, hi = int(argv[2]), int(argv[3])
        for i in range(lo, hi + 1):
            if i < len(parts):
                print(f'=================== ENTRY {i} ===================')
                print(parts[i][:12000])
    elif mode == 'grep':
        pat = re.compile(argv[2], re.I)
        n = 0
        for i, p in enumerate(parts):
            hdr = p.split('\n', 1)[0][:70]
            for m in pat.finditer(p):
                n += 1
                s = max(0, m.start() - 110)
                e = min(len(p), m.end() + 110)
                print(f'[{i}|{hdr}] ...{p[s:e].replace(chr(10), " / ")}...')
        print('TOTAL HITS', n)
    elif mode == 'headers':
        n = int(argv[2]) if len(argv) > 2 and argv[2].isdigit() else 10
        for p in parts[1:n + 1]:
            print(p.split('\n', 1)[0])
        print('total entries', len(parts) - 1)
    else:
        print(__doc__)
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
