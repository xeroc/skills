# Pending-Tweet Ledger Format (x-tweet-pipelines)

Anatomy of `~/.hermes/{tributary,riprap,accord}_pending_tweet.md`, distilled
from the riprap ledger on 2026-10-27. Structure top-to-bottom:

```
# POSTED <UTC ISO> — <post URL> (approved by Fabian in TG). History preserved below this line.
# ACCOUNT STATE <newest first — one per pipeline run AND one per manual post>
... older ACCOUNT STATE lines ...
<current draft block: UTC ISO timestamp / TWEET: / REPLY_TO: / RATIONALE: / POST:>
```

## ACCOUNT STATE line grammar

Each line packs what the next run must know, in this order:

1. **Timestamp + trigger** — `# ACCOUNT STATE 2026-10-27 14:58 UTC:` (pipeline
   run) or `# ACCOUNT STATE 2026-10-27 16:35 UTC (manual, Hermes for Fabian):`
2. **Posting-state pull** — `from:<account> since:<date> → N rows
   (shape-verified: tweets+cursor, no error key)` — proves the live X read.
3. **New live posts found** — URL + quoted text, flagged `= live kill
   vocabulary`. Founder-run posts are marked `no pipeline draft involved`.
4. **Draft disposition** — `<date>T<time> <angle-name> draft unposted →
   spent under the proposed-but-unapproved law, overwritten by this file,
   overwrite named in the proposal.` (The pipelines call this the
   proposed-but-unapproved law: a proposed angle retires when the next draft
   overwrites it, even if nothing was ever posted.)
5. **Own-thread sweep** — reply counts on own roots, outsider asks, whether
   reply windows are open or closed.

## Real examples (riprap, verbatim 2026-10-27)

Pipeline-run line:

    # ACCOUNT STATE 2026-10-27 14:58 UTC: term-free posting-state pull
    from:riprapxyz since:2026-10-10 → 17 rows (shape-verified: tweets+cursor,
    no error key) → NEW founder-run live post 12:56 UTC — https://x.com/riprapxyz/status/2115064974456594489
    ("riprap now supports user-defined Pools / wizard / …" = live kill
    vocabulary; no pipeline draft involved) → the 10-27T07:46 no-staff draft
    unposted → spent under the proposed-but-unapproved law, overwritten by
    this file, overwrite named in the proposal. Own-thread sweep: …

Manual-post line (written after Fabian dictated a post, 2026-10-27):

    # ACCOUNT STATE 2026-10-27 16:35 UTC (manual, Hermes for Fabian): Fabian
    hand-wrote and posted original https://x.com/riprapxyz/status/2115100627449651523
    ("it's weird. really weird. You can make a Mutual on riprap with
    immutable policy. almost like we couldn't decide: mutual, immutual,
    immortal ...") — live kill vocabulary now includes weird/immutual/immortal
    wordplay, treat as spent angle. The 10-27T14:58 landing-page-vocabulary
    draft … went unposted → spent under the proposed-but-unapproved law.
    LEDGER NOTE: this file was accidentally deleted 10-27 ~16:30 UTC and
    rebuilt from surviving context; …

## Deletion-incident reconstruction recipe (2026-10-27)

What happened: after posting Fabian's manual text, I `rm`'d
`riprap_pending_tweet.md` to "clear the stale draft". The file was the
ledger. Recovery:

1. **Cron outputs are NOT a backup.** `~/.hermes/cron/output/<job_id>/` holds
   the job prompt + a one-line final status per run. Verify with
   `tail <output>.md` — the "## Response" section is one line. Verbatim
   ledger content does not exist there.
2. Recover whatever the current session actually read into context (here: a
   `head -5` capture had the operative state lines 10-26 onward, verbatim).
3. Rebuild in original order (header → newest-first state lines), prepend a
   new state line for the triggering event, and include an honest
   `LEDGER NOTE:` naming the loss and what survived.
4. Older "history preserved" sections are posted-tweet history; the next
   pipeline run rebuilds that from its live `from:<account>` pull. Loss is
   cosmetic, not operational.
5. Log manual posts as state lines from now on (step 4 of the manual-post
   protocol in SKILL.md) so kill vocabulary survives even if drafts churn.

Rule that falls out: treat these files like ledgers/hledger journals —
append-only, overwrite the draft block only, never `rm`.
