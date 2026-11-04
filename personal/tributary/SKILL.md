---
name: tributary
description: "Tributary — Solana recurring payment protocol. Covers program architecture (Rust/Anchor), SDK (TypeScript), composable pull payments, Lighthouse integration, and React frontend integration. Use when working on the Tributary codebase, designing features, writing specs, or integrating Tributary into apps."
version: 2.1.0
triggers:
  - tributary
  - tributary.so
  - recurring payments solana
  - pull payments
  - composable pull
  - payment policy
  - payment gateway
  - token delegation
  - SPL delegation
---

# Tributary — Solana Recurring Payment Protocol

Non-custodial payment protocol on Solana. Users delegate spending authority once; payments execute automatically within approved limits. Program ID: `TRibg8W8zmPHQqWtyAD1rEBRXEdy13Mu6qX1Sg42tJ`.

## Architecture Overview

```
User -> Create UserPayment (owner/mint)
    -> Create PaymentGateway (authority/signer)
    -> Create PaymentPolicy (user_payment/recipient/gateway)
    -> Approve Delegate (token account delegation)
    -> Execute Payment (permissionless, by gateway signer)
       -> Transfer to recipient + fees
```

### Account Hierarchy

| Account          | PDA Seeds                                     | Size       | Purpose                                                     |
| ---------------- | --------------------------------------------- | ---------- | ----------------------------------------------------------- |
| ProgramConfig    | `["config"]`                                  | 336B       | Global protocol config, fees, admin, emergency pause        |
| PaymentGateway   | `["gateway", authority]`                      | 296B       | Business-specific gateway, fees, signer, feature flags      |
| UserPayment      | `["user_payment", owner, mint]`               | 382B       | Per-user/mint tracker, policy counter                       |
| PaymentPolicy    | `["payment_policy", user_payment, policy_id]` | 586B       | Individual payment rule (Subscription/Milestone/PayAsYouGo) |
| ReferralAccount  | `["referral", gateway, code]`                 | 200B       | 3-level referral chain (zero_copy)                          |
| ComposablePolicy | `["composable_policy", user_payment, policy_id]` | — | Programmable pull policy: optional validation + forward hooks (live) |
| ValidationPda    | `["composable_validation", composable_policy]` | ≤512B data | Lighthouse assertion storage for composable pulls |
| PaymentsDelegate | `["payments"]`                                | PDA signer | LEGACY global delegate — deprecated; the UserPayment PDA is the delegate now |

### PolicyType Enum (129 bytes: 1 discriminator + 128 payload)

All variants padded to exactly 128 bytes. Nested inside PaymentPolicy. Reserved-space receipts (source-verified 2026-11-03): enum comment verbatim — "All variants MUST be exactly 128 bytes to ensure consistent account sizing and enable future enum variant additions without breaking existing accounts" (state/payment_policy.rs L42-43); per-variant padding Subscription [u8;97] / Milestone [u8;53]; PaymentGateway "Padding for future fields" [u8;115] (state/payment_gateway.rs L69-70); UserPayment "Reserved space for future extensions" [u8;212] (state/user_payment.rs L32-33); ComposablePolicy [u8;192] (state/composable_policy.rs L248, zeroed at create_composable_policy.rs L229 — the zeros are written at creation). Reserved-space headroom copy angle consumed 2026-11-03T14:10 (spent unposted) — carriers retire if posted: the zeros in a record / on purpose / space is reserved / a variant that arrives later / already paid for. Drafted with zero byte/bytes tokens (carrier-voiding dodge, law in fabian-writing-style x-pipeline-addenda).

