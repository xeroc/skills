# Tributary run-note 2026-11-30T07:19Z — Custom-frequency interval bounds

Dated run-note for the owner to lift into `tributary` SKILL.md by hand (that
skill is manual-authored, `created_by=None`; autonomous curation is refused —
see SKILL.md law 22 here). Everything below is source-verified in the
2026-11-30 trib am run.

## CONSUMED record → paste into the PaymentFrequency section (after the MAX_MONTHLY_ITERATIONS note)

Custom-frequency interval bounds CONSUMED 2026-11-30T07:19 (spent unposted;
drafted "a subscription can bill every day. every week. or at a custom interval,
counted in seconds. / a decade is allowed. two seconds are allowed. / both ends
are checked at creation, and again at every pull." — carriers retire if posted:
can bill / every day / every week / custom interval / counted in seconds /
a decade is allowed / two seconds are allowed / both ends are checked /
at creation / and again at every pull. Source: policies/subscription.rs L16-24
`require!(interval > 0)` AND `require!(interval <= i64::MAX as u64)`, both
`InvalidFrequency`, comment verbatim "Custom intervals must fit i64 (the cast
boundary enforced at execute-time in calculate_next_payment_due)"; regression
comment L38-40 verbatim "Custom(u64) intervals are now fully validated at
create-time (both > 0 AND <= i64::MAX), closing the gap where
calculate_next_payment_due was the only boundary check" (tributary-q8x9,
commit 4c8efbf4 2026-06-25 "move Custom(u64) frequency check to create-time");
shared/schedule.rs L84-88 re-requires both bounds in the Custom arm, so the
two-site claim is LIVE. In-run kills (accuracy class — law 15 here): "the second
one exists for the same reason" (false — lower = zero-interval guard, upper =
cast boundary); "refused at creation, not at the first pull" (negation-frame AND
false — execute-time re-check exists); "is fine" (own 11-03 closer, 27d restable,
same deadpan twice in two beats); "fits" (trib 11-26 memo-32 kill-set, 4d).
"two seconds" is an in-range EXAMPLE, never the bound — the real floor is 1 s.
Closer frame: two-site "X, and again at Y" — 2d from acc 11-28 "at proposal, and
when the update", adjacency logged, accepted (law 16). Family: NEW —
Custom-frequency bounds, first member 11-30; next ~Dec 7+ at weekly cadence.)

## NEW BANKS from the same verify read (undated)

- (a) Predefined variants skip the check — Daily 86400 / Weekly 604800 are
  compile-time constants; only `Custom` is caller-supplied, so only it carries
  the bounds. Test `predefined_frequency_skips_interval_check`. Construction:
  a WHY-not-WHERE draft ("the named frequencies never meet the check, because
  nothing about them is supplied"). Undated; needs a carrier away from
  "custom interval" / "counted in seconds" (spent with the 11-30 member).
- (b) `skip_fixed_interval` O(1) arithmetic — `elapsed / interval + 1`,
  `checked_mul`, `ArithmeticOverflow` on the multiply (schedule.rs L95-107).
  The fixed-interval class's WHY: one division, no loop. The 11-08 draft's
  closer "a month is a bounded loop" is the contrasting half (spent, 22d);
  "bounded" and "loop" stay retired; "arithmetic" was spent with the same 11-08
  draft ("seconds arithmetic") — build from div / one step / no walking.
- (c) `pay_as_you_go.rs` L23 `period_length_seconds <= i64::MAX as u64` — the
  twin cast-boundary guard on the PAYG period. PAYG family floor ~Dec 1+;
  same rationale as (the upper half of) the 11-30 member, so a draft must lead
  with the PAYG-specific face (period length, not interval) and claim only the
  twin fact.

## Fresh-left carry (trib, after this run)

ADR-0024 padding-carve remainders (soft-gate/no-new-status, orthogonality) ~Dec 3+;
ADR-0017 memo-32 ~Dec 1+ (human-readable-label payoff only); fee cluster
transfer.rs hard-coded-gross sibling ~Dec 1+; referral SZ-M-3 banks ~Dec 5+
(write-time u32 gate, flags-path gate, u128 overflow guard, 10.933-on-10 repro);
mint refusal reasons NonTransferable / TransferFeeConfig / MintCloseAuthority
(mint family next ~Dec 2+); composable banks: SystemProgram placeholder +
forward-optionality (~Dec 2+, "the system program" spent 11-29 am — re-screen),
phase-order remainders behind settle/pays re-screen, census virgin
change_composable_status. ADR-series clock: 11-29 pm ADR-sourced (0024),
11-30 am code-sourced → an ADR pick is eligible again from the next run if its
own floor is met.

## Files touched this run (paths, for the next run's calibration)

- Pending: `~/.hermes/tributary_pending_tweet.md` (STATE stamped 2026-11-30T07:19:12Z,
  16 state lines, overwrote the 11-29T14:05 ADR-0024 padding-carve draft).
- Ledger: `fabian-writing-style/references/cron-tweet-pipeline.md` — new entry at
  line 34 "Custom-frequency interval-bounds original + wrapper delivery (Tributary
  run, 2026-11-30T07:19Z)"; lineage count FIFTY-SIXTH consecutive trib wrapper run.
- Posting state: own account last live post still Nov 4 (Circle Alliance); founder
  Nov 29 posts unrelated (local-inference reply, fine-tuned-model quote, congrats).
