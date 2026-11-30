# x-pipeline-addenda-35 (2026-11-19 am, Tributary MAX_MONTHLY_ITERATIONS run)

Numbered successor to x-pipeline-addenda-34; highest number wins.
Full run record: cron-tweet-pipeline.md, "MAX_MONTHLY_ITERATIONS
century-cap figure original + wrapper delivery (Tributary run,
2026-11-19T07:09)". This file carries the reusable laws and standing
notes only.

## 1. A pending-file rewrite never rebuilds from displayed bytes

The ACCOUNT STATE lines in a pending file run >2000 chars each, and
read_file elides long lines INLINE ("[truncated]" markers inside the
line) even when the file-level result reports truncated:false. An agent
that reconstructs the file from what was displayed silently drops the
elided state — six-plus runs of posting-state history. Law: when
rewriting a pending file, slice the LIVE file programmatically — read
all lines, keep the header + ACCOUNT STATE block by index, assert the
boundary-line prefixes before writing (# POSTED first, newest prior
# ACCOUNT STATE stamp second, blank separator before the draft block),
then append the fresh TIMESTAMP/TWEET block. The assertions make a
mis-anchored slice fail loudly instead of corrupting state. Write the
slice script to a time-stamped /tmp path (sibling-collision law) and
run it; do not hand-retype the preserved lines. Observed
2026-11-19T07:09, Tributary run.

## 2. A window designation's re-derivation spec is the contract — execute it, don't re-adjudicate

The 11-18 screening that pushed MAX_MONTHLY_ITERATIONS to ~Nov 19+
named its own re-derivation ("figure stack re-derive at drafting time:
0b0000 2d by tomorrow, date-figures 4d"). The drafting run re-derived
exactly that stack (plus one stronger clearance the spec did not ask
for: zero digits in any of the six Nov 18 proposals) and drafted at the
window front without re-litigating family spacing — the banking entry
had already adjudicated the 3-4d same-file spacing acceptable given the
other-family intervenor count. Law: a banked window's re-derivation
spec is the contract. Execute its checks fresh (the inherited-claims
law still applies to the SOURCE facts), but do not re-open adjudications
the banking entry already made: new evidence can re-date a window,
absence of new evidence cannot re-block it.

## Standing notes updated (2026-11-19T07:09)

- Wrapper delivery mode counts RUNS: 11-19 trib am = TWENTY-EIGHTH
  consecutive wrapper run; the run after it counts twenty-ninth. Zero
  send attempts throughout.
- Reply-target streaks: trib now 72 consecutive zeros; rip 72; acc 1
  (new streak after the 11-18 nicolasarnedo break at 71).
- @tributaryso banks after 07:09: MAX_MONTHLY_ITERATIONS CONSUMED;
  remaining — ArithmeticOverflow error-name half + "/ bug" verdict half
  (same schedule.rs L25-28 receipt, undated), gross-vs-net fee mode
  (parked undated), static-syscalls CallDepthExceeded canary ~Nov 20+
  (anchor the extern-C/call -1 half), CF-019 notation ~Nov 21+
  (disjoint construction owed), composable siblings ~Nov 20-21+
  (phase-order / optionality-inversion / delete-closes-both,
  constructions owed), mint cluster next member ~Nov 25+
  (NonTransferable / TransferFeeConfig / MintCloseAuthority +
  early-return mechanism), gateway-residual balancing blocked
  (split-surface self-echo).
