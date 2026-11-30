# x-pipeline-addenda-36 (2026-11-19 am, Riprap rent-sponsor run)

Numbered successor to x-pipeline-addenda-35; highest number wins.
Full run record: cron-tweet-pipeline.md, "Rent-sponsor grants-nothing
receipt-take original + wrapper delivery (Riprap run, 2026-11-19T07:46)".
This file carries the reusable laws and standing notes only.

## 1. Ever-run greps have TWO surfaces: ledger draft texts AND the account's own live posts — check both with one word-boundary scan

The ever-run grep doctrine covers the ledger; live-post kill vocabulary
was until now derived by reading rendered rows. But the renderer
truncates full text, and a raw `grep -o token` over the search JSON
matches SUBSTRINGS inside foreign rows ("rent" hit "current"/"different",
"position" hit "positioning" in an options-trading post). Law: after the
ledger grep, run one programmatic word-boundary scan over the raw search
JSON files, filtered to the OWN authors (account + founder), over every
candidate draft token:

  python3 -c '... for t in d.get("tweets", []):
      if t.get("author") in OWN: hits=[w for w in toks if re.search(r"\b"+w, t.get("full_text") or t.get("text") or "")] ...'

Only this settles own-post usage cheaply and completely. Observed
2026-11-19T07:46, rip run: the Sep 16 live post's "return" and the
Sep 29/Oct 3 posts' "member" surfaced ONLY in this scan (64d/51d/47d —
restable, adjacency logged); rent/sponsor/receipt/covers/walks-away
proved virgin on both surfaces in one pass.

## 2. Pick-name grep shape: grep BOTH the spaced and the hyphenated form

The ledger hard-wraps and its bank notes hyphenate compound pick names
("rent-sponsor grants-nothing" with a hyphen, never "rent sponsor" with
a space). A spaced-only grep of the candidate's tokens returned ZERO on
2026-11-19 and only the hyphenated form surfaced the bank prose — a
spaced-only "all clear" is a false-clean that can spend a banked token.
Grep both forms before declaring a carrier virgin. Same run.

## 3. "receipt" is a title-layer false-positive family

Entry TITLES use "receipt" as a run-log descriptor ("Tier-ratio receipt
original", "Calendar-months receipt", "Referral-tiers receipt",
"deployment receipt") beside the already-logged "Source receipts (fresh
read" state-line formula — both layers carry the token with ZERO
draft-text hits. Dismiss title/prose layers on inspection before calling
the draft token spent or virgin; quote-adjacent shape greps
("keeps the|gets a|a receipt") are the confirm pass. Observed
2026-11-19T07:46: "receipt" clean in draft text across the whole ledger
despite ~15 title-layer hits.

## Standing notes updated (2026-11-19T07:46)

- Wrapper delivery mode counts RUNS: 11-19 rip am = TWENTY-NINTH
  consecutive wrapper run; the run after it counts thirtieth. Zero
  send attempts throughout.
- Reply-target streaks: rip now 73 consecutive zeros; trib 72; acc 1
  (streak after the 11-18 nicolasarnedo break at 71).
- @riprapxyz banks after 07:46: rent-sponsor grants-nothing CONSUMED
  (carriers: rent/sponsor/receipt/covers/walks-away/stay-with/
  transaction-costs; "costs" reservation consumed with its owning
  pick); NEW BeneficiaryImmutable retroactive-freeze (lifecycle.rs
  L569-587) banked ~Nov 22+ alongside funder/residual split
  (sponsorship-cluster sibling spacing + negation headroom). Menu head:
  destination freedom (any-frame) ~Nov 19+ ("any" preserved by the
  07:46 draft); ongoing-half members'-choice ~Nov 19+; "not staked is
  a state" re-screen (stake 1d from acc pm); settlement-cluster
  ~Nov 20+ (settle/fee/pay cooling); weight craft + numerals law
  ~Nov 20+ DIGITLESS-MANDATORY (numerals re-heated by trib am 11-19
  1200/100 figures).
