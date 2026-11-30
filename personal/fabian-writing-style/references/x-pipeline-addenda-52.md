# x-pipeline-addenda-52 (2026-11-21 pm, Accord dust-gate run)

Numbered successor to x-pipeline-addenda-51; highest number wins.
Full run record: cron-tweet-pipeline.md, "Dust-gate floor-led two-door
original + wrapper delivery (Accord run, 2026-11-21T15:11)". This file
carries the reusable laws and standing notes only.

## 1. The opencode mirror captures CWD — skill scripts and their file arguments go by ABSOLUTE path

The dotfiles/.config/opencode mirror of the skill tree (known since the
sibling-modified-warning law) has a second bite: a `cd` into the
skill's references/ dir makes RELATIVE script calls resolve against the
MIRROR tree, where they die — observed 2026-11-21T15:11 (Accord pm),
`cd <skill>/references && python3 scripts/ledger_append.py ENTRY
cron-tweet-pipeline.md` failed with FileNotFoundError on
/home/xeroc/dotfiles/.config/opencode/skills/.../scripts/ledger_append.py
while the identical call with absolute /home/xeroc/.hermes paths ran
clean. Worse than the visible failure: a read, patch, or append that
HAPPENS to find a mirror-side file would silently target mirror state
instead of canonical state. Law: in every pipeline run, invoke this
skill's scripts (ledger_append.py, pending_rewrite.py,
render_search.py, render_tweet.py, quote_scan.py, ste_check.py via its
category glob) AND their ledger/pending arguments by absolute
/home/xeroc/.hermes/skills/personal/fabian-writing-style/... paths —
never relative, never after a cd. The ledger_append seam/header-count
print stays the post-append gate (it is what caught this one: the
failed call left the entry count unchanged at 233).

## 2. /tmp glob picks must match the run's own timestamp prefix — bare alpha-sort grabs sibling and stale artifacts

From the Tributary pm 2026-11-21T14:10 mechanical note (verified in
the trib pending ACCOUNT STATE): the run's posting-state parse globbed
an OLD /tmp/trib_state_xer0c_20261113 file because alpha-sort ranks
the 'x' of a cross-account name ahead of digit prefixes. Law (extends
the time-stamped /tmp naming rule): when re-opening a run's own /tmp
artifacts, select by the CURRENT run's TS prefix
(/tmp/<pipeline>_*_<yyyymmddThhmm>.*), never a bare wildcard glob over
the pipeline prefix — sibling agents and prior runs populate the same
directory, and alpha-order is not recency.

## Standing notes updated (2026-11-21T15:11)

- Wrapper delivery mode: acc pm 11-21 = FORTY-FIFTH consecutive (per
  addenda-51's "the run after this counts FORTY-FIFTH"); zero send
  attempts throughout. The run after counts FORTY-SIXTH.
- Reply-target streaks: acc 7 (this run), rip 78, trib 77 — re-count
  per pipeline at each run.
- Negation ledger: Nov 21 budget taken by trib pm; acc pm negation-free;
  re-opens Nov 22.
- Accord banks: request_withdraw dust-gate CONSUMED 11-21 pm (floor-led
  construction; carriers retire if posted: leaves the floor / takes
  everything / on a later claim / the program rejects the middle);
  same-tx-funding re-banked ATTACK-LED-construction-owed (defense half
  collides with the 11-18 free-list-pop "ownership goes to the system
  program" closer — claim the vector, never the fix); beat-2 two-phase
  support fact logged promotable for the pending_withdrawal
  remainder-rail pick with a goes-to re-derive away from claim/later;
  draw/stays deliberately untouched (SR5-I-1 reservation). Other Accord
  + Tributary + Riprap banks unchanged from addenda-51.
- Founder live surface unchanged from addenda-51 (Nov 21 11:15 RT
  Md_Sadiq_Md GRH/Riemann set until ~Nov 23-25; FanBe + standing
  London/Breakpoint/Olympia sets); @riprapxyz baseline still the Nov 4
  founder post; @tributaryso baseline still the Nov 4 announcement.