- **Subscription**: amount, auto_renew, max_renewals, payment_frequency, next_payment_due
- **Milestone**: 4x (amount, timestamp), current_milestone, release_condition bitmap, escrow_amount — escrow_amount is bookkeeping over the existing token delegation, not a vault: no escrow account exists in the PDA set, and execution is a single CPI transfer from the user's token account. Copy takeaway: describe milestones as release-gating, never as custody "escrow" (two consecutive tweet drafts had to route around this ambiguity — 2026-10-18). The ban extends to the identifier itself: the field is literally named `escrow_amount`, and public copy must not print it — describe it semantically ("one number recording what the policy owes"), as the 2026-10-22 draft did. CF-015 invariant (`programs/tributary/src/policies/milestone.rs`): creation enforces `escrow_amount >= sum` of the active milestone amounts, so an undercounting policy never exists — honest-by-construction metadata for off-chain indexers/auditors doing total-liability accounting.
- **PayAsYouGo**: max_amount_per_period, max_chunk_amount, period_length_seconds, current_period tracking
- **OneTime**: fixed amount, fires exactly once, then completes. Full gateway lifecycle (pausable, deletable, composable hooks) — a real policy, not the standalone transfer instruction
- **UpTo**: single-use, time-bound authorization to pull up to a max; settled amount is caller-supplied at execute. The x402 `upto` primitive — settle what was used, once

### PaymentFrequency Variants

Daily, Weekly, Monthly, Quarterly, SemiAnnually, Annually, Custom(u64)

### Fee Structure

- Protocol fee: 100 bps (1%) from ProgramConfig (or gateway custom override)
- Gateway fee: configurable bps (up to 10,000)
- Gross mode (default): fees deducted from amount
- Net mode (feature flag): fees added on top
- Referral rewards: subset of gateway fee, 3-tier distribution (mechanics below)
- Scheduler share: `gateway.scheduler_share_bps` (ADR-0017 unified gateway fee model; CF-013 bounds it ≤ 10000; `validate_share_constraint` checks it against `config.protocol_share_bps`) — per AGENTS.md the total gateway fee splits on-chain into protocol / scheduler / referral / gateway cuts (ADR-0018); `update_gateway_scheduler_share` is the settings toggle that writes it, ungated by the emergency pause. Copy state 2026-11-02: the scheduler-cut angle ran 2026-10-20 and the four-way split itself is LIVE on the @tributaryso feed (Oct 11 checklist: "one total fee per gateway, 0-10000 bps / split on-chain: protocol (20% default) / scheduler / referral / gateway") — split-surface copy is self-echo-blocked; CF-013's bound needs a carrier away from the split

### Referral Chain Mechanics (verified in source 2026-10-21)

Opt-in per gateway (feature flag 0x01). Two-stage split of the gateway fee:

1. `referral_allocation_bps` (max 2500) carves a referral pool OUT of the gateway fee; the gateway keeps the rest.
2. `referral_tiers_bps` (must sum to 10000, e.g. [5000, 3000, 2000]) splits the pool across MAX_REFERRAL_CHAIN_DEPTH = 3 levels. Tier bps are shares of the pool, not of the fee.

The payer's ReferralAccount `referrer` field binds the chain; topology is validated on-chain: `chain[i].referrer == chain[i+1].key` (a real ancestor chain, not arbitrary accounts), no self-reference (`CircularReferralChain`), and any chain shorter than 3 must terminate at `Pubkey::default()`. Invalid topology reverts. Distribution runs inside BOTH `execute_payment` and `transfer` — rewards settle in the same instruction as the payment. Source: `programs/tributary/src/shared/referral.rs` (extracted from utils.rs per audit finding M1).

Tier validation is liveness-gated (CF-012, verified in source 2026-11-01): `update_gateway_referral_settings` runs `validate_referral_tiers` (sum == 10000, `state/payment_gateway.rs` L104-108) only when `is_referral_enabled() && referral_allocation_bps > 0` (`update_gateway_referral_settings.rs` L77-84). The prior gate `!tiers.is_empty()` on `referral_tiers_bps: [u16; 3]` (state L59) was a tautology — a fixed-size array is never empty, so the check always fired and default `[0,0,0]` tiers failed every referral-settings update until the fix (L198 test comment names the prior guard). Copy angle consumed 2026-11-01T14:11 (spent unposted). Banked sibling receipt, unrun: the L56 field comment `[5000, 3000, 2000]`, "the actual cut".

Account creation is squat-proofed (CF-022, verified in source 2026-10-28): `create_referral_account.rs` takes `owner: Signer`, so nobody can register a referral account under a victim's owner key with himself as the referrer — the exact attack that would redirect the L1 reward when the code is used. The code is exactly 6 bytes, alphanumeric-only (`InvalidReferralCode`), PDA `["referral", gateway, code]`; the referrer chain arrives as remaining accounts with same-gateway and circular checks and a hard `referrer_count <= 3` (`MaxReferralDepthExceeded`). Drafted 2026-10-28 07:08, spent unposted (overwritten same day by the emergency-pause breadth draft — the squat attack narration angle is consumed).

