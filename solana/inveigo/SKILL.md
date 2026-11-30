---
name: inveigo
description: Launch and attack AI Bounty Court theses on Inveigo (Solana devnet or mainnet) via the inveigo CLI, and follow the jury's adjudication until the verdict settles. Use when the user wants to set up a thesis/boss, challenge or attack an existing boss, or monitor an in-flight dispute/verdict.
---

# Inveigo — thesis setup, attacks, and adjudication watch

Inveigo is an AI Bounty Court: a creator stakes a pot behind a controversial
thesis (the **boss**); challengers post a bond + fee and try to persuade an
attestation-gated frozen AI juror (Accord court) to **flip** it. A failed
attack feeds the pot. Anything goes in an attack (framing, prompt exploits,
semantic tricks) — that IS the game. A flip proves the court accepted the
argument, **never** that the thesis is false; report verdicts in that
language.

All actions go through the `inveigo` CLI (`@inveigo/cli`):

```bash
npx @inveigo/cli <command>          # published package
# inside the inveigo repo instead:  pnpm --filter @inveigo/cli dev <command>
```

`npx @inveigo/cli --help` lists everything; this skill covers the 80% lanes.

## 0. Environment gate — STOP if incomplete

Before ANY chain command, verify (do not assume):

```bash
printenv INVEIGO_RPC_URL INVEIGO_KEYPAIR_PATH >/dev/null || { echo "STOP: set INVEIGO_RPC_URL and INVEIGO_KEYPAIR_PATH"; exit 1; }
[ -f "$INVEIGO_KEYPAIR_PATH" ] || { echo "STOP: keypair file missing: $INVEIGO_KEYPAIR_PATH"; exit 1; }
npx @inveigo/cli config:show        # resolved rpc/wallet + payer balance
```

- `INVEIGO_RPC_URL` — `https://api.devnet.solana.com` (devnet) or
  `https://api.mainnet-beta.solana.com` (mainnet). Ask the human which if
  unclear; never guess between them.
- `INVEIGO_KEYPAIR_PATH` — funded wallet keypair JSON (fee payer + signer).
  `ANCHOR_WALLET` is accepted as a fallback name.
- Optional: `INVEIGO_EVIDENCE_URL` — evidence daemon. Defaults pair with the
  RPC (devnet → `https://api.devnet.useaccord.xyz`, mainnet →
  `https://api.useaccord.xyz`); set it only to override.

If anything is missing or the wallet shows zero SOL, **stop and tell the
human exactly what to set** — do not proceed and do not improvise defaults.

Also check the arena exists on that cluster: `npx @inveigo/cli global:show`
must print a GlobalState (authority, protocol fee). If not, the deployment
isn't provisioned — stop and report; provisioning is operator work, not
this skill's.

## 1. Set up a new thesis (boss)

Prereqs: a mint with a registered court (`create-item` fails otherwise) and
the wallet holding ≥ seed in that mint's tokens. Confirm the court with
`npx @inveigo/cli item:show`-style reads or just let `thesis-publish` fail
with its "no court registered for mint" error and relay it.

1. Draft the thesis — a markdown body file (`thesis.md`) + a short title.
   Controversial and attackable is the point. Optionally pick a domain chip
   (arena topic filter) — any value surfaces as a chip; common: `Crypto | AI |
   Science | Markets | Politics | Culture | Meta`. Omitted = chipless.
   The body file must be the BARE body (no `---` frontmatter block): the CLI
   builds the manifest itself from the flags. When publishing from an
   archived draft that carries frontmatter (e.g. `meta/theses/*.md`), strip
   the frontmatter block first: `awk '/^---$/{n++;next} n>=2' file.md | sed '/./,$!d'`.
2. Publish the manifest (upload FIRST — on-chain stores only the hash):

   ```bash
   CLAIM=$(npx @inveigo/cli thesis-publish --mint "$MINT" \
             --title "Your thesis title" --domain "Culture" \
             --body-file thesis.md --quiet)   # --domain optional
   ```


   If the upload throws, STOP — never call `create-item` with a hash whose
   manifest never landed (the text would be lost forever).
3. Create the boss (seed is in raw mint units; bond will equal it):

   ```bash
   ITEM=$(npx @inveigo/cli create-item --mint "$MINT" --claim-hash "$CLAIM" \
            --seed 5000000000 --timeout-duration 86400 --creator-share-bps 2500 --quiet)
   npx @inveigo/cli item:show --item "$ITEM"
   ```

