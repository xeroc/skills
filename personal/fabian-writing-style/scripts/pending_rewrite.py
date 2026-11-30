#!/usr/bin/env python3
"""Assemble a pipeline pending-tweet file (POSTED + new STATE + old states + draft).

Implements the 2026-11-08 "pending-file rewrite is mechanical, never
transcribed" law from fabian-writing-style's x-pipeline addenda: long
ACCOUNT STATE lines are preserved byte-for-byte by splitting on the
'# POSTED' / '# ACCOUNT STATE' prefixes instead of retyping them.

Usage:
    pending_rewrite.py PENDING_PATH FRAGMENT_FILE

FRAGMENT_FILE is UTF-8 text with sections, each introduced by a line
'# NAME' where NAME is one of STATE, TWEET, REPLY_TO, RATIONALE, POST:

    # STATE
    <one long line: the new ACCOUNT STATE body>
    # TWEET
    <verbatim tweet text, blank lines preserved, until the next section>
    # REPLY_TO
    <one line, e.g. "(none - original)">
    # RATIONALE
    <one paragraph until the next section>
    # POST
    <the exact x2llm post command; a multi-line quoted tweet passes
    through verbatim — the tweet-verbatim verify print is the gate>

REPLY_TO may be omitted; it defaults to "(none - original)". The script
stamps UTC now, prefixes the STATE body with '# ACCOUNT STATE <stamp>
UTC: ', keeps the existing '# POSTED' line as line 0, appends the old
'# ACCOUNT STATE' lines in file order after the new one, then writes
TIMESTAMP / TWEET / REPLY_TO / RATIONALE / POST. Verify prints: state
count increment, tweet-verbatim, POSTED-first. A verification that
prints nothing reads as failed — these prints are the pass signal.
"""
import sys
from datetime import datetime, timezone

SECTIONS = ("STATE", "TWEET", "REPLY_TO", "RATIONALE", "POST")


def parse_fragment(path):
    sections = {}
    cur, buf = None, []
    with open(path) as f:
        for line in f.read().splitlines():
            if line.startswith("# "):
                name = line[2:].strip()
                if name in SECTIONS:
                    if cur:
                        sections[cur] = "\n".join(buf).strip("\n")
                    cur, buf = name, []
                    continue
            buf.append(line)
    if cur:
        sections[cur] = "\n".join(buf).strip("\n")
    missing = {"STATE", "TWEET", "RATIONALE", "POST"} - set(sections)
    if missing:
        sys.exit("fragment missing sections: %s" % sorted(missing))
    sections.setdefault("REPLY_TO", "(none - original)")
    return sections


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    pending, fragment = sys.argv[1], sys.argv[2]
    s = parse_fragment(fragment)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(pending) as f:
        lines = [l.rstrip("\n") for l in f.readlines()]
    posted = [l for l in lines if l.startswith("# POSTED")]
    old_states = [l for l in lines if l.startswith("# ACCOUNT STATE")]
    if not posted:
        sys.exit("no # POSTED line found - refusing to rewrite")
    n_before = len(old_states)

    new_state = "# ACCOUNT STATE %s UTC: %s" % (stamp[:-1], s["STATE"])
    out = (
        posted[0] + "\n"
        + new_state + "\n"
        + "\n".join(old_states) + "\n"
        + "\nTIMESTAMP: " + stamp + "\n"
        + "TWEET:\n" + s["TWEET"] + "\n\n"
        + "REPLY_TO: " + s["REPLY_TO"] + "\n\n"
        + "RATIONALE: " + s["RATIONALE"] + "\n\n"
        + "POST: " + s["POST"] + "\n"
    )
    with open(pending, "w") as f:
        f.write(out)

    with open(pending) as f:
        check = f.read()
    n_after = sum(1 for l in check.splitlines() if l.startswith("# ACCOUNT STATE"))
    print("WROTE", len(check), "bytes")
    print("state lines:", n_after, "(was %d)" % n_before)
    print("tweet verbatim in file:", s["TWEET"] in check)
    print("posted first:", check.splitlines()[0].startswith("# POSTED"))
    print("stamp:", stamp)


if __name__ == "__main__":
    main()
