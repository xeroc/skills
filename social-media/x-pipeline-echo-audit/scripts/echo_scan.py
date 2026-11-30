#!/usr/bin/env python3
"""Draft-text-layer echo check for the X tweet pipelines (see SKILL.md).

Corpus:
  1. every QUOTED span ("...") of 12+ chars on ledger lines that start with
     "- Draft", PLUS the indented beat sub-bullets that follow such a line.
     The ledger carries TWO Draft formats (seen 2026-11-28):
       A  - Draft: "full text ..." 179 chars incl. breaks, ...
       B  - Draft: original, 210 chars ...:
             - "beat one"
             - "beat two"
     A parser that reads only lines starting with "- Draft" prints every
     format-B draft as clean (false-negative class). Draft text lives in
     quoted fragments, never as TWEET blocks.
  2. the TWEET body of every ~/.hermes/*_pending_tweet.md (lines between
     "TWEET:" and the next labelled line). RATIONALE / POST / state lines
     are excluded.

Why a corpus and not a raw grep: a TWEET-block parser over the ledger
returns 0 blocks for every token (false-clean, 2026-10-27); a whole-line
regex on a common word over-matches the rationale prose that follows the
quote on the same line (false-positive, 2026-11-26: "terms" hit 60+ Draft
lines, every hit rationale). The quoted-span corpus returns the true 0/1
for the draft-text layer. The contextual-window grep over raw ledger text
remains the tool for the prose / rationale / source-quote layers - run
BOTH before spending a carrier. A hit inside a Draft line's rationale tail
(an in-run kill quote) means "considered, killed", not "spent" - inspect.

Quote matching: the one-line Draft form nests the draft's own quotes inside
the rationale's outer quotes as \" escapes, so a span may legally contain
\" - the regex accepts escaped quotes and the stored span is unescaped, so a
phrase typed with plain quotes still matches (2026-11-28: a draft written
minutes earlier scanned as virgin under the naive "[^"]+" span regex).

Usage:
    echo_scan.py PHRASE [PHRASE ...]      exact substring, case-insensitive
    echo_scan.py -w WORD [WORD ...]       whole-word carriers (letter/digit bounds)
    echo_scan.py -f FILE                  phrases one per line (# comments ok)
Options:
    --ledger PATH   default: fabian-writing-style/references/cron-tweet-pipeline.md,
                    located by category glob (skill placements move)
    --pending GLOB  default: ~/.hermes/*_pending_tweet.md (repeatable)
    -n N            context windows per phrase to print (default 3)
    -q              counts only

Exit 0 on a completed scan, 2 when no ledger spans could be loaded (an
empty corpus would print "clean" for every phrase - that is the 2026-10-27
false-clean class, so it is refused, not reported). Zero hits on a loaded
corpus = draft-text-layer clean, NOT a full clearance: same-day kill sets,
standing reservations and closer-frame audits still apply by set-check.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS_ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
LEDGER_RELPATH = os.path.join("references", "cron-tweet-pipeline.md")


def default_ledger():
    """Locate fabian-writing-style's ledger by category glob. Skill placements
    MOVE between category subdirs and the tree top (fabian-writing-style's own
    pitfall note) - never trust one hardcoded relative path. Returns '' when
    nothing resolves so main() can fail loudly instead of scanning nothing."""
    hits = sorted(glob.glob(os.path.join(SKILLS_ROOT, "*", "fabian-writing-style", LEDGER_RELPATH)))
    if hits:
        return hits[0]
    top = os.path.join(SKILLS_ROOT, "fabian-writing-style", LEDGER_RELPATH)
    return top if os.path.exists(top) else ""


DEFAULT_LEDGER = default_ledger()
DEFAULT_PENDING = os.path.join(os.path.expanduser("~"), ".hermes", "*_pending_tweet.md")
# A span may contain \" escapes (nested quotes in the one-line Draft form).
QUOTE_SPAN = re.compile(r'"((?:[^"\\]|\\.){12,})"')
STOP_PREFIXES = ("REPLY_TO:", "RATIONALE:", "POST:", "TIMESTAMP:", "# ACCOUNT STATE")
DRAFT_BULLET = re.compile(r"^\s*-\s*Draft\b")
BEAT_BULLET = re.compile(r"^\s{2,}-\s")   # indented sub-bullet (format B beats)


def ledger_spans(path):
    """Quoted draft spans from both Draft line formats (A: one line, B: header
    line + indented beat sub-bullets). Beat lines count only while the most
    recent bullet was a Draft bullet, so sub-bullets under other labels are
    never mistaken for draft text. Escaped quotes are normalised for matching."""
    out = []
    if not path:
        return out
    try:
        with open(path, encoding="utf-8") as f:
            in_draft = False
            for n, line in enumerate(f, 1):
                if DRAFT_BULLET.match(line):
                    in_draft = True
                elif in_draft and BEAT_BULLET.match(line):
                    pass
                else:
                    in_draft = False
                    continue
                for m in QUOTE_SPAN.finditer(line):
                    out.append((f"ledger L{n}", m.group(1).replace('\\"', '"')))
    except FileNotFoundError:
        print(f"note: ledger not found: {path}", file=sys.stderr)
    return out


def pending_tweets(pattern):
    out = []
    for p in sorted(glob.glob(pattern)):
        try:
            lines = open(p, encoding="utf-8").read().split("\n")
        except OSError as e:  # unreadable sibling file is a note, not a failure
            print(f"note: unreadable {p}: {e}", file=sys.stderr)
            continue
        body, grab = [], False
        for line in lines:
            if line.strip() == "TWEET:":
                body, grab = [], True
                continue
            if grab and line.startswith(STOP_PREFIXES):
                break
            if grab:
                body.append(line)
        text = "\n".join(body).strip("\n")
        if text:
            out.append((f"{os.path.basename(p)}:TWEET", text))
    return out


def context(text, start, end, window):
    a, b = max(0, start - window), min(len(text), end + window)
    snippet = text[a:b].replace("\n", " / ")
    return ("..." if a > 0 else "") + snippet + ("..." if b < len(text) else "")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Draft-text-layer echo check.")
    ap.add_argument("phrases", nargs="*", help="phrases to check")
    ap.add_argument("-w", "--words", action="store_true", help="whole-word match")
    ap.add_argument("-f", "--file", help="phrases one per line")
    ap.add_argument("--ledger", default=DEFAULT_LEDGER)
    ap.add_argument("--pending", action="append", default=None)
    ap.add_argument("-n", type=int, default=3, help="context windows per phrase")
    ap.add_argument("-q", "--quiet", action="store_true")
    args = ap.parse_args(argv)

    phrases = list(args.phrases)
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            phrases += [l.strip() for l in f if l.strip() and not l.startswith("#")]
    if not phrases:
        ap.error("no phrases given")

    corpus = ledger_spans(args.ledger)
    for pat in (args.pending or [DEFAULT_PENDING]):
        corpus += pending_tweets(pat)
    lowered = [(loc, t.lower()) for loc, t in corpus]
    n_ledger = sum(1 for loc, _ in lowered if loc.startswith("ledger"))
    print(f"corpus: {len(lowered)} draft-text spans "
          f"({n_ledger} ledger quotes, {len(lowered) - n_ledger} pending TWEET bodies)")
    if n_ledger == 0:
        # An empty corpus prints "clean" for every phrase. That is the 2026-10-27
        # false-clean class wearing a new hat - refuse to report it as a result.
        print(f"ERROR: no ledger spans loaded (ledger path: {args.ledger or '(unresolved)'}). "
              f"Pass --ledger PATH explicitly. No clean result is being reported.", file=sys.stderr)
        return 2

    with_hits = 0
    for ph in phrases:
        core = re.escape(ph.lower())
        rx = re.compile((r"(?<![a-z0-9])" + core + r"(?![a-z0-9])") if args.words else core)
        hits = []
        for loc, t in lowered:
            for m in rx.finditer(t):
                hits.append((loc, t, m.start(), m.end()))
        flag = "HIT " if hits else "clean"
        if hits:
            with_hits += 1
        print(f"{flag} {ph!r} -> {len(hits)}")
        if hits and not args.quiet:
            for loc, t, s, e in hits[: args.n]:
                print(f"      {loc}: {context(t, s, e, 60)}")
    print(f"summary: {len(phrases)} phrases, {with_hits} with hits, {len(phrases) - with_hits} clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