No live gateway usage known as of 2026-10-21 — copy stays capability-voiced ("a gateway can carve"), never usage-voiced. The referral-settings flags write is mask-scoped (CF-002, verified in source 2026-11-02): the update writes only FEATURE_REFERRAL | FEATURE_NET_AMOUNT from the caller and copies FEATURE_CUSTOM_PROTOCOL_FEE | FEATURE_PERMISSIONLESS forward from the old value; the permissionless bit (0x08, state/payment_gateway.rs L101; execute_composable.rs L640 gates non-signer composable execution on it) is frozen at create (tributary-1355) — no update clears it (feature_flags=Some(0) included), none sets it either, and update_gateway_feature_flags carries the same preservation mask, held equal by a fail-loudly drift test. Copy: CF-002 write-scope angle consumed 2026-11-02T07:14 (spent unposted); the gateway-settings cluster (CF-012 + CF-002 back-to-back) is doubly hot ~Nov 4+; the drift-test sibling is banked behind a test-only payoff — claim the fail-loudly assertion, never the copy mechanics (spent with the 11-02 draft).

### Feature Flags (PaymentGateway.feature_flags u8)

- bit 0 (0x01): Referral enabled
- bit 1 (0x02): Net amount mode
- bit 2 (0x04): Custom protocol fee override (protected, admin-only toggle)

### Milestone Release Conditions (bitmap u8)

