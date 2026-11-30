# x-pipeline-addenda-65 (2026-11-25T14:07, Tributary pm run)

Numbered successor to x-pipeline-addenda-64; highest number wins.
Full run record: cron-tweet-pipeline.md, "Per-mint delegate blast-radius
rationale original + wrapper delivery (Tributary run, 2026-11-25T14:07)".
This file carries the reusable laws only.

## 1. An exhausted CF mine + all-blocked floors → file-level census of never-read sources

When `grep -rhoE "CF-[0-9]{3}" programs/tributary/src --include=*.rs | sort | uniq -c`
enumerates a mine whose EVERY member is drafted (Tributary 2026-11-25: 12
CFs, zero never-run remainder) AND every dated family floor is ≥1 day out,
the all-blocked-menu law's next move is a FILE-LEVEL census, not menu
archaeology: list the source files no ledger entry has ever read (shared/*,
the small instruction files, policies/*) and read them for comment-backed
facts. The least-mined-surface doctrine applied at file granularity. Observed:
ADR-0001's blast-radius rationale paragraph sat un-drafted for seven weeks
while every menu pointed at the CF list; the file read that surfaced it was
`shared/delegation.rs` (56 lines), reached in one `ls` + one `cat`.

Two receipts ride along:
(a) A skill table row can UNDER-claim the code. The tributary SKILL.md
account-hierarchy row reads "PaymentsDelegate — LEGACY global delegate —
deprecated; the UserPayment PDA is the delegate now", and CONTEXT.md's
gloss says the legacy PDA is "still accepted by execute_composable" — the
code accepts it in BOTH execute paths (execute_payment.rs L70-73,
execute_composable.rs L766-769, `token_account_has_any_delegate`). The row
and the gloss are claims; the code is the receipt (inherited-claims law,
now extended to "deprecated" labels: deprecated ≠ refused).
(b) Delegation state, if recorded: (trib lineage wrapper count after this
run: trib pm 11-25 = forty-ninth; reply-target zero streak: 84th trib).

## 2. A spent sibling's OPENER FRAME is a kill even when the noun differs

The 10-27 delegate draft opened "one delegate slot per token account. sounds
like one subscription, max." — the 11-25 blast-radius draft's first candidate
opened "one delegate for every token you hold sounds simpler." Noun different
(token vs slot), claim different (rationale vs count), but the `sounds X`
opener frame is the spent sibling's construction, same family, same surface.
Killed on sight; the def-NP copular opener replaced it. Extends the 10-29
opener-label frame audit with a verb-frame instance: audit the opener's
PREDICATE SHAPE (sounds-X, is-one-of-X, could-have-been-X) against the
family's spent openers, not only its label nouns.

## 3. Reservations bind CLOSER VERBS cross-pipeline — keep a standing verb list

"stays" (retention, riprap reservation), "ends up" (riprap 0d closer),
"reach" (arrival family, killed 11-22), "touch" (riprap 2d), "stops at"
(own 2d opener), "sits on" (own 11-10): six candidate closer/main verbs
killed in one construction, each replaced after its own grep. The standing
reservation list in the pending-file kill-set line should carry VERBS
alongside the noun roots (pay/settle/check/count/crank/reads/...): a
retention verb is as carrier-shaped as a settlement noun. Candidate closer
verbs that ran clean 2026-11-25 and are now SPENT: contain ("a failure is
contained."), spread ("spread across the wallet"), affect.
