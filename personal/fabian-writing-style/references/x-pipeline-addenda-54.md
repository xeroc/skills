# x-pipeline-addenda-54 (2026-11-22 am, Accord 48h-timelock run)

Numbered successor to x-pipeline-addenda-53; highest number wins.
Full run record: cron-tweet-pipeline.md, "48h-timelock age-gap original
+ wrapper delivery (Accord run, 2026-11-22T08:14)". This file carries the
reusable laws and standing notes only.

## 1. Git blame is a receipt source — and code comments overstate their own deltas

When a source comment reads like an admission (a NOTE flagging a disabled
check, a dropped safety value), run `git log -L <start>,<end>:<file>
--format='%h %ad %s' --date=format:'%b %d'` on those lines. The dated
commit that wrote the comment often carries the tweetable receipt in its
MESSAGE. Observed 2026-11-22T08:14 (Accord am): constants.rs L48-49 NOTE
("in order to allow quick ai agent review, we disabled this check by
setting the min seconds to 0") blames to f870724e Oct 26 "refactor:
remove min review window to allow faster verdicts with ai" — the honest
fact (an ADR-0022 spec floor of 3600s lowered so ai reviewers reach
verdicts faster) came from the commit message plus the blame date, not
from the comment alone. Law part 2: the comment OVERSTATED its own delta
— the shipped constant is 1, not 0, and the enforcement gate is live
(create_subaccord.rs:117 `appeal_window >= MIN_APPEAL_WINDOW_SECS`).
Claim the CONSTANT's verified value, never the comment's
self-description; a comment-vs-constant discrepancy is itself bankable
context. This extends the inherited-claims law (menu lines, prior-audit
counts) to code comments: a comment is a claim about the code, not a
receipt.

## 2. Reservation-wall reclassification: construction-owed vs register-blocked

A banked pick whose every natural verb and noun sits behind a standing
reservation or a 0-1d carrier (the settlement family: pay/payout/fee/
settle/check/count/pull/remainder/stake/ruling/juror/money/treasury...)
is REGISTER-BLOCKED, not "construction owed" — a seventh re-screen
forces a starved construction and wastes the slot. Observed
2026-11-22T08:14: conservation invariant, neutral-payout, stuck-round
escape, Synod Failed-path, and same-tx-funding all screened in one pass
and all walled on vocabulary alone (several have sat "construction owed"
for 2+ weeks for exactly this reason). Reclassify such picks in the
ledger as register-blocked-until-reservation-release; the only escapes
are a reservation owner consuming its pick (releasing the wall) or a
noun-exhaustion substitute (the 10-31 "voters" precedent — a plain
role/unit noun with 0 ever-run hits).

## 3. Constants files are a first-class angle mine — census them when the menu is walled

The productive move after a full-wall screen (law 2) is a SOURCE-FILE
CENSUS of a file class the pipelines have never mined as a mine. A
protocol's constants file is exactly that class: `grep -n "pub const"`
+ doc comments over programs/*/src/constants.rs yielded
UPDATE_TIMELOCK_SLOTS = 432_000 ("48h ~= 432_000 slots", "~400ms
mainnet") at ZERO ever-run hits — a virgin mechanism axis (the two-day
on-chain age of every subaccord parameter change) sitting beside
constants that HAD been drafted (membersNeeded formula 10-29,
shared-duration 11-14), undiscovered only because the settlement
clusters consumed the menu first. Same class as the CF-0 comment mine
and data.ts: enumerate the file's full invariant set, diff against
drafted axes, draft the never-run remainder. Corollary: constants with
rationale-bearing doc comments (why the value, what it bounds, the unit
gloss) beat bare numbers as picks — the "~400ms mainnet" gloss became
the draft's third beat verbatim.

## Standing notes updated (2026-11-22T08:14)

- Wrapper delivery mode: acc am 11-22 = FORTY-SIXTH consecutive wrapper
  run in the acc lineage (lineage labeling per addenda-53 law 3; task
  text carried prohibition + restoring sentence, resolved to the
  prohibition). Zero send attempts throughout.
- Reply-target streaks: acc 8, trib 78, rip 79 — re-count per pipeline
  at each run.
- Negation ledger: Nov 22 budget TAKEN (rip am "nobody pulls"); pm runs
  negation-free; re-opens Nov 23 am.
- Accord banks: appeal-window-floor receipt (f870724e, gate live at
  create_subaccord.rs:117 + utils.rs:25) ~Nov 23-24 behind appeal-root
  cooling — construction note in the ledger entry (avoid floor/minimum,
  lead with the hour-to-second drop or the ai-reviewer angle);
  permissionless-landing half of execute_subaccord_update and the H-1
  propose-time-validation receipt banked undated; UPDATE_TIMELOCK 48h
  age-gap consumed 11-22 am unposted (restable ~Nov 29 if unposted).
- Transient txid-404 class: another clean single-retry instance
  (agents-payments search 2026-11-22 am, sibling calls in the same
  batch clean) — the doctrine holds.
