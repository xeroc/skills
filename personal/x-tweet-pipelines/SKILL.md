---
name: x-tweet-pipelines
description: "Operate Fabian's X/Twitter automation: tweet pipelines for @tributaryso/@riprapxyz/@xer0c(Accord), the x-reply-scout reply-target job (incl. Inveigo prospecting), the 👍/👎 approval flow, manual x2llm posts, and the append-only pending-tweet ledgers that carry spent-angle memory. @inveigoxyz (Inveigo brand account) is NOT a pipeline account — see its section for the playbook redirect."
version: 1.0.0
category: personal
metadata:
  hermes:
    tags: [x, twitter, x2llm, pipelines, cron, riprap, tributary, accord, ledgers]
---

# X Tweet Pipelines (Fabian's X accounts)

Any message that touches posting on X for Fabian: approvals of pipeline drafts
(👍 / 👎 / "send <name>"), requests to post custom text on @tributaryso,
@riprapxyz, or @xer0c, questions about pipeline state, or anything naming the
pending-tweet files. Note: the `xurl` skill documents a DIFFERENT CLI — these
accounts are driven by **x2llm** (JSON out, read + post).

## The moving parts (verify live with `hermes cron list`)

- 3 tweet pipelines (tributaryso / riprapxyz / xer0c=Accord), 2×/day each,
  deliver proposals to Fabian's Telegram DM, never post on their own.
- Drafts + state live in `~/.hermes/{tributary,riprap,accord}_pending_tweet.md`.
- `x-reply-scout` (renamed from germes-x-reply-scout 2026-11-04): Mon–Sat
  reply-target scout for @xer0c (job id 37ff50512e32) — search queries PLUS
  both home timelines since 2026-11-11 (for_you tab first: surfaces authors
  he doesn't yet follow, which is the point of the expansion). Dedupe file
  `~/.hermes/x_reply_targets_seen.md`. Deliverable = ONLY category headlines
  + full tweet links + verbatim tweet content — Fabian explicitly rejected
  metrics/angles/recommendations annotations ("just the pure links and the
  content"). Category H prospects Inveigo users (controversial-thesis
  authors); @inveigoxyz posting itself still follows the GTM playbook
  redirect below. Runbook: references/x-reply-scout.md.
- Pipeline run outputs land in `~/.hermes/cron/output/<job_id>/<timestamp>.md`.

## @inveigoxyz is NOT a pipeline account

Inveigo brand-account work (posts, replies, likes, research) is governed by
the GTM operating playbook at
`~/projects/Accord/inveigo/meta/go-to-market/AGENTS.md` (§Inveigo), not by
this skill. Key differences: drafts land as `Q-` entries in
`meta/go-to-market/state/inveigo/queue.md` behind the playbook's Telegram
approval path (`send <Q-id>` / 👍); every x2llm call MUST pass
`-u inveigoxyz` (the stored default is xer0c — brand content posted as the
founder is the catastrophic failure); copy must obey the playbook's hard
voice rules (vocabulary law, honesty rule, locked taglines). Asked to post
for Inveigo? Load that playbook and follow its session protocol: read
`state/STATE.md` → execute NEXT → write state + log before the session ends.

## Standing rule — approval before ANY public post

Operator instruction (2026-10-27, explicit): nothing goes out publicly on
ANY social platform — any account, pipeline or ad-hoc, posts / replies /
likes alike — without approval first. An unprompted "just post this"
request still gets a draft + explicit approval; ambiguous approval does
not count — ask.

## Approval protocol (pipeline proposals)

- "send <name>" or 👍 → post the freshest pending draft for that account.
- 👎 → discard draft; mark it spent in the ledger (see below).
- Edits → apply, re-confirm before posting. NEVER post unapproved text.

## Manual post protocol (Fabian dictates text)

His dictation IS the approval — for that exact text only.

1. `x2llm prime` (always first).
2. `x2llm -u <account> post "<text>"` (accounts: riprapxyz, tributaryso,
   xer0c = default).
3. On HTTP 226 "looks automated": retry ONCE, then offer a manual paste
   string. Do not hammer — reads usually still work while posts are flagged.
4. MANDATORY ledger update — a manual post is live kill vocabulary:
   append a `# ACCOUNT STATE` line to that account's pending file recording
   the post URL + exact text ("treat as spent angle"), and mark any pending
   draft it supersedes as spent-unposted. See references/ledger-format.md.
5. If a pipeline draft was pending, overwrite ONLY the draft section — never
   delete the file.

## Ledger invariants (hard rules)

- The pending files are **append-only ledgers**, not disposable drafts:
  header `# POSTED` line → stacked `# ACCOUNT STATE` lines (newest first,
  each written by a pipeline run or a manual post) → current draft block.
- ACCOUNT STATE lines are the pipelines' spent-angle / kill-vocabulary
  memory. Losing them risks re-proposing a spent angle or echoing Fabian's
  own live wording back at him.
- **Never `rm` these files.** Overwrite the draft block only. If the file
  must be rebuilt, keep an honest `LEDGER NOTE` marker that history was
  truncated.
- Deleting one is not recoverable from cron outputs: run outputs contain the
  job prompt + a one-line status, NOT the ledger contents. The only faithful
  copy is the file itself (plus whatever the current session happened to read).

## If a ledger is damaged or lost

Lines lost are usually SIBLING runs' state lines — their verbatim text is
NOT in the current session's context. Ordered recovery (proven 2026-11-27,
three lines recovered byte-identical):

