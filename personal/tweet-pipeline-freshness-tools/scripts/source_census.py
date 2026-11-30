#!/usr/bin/env python3
"""Rank the files of an angle mine by how often the pipeline ledger names them.

Scripted form of the all-blocked-menu move (fabian-writing-style,
x-pipeline-addenda-65 law 1): when every fresh-left pick is dated or
cooling, list the files of a mine and read the ones no ledger entry has
ever read.

Usage:
    source_census.py LEDGER DIR [DIR ...] [--recursive] [--ext .rs .md]
                       [--pending PATH ...] [--top N]

Per file: ledger mention count + line count. Mention key:
  * file names that start with four digits and a dash -> "ADR-NNNN"
    (apps/docs/adr/accord/0027-domain-....md -> ADR-0027)
  * otherwise the file stem as a whole word, with or without the
    extension (instructions/stake.rs -> "stake" / "stake.rs")
index.* files are skipped (the key would over-match).

0 mentions = never read by any ledger entry -- a CANDIDATE, not a
clearance: cluster adjacency, founder-hot surfaces, reservations and the
payoff-collision screen still apply before drafting from it. Generic
stems (data, state, mod) over-match; read counts as "at least", trust
only the 0. Output ascending by mentions, then lines descending.
"""
import argparse
import os
import re
import sys


def mention_key(fname):
    m = re.match(r"^(\d{4})-", fname)
    if m:
        return "ADR-" + m.group(1), None
    stem, ext = os.path.splitext(fname)
    return (stem or None), ext.lstrip(".")


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("ledger", help="cron-tweet-pipeline.md path")
    ap.add_argument("dirs", nargs="+", help="files and/or directories to census")
    ap.add_argument("--recursive", action="store_true")
    ap.add_argument("--ext", nargs="*", default=None, help="only these extensions, e.g. .rs .md")
    ap.add_argument("--pending", nargs="*", default=[], help="pending files to count too")
    ap.add_argument("--top", type=int, default=0, help="print only the first N rows")
    a = ap.parse_args()

    corpus = open(a.ledger, encoding="utf-8", errors="replace").read()
    for p in a.pending:
        if os.path.exists(p):
            corpus += "\n" + open(p, encoding="utf-8", errors="replace").read()

    files = []
    for d in a.dirs:
        if os.path.isfile(d):
            files.append(d)
            continue
        if a.recursive:
            for root, _, names in os.walk(d):
                files += [os.path.join(root, n) for n in sorted(names)]
        else:
            files += [os.path.join(d, n) for n in sorted(os.listdir(d)) if os.path.isfile(os.path.join(d, n))]
    files = [f for f in files if (not a.ext) or os.path.splitext(f)[1] in a.ext]

    rows = []
    for f in files:
        key, ext = mention_key(os.path.basename(f))
        if not key or key == "index":
            continue
        pattern = r"\b" + re.escape(key) + (r"(\." + re.escape(ext) + r")?" if ext else "") + r"\b"
        try:
            with open(f, encoding="utf-8", errors="replace") as fh:
                lines = sum(1 for _ in fh)
        except OSError:
            continue
        rows.append((len(re.findall(pattern, corpus)), lines, key, f))
    rows.sort(key=lambda r: (r[0], -r[1], r[3]))
    if a.top:
        rows = rows[: a.top]

    print(f"{'mentions':>8} {'lines':>6}  {'key':14s} path")
    for m, n, k, f in rows:
        print(f"{m:8d} {n:6d}  {k:14s} {f}")
    virgin = sum(1 for r in rows if r[0] == 0)
    print(f"\n{len(rows)} files, {virgin} with 0 mentions (never read by the ledger)")


if __name__ == "__main__":
    sys.exit(main())
