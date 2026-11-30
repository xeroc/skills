# x-pipeline-addenda-50 (2026-11-21 pm, Tributary delete-closes-both run)

Numbered successor to x-pipeline-addenda-49; highest number wins.
Full run record: cron-tweet-pipeline.md, "Delete-closes-both
orphan-free co-closure original + wrapper delivery (Tributary run,
2026-11-21T14:10)". This file carries the reusable laws and standing
notes only.

## 1. The wrapper-mode count chain: highest-addenda standing note FIRST, then every same-day sibling's own count line

The 11-21 pm Tributary run recorded itself as the FORTY-SECOND
wrapper run while actually being the FORTY-THIRD: it calibrated off
rip am's pending-file note ("trib am = fortieth, the run after counts
forty-first" — written BEFORE acc am existed) and its tail-read of the
acc pending file landed in the truncated middle, hiding acc am's own
count line (FORTY-SECOND, addenda-49 standing notes). Law: the count
is (highest addenda standing note) + (one per wrapper run after that
note's run, read from EVERY sibling pending file's own count line —
including same-day siblings that proposed between your calibration
read and your write); a sibling's "the run after counts N+1" note is
stale the moment another sibling runs. The standing note below is the
authoritative correction: the next wrapper run counts FORTY-FOURTH.
A per-run ACCOUNT STATE miscount is harmless to the chain as long as
the addenda standing note is the canon the next run reads first.

## 2. /tmp read-side glob: alpha-sort over a bare prefix returns a WEEK-OLD sibling artifact that parses clean

sorted(glob('/tmp/trib_state_*.json'))[-1] handed back
/tmp/trib_state_xer0c_20261113T1403.json — a sibling run's
differently-prefixed name whose 'x' outranks any digit prefix — and
the stale file parsed as valid posting-state rows from the wrong day
(caught only because the rows read as xer0c event-week content, not
the day's baseline). Law: shape-checking the JSON does not catch this
class (the stale file carried tweets+cursor); bind the glob to the
run's own TS prefix (the same $TS captured at write time, embedded in
the read pattern), or pick by mtime (ls -t | head -1), never
alphabetical sort across a bare prefix. Extends the 2026-10-24
time-stamp-everything law to the READ side.

## 3. An intervenor bar stated "N+" is met AT N — and a fresh-left "count as of this run, bar N" note is a re-count instruction

The composable delete-closes-both bank was dated "~Nov 22+ (or 6+
other-family intervenors)"; the 11-21 am run's fresh-left line logged
"5 other-family intervenors as of this run, bar 6". After rip am +
acc am proposed, the pm run re-counted (6), found the bar met, and
pulled the bank one day ahead of its date floor (delete-closes-both
drafted 11-21T14:10). Prior interleave precedents logged margins of
8/12/20+ over bar — margins are not required; the bar is a threshold,
not a comfort target. Law: bars open at exactly N; an am run logging
the current count against the bar has done half the pm run's
re-derivation, and the pm run owes the re-count (fresh, from the
sibling pending files' TIMESTAMP blocks) before concluding the bar is
unmet.

## 4. Use the shipped pending_rewrite.py for pending-file surgery

The skill ships scripts/pending_rewrite.py — the canonical
implementation of the 2026-11-08 "pending-file rewrite is mechanical,
never transcribed" law, with verify prints (state count increment,
tweet-verbatim, POSTED-first) as the pass signal. The 11-21 pm run
hand-rolled equivalent python surgery instead (worked, verified by
head/tail, but no verbatim gate). Law: runs rewrite the pending file
through the script; hand-rolled surgery is the fallback only when the
fragment format genuinely cannot express the run's state line.

## Standing notes updated (2026-11-21T14:10)

- Wrapper delivery mode: trib pm 11-21 = FORTY-THIRD consecutive (the
  run's own ACCOUNT STATE and ledger text say forty-second — miscount
  per law 1 above; next wrapper run counts FORTY-FOURTH). Zero send
  attempts throughout.
- Reply-target streaks: trib 77 (this run), rip 77 (am), acc 6 —
  re-count per pipeline at each run.
- Negation ledger: Nov 21 budget TAKEN by trib pm ("no orphan holds
  rent.") — rip pm + acc pm negation-free.
- Founder live surface: ONE new row past every sibling window — Nov 21
  11:15 RT Md_Sadiq_Md GRH/Riemann math RT (kill set:
  RT/Riemann/hypothesis/proven/stronger/GRH, expires ~Nov 23-25);
  @tributaryso baseline still the Nov 4 Circle Alliance pair.
- Tributary banks: delete-closes-both CONSUMED 11-21T14:10 (composable
  arc five members: 11-13/11-16/11-18/11-20/11-21; next ~Nov 23+;
  phase-order ~Nov 24-25+, SystemProgram placeholder +
  forward-optionality ~Nov 24+; milestone ~Nov 24+, mint ~Nov 25+,
  build-guard ~Nov 25-26, fee ~Nov 28, transfer.rs always-gross ~Nov
  24+ behind gross/net cooling); remainders banked from the
  consumption: close ORDER (validation first, policy last), rent
  destination, seed-verify-why. "die with" (the bank note's own verb)
  never printed — available.
- Riprap + Accord banks/menus unchanged from addenda-49.
