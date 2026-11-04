# Laycrake — B2B lead search, enrichment, email verification (MCP)

Credit-metered B2B contact database over the LinkedIn graph, exposed as MCP tools
(`growth` server, `mcp_growth_laycrake__*`). Use it for prospect lists, verified
work emails, and buying-signal scans when Layrcake is wired up. Everything below
is from a verified working session (2026-10-27, web3/crypto beta-user search).

## Cost model
| Call | Cost |
|------|------|
| `get_usage`, `get_me` | free — call `get_usage` before and after; report exact spend |
| `find_leads` | 0.25 cr per returned lead, 3 cr minimum (25-lead pool = 6 cr); zero results free |
| `enrich` | 5 cr per hit (work_email + profile); **misses are free** — enrich generously |
| `verify_email` | 1.25 cr — resolves `unknown`/`catch_all` verdicts |
| `find_companies`, `find_intent`, `find_posts` | 11–33 cr — skip for plain lead lists |

- `budget_credits` ceilings are enforced per call — set one on every paid call.
- `want: ["mobile_phone"]` triggers a separate 17-cr mobile search — leave it out
  unless the user explicitly wants phone numbers.
- Send an `idempotency_key` on every paid call so a retry returns the original
  result instead of charging twice.

## Workflow (pool → qualify → enrich → verify)
1. `get_usage` — know the balance before spending.
2. `find_leads` — pull a pool of 2–2.5× the target count: plain-language
   `audience`, exact-taxonomy `industries`, tight `titles`, explicit
   `company_headcount` bounds, `limit` 25, `route: "broadest"` (same price).
3. Qualify and rank against the ICP from title/company/domain BEFORE enriching —
   misses are free, but don't enrich the whole pool before ranking.
4. `enrich` the shortlist — `linkedin_url` is the strongest identifier; enriched
   records are fresher than find_leads rows (people move companies — trust enrich).
5. `verify_email` any hit whose verdict is `unknown` when deliverability matters.
6. `get_usage` again — report exact credits spent to the user.

## Pitfalls
- **`industries` must be exact LinkedIn taxonomy strings.** "Venture Capital &
  Private Equity", "Online Audio and Video Media", "Media Production" are all
  rejected; the error's `details.candidates` names the right strings ("Venture
  Capital and Private Equity Principals", "Media Production and Publishing").
  Read the error, take the suggestion, retry — failed calls are not charged.
- **The title "Partner" poisons results** — it matches "People Partner", "HR
  Partner", "Partner Alliance Manager" (HR/consulting roles). Use "Investor",
  "Principal", "Managing Director" instead.
- **`find_leads` returns `work_email: null`** — contact info only comes from
  `enrich`; don't call find_leads expecting emails.
- **`company_headcount` defaults to excluding <10-employee companies** — set
  `{min: 1}` when solo creators and small startups are in scope.
- Email verdicts: `valid` (send), `catch_all_valid` (deliverable, catch-all
  domain — send with care), `unknown` (run `verify_email`).

## Web3/crypto vertical (recurring need: beta users for Solana products)
- `"Blockchain Services"` is the crypto-native industry filter. Broad industries
  ("Software Development", "Technology, Information and Internet") dilute the
  pool with generic corporate people — run crypto searches on Blockchain
  Services alone.
- **No follower-count field exists.** For "people with a lot of followers",
  proxy by role (Founder, Content Creator, Head of Community/Growth, DevRel,
  Podcast Host) + company + public reputation, and say so in the output.
- **Pseudonymous crypto-X KOLs are structurally invisible** to this
  LinkedIn-graph DB — that lane needs an X-side search, not Layrcake. Say so
  when the user asks for "crypto influencers".

## Compliance
- Licensed provider — a legitimate source under prospecting guardrail 7.
- For EU contacts prefer LinkedIn DM or warm intro over cold email; capture
  source lineage (provider + observed date) for every contact on the sheet.

## Worked example (2026-10-27, Inveigo beta users)
Pool: `industries: ["Blockchain Services"]`, titles [Founder, Co-Founder, CEO,
Content Creator, Head of Community, Head of Growth, Developer Relations
Engineer, Developer Evangelist, Community Manager, Podcast Host, Crypto
Researcher, Investor, Head of Marketing, CMO, Blockchain Developer, Web3 Content
Creator], `company_headcount {min:1, max:20000}`, `limit 25`, `route broadest`
→ 24 crypto-native leads for 6 cr. 13 enrich calls → 7 hits (35 cr), 1 verify
(1.25 cr). 48.25 cr total for 10 qualified leads, 7 with verified/catch-all
emails.