1. Recover from the current session's context what it actually read in full
   (an initial `read_file` of the file; display-truncated lines do NOT count).
2. Pull the rest from the **session store**: `session_search` the stamp as a
   quoted phrase (`"ACCOUNT STATE 2026-11-25T14:07"`). FTS often surfaces a
   sibling run that merely grepped the file — that still names the owning
   session. If the write call is outside the ±5 window, list the persisted
   JSON's `tool_calls` (`/tmp/hermes-results/call_*.txt`) for the
   `write_file` whose path contains `fragment`, note the message id, and
   scroll to it (`session_id` + `around_message_id`). The fragment's
   `# STATE` body IS the line; prepend `# ACCOUNT STATE <stamp> UTC: `.
   Do NOT broad-scan the `.db` files with LIKE — it times out.
3. Re-insert and verify by string equality against the recovered fragment;
   print the stamp list; assert no duplicate stamps and `# POSTED` first.
4. Only then: a new state line for the event, and an honest `LEDGER NOTE`
   naming anything still missing. Never reconstruct a truncated line from
   memory — a plausible guess is worse than a gap.
5. Posted history older than the ledger is rebuildable by the next pipeline
   run via its live `from:<account>` pull — that part is low-stakes.

**How damage happens:** hand-rolling the header rewrite instead of calling
`pending_rewrite.py`. Two traps: a dedup key taken from the DATE only
(`split(":", 2)[1]`) collapses every same-day sibling pair; and a re-run of a
prepend-style rewrite stacks duplicates. Rule: use the script; if you must
hand-roll, read the state-line COUNT after every write — it must rise by
exactly one, a drop means stop and recover before writing again. `~/.hermes`
has no git tree or snapshot backup.

## Posting-adjacent pitfalls

