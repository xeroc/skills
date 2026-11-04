# Pipeline doctrine addenda

Exists because SKILL.md hit the 100,000-char write cap on 2026-11-02 (any
body patch is refused until the file is split or shrunk — flag for the
curator: the Twitter/X pipeline section is the natural split candidate).
Distilled laws from runs after the cap; merge into the SKILL.md body when a
split frees room. Newest first.

## 2026-11-02T14:41 (Riprap run)

- **Ledger slice DIRECTION: idx[n] to idx[n+1], never idx[n-1].** The
  header list runs newest-first, so entry n ends where the next OLDER
  header begins; the n-1 form returns a silently EMPTY body (0 chars, no
  error) that reads as a missing entry — this run burned two dead slice
  scripts before the fix. Debug tell: "entry N chars: 0" prints while the
  === separators still render, so it looks like a present-but-empty entry.
- **Interleave pull, second instance (logomark ring, one day early).**
  The 11-01 one-day-early doctrine extends in two ways: the pull also
  holds when the pick's ~date guards FRAME COOLING rather than family
  spacing and the draft satisfies the banking constraint by construction
  (zero count-frames, no "one" anywhere — the one-X audit is MET, not
  waited out); and "stage differs" can reach INSIDE one family via the
  artifact-class distinction (craft: geometry/type law vs the logomark —
  the 10-30 cross-pipeline artifact-class logic applied same-pipeline).
  Still required and logged: 6+ other-family proposals since the family's
  last draft, spent phrases out, payoff on a never-run beat.
- **Craft-mine specifics: logomark ring spent.** If posted, carriers
  retire: ring of stones / deliberate gap / harbor blue / newest member /
  open membership / logomark. DESIGN.md L16/L25 are the source lines; the
  motion behaviors (assemble/dissolve) stayed UNclaimed — design law is
  draftable, unverified landing motion is not (liveness discipline).

## 2026-11-02T08:16 (Accord run)

- **AGENTS.md is an Accord angle mine.** The repo root AGENTS.md's bolded
  ADR-summary bullets are receipt-grade axis sources (first yield: L230
  "Two mints / two vaults (ADR-0020)" — "Slashing is ledger-only
  (stake_delta); the stake_vault balance is invariant under
  slash+redistribution" → the 11-02 slash-ledger-only draft). The verify
  read extends into state.rs/instructions for the enforcement receipt.
  Grep the derived axis's tokens first (derived-axis law).
- **Movement claims need a transfer map.** "X moves no tokens" requires the
  full uncapped instruction-level transfer grep
  (`anchor_spl::token_interface::transfer|token::transfer` across
  programs/*/src/instructions/): name every instruction that CAN move
  tokens (nine in Accord), then scope the copy to exactly the transfer-free
  paths (settle_round, finalize_dispute, reconcile_stake move none) — never
  "nothing moves" program-wide. Extends the 10-28 complement-grep law.
- **Archaeology step (d): noun-mine re-check.** A vanished pick whose hold
  expired is still non-draftable when its own load-bearing NOUNS are hot in
  the current landscape (0.0007 SOL rent: Trib-rent hold expired ~Nov 1,
  but juror/seat/membership sat ≤2d/founder-hot → re-dated ~Nov 5+, not
  drafted as a noun-stripped husk).
- **Pending-file overwrite: splice on disk, never retype.** ACCOUNT STATE
  lines exceed the file reader's per-line cap and come back truncated
  mid-line; a retyped overwrite silently drops the tail. Use a small python
  script: keep line 0 + old ACCOUNT STATE lines verbatim off disk, insert
  the new line, replace the tail from the old TIMESTAMP onward.
- **`\n` escapes in `python3 -c`: literals only.** The escape is safe only
  INSIDE a quoted string literal in the -c code; as a separator BETWEEN
  statements it arrives literalized and dies ("unexpected character after
  line continuation character"). Multi-statement python → timestamped /tmp
  script file; semicolons for true one-liners.
- **STE state-word pass.** A rule-3.5 -ing hit on the source comment's own
  state word passes the technical-name allowance: "pending" is redraw.rs's
  own parenthetical ("realize the slash into stake_delta (pending)") — a
  state adjective from the code is source vocabulary, not a verb form
  (0 errors, 1 warning, shipped).
