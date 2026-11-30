# x-pipeline-addenda-62 (2026-11-24, Tributary am run)

## Law 1 — structure enumerations and execution-order claims are claims, not receipts

Extends the inherited-counts law (SKILL.md: "list contents and counts come
from the repo read of the drafting run, never inherited from the banking
entry"). Two new sub-classes, both caught in the wild on 2026-11-24:

1. **Structure enumerations.** A bank note's list of what exists in the
   source (which phases, fields, instructions, guards) can be silently
   incomplete. Instance: the phase-order bank note named four
   execute_composable phases ("pre-validation, forward, post-validation,
   settlement") while the file numbers SIX — Phase 1 PULL and Phase 1b SKIM
   FEES were omitted (the 1b step became the drafted axis only because the
   in-run grep counted the labeled comments). Prescription: a verify read
   GREPs the structure — `grep -n "Phase" file.rs`, count the labeled
   comments, diff against the note's list — instead of trusting it.

2. **Execution-order claims.** A bank note (or an already-drafted tweet's
   accuracy basis) can be falsified by a later refactor. Instance: the C-1
   note's "intermediates are funded only AFTER validation runs" stopped
   matching the code when ADR-0026 put Phase 1 PULL before Phase 2
   PRE-VALIDATION — the spent 11-13 draft's "the money lands afterwards"
   beat is now falsifiable against the live layout. Prescription: any
   order-of-operations claim gets a fresh sequential read of the current
   file in the drafting run; the older note is history, not state.

Both corrections are embedded at their bank notes in the tributary skill
(CENSUS CORRECTED / STALE markers, 2026-11-24).

## Standing note — wrapper-mode count

Trib lineage: forty-seventh consecutive wrapper run as of 2026-11-24T07:12
(task text carried BOTH the send_message prohibition and the restoring
sentence; resolved to the prohibition per addenda's 11-08 law). The count
also lives in each run's pending-file ACCOUNT STATE line — count from the
newest one.
