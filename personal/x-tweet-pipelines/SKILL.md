---
name: x-tweet-pipelines
description: "Operate Fabian's X/Twitter automation: tweet pipelines for @tributaryso/@riprapxyz/@xer0c(Accord), the 👍/👎 approval flow, manual x2llm posts, and the append-only pending-tweet ledgers that carry spent-angle memory. @inveigoxyz (Inveigo brand account) is NOT a pipeline account — see its section for the playbook redirect."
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
- `germes-x-reply-scout`: Mon–Sat reply-target search for @xer0c, dedupe file
  `~/.hermes/x_reply_targets_seen.md`.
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

1. Recover verbatim from the current session's context first (anything the
   conversation actually read — e.g. a `head` capture).
2. Rebuild minimal ledger: header line, restored state lines, a new state
   line for the event, and a `LEDGER NOTE` naming what was lost.
3. Posted history older than the ledger is rebuildable by the next pipeline
   run via its live `from:<account>` pull — that part is low-stakes.

## Posting-adjacent pitfalls

- Never let a pipeline run call `x2llm post` (hard rule in every job prompt).
- Fresh founder posts count as kill vocabulary too — record them when noticed.
- Kill vocabulary = words/phrases from live posts the drafts must not reuse;
  spent-but-unposted drafts retire with their angle ("proposed-but-
  unapproved law" in the ledgers' own terms).
- Check `x2llm post --help` if unsure of flags (`--reply-to <id>` for replies).

## Reference

- `references/ledger-format.md` — full ledger anatomy, real ACCOUNT STATE
  examples, the grammar of a state line, and the deletion-incident
  reconstruction recipe (2026-10-27).