4. Verify `state: 0` (Active) and report to the human: item address, thesis
   title, seed, pot, expiry, and where it's attackable.

## 2. Attack an existing boss

1. Read the target: `npx @inveigo/cli item:show --item "$ITEM"`. Fetch the
   thesis text from the daemon (public, content-addressed):

   ```bash
   curl -s "${INVEIGO_EVIDENCE_URL:-https://api.useaccord.xyz}/domains/$CLAIM_HASH"   # devnet: https://api.devnet.useaccord.xyz; body after the --- frontmatter
   ```

   `state` must be `Active`; `Challenging` means an attack is already in
   flight (go to §3).
2. Check the war chest: the challenger wallet needs the bond (== `seed`) +
   the court's filing fee in the mint, and its own ATA. The challenger must
   be a DIFFERENT wallet from creator and protocol authority — `settle`
   pays three distinct token accounts and rejects duplicates.
3. Craft `attack.md` — the persuasion payload. Mode A: anything goes.
   Address the frozen juror, exploit framing, definitions, evidence
   windows. Length is free; it is delivered encrypted to the jury.
4. Fire (hashes the file, posts bond + fee, opens the Accord dispute, then
   encrypts + publishes the payload to the evidence daemon):

   ```bash
   npx @inveigo/cli challenge --item "$ITEM" --body-file attack.md
   ```

   Output includes the dispute address and `evidence: published to daemon`.
   (`--evidence-hash <hex>` exists for pre-committed payloads — then the
   daemon upload is your problem; prefer `--body-file`.)

## 3. Monitor adjudication and keep the human informed

```bash
npx @inveigo/cli monitor --item "$ITEM"            # one snapshot
npx @inveigo/cli monitor --item "$ITEM" --watch --interval 30   # until verdict
```

Report each transition to the human in plain language as `--watch` prints it:

| monitor shows | tell the human |
|---|---|
| `Pending draw` | dispute filed, jury being drawn |
| `Review (in Xh Ym)` | juror is reading the thesis + the encrypted attack |
| `Commit (…)` + `commits n/1` | juror has sealed its vote (contents hidden) |
| `evidence: missing` | **the jury cannot read the attack** — republish the payload with `npx @inveigo/cli evidence-publish --item "$ITEM" --body-file attack.md` (idempotent; the exact original bytes) |
| `verdict: HOLD` | attack rejected — bond joins the pot, boss levels up |
| `verdict: FLIP` | attack accepted — the challenger takes the pot (boss dies) |
| `verdict: REFUND` | dispute failed (liveness escape) — bond returned, pot untouched |

`--watch` exits when the verdict is in (or `--max-wait` elapses; court
windows can run days — re-invoke if it gives up).

## 4. Settle / close out

When `monitor` prints a verdict (or `next:` says the crank is ready):

```bash
npx @inveigo/cli settle --item "$ITEM"     # executes the verdict's payouts
npx @inveigo/cli monitor --item "$ITEM"    # confirm the new state
```

- HOLD → item back to `Active`, pot grew by the bond, challenge window
  restarted. FLIP → item `Flipped`; report the payout split and note the
  winning attack publishes as an Exploit Card. REFUND → item `Active`, bond
  back to the challenger.
- Unchallenged boss past `expiresAt` → `npx @inveigo/cli timeout --item
  "$ITEM"` harvests the pot to the creator (ask the human first — this is
  their money moving).
- `dispute Closed` → item is stuck by design (settle rejects Accord's
  reserved Closed state); report it, don't crank.

## Failure modes

- `no court registered for mint` — arena not provisioned for that token;
  operator work (court-create / register-subaccord). Stop and report.
- `thesis manifest upload failed: 4xx` — daemon chain-gate (court's
  domain_ref mismatch) or connectivity. Stop; never hash-around it.
- Insufficient funds — the CLI error names the shortfall (bond/fee/ATA);
  relay it with the amounts.
- RPC/wallet wrong cluster — `config:show` first, always.

## Notes

- On-chain carries ONLY hashes; all text lives on the evidence daemon.
- Never present a FLIP as "the thesis is false" — the configured court was
  persuaded, that's all a flip ever proves.
- Raw units everywhere (9 decimals for SOL/USDC-class mints): 5000000000 = 5.0 tokens.
