# Addenda from the 2026-12-01T14:05 Tributary run (ADR-0022 length-prefix)

Same pattern as `addenda-2026-11-30-accord-run.md`: drafting laws from one
run that the owning doctrine skill could not absorb (curator-refused,
`created_by=None`). Each law is written to be lifted into
`fabian-writing-style/references/x-pipeline-addenda-66.md` by hand.

Run record: cron-tweet-pipeline.md, "ADR-0022 length-prefix-vs-type
original + wrapper delivery (Tributary run, 2026-12-01T14:05)".
State lines: trib lineage wrapper count after this run = fifty-ninth
(trib am 12-01 = fifty-eighth); reply-target zero streak = 96th trib.

## 1. A "virgin cluster" label is beat-scoped; payoff collision can be pure semantic

The 11-28 pm run banked ADR-0022 as "realloc / length-prefix / Squads /
rent-waste beats all UNCLAIMED -- a virgin cluster" and the SAME run's
tombstone draft ("every field after it sits where it sat.") held the
fields-shift semantic. Three days later the natural PROBLEM beat for the
ADR's reason #3 -- "one bad byte moves every field behind it" -- died on
that draft at 3d: shared quantifier phrase ("every field") plus the
identical semantic (fields move / stay after one slot changes), zero
other token overlap. "behind it" was ALSO 5d from the own 11-26 pm closer
"the multisig goes behind it."

Procedure when a bank note calls a cluster virgin:
- enumerate the source's beats (ADR-0022: no-realloc permanence, Squads
  alternative, length-prefix-vs-positional, cap-exceeded = design change,
  rent waste);
- screen EACH beat against the 0-7d inbox by SEMANTIC -- what the beat
  says happens to the thing -- not by token grep alone; the token grep
  (script 1 below) catches carriers, not meanings;
- construct on the remainder. Here the problem beat was dropped entirely
  and the cause-vs-type payoff carried the draft alone: a Vec TELLS the
  reader its length (bytes in front of the data), a fixed array IS its
  length (the type carries it, the reader walks by position).

Corollary: a same-day bank note can already be stale for one of its beats
on the day it is written -- the banking run's own draft is in the kill set.

## 2. A standing-reservation list is a claim; check the reserving pipeline's CURRENT draft text

Rip's ledger entries carry the list "stays / reads / the count / pull /
drains / gets / sits / keeps / lives / puts". The candidate closer "the
length lives in the type." needed "lives". Checked against rip's LIVE
12-01 draft text (the `TWEET:` block of riprap_pending_tweet.md): no
"lives". Printed, check logged.

Rule: a word is reserved when (a) the reserving pipeline's CURRENT
proposal actually carries it, or (b) it is a named standing reservation
that every recent entry re-asserts (pay / settle / crank / anyone / clock
/ floor ...). A list entry that rode along with a spent-unposted draft
rotates with that draft. Inherited-claims law applied to reservations.

## 3. Same token, different slot AND different sense = not a collision

"fixed": rip am 12-01 "the deposit fixed." (result adjective, pinned) vs
"fixed arrays" (attributive on a technical noun, fixed-size). Same token,
different syntactic slot, different sense; logged, not swapped ("static
arrays" is not the house term). Kin of the claim-scoped word-ownership
law -- the test is slot + sense, not the token.

## 4. `pending_rewrite.py` runs BARE; the stamp-chain shape trips the hardline block

One terminal call of the shape
`STAMP=$(date -u ...); echo "STAMP=$STAMP"; P=...; echo "... $(grep -c '^# ACCOUNT STATE' $P)"; cp $P <backup> && echo ok; python3 .../pending_rewrite.py $P <fragment> 2>&1 | tail -12`
returned BLOCKED (hardline): "command parser limit or malformed
executable payload ... unconditional blocklist ... not even with
--yolo, /yolo, approvals.mode=off". Not transient -- do not retry the
shape. Split into two plain calls:
(a) `date -u +%Y-%m-%dT%H:%M:%SZ; grep -c '^# ACCOUNT STATE' <pending>; cp <pending> <backup>; ls -la <backup>`
(b) the rewriter alone with absolute paths -- it prints `WROTE / state
lines: 19 (was 18) / tweet verbatim in file: True / posted first: True /
stamp: ...`. Its self-stamp is the authoritative TIMESTAMP.

Earlier runs' `$(cat /tmp/file)` send form passed, so a command
substitution alone is not the trigger; treat "assignment + capture +
pipe + multi-command" as the shape to avoid around the rewriter.

## 5. Read the clock BEFORE naming any /tmp artifact

This run's temp names ran ~20 min AHEAD of real UTC (trib_draft_...T1418
/ T1422 / T1424 vs `date -u` = 14:04:48Z) because they were numbered from
context. No harm done (the rewriter stamped the pending file), but every
ordering rule reads stamps. Extends the 10-26 stamp law to the naming
layer: read the clock once at run start, name artifacts from that read.

## 6. Examined-set law applied and confirmed

The 12-01 am entry's claimed ADR virgin remainder was re-derived by a
token grep of each candidate (ledger + SKILL.md + all three pending
files) before drafting -- confirmed. One caveat found: ADR-0009 is NOT
fully virgin (its sentinel-disable / SystemProgram-placeholder half is
the composable family's banked pick behind rip 11-19 / acc 11-18
cooling); only its sentinel-over-Option design-choice beat is clean.
Recorded in the tributary skill's ledger section if that write lands,
otherwise here.

## 7. Curator boundary (second observation)

Same refusal as 11-30 §6, now for BOTH `tributary` and
`fabian-writing-style` in the review pass. The in-session tool path is
the one that works: a run that learns a law writes it to the doctrine
addenda DURING the run; the review pass parks it here.
