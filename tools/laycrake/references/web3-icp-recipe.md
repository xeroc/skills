# web3-icp-recipe — Layrcake crypto/web3 lead search (session 2026-10-27)

Known-good parameters and raw session detail for reproducing the web3 ICP
lead search. Reproduce with modifications for other niches.

## The find_leads call that worked (crypto/web3 ICP)

```
industries: ["Blockchain Services"]
titles: [Founder, Co-Founder, Chief Executive Officer, Content Creator,
  Head of Community, Head of Growth, Developer Relations Engineer,
  Head of Developer Relations, Developer Evangelist, Community Manager,
  Podcast Host, Crypto Researcher, Research Analyst, Investor,
  Head of Marketing, Chief Marketing Officer, Blockchain Developer,
  Web3 Content Creator]
company_headcount: {min: 1, max: 20000}
route: broadest, limit: 25, budget_credits: 7
audience: <one paragraph describing the ICP and the product>
```

Cost: 6.00 cr per 24-lead pool. total_found ≈ 7.6k for this filter combo.

## Industry-name corrections (error → exact LinkedIn taxonomy)

| Sent | Result |
| --- | --- |
| "Venture Capital & Private Equity" | invalid, no candidates |
| "Venture Capital and Private Equity" | → "Venture Capital and Private Equity Principals" |
| "Media Production" | → "Media Production and Publishing" |
| "Online Audio and Video Media" | invalid, no candidates |

Failed `invalid_request` calls charged 0 credits.

## What poisons a pool

Broad industries + the title "Partner" produced SAP, Amazon, Workday, Pan
Macmillan, HR "People Partner"/"Partner Alliance Manager"/"Partner Autonomy
Lead" matches — a fully discarded 6-cr pool. Keep industries niche; never use
"Partner" as a title filter.

## Enrich request pattern

```
person: {full_name, company_name, company_domain, linkedin_url}
  (linkedin_url is the strongest identifier)
want: ["work_email", "profile"]
budget_credits: 5, idempotency_key: "<run>-enrich-<n>"
```

Hit (5 cr) returns: work_email, work_email_status, email_verdict,
mobile_phone, title, company_name/domain, linkedin_url, location,
fingerprint. Miss → 0 cr. Session rate: 7 hits / 13 calls.

**Enrichment is fresher than search data** — same fingerprint, different
current role:
- Pires: search "Angel Investor @ Peanut (Porto)" → enrich "Head of Growth @
  Secure Coin Broker (Toronto)"
- Clusa: search "CEO BeyondW3b" → enrich "CEO NEURONIX (web3 executive search)"
- Bassler: search "Plooshies advisor" → enrich "Founding Partner Boring
  Ventures (crypto VC)"

## verify_email

Enrich verdict `unknown` on brian@hevea.capital → `verify_email` returned
`valid` (1.25 cr). Always resolve unknowns before listing an email as usable.

## X verification query table (twitterapi search_users)

| Person | Failed query (empty) | Worked |
| --- | --- | --- |
| Owen Simonin | "Owen Simonin hasheur" | "hasheur" → @PowerHasheur (456k, blue, DMs open) |
| John Patrick Mullin | "John Patrick Mullin MANTRA" | "jpmullin" → @jp_mullin888 (144k, blue, DMs open) |
| Michael Bassler | "Michael Bassler crypto" | "Michael Bassler" → @michaelbslr (Cologne bio match, 131) |
| Julian Ullrich | "Julian Ullrich stabble" | "stabble" → @stabbleorg (company, 155k, DMs open) |
| Ryan McNutt | "Ryan McNutt crypto" | — no matching account |
| Frederico Pires | "Frederico Pires web3" | — common name, no match |
| Srikumar Misra | — | "Srikumar Misra" → only wrong people; "aarna" → @aarnasays (company, 10k) |
| Cory Warfield | — | "Cory Warfield" → @Cory_Warfield (bio claims "LinkedIn 540K+") |
| Mark Fidelman | — | "Mark Fidelman" → @markfidelman (75k, blue, can_dm false) |
| Marc Clusa | — | "Marc Clusa" → @marcclusa (bio: NEURONIX & BeyondW3b) |

Pattern: 3+ word queries return empty; 1–2 words or a single brand term work.
Impersonator clusters: Hasheur (10+ clones copying his bio), JP Mullin
(@jp_mullin88Us, @mullin28950, plus a "MantraScam" troll account). Always
confirm `isBlueVerified` + bio cross-check before recording a handle.

## Cost transcript (2026-10-27)

| Step | Credits |
| --- | --- |
| find_leads pool 1 (broad industries — discarded) | 6.00 |
| find_leads pool 2 ("Blockchain Services") | 6.00 |
| enrich ×13 (7 hits) | 35.00 |
| verify_email ×1 | 1.25 |
| **Total** | **48.25** (balance 300 → 251.75) |

## Storage & protocol notes

- Lead file landed in the repo at `meta/go-to-market/LEADS.md` — directory
  confirmed gitignored via `git check-ignore`, so contact PII stays local.
- When working inside `meta/go-to-market/`, its AGENTS.md session protocol
  applies: read `state/STATE.md` first, reconcile STATE.md + append to
  `state/log.md` after ad-hoc requests, record Layrcake spend in the cost
  ledger.
- Leads with verified X handles are candidates for `state/inveigo/targets.json`
  upsert (buckets mostly kol/degen) — operator's call, per that playbook.
