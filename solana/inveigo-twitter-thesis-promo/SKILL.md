---
name: inveigo-twitter-thesis-promo
description: Promote open Inveigo theses on Twitter/X — scan all open (Active) theses on Solana mainnet via gPA, find recent on-topic tweets via the local x2llm client, and post paced promo replies from the operator-approved template set, each linking the thesis fight page. Use when the user wants to drive challengers/testers to open theses.
---

# Inveigo Twitter thesis promo

Three phases, each runnable standalone. Posting is REAL and permanent —
the `post` phase never runs without the operator seeing the candidates first.

## 0. Environment gate

```bash
~/.local/bin/x2llm me                     # session must resolve (account id/followers)
printenv INVEIGO_RPC_URL >/dev/null || export INVEIGO_RPC_URL=https://api.mainnet-beta.solana.com
```

- Repo: `~/projects/Accord/inveigo` (scan script needs its `@inveigo/sdk`).
- `x2llm` = local read/write X client at `~/.local/bin/x2llm`. The deployed
  MCP (`x2llm.useaccord.xyz`) is internal-only (no public cert) — always the
  local CLI. Reply history exclusion assumes the default account `xer0c`
  (override with `--account`).
- Thesis deep link: `https://inveigo.xyz/#/arena/attack/<item-address>`.

## 1. Obtain all open theses

Stage-and-run (bun resolves imports from the script's own path, so the copy
into the repo tree is REQUIRED — running the skill's copy directly fails):

```bash
SK=<skill-dir>; REPO=~/projects/Accord/inveigo
cp "$SK/scripts/scan_theses.ts" "$REPO/apps/cli/scan_theses.tmp.ts"
(cd "$REPO/apps/cli" && INVEIGO_RPC_URL=$INVEIGO_RPC_URL bun scan_theses.tmp.ts) > /tmp/promo/theses.json
rm "$REPO/apps/cli/scan_theses.tmp.ts"
```

Emits one JSON per line: `{address, title, pot, seed, expiresAt, mint}` —
Active items only, title fetched from the evidence daemon
(`api.useaccord.xyz` mainnet / `api.devnet.useaccord.xyz` devnet).
```bash
SK=<skill-dir>; REPO=~/projects/Accord/inveigo
cp "$SK/scripts/scan_theses.ts" "$REPO/apps/cli/scan_theses.tmp.ts"
(cd "$REPO/apps/cli" && INVEIGO_RPC_URL=$INVEIGO_RPC_URL bun scan_theses.tmp.ts) > /tmp/promo/theses.json
rm "$REPO/apps/cli/scan_theses.tmp.ts"
```

Bun resolves imports from the script's own path, so the copy into the repo
tree is REQUIRED — running the skill's copy directly fails module resolution.
one crypto-flavored if the thesis is crypto-native). Write them to
`/tmp/promo/queries.json` as `{"<address>": ["q1", "q2"], ...}`, then:

```bash
python3 <skill-dir>/scripts/promo.py candidates \
  --theses /tmp/promo/theses.json --queries /tmp/promo/queries.json \
  --out /tmp/promo/candidates.json
```

The script: searches via `x2llm search "<q>" --limit 20 --product Top`
(`--product Latest` retry per query if Top returns 0), dedupes, keeps English
+ last 90 days (`--days` to widen), ranks by likes/views, drops handles the
account already replied to recently (auto-fetched from reply history), and
drops org/media accounts listed in `<skill-dir>/scripts/org_denylist.txt`
(edit that file when new orgs show up). Output: top 10 per thesis for review.

**Show the operator the candidates. Do not proceed silently.**

## 3. Reply (rate-limited, approved templates only)

```bash
python3 <skill-dir>/scripts/promo.py post --candidates /tmp/promo/candidates.json
```

- Random template per target from the APPROVED set baked into the script
  (T1, T2, T3, T5–T10; T4 was rejected 2026-11-10 — do not re-add without
  operator sign-off). `--templates T1,T5` to restrict.
- **Pacing: 15–30 s between posts** (operator-set; keep it), targets shuffled
  so no same-thesis run lands back-to-back. One retry after 60 s per failure.
- Log line per post; summary `DONE ok=N fail=M` at the end.
- `--limit K` to cap the run; `--dry-run` prints rendered replies without
  posting (use it to sanity-check title/link substitution first).

## Guardrails

- Never double-reply a handle: history exclusion runs inside `candidates`.
- Never reply under org/media accounts — denylist + human review.
- Never invent pot sizes: T3 interpolates the on-chain pot from the scan.
- One promo reply per target tweet, ever. If a thesis has < 5 candidates,
  say so instead of padding with weak fits.
- Templates quote the exact on-chain thesis title (>` blockquote`) and end
  with the attack deep link — keep that shape in any new template.
