#!/usr/bin/env python3
"""Verify a pipeline pending-tweet file after pending_rewrite.py (see SKILL.md).

Companion to fabian-writing-style's scripts/pending_rewrite.py. That script
prints five pass-gate lines, but its "tweet verbatim" check only tests that
the TWEET string occurs somewhere in the file. It does NOT test the thing
that would actually post wrong: the quoted body of the POST command drifting
from the TWEET block (a hand-typed POST, or a stale command). This script
checks that, plus the limits a proposal must meet.

    pending_verify.py PENDING_PATH [--max-chars=280]

Prints one line per check, "ok" or "FAIL", then "ALL CHECKS PASSED" or
"FAILED: <n>". Exit 0 only when everything passes. A run that prints nothing
reads as failed - never assume the write landed.

File shape it expects (what pending_rewrite.py writes):
    line 0            # POSTED ...
    1..N              # ACCOUNT STATE <stamp> UTC: <body>   (newest first)
    blank
    TIMESTAMP: <UTC ISO>
    TWEET:
    <verbatim tweet, blank lines preserved>
    blank
    REPLY_TO: <id + author> | (none - original)     <- content ON the label line
    blank
    RATIONALE: <one paragraph>                      <- content ON the label line
    blank
    POST: <the exact post command>                  <- MULTI-LINE: the tweet keeps
                                                        its blank-line beats

Two verifier bugs observed 2026-11-26, both in ad-hoc checks, neither in the
file: (1) looking for a bare "REPLY_TO:" line raised ValueError because the
label carries its content on the same line; (2) slicing the POST command as a
single line gave "body chars 0 / equals tweet: False" because the command
legitimately spans several lines. The POST block must be sliced from "POST:"
to end of file.

NEVER place the post-command text inside a shell command line (python3 -c
source included): the sandbox parser blocks the whole call on that shape.
Run this script by path; it reads the command from the file.
"""
import os
import re
import sys


def label_index(lines, prefix):
    for n, line in enumerate(lines):
        if line.startswith(prefix):
            return n
    return -1


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    max_chars = 280
    for a in argv:
        if a.startswith("--max-chars="):
            max_chars = int(a.split("=", 1)[1])
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    path = args[0]
    if not os.path.isabs(path):
        print(f"FAIL use an absolute path (relative paths can resolve against a "
              f"skill-mirror tree): {path}")
        return 1

    text = open(path, encoding="utf-8").read()
    lines = text.split("\n")
    fails = 0

    def check(name, ok, detail=""):
        nonlocal fails
        fails += 0 if ok else 1
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + (f" - {detail}" if detail else ""))

    i_ts = label_index(lines, "TIMESTAMP:")
    i_tw = label_index(lines, "TWEET:")
    i_rt = label_index(lines, "REPLY_TO:")
    i_ra = label_index(lines, "RATIONALE:")
    i_po = label_index(lines, "POST:")

    for name, i in (("TIMESTAMP label", i_ts), ("TWEET label", i_tw),
                    ("REPLY_TO label", i_rt), ("RATIONALE label", i_ra),
                    ("POST label", i_po)):
        check(name, i >= 0)

    check("POSTED line is line 0", lines[0].startswith("# POSTED"))
    states = sum(1 for l in lines if l.startswith("# ACCOUNT STATE"))
    check("ACCOUNT STATE lines present", states >= 1, f"{states} state lines")

    if i_ts >= 0:
        ts = lines[i_ts][len("TIMESTAMP:"):].strip()
        check("TIMESTAMP is UTC ISO",
              bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", ts)), ts)

    if not (i_tw >= 0 and i_rt > i_tw and i_po > i_rt):
        print("FAILED: label order or presence - cannot compare tweet and POST")
        return 1

    rt = lines[i_rt][len("REPLY_TO:"):].strip()
    check("REPLY_TO filled", bool(rt), rt[:90])

    tweet = "\n".join(lines[i_tw + 1:i_rt]).strip("\n")
    # The POST command is the LAST block and legitimately multi-line: slice it
    # from the "POST:" label to end of file, never as a single line.
    k = text.index("\nPOST:") + 1
    post = text[k:][len("POST:"):].strip("\n")
    first_q = post.find('"')
    last_q = post.rfind('"')
    body = post[first_q + 1:last_q] if 0 <= first_q < last_q else ""
    tail = post[last_q + 1:] if last_q >= 0 else ""

    check("TWEET non-empty", bool(tweet.strip()), f"{len(tweet)} chars")
    check("TWEET within limit", 0 < len(tweet) <= max_chars, f"{len(tweet)}/{max_chars}")
    check("POST command present", post.startswith("x2llm "), post[:40])
    check("POST body equals TWEET", body == tweet,
          "identical" if body == tweet
          else f"post body {len(body)} chars vs tweet {len(tweet)}")

    reply = re.search(r"--reply-to\s+(\d+)", tail)
    if reply:
        check("POST --reply-to matches REPLY_TO", reply.group(1) in rt, reply.group(1))
    else:
        check("POST is an original (no --reply-to)",
              "(none" in rt or "original" in rt.lower())

    if fails:
        print(f"FAILED: {fails}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