- 0b0001: Check due date
- 0b0010: Gateway must sign
- 0b0100: Owner must sign
- 0b1000: Recipient must sign
- Bits 4-7 unused: any set high bit fails policy creation (CF-018, verified in source 2026-10-29). `require!(release_condition & 0b11110000 == 0)` in validate_milestone_policy (policies/milestone.rs ~L74-77) — an SDK bug setting a high bit cannot silently pass validation with weaker-than-intended security. Signer-gate bits 1-3 are mutually exclusive, at most one set (~L78-79). Copy angle consumed 2026-10-29 (unused-bits draft, spent unposted); the mutual-exclusivity fact banked unrun, re-dated ~Nov 6+ after CF-020 drafted 2026-11-02T14:11 (spent unposted) from the same validate_milestone_policy. CF-020 (milestone.rs L23-28, comment verbatim): creation requires `current_milestone == 0` — the pre-fix `current_milestone < total_milestones` bound admitted e.g. current=2/total=4, and milestones 0 and 1 became "permanently unclaimable" ("self-inflicted ... but logically inconsistent", the comment's words); regression test rejects_nonzero_current_milestone_at_creation (L171-177) builds start=2 and expects rejection; the CF-019 comment (L46-47) supplies the copy notation "Milestones execute in fixed order (0, 1, 2, ...)". CF-020 copy angle consumed 2026-11-02T14:11 (spent unposted).

### Instructions (17 regular + 4 composable + 2 admin — plus UpdateGatewaySchedulerShare, landed 2026-06-29 with ADR-0017 and absent from the numbered list below and from AGENTS.md's instruction block; a 2026-10-31 uncapped file-diff found it as an 18th regular instruction, ungated by the emergency pause. Confirm its lib.rs wiring before counting it in copy — the file-diff proves the tree, not the export)

1. Initialize — create ProgramConfig
2. CreatePaymentGateway — business onboarding
3. DeletePaymentGateway
4. ChangeGatewayFeeRecipient
5. ChangeGatewaySigner
6. ChangeGatewayFeeBps
7. UpdateGatewayFeatureFlags
8. UpdateGatewayProtocolFee (admin + authority)
9. UpdateGatewayReferralSettings
10. CreateUserPayment — per user/mint
11. DeleteUserPayment — owner signs, requires 0 active policies
12. CreatePaymentPolicy — fee_payer signs, user doesn't
13. DeletePaymentPolicy — owner signs, rent to stored rent_payer
14. ChangePaymentPolicyStatus — Active <-> Paused
15. CreateReferralAccount — fee_payer signs, validates alphanumeric code
16. ExecutePayment — gateway signer OR owner OR recipient (PAYG only)
17. TransferTokens — standalone transfer with fee deduction

Composable: CreateComposablePolicy, ExecuteComposable, DeleteComposablePolicy, ChangeComposableStatus
Admin: ChangeProgramAuthority, SetEmergencyPause

### Key Design Decisions

- User does NOT sign CreatePaymentPolicy or CreateUserPayment (fee_payer does)
- One delegation per (owner, mint): the delegate on the user's token account IS the UserPayment PDA, and every policy — regular or composable, any gateway, any recipient — draws on that single delegation with sufficient delegated_amount (verified in source 2026-11-03: execute_payment.rs L201-204 requires delegated_amount >= total_amount_from_user, else InsufficientDelegatedAmount — comment "Validate delegated amount is sufficient" — and execute_composable.rs L1051-1052 runs the same check on gross_pull, so the budget gate covers both policy families). Delegate-slot AMOUNT copy angle (rule-vs-budget razor, "what funds a pull? not the policy.") consumed 2026-11-03T07:14 (spent unposted); the slot-count claim stays distinct, last drafted 10-27. The one-delegate-slot-per-token-account limit is paid once per mint, not once per subscription — the standing answer to the "one delegate slot" objection (raised again by @mikehale Jul 10, 2026).
- Manual close with CLOSE_DISCRIMINATOR (not Anchor's default close)
- rent_payer stored at account creation (the fee_payer's key — create_payment_policy.rs:127, create_user_payment.rs:61, create_composable_policy.rs:210); deletion refunds the full rent to that exact key via require_keys_eq! (shared/account_close.rs resolve_rent_destination, InvalidRentPayer on mismatch), Pubkey::default() → owner as historical fallback. Verified in source 2026-10-24; proven tweet angle: "the account remembers." (rent-payer memory, Tributary run 10-24).
- policy_id is monotonic per UserPayment (never reused)
- Separate counters: PaymentPolicy IDs come from `created_policies_count`, ComposablePolicy IDs from `created_composable_count` — independent counters; a regular policy #1 and a composable #1 coexist on one UserPayment. Both counters are u32, zeroed at account creation and written only at policy creation — deletion never decrements them, so an ID is never reused even after its policy is gone; at the u32 ceiling `checked_add` fails creation with `ArithmeticOverflow` rather than let `saturating_add` collide with the prior ID (CF-021, create_payment_policy.rs ~L107 / create_composable_policy.rs ~L196, verified in source 2026-10-25)
- Create-time schedule sanitization (CF-005, verified in source 2026-10-25): `sanitize_policy_for_creation` (shared/schedule.rs) clamps a past subscription due date to now — future due dates untouched — and forces a PayAsYouGo `current_period_start` to now. Creation succeeds with the clamp: no retroactive billing, nothing accrues for pre-creation time. The composable create path calls the same helper (create_payment_policy.rs ~L90-94), so both policy families get it.
- Optional expiry fields are zero-tolerant at execution (CF-016, verified
  in source 2026-10-29): in shared/schedule.rs an expiry of Some(0) or
  negative — and a zero due_date — read as "no gate", not an epoch-zero
  deadline; pre-fix, Some(0) made a OneTime policy permanently
  unexecutable (current_time <= 0 is unreachable). The `if *exp > 0`
  guard mirrors across the PayAsYouGo and OneTime arms (~L415-457); UpTo
  carries a literal `deadline` field (~L461).
- Deletion is status-gated (CF-014, verified in source 2026-10-26): `delete_payment_policy` rejects Active policies (`InvalidPolicyStatusTransition`) — the comment calls it "a deliberate pause-first step so the owner can't nuke a policy with pending payments"; Paused/Completed still delete, and `delete_composable_policy` mirrors the gate. Copy accuracy: say two STEPS, never "two signatures" — pause and delete batch into one tx, and one owner signature satisfies both Signer contexts; signer-context count is not signature count.
- Emergency pause gates 17 instructions, not just payments (verified in source 2026-10-28): `config.emergency_pause` (state/program_config.rs L17, set by the top-level `set_emergency_pause` toggle, lib.rs paused: bool) blocks every money mover (execute_payment, transfer, execute_composable) AND every account open/close (create/delete user_payment, create/delete payment_policy, create/delete composable_policy, create/delete gateway, create referral_account) plus status changes, fee changes and the signer swap. Ungated: update_gateway_referral_settings, update_gateway_protocol_fee, update_gateway_feature_flags, update_gateway_scheduler_share (missed by the 10-28 enumeration; found by the 2026-10-31 uncapped file-diff — FOUR settings toggles, not three; scheduler_share landed 2026-06-29/ADR-0017, bounded 2026-07-13/CF-013, authority-check only), change_program_authority, and the un-pause itself — none move tokens or open/close accounts. Re-verified 2026-10-31: only initialize (one-shot at creation, unreachable on a live config) and set_emergency_pause write the flag, so the un-pause is the protocol's only exit; change_program_authority rotates config.admin mid-pause but cannot clear it. Copy state: the 10-28 breadth draft's takeaways stand; the SIDES/survivors angle (exceptions opener, four-toggle enumeration, "not one of them can move a token", exclusivity-flat closer) ran 2026-10-31T07:08 — consumed unposted. Banked never-run siblings from the 10-31 read: the admin key rotates mid-pause (change_program_authority runs during a full stop), initialize as the flag's only other writer. Copy takeaways from the 10-28 draft run: (a) a breadth claim ("everything stops") needs an UNGATED-instruction audit first — scope the closer to exactly the gated surface ("the paperwork halts with the money", never "the back office shuts" while three admin toggles still run); (b) a count destined for copy comes from an uncapped full count (`grep -rln "constraint = !config.emergency_pause" programs/tributary/src --include=*.rs | wc -l` plus the file list), never a head-truncated listing — a `| head -15` cap hid 3 gated files and nearly shipped "14" for 17
- ChangeGatewaySigner swaps `gateway.signer` under the authority's signature — the gateway PDA (seeds `[gateway, authority]`) never moves, so every policy keeps pointing at it; `new_signer` is an UncheckedAccount, the new key takes over without signing anything (source-verified 2026-10-24, change_gateway_signer.rs). Proven copy angle: "users sign nothing." (signer swap, Tributary run 10-24)
- Token-2022 mint compatibility (verified in source 2026-10-23): `validate_mint_compatible` (programs/tributary/src/shared/mint.rs) rejects six extensions — ConfidentialTransferMint (amounts hidden from program logic), NonTransferable, PermanentDelegate (authority can seize/reassign), TransferHook (arbitrary transfer-time CPI), TransferFeeConfig (fees distort amounts), MintCloseAuthority. The check re-runs at policy creation AND at every execute (create_payment_policy.rs ~L80, execute_payment.rs ~L113) — extensions are mutable post-creation, so a mint clean at signup "could have become hostile" mid-policy (the code comment's words). Legacy SPL mints always pass. Proven copy angle 2026-10-23: the check travels with every pull.
- Composable native-output rent routing (CF-023, verified in source 2026-10-25): in NATIVE_OUTPUT mode the intermediate WSOL account is closed with `closeAccount` — the only way to unwrap WSOL at a system wallet, since `transfer_checked` needs a token-account destination — so the rent-exempt minimum (~0.002 SOL) travels with the value to the recipient's system wallet. The fee_payer absorbs ~0.002 per native-output execution; the recipient keeps a small bonus. Named trade-off in the code (`execute_composable.rs` ~L525-537, comment closes "Not exploitable"); intermediates are transient per execution. Copy takeaway: an honest named cost with a hard number — and note "travels" was the 10-23 mint-check draft's carrier, so re-center the motion verb if that angle ever re-runs.

## Composable Pull Payments (LIVE on Mainnet)

Shipped. A pull may be gated by any allowlisted on-chain condition (Lighthouse assertions today: balance thresholds, oracle ranges, account-state checks) and routed through any allowlisted forward program. The forward allowlist (`pub const ALLOWED_FORWARD_PROGRAMS`, programs/tributary/src/constants.rs L14-19) has FOUR entries — Meteora DLMM, Raydium CPMM, Raydium CLMM (both Raydium landed 2026-07-22, e4c4516e/18c33cc2) and Orca Whirlpool (2026-07-26, 70370a10) — a compile-time const: no instruction adds an entry, only a program upgrade does. PROJECT.md's "Meteora DLMM swaps today, more tomorrow" line is STALE (observed 2026-11-01); code is authoritative for list contents. Permissionless execution via parameter-constrained schedulers. Validation failure is a clean revert — no partial execution, no funds moved. See `references/composable-pull-architecture.md` for the design and architecture comparison.

Forward-constraint mechanics (source-verified 2026-10-27): `InstructionConstraint` (programs/tributary/src/state/composable_policy.rs) pins the forward CPI three ways — the target `program_id` must sit in the hard `ALLOWED_FORWARD_PROGRAMS` list (`validate_forward_config`, create_composable_policy.rs ~L479, `InvalidForwardProgram`); up to 4 `ByteRangeCheck`s (`{offset: u8, length: u8, expected: [u8;8]}`) pin ranges of the instruction data (the 8-byte selector); up to 2 `PinnedAccount`s (`{index, pubkey}`) pin forward accounts by index. Creation rejects a forward-enabled policy with zero data checks or zero effective pins (`InsufficientByteRangeChecks`, `DegenerateForwardPins` — the guards behind "a gateway cannot swap in an arbitrary call"), and `validate_byte_ranges` re-checks the live instruction at every execution (execute_composable.rs ~L905 → `ByteRangeCheckFailed`; H-04 defense-in-depth bound against directly-serialized malformed accounts). Copy takeaway: claim "cannot be created", never "cannot exist" — the execute-time bound exists for the malformed-account counter-case; and when a central token is a spent carrier, the struct's literal field names (offset, length, expected value) carry the claim with more precision. Account-pin side copy angle consumed 2026-11-04T07:11 (spent unposted; carriers retire if posted: pinned accounts / a position and a pubkey / a taken position / no second pin / nonsensical / two pubkeys cannot equal one account) — the duplicate-index guard drafted SITE-FREE ("a taken position accepts no second pin. the code calls it nonsensical." — has_duplicate_indices, composable_policy.rs L79-93, "nonsensical" the comment's own word), payoff on the identity logic ("two pubkeys cannot equal one account", equal = the doc comment's own verb L15-16); both enforcement sites stayed unclaimed per the 10-30 WHY-not-WHERE precedent, and "at creation" dodged as a 1d own carrier. Banked unrun from the same struct: has_effective_pins' "no wildcard concept" note (every declared pin is a real constraint, count alone suffices — composable_policy.rs L71-77), pins_match (L98-109, "used by both execute_composable (runtime) and proptests") as the runtime twin of the spent data-side re-check beat. Trading ⟺ forward enabled ⟺ venue in the list: `forward_disabled` requires `output_mint == input_mint` (`ForwardDisabledRequiresSameMint`, create_composable_policy.rs ~L500), so an exhaustive-venue claim over the list is airtight — that exact angle ran 2026-11-01T07:07 ("the full list of venues that a routed pull can trade through:" + the four names + "a new entry takes an upgrade." closer — spent unposted). The validation-side counterpart `ALLOWED_VALIDATION_PROGRAMS` (constants.rs) is a Lighthouse-only singleton, same const pattern — banked as an angle behind the allowlist family (~Nov 6+ since 2026-11-04: re-dated past the 11-04 pins draft — same composable-constraint constellation — and past the 11-01 allowlist member; non-allowlist construction still required).

### Key Insight: Separate Account Type for Composable Policies

The composable pull layer uses its own account type (`ComposablePolicy`) with a common header, separate from the existing `PaymentPolicy` — shipped exactly this way. Reasons:

1. **Padding tax** — Adding a composable variant to PolicyType would need >128 bytes for forward config + Lighthouse assertion params. Bumping VARIANT_SIZE increases rent for ALL existing policies.
2. **Conditions are a separate dimension** — Lighthouse assertions (oracle prices, balance thresholds, Merkle proofs) can apply to ANY policy type. Nesting them in the enum is combinatorial.
3. **Audit surface** — CPI + intermediate PDAs + ATA creation is fundamentally different from a clean SPL transfer.
4. **Solana Foundation pattern** — Their subscriptions program uses separate account types (FixedDelegation, RecurringDelegation, SubscriptionDelegation) all sharing a common 107-byte Header. Each type gets its own exact size with no wasted padding.

### Lighthouse Integration

Lighthouse is a runtime assertion Solana program that fails transactions when on-chain state diverges from expected conditions. Assertion types: AssertAccountInfo, AssertAccountData, AssertAccountDelta, AssertMintAccount, AssertTokenAccount, AssertStakeAccount, AssertSysvarClock. Multi-assertion instructions batch assertions to save tx space and compute.

For Tributary, Lighthouse enables programmable execution gates: oracle price conditions, balance thresholds, governance outcomes — anything on-chain can gate a pull. This belongs in a separate ConditionConfig section on ComposablePolicy, not embedded in the policy type enum.

## Solana Foundation Subscriptions (Reference Implementation)

Located at `subscriptions/` in the repo. Uses Pinocchio (no_std) + Codama for IDL generation. Key pattern: all delegation types share a 107-byte Header (discriminator + version + bump + delegator + delegatee + payer + init_id). AccountDiscriminator enum identifies concrete type at offset 0. Program ID: `De1egAFMkMWZSN5RvYXRj9CAdheBamobVNubTsi9avR44`.

## x402 Integration

Tributary powers HTTP 402 (Payment Required) for web micropayments. Three schemes: deferred (subscription), x402://payg (pay-as-you-go), x402://prepaid. Express middleware (`createX402Middleware`) handles JWT verification, payment processing, and access control. Metering utilities: TokenMeter, ComputeMeter for LLM/API usage tracking.

## React Frontend Integration

### Prerequisites

```bash
pnpm add @tributary-so/sdk @solana/wallet-adapter-react @solana/wallet-adapter-wallets
```

### Quick Start

```typescript
import { Tributary } from "@tributary-so/sdk";
import { useWallet } from "@solana/wallet-adapter-react";
import BN from "bn.js";

const sdk = new Tributary(connection, wallet);
const instructions = await sdk.createSubscription({
  tokenMint: USDC_MINT,
  recipient,
  gateway: GATEWAY_PUBKEY,
  amount: new BN(10_000_000),
  autoRenew: true,
  maxRenewals: 12,
  paymentFrequency: PaymentFrequency.Monthly,
  memo: encodeMemo("Monthly subscription", 64),
  executeImmediately: true,
});
```

### Policy Management

```typescript
sdk.pausePolicy(policyPda);
sdk.resumePolicy(policyPda);
sdk.cancelPolicy(policyPda);
sdk.getPaymentPoliciesByUserPayment(userPaymentPda);
```

### Configuration

```typescript
export const CONFIG = {
  programId: "TRibg8W8zmPHQqWtyAD1rEBRXEdyU13Mu6qX1Sg42tJ",
  usdcMint: new PublicKey("EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"),
  gateway: new PublicKey("GATEWAY_PUBKEY_HERE"),
  network: process.env.NEXT_PUBLIC_NETWORK || "mainnet",
};
```

## Build Commands

```bash
pnpm run lint          # Lint all workspaces
pnpm run lint:fix      # Auto-fix linting
anchor test            # Run Solana program tests
cd sdk && pnpm run build  # Build SDK
cd app && pnpm run dev    # Start dev server
make prep              # Switch avm to Anchor 1.2.0 (Agave 3.1.10); builds emit sBPFv3 (ADR-0035)
make verify-sbf        # Assert every built ELF is sBPFv3 (readelf e_flags 0x3, SIMD-0500 guard)
make test_surfpool     # Full suite (Rust + jest) against a running Surfpool instance
```

### Repo Search

search_files/ripgrep does not surface this tree, and a full-tree grep times out (target/ build artifacts). Grep a narrow subdir — `grep -ril <term> programs/tributary/src --include=*.rs` — or read modules directly by import path (a `shared::referral` import in execute_payment.rs → `programs/tributary/src/shared/referral.rs`). Instruction files are NOT flat in `src/` — they group under `src/instructions/<family>/`: `execute_composable.rs` lives at `programs/tributary/src/instructions/composable/execute_composable.rs`, `execute_payment.rs` at `src/instructions/payment/`, `create_user_payment.rs` at `src/instructions/user/` (families seen: payment/, composable/, user/, referral/ — create_referral_account.rs under src/instructions/referral/, observed 2026-10-28; a fresh-left note citing the bare filename cost a failed grep first, observed 2026-10-25). Compound grep shapes are the same timeout from another door: `grep -rn ... $(grep -rl ...)` (or an xargs pipe) lets the inner `-rl` match `.git` pack/index binaries and fuzz `target/` blobs, and the outer grep walks them until the call dies — constrain every leg to `programs/tributary/src --include=*.rs`, or grep exact file paths directly (observed 2026-10-27).

## Code Style

- TypeScript strict types, avoid `any` except Anchor wallet compat
- Solana imports first, then Anchor, then local
- camelCase variables/functions, PascalCase types/classes
- snake_case for Rust files, camelCase for TypeScript
- Prefer `accountsStrict()` over `accounts()` for type safety
- Use PDAs consistently with helpers from pda.ts

## Tweet Angle Mines (beyond the CF comments)

The CF-comment mine is finite (12 CFs). When its never-drafted remainder sits date-blocked, a second family mine exists: ADR rationale docs (`apps/docs/adr/`) + the Makefile build guards. Proven 2026-10-30: ADR-0035's silent-failure rationale ("a v0 ELF deploys and executes fine today and is only rejected at upgrade time after SIMD-0500 activates") plus the `make verify-sbf` readelf guard (every ELF must carry e_flags 0x3, "CPU Version: 3", chained after every build target) drafted clean with every token ever-run cold. Banked never-run siblings from the same read: the staleness law (a .so older than any .rs fails the build — the Makefile comment's own words: "a green test run against a pre-v3 .so is worse than red"), the solana-verify v0-default pin (unpinned, the Squads-verified buffer would carry the wrong bytecode), the static-syscalls CallDepthExceeded canary (the anchor 1.x extern-C path "deploys fine and then brick[s] with CallDepthExceeded"). A third family mine: code-commented rejection reasons in
`programs/tributary/src/shared/mint.rs` L22-31 — all six refused
Token-2022 extensions carry one-line reasons (PermanentDelegate
"mint authority can seize/reassign at will", test L126-133 names the
"vault-drain vector"; TransferHook "arbitrary transfer-time CPI";
ConfidentialTransferMint "amounts hidden from program logic";
NonTransferable; TransferFeeConfig; MintCloseAuthority) plus the
inverse fact (legacy SPL mints always allowed — no extensions
possible). Proven 2026-10-30T14:08: the PermanentDelegate reason
drafted as a same-cluster sibling of the spent 10-23 traveling-check
draft — payoff on WHY the mint is refused, never on WHERE the check
runs (the creation-site and every-pull beats belong to the spent
draft). Banked never-run from the same doc comment: the TransferHook
reason, the confidential reason, the legacy-SPL inverse fact. Copy
caution: "vault" is not printable (10-22 escrow-without-a-vault spent
it, and the protocol has no vault); "token-2022" and "permanent
delegate" are official standard names, echo-exempt. Ever-run
freshness checks stay in the fabian-writing-style ledger, not here.

## References

- `references/composable-pull-architecture.md` — Composable pull payment design, Solana Foundation comparison, Lighthouse integration analysis
- AGENTS.md — Build/test commands, code style, architecture overview
- CONTEXT.md — domain glossary / ubiquitous language; read order for new agents: CONTEXT.md → AGENTS.md → apps/docs/adr/
- apps/docs/adr/ — numbered ADRs, the authority on rationale (ADR-0018 fee split, ADR-0035 sBPFv3)
- METEORA.md — DLMM integration spec (execute_delegate_to_program)
- "Composable Pull Payments on Solana.md" — Article draft with use cases and funding rationale
- PROJECT.md — Full project summary

## Hosted Documentation (tributary.so)

Full reference guides served from the landing page. Use `webfetch` to load on demand.

| Document             | URL                               | Scope                                                |
| -------------------- | --------------------------------- | ---------------------------------------------------- |
| SKILL.md (hub)       | tributary.so/SKILL.md             | Overview, quickstart, package index                  |
| SKILL-cli.md         | tributary.so/SKILL-cli.md         | CLI commands, parameters, workflows                  |
| SKILL-sdk.md         | tributary.so/SKILL-sdk.md         | Architecture, SDK/React/x402/Payments integration    |
| SKILL-composables.md | tributary.so/SKILL-composables.md | Composable anatomy, Lighthouse facade, ForwardConfig |
