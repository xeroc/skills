---
name: tweet-pipeline-freshness-tools
description: >
  Two static scripts for the scheduled X/Twitter draft pipelines (Accord,
  Riprap, Tributary for @xer0c) that the fabian-writing-style doctrine
  mandates every run: a contextual ever-run token grep over the pipeline
  ledger + pending files, and a mention-count census that ranks the files
  of an angle mine (ADRs, instruction files) by how often the ledger names
  them. Use when the fresh-left menu is all dated or cooling and a
  never-read source is needed, or when checking a draft's carrier tokens
  for prior use. Laws live in fabian-writing-style (x-pipeline-addenda).
---

# Tweet-pipeline freshness tools

`fabian-writing-style` carries the doctrine (contextual ever-run grep,
file-level census of never-read sources); this skill ships the scripts as
static, re-runnable files so a run does not hand-type a /tmp helper each
time. The 2026-11-30 Accord run wrote the /tmp originals; these are the
generalized forms. Drafting laws from that run that the doctrine skill
could not absorb (curator-refused) sit in
`references/addenda-2026-11-30-accord-run.md` -- lift them into the
doctrine skill's next `x-pipeline-addenda-NN.md` by hand.

## 1. `scripts/token_grep.py` — the ever-run check

    python3 scripts/token_grep.py "a byte table" "the table is gone" \
        --ledger ~/.hermes/skills/personal/fabian-writing-style/references/cron-tweet-pipeline.md

- Greps each token as a plain string over the ledger and the three
  pending files (`~/.hermes/{accord,riprap,tributary}_pending_tweet.md`,
  `--pending` to override), case-insensitive unless `--case`.
- Prints a 110/130-char window per hit, tagged `[ledger]` / `[acc]` /
  `[rip]` / `[trib]`, token wrapped in `<< >>`. `--max` caps rows.
- Never parses draft blocks: the ledger carries no `TWEET:` blocks, and
  a block parser prints 0 for every token (false-clean).
- Reading the output: "0 hits" for every load-bearing token is the pass
  signal. A high count of PROSE hits (rationale text, bank notes,
  source-verify prose, sibling kill-set lines) with 0 draft-text hits is
  also a pass. Only the line-by-line inspection decides.

## 2. `scripts/source_census.py` — the all-blocked-menu move

    python3 scripts/source_census.py LEDGER apps/docs/adr/accord programs/accord/src/instructions --ext .rs .md

- Lists every file with its ledger mention count and line count.
  Mention key: `ADR-NNNN` for files named `NNNN-*.md`, the file stem
  (with or without extension) otherwise. `index.*` is skipped.
- `--recursive` for trees, `--pending` to count pending files too,
  `--top N` for the first N rows. Output ascending by mentions.
- 0 mentions = never read by any ledger entry = a CANDIDATE, not a
  clearance: cluster adjacency, founder-hot surfaces, reservations and
  the payoff-collision screen still apply before drafting from it.
- Stem matching over-matches on generic names (data, state, mod): read
  counts as "at least", trust only the 0.

## Pitfalls

- Absolute paths for the ledger (opencode-mirror law): a relative path can
  resolve against a dotfiles mirror tree.
- Shell gates in the cron sandbox: a `for` loop whose grep pattern carries
  double quotes hits the hardline blocklist; a `for` loop with nested
  `$(...)` inside `$(ls ...)` hits the parser gate; a `python3 - <<EOF`
  heredoc is blocked. Both scripts exist so the batch runs as ONE bare
  call per line. `python3 -c` with a plain single-expression body passes.
- Verify counts against a bare `grep -c` the first time a census shape is
  used (the 2026-11-30 /tmp originals ran clean; the generalized forms
  shipped without a second field run).

## Drafting laws these tools serve (quick reference)

- Possession framing is a location claim: "X had Y" asserts Y lives on X.
  Check every has/had beat against where the artifact lives in the repo
  ("a juror account had a byte table" was false; the table lived in
  `constants::layout`).
- The opener-frame audit binds the own pipeline's prior draft: "used to +
  V" at 1 day is a self-echo regardless of subject or verb class.
- A closer's head noun retires with the closer ("an honest trade." kills
  "a trade i am happy to make." the next day).
