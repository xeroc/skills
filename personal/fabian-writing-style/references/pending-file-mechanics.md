# Pending-file mechanics — pending_rewrite.py (law, 2026-11-08; usage verified 2026-11-22)

The pending-file overwrite in every tweet-pipeline run is MECHANICAL, never
transcribed. Hand-retyping the long `# ACCOUNT STATE` lines corrupts state;
the script splits on the `# POSTED` / `# ACCOUNT STATE` prefixes and preserves
old state lines byte-for-byte.

## Usage

    python3 /home/xeroc/.hermes/skills/personal/fabian-writing-style/scripts/pending_rewrite.py PENDING_PATH FRAGMENT_FILE

Absolute paths always (opencode-mirror law, addenda-52: relative calls or a
prior `cd` can resolve against the dotfiles mirror tree and silently target
mirror state). PENDING_PATH is e.g. `~/.hermes/riprap_pending_tweet.md`.

## Fragment file format

UTF-8 text with sections, each introduced by a `# NAME` line, NAME one of
STATE, TWEET, REPLY_TO, RATIONALE, POST:

    # STATE
    <one long line: the new ACCOUNT STATE body — no prefix, the script adds it>
    # TWEET
    <verbatim tweet text, blank lines preserved, until the next section>
    # REPLY_TO
    <one line, e.g. "(none - original)"; may be omitted — defaults to that>
    # RATIONALE
    <one paragraph until the next section>
    # POST
    <the exact x2llm post command; the tweet text passes through verbatim>

## What the script does

1. Keeps the existing `# POSTED` line as line 0.
2. Prefixes the STATE body with `# ACCOUNT STATE <UTC-now stamp> UTC: `.
3. Appends the old `# ACCOUNT STATE` lines in file order after the new one.
4. Writes TIMESTAMP / TWEET / REPLY_TO / RATIONALE / POST below.

## Pass gate — the verify prints

The script prints after writing:

- `state lines: N (was N-1)` — the count must increment by exactly one
- `tweet verbatim in file: True`
- `posted first: True`
- `stamp: <UTC ISO>`

A verification that prints nothing reads as FAILED — these prints are the
pass signal. Check them in the run log; never assume the write landed.

## Hand-rolled rewrite hazards (observed 2026-11-27, Tributary run)

A run that writes its OWN header rewrite instead of calling
`pending_rewrite.py` inherits two traps that cost a full recovery cycle:

- **Dedup key must be the FULL stamp token (date + time).** Keying on
  `split(":", 2)[1]` strips the time and collapses every same-day sibling
  pair — the 11-26T14:07 and 11-25T14:07 lines vanished from the header.
  Extract the stamp with `l.split(" ", 3)[3]`, never a colon split.
- **A re-run stacks duplicates.** A prepend-style rewrite adds its own line
  on every invocation; idempotence means "drop any line carrying THIS run's
  stamp before prepending", then print the stamp list and assert no dupes.
- **No backup exists.** `.hermes` is not a git tree and has no snapshot. If
  lines are lost, the sibling sessions' own `write_file` fragments carry the
  verbatim text: `session_search` the stamp string (FTS surfaces the run
  that grepped the file), scroll to the write call, pull the content from
  the persisted JSON, and re-insert with string-equality verification
  against the recovered fragment. Never reconstruct a truncated state line
  from memory — it is the cross-run calibration set.

## Sizing note

fabian-writing-style SKILL.md sits at the 100k-char skill-manage limit; do not
grow it to document new mechanics — add a references/ file and keep the
SKILL.md pointer to one line.
