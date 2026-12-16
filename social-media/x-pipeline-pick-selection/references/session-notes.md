# Session notes — x-pipeline-pick-selection

Dated receipts behind each law. Tokens quoted here are DRAFT TEXT that
ran (spent) or was killed in-run; a later run greps its own candidates
against these the same way it greps the ledger.

## 2026-12-02 — Riprap am run (ownership-authority program address)

**Pick:** the 12-01 pm directive named two ~Dec 2+ picks —
"claimant-never-signs" and "ownership-authority signer". Screened by
source comment, not name. The survivor drafted: "the key that ends a
pool is a program address. no wallet holds it. / only dissolve signs
with it, after the pull window. / the end follows the schedule." 150
chars, ONE negation (the day's budget; trib am spent zero).

**Law 8 receipt (name vs source comment):**
- Banked since 11-30 pm as "claimant-never-signs (hanse claim_payout
  cranker) ~Dec 2+", carried through five fresh-left menus.
- Source comment, `programs/hanse/src/instructions/claim_payout.rs`
  L22-23: "cranking someone else's claim pays that someone, never the
  cranker." L8-12: "The claimant NEVER signs — the payout lands in their
  canonical ATA whoever turns the crank."
- Spent draft, own 12-01 am (1d, same account, pool program's crank.rs):
  "the crank pays the payee the deposit fixed. whoever sends it. / a
  stranger's token account fails. so does the owner's, once a sponsor
  paid." Same claim (payout lands on the fixed payee regardless of who
  cranks), different program, zero shared label tokens. The
  instruction's other halves were also spent (spend+burn 11-28 pm,
  cranker-pays-fee 11-18). Re-dated ~Dec 5+ behind crank-subject cooling.
- The survivor's source read: `initialize_mutual.rs` L239/L333
  (`ownership_authority: mutual_own`, a PDA), `dissolve.rs` L52
  (`now >= pull_close_at`) + L64-80 (the only call site signing with
  `mutual_own`), `liquidate.rs` L18-19. Grep `mutual_own` across
  hanse = init + dissolve only — the "sole signer" fact is a count
  receipt, not an inference.

**Law 9 receipt (shared nouns per referent, logged):**
- key — trib 12-02 am "one global key" (legacy payments delegate) vs the
  ownership authority; mine used once, not count-framed.
- address — own 12-01 pm "an address anyone can work out" (attestation
  PDA) vs "a program address" (the authority).
- wallet — own 12-01 pm (the member wallet) vs "no wallet" (any signer).
- signs — trib 12-02 am "the program signs the pull under either key",
  own 11-28 pm "the rights authority signs both" (bare SVO) vs "only
  dissolve signs with it" (with-PP; "signs with" 0 hits anywhere).
- pool — standing domain noun (own 0d/1d/3d headlines); unavoidable,
  logged.

