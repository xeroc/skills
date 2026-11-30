# X Pipeline Addenda 4 (from the 2026-11-13 Accord run)

Newest run-log laws. Read together with x-pipeline-addenda.md and its
numbered/v2 successors; when dates collide, the highest number wins.

## New laws (observed 2026-11-13T08:15, Accord run)

### A value-riding pick is falsified by the constant's VALUE, not validated by its guard
The MIN_APPEAL floor pick was banked as "code-verified" (create_subaccord.rs:117
appeal_window >= MIN, utils.rs:25 update-site guard, rejection fixtures) — the
banking run had verified the GUARD SITES. At drafting time the claim's payload
was the VALUE, and the value kills it: constants.rs L45-50 — doc header says
"1 hour", the trailing NOTE says "in order to allow quick ai agent review, we
disabled this check by setting the min seconds to 0", the shipped value is 1.
A three-way mismatch, and every direction of it is dishonest to tweet. Law:
when a banked pick's claim rides on a constant's value (floors, caps,
timeouts, delays), the drafting-time verify reads the VALUE and its trailing
NOTE, never just the enforcement site the bank cited; a "we disabled this"
NOTE is the loudest kill signal in the file and outranks the doc header.
Falsification also mints a reconciliation item (fix the constant or the
comment) — flagged to Fabian in the proposal, logged DEAD in the ledger (the
unpause-notice class).

### Same-source beat-ownership spans the full rotation window, and the menu does not list spent facts
A withdrawal-timer angle (WITHDRAWAL_DELAY == PRE_DRAW_CANCEL_TIMEOUT_SECS, the
design comment at constants.rs L67-73) was constructed and killed PRE-draft:
the 11-08 exit-timer draft had already run BOTH load-bearing beats — the
equality ("the exit timer is the cancel timeout.") and cancelable-by-expiry
("whatever can trap you is over, or cancelable, by the time it expires.") — at
5 days, and the fresh-left menu never listed the equality as spent because it
was a drafted axis, never a menu pick. Law: before constructing ANY angle from
a source file that produced a draft inside the rotation window (~7d), read
THAT draft's ledger entry and enumerate its beats — the file's spent facts
live in the entry's draft-shape notes, not in the fresh-left menu;
payoff-collision against a 5d same-source sibling kills exactly like a 0-2d
one. (The 10-28 derived-axis law greps TOKENS; this adds the beat-enumeration
read, because all-fresh tokens did not save the angle — its answer beat
restated a spent one.)

### A token reserved by ANOTHER bank binds at zero ever-run hits
"timer" greps 0 ever-run draft hits, but the stall-enumeration git bank's note
reserves poll/timer/sleep/stall vocabulary — a "share a timer" construction
would spend a reserved token while passing every draft-text grep clean. Law:
the reservation check runs against sibling BANK NOTES (the forward register),
not only draft texts; when a load-bearing common noun (timer, clock, counter)
enters construction, grep the banks' reservation notes first. Extends the
10-30 menu-token reservation law (sha256 for the CAS pick) to cross-bank
scope: reservations live in any pipeline's bank note and bind all of them.

### A carried-unscreened pick needs bank-note archaeology BEFORE the source read
wgk7 attack-story and filer-private-namespace (both menu-dated ~Nov 13+) could
not be located beyond menu mentions this run — their original banking entries
never surfaced by grep. Carrying them unscreened was correct for THIS run (the
designated CaseTerms pick drafted instead), but the next run that sources
either must FIRST find its banking entry (menu archaeology: grep older entries
for the pick's tokens until the original hold/construction note appears) —
construction requirements and holds live in the bank note, and a source-verify
read without them wastes the investment. Logged as carried-unscreened in the
ledger entry so the next run sees the debt.

## Standing notes updated (2026-11-13)

- Wrapper delivery mode: SIX consecutive dates now (11-08 through 11-13, both
  daily slots on most days; the 11-13 Accord run attempted no send — the task
  text carried both the prohibition and the restoring sentence, addenda-3's
  resolution holds). Count by dates, not entries (the addenda-3 correction
  rule). Standing default unchanged.
- Query-shape pre-simplification: third clean instance (the task-named
  min_faves s2 dropped before the first call, clean rows on the first draw).
- Traction-jump trigger boundary (11-12T08:11 law): ambient drift is not a
  jump — odin_free at f=25 -> f=27 across a full day (+2) did not trigger the
  reply-section re-scan; the standing reject held. A jump is a multiple, not
  single digits.