- Never let a pipeline run call `x2llm post` (hard rule in every job prompt).
- Fresh founder posts count as kill vocabulary too — record them when noticed.
- Kill vocabulary = words/phrases from live posts the drafts must not reuse;
  spent-but-unposted drafts retire with their angle ("proposed-but-
  unapproved law" in the ledgers' own terms).
- Check `x2llm post --help` if unsure of flags (`--reply-to <id>` for replies).
- A staged ledger entry (`ledger-pending-append-<ts>.md` in the
  fabian-writing-style references) is the OWNING pipeline's duty on its next
  terminal-enabled run — append it via `ledger_append.py` BEFORE the run's
  own entry, verify header order, delete the staged file. Observed: one sat
  two days while four sibling runs each deferred it.
- No heredocs (`python3 - <<'EOF'`) in cron runs — the sandbox gates them to
  `pending_approval`. The gate is the heredoc SHAPE: an EMPTY leftover
  `<<'EOF' / EOF` stub inside a longer chain kills the whole chain
  (2026-11-25). No `$(wc -c < f)` input-redirect substitutions inside a
  chained `echo` either — hard-blocked as a malformed payload, atomically
  (nothing runs; re-count before retrying split out). Run counts and
  scripts as separate plain calls. Write helpers to a time-stamped /tmp
  file; the reusable ledger slicer ships as `scripts/ledger_slice.py`.
- Build kill sets from the sibling pending files' QUOTED draft text, never
  from a list edited by hand; re-derive a reported hit against the actual
  sibling text before killing a phrase. Frame collisions reach opener
  skeleton shape (verb + wh-complement), not only closers and token roots.
- A code weak spot found during a source-verify read is an ENGINEERING FLAG
  (ledger + project skill + a side note to Fabian), never copy.
- Full mechanics: references/pipeline-run-mechanics.md.

## Cron approval-guard pitfall (can eat reply-scout query batches)

`approvals.cron_mode: deny` (default) blocks pattern-flagged terminal
commands in cron jobs — visible as `pending_approval` warnings in
`~/.hermes/logs/errors.log`. The job prompt tells the agent to skip blocked
queries and continue; it usually self-recovers by rephrasing, but a burst
can cost a whole category for that run (2026-11-04: first batch incl.
Category A blocked). Sporadic single entries across runs are normal. Fix if
it recurs (offered 2026-11-04, Fabian undecided):
`hermes config set approvals.cron_mode approve`. Full diagnosis recipe +
manual-run verification: references/x-reply-scout.md.

## Reference

- `references/pipeline-run-mechanics.md` — drafting-run mechanics: staged
  ledger-entry discharge, heredoc-gate escape, kill-set verification,
  pick-screening walls (negation-qualifier / banked-halves menu slip /
  gloss-noun heat / reservation-parked virgin fact), file-level census when
  every menu floor is out, positive rendering of source-negated mechanisms,
  opener-shape frame collision, engineering-flag handling, pending_rewrite
  usage incl. the FIVE-LABEL pass gate, the label-quirk re-run procedure and
  the never-hand-roll count gate (2026-11-27),
  cron gates beyond the heredoc (execute_code blocked, bare `rm` gated,
  ste_check.py path), the ADR-granularity census that follows the
  file-level census (ADR-number greps are pipeline-ambiguous; count
  Draft-line hits per own-lineage entry; "UNCLAIMED" remainder notes),
  state-pull helpers must take the new file as an argument, effect-level
  gloss for fail-closed mechanisms, verb heat by header rank (2026-11-26),
  line-based header-rank mapping with an INTRO exclusion (the byte-offset
  probe inverted hot/cold), `python3 -c` set-intersection sandbox trip,
  asks inside competitor-promo threads stay rejects, `nothing` in an
  additive tail counts against the negation budget, virgin-file screening
  by field name before any verify read (2026-11-27), the soft-drop
  construction SERIES audit + drop-free fallback, the named-and-dropped
  reply acceptance class with quote-led openers, one-proposal banking of
  the in-window original when a reply wins the slot (2026-12-01).
- `scripts/ledger_slice.py` — slice/grep the ~1.8 MB run ledger newest-first
  without reading it whole (`head lo hi`, `grep <regex>`, `headers [n]`).
- `references/ledger-format.md` — full ledger anatomy, real ACCOUNT STATE
  examples, the grammar of a state line, and the deletion-incident
  reconstruction recipe (2026-10-27).
- `references/x-reply-scout.md` — reply-scout runbook: output contract,
  category structure incl. Inveigo prospecting, manual-run verification
  recipe, cron approval-guard forensics (2026-11-04).