**Other kills this run (each grepped):** "sits in the program" (sits =
reservation), "lives in our program" (lives = reservation; trib 0d "the
length lives in the type"), "a wallet never signs it" + "not a hand"
(second negation — one-per-day), "the ending follows" (STE 3.5 own
gerund → "the end", 0 hits any layer), "belongs to the program" (acc
11-26 in-run kill "belongs to the program alone", avoided by
construction), "has a date" / "dissolves after it" (own 11-17 am finite-
pool payoff, 15d — the closer landed on the SIGNER instead).

**Adjacent bank re-dated by this draft:** ADR-0002 fixed pull-window
(~Dec 3+) — "after the pull window" is now a printed carrier, so that
draft needs a different window construction.

## 2026-11-29 — Riprap pm run (hanse float sweep)

**Pick:** own menu all dated; hanse never-read set read at the repo
(`settle_pool.rs`, `settle_claim.rs`, `set_subaccord_param.rs`). Two
strong-looking beats dropped pre-draft: "settlement waits for the window
AND the last dispute" (own 11-16 draft, verbatim comment) and the
denied-fee-stays-with-the-jurors arm (own 11-07 deny beat + "stays"
reservation). The sweep's ORDER fact drafted: "a claim's fee is in a
separate account, outside the pool. / at settlement, the sweep puts it
into the pool before the split. / a refund that falls short settles the
pool too." 172 chars, zero negation.

**Law 5 receipt (reservation released by its own pick):**
- Bank note since 11-20: "settle_pool post-CPI-reload correctness
  (BANKED, treasury reserved)". This run WAS that pick; "treasury" was
  therefore available — and the draft used the plain "the pool" instead
  (member-voiced register, acc 11-27 "money/treasury" heat beside).
  Reservation satisfied, word not obliged.

**Law 6 receipt ("mined out" decomposes by beat):**
- 11-28 entry: "settle_pool.rs — fee-float sweep into treasury + fee
  refunds in the same denominator as approved claims: MINED OUT", citing
  "fee refund rides the ratio" (11-07) and "first-come-first-served can
  never happen" (11-16).
- Re-read as steps: 11-07 = refund ECONOMICS ("comes back if the
  adjudication itself fails / a denial leaves it with the jurors"), 11-16
  = the two GUARDS, 10-30 = the frozen RATIO. PATH (float account) and
  ORDER (sweep before the ratio) unstated by all three.
- Order tokens, 0 draft-text hits each: "float swept", "swept into",
  "before the split", "the sweep puts", "puts it into", "outside the
  pool", "that falls short", "settles the pool". Receipt in the source:
  test name `failed_fee_float_swept_into_treasury_before_ratio` (audit
  H-2 amendment 2026-09-25).
- Verb screen for the sweep: drains (banked "vault drains exactly"),
  pulls, takes (1d), moves (own 11-12), folds, brings — all hot or
  reserved; "puts" 0 anywhere.

## 2026-11-29 — Tributary pm run (ADR-0024 padding carve)

**Pick:** the 07:06 menu listed PAYG/variant-lifecycle "~Nov 27+ met".
Four ADR-0024 banks screened; orthogonality (whichever/wins hot) and
soft-gate (error-vocab care) stayed banked. Padding-carve + legacy-None
drafted as ONE tweet, payoff on the legacy-None RECEIPT only.

**Law 1 receipt (mechanism vs receipt):**
- riprap 2026-11-23 am, unposted: "an account keeps the size it was
  made with. / ours carry a spare tail. / a new field eats it." — the
  ROOM claim. 6d at drafting.
- This draft: "a usage policy can set an end date. 9 bytes, taken from
  the padding: 88 before, 79 after. / the policy holds at 128. a policy
  created earlier decodes the date as empty. / empty means open-ended.
  which is what it was before. the date arrived after them and left
  them as they were." — the VALUE claim. 277 chars, zero negation.

**Law 2 receipt (own old closer blocks construction):**
- Own CF-016 closer 2026-10-29: "zero now reads as unset." — 31d old.
  Same account, same policy-field family, same reads-as frame. Killed
  every "reads as" phrasing; verb changed to "decodes" (1 ever-run hit,
  inside a source quote, not draft text).
- Own 2026-11-27 tombstone draft (2d): "an old account reads the same /
  the bytes stayed." — killed "old account", "reads", "bytes" outright.

**Law 3 receipt (unit noun dropped):**
- "bytes" = 2d own carrier ("the bytes stayed"). Figures kept, noun
  omitted: "88 before, 79 after", "holds at 128". Surface forms 88 / 79
  / 9 verified 0 draft hits (digit "9" hits were a list marker and
  "9 USDC on the table" — false-positive family, dismissed on
  inspection).

**Law 4 receipt (negation budget):**
- riprap 2026-11-29 am: "a rate of zero looks like a gift: money in, no
  stake out. it means shut." — took the day's negation. This draft
  grep-verified: no/not/never/none/nothing/without absent.

**Law 5 receipt (ADR glob):**
- `grep ... apps/docs/adr/ADR-0024*` → "No such file or directory",
  exit 0. `ls apps/docs/adr/ | grep -i 0024` →
  `0024-payasyougo-optional-expiration.md`.

**Other kills this run (each grepped):** field (0d acc ×3), slot /
keeps / stays the same / shape / still (0d own am), zero / zeros (0d
rip am), unset (3d acc), on purpose (spent rip closer ×2),
expiry / gained / metered / loose / one-shot (6d own), upgrade (own
11-01), "already paid for" (own 11-03), "zero means never" (acc
bank-note phrase, never printed), "no date" (rip Layer-1 ×4).

## Probe method that produced these receipts

`scripts/token_probe.py` — two layers (ledger quoted spans + pending
TWEET bodies), word-boundary regex, prose-line count separated so a
bank-note mention does not read as a draft hit. A hit inside a quoted
SOURCE comment (not draft text) is dismissed on inspection; a hit
inside a quoted DRAFT line is spent. Always read the sample so the
dismissal is a judgment, not a count.

## Standing constraints observed (not laws — environment-specific)

- In this environment `fabian-writing-style`, `tributary`, and
  `simplified-technical-english` are `created_by=None` (manually
  authored) and refuse autonomous patches. Learnings for that
  territory go here; the user applies them upstream by hand.
