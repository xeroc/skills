# x-pipeline-addenda-47 (2026-11-21 am, Tributary gross-vs-net cut-funding run)

Numbered successor to x-pipeline-addenda-46; highest number wins.
Full run record: cron-tweet-pipeline.md, "Gross-vs-net cut-funding
arithmetic original + wrapper delivery (Tributary run,
2026-11-21T07:12)". This file carries the reusable laws and standing
notes only.

## 1. A default-state closer is verified against the CREATE instruction's arguments

The gross-vs-net draft's first closer ("a gateway starts gross.")
died not on freshness but on accuracy: create_payment_gateway.rs
L40-75 takes `initial_feature_flags` and writes it directly, so a
gateway CAN be born with the net flag set. Law: any copy claim of the
shape "X starts/defaults/is always Y" must be checked against the
create instruction's INPUT LIST, not the field's default value — a
caller-supplied flag at create makes the default-state claim
falsifiable. Repair that shipped: rephrase to the REQUIREMENT form
("net needs a flag.") — true at create AND after, because the flag
must be set somewhere either way. Requirement-form closers are also a
fresh closer family (requirement-flat), distinct from
definition-flat and temporal-flat.

## 2. POS-split extends the different-compound+claim law

"funds" as a VERB was draft-text virgin while the NOUN ran 6d own
("user funds", 11-15) — accepted under the 10-27 same-root law with
the part-of-speech split logged, same lineage as the 9d "executes"
precedent. When a candidate verb's root is warm only as another POS,
grep the exact surface form and log the split; do not auto-kill the
root.

## 3. The reserved subject-noun: the synonym carries the WHOLE claim

The fee cluster's pick had rip's reserved "fee"/"pay" (accord's
banked claim_appeal_refund pick) as its natural subject nouns. The
draft ran on "the cut" (13d restable own carrier) with
fee/pay/payment/pull/remainder never printed — the reservation held
while the reserved token's whole semantic territory was claimed
through the synonym. Extends the sha256 reservation law:
reservations bind TOKENS, not topics; a near-dated sibling pick's
window survives a same-topic draft iff every reserved surface form
stays unprinted.

## 4. quote_scan containers: eats inside beats/treats; frame hits beat token hits

New member of the substring false-positive family: "eats" matched
inside "beats" and "treats" (b-EATS, tr-EATS) — print the --quotes
context and dismiss line-by-line; the docstring's container law
already covers the class. The hit that actually killed the
eats-opener was a FRAME hit, not a token hit: acc 11-04 "Who eats
the loss" (same who-eats-X interrogative frame at 17d) plus rip's
"ate" root at 8d. Interrogative-frame shape (who-eats-X) joins the
closer/verb-polarity/opener-label shape audit set.

## Standing notes updated (2026-11-21T07:12)

- Wrapper delivery mode counts RUNS: trib 11-21 am = FORTIETH
  consecutive wrapper run; zero send attempts throughout.
- Reply-target streaks: trib 76 (this run); rip 76, acc 5 as of
  11-20 pm — re-count per pipeline at each run.
- Negation ledger: Nov 21 budget OPEN (trib am draft negation-free,
  left for siblings).
- Founder live surface: Nov 20 16:24 RT yifanzhang_
  Riemann-Hypothesis-solved meme row joins the standing kill set
  (with the FanBe + Shatner sets) until cooling (~Nov 23-25).
- Tributary banks: gross-vs-net CONSUMED 11-21 (fee cluster next
  ~Nov 28; gateway-residual balancing item still behind the
  split-surface block); NEW transfer-always-gross (transfer.rs
  L102-103, undated) + create-time initial_feature_flags accuracy
  receipt. Other families unchanged (milestone ~Nov 24+, composable
  ~Nov 22+, mint ~Nov 25+, build-guard ~Nov 25-26).
- Accord banks unchanged (GIT mine HEAD 6677c114 Nov 15 — re-log on
  commits).
