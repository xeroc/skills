---
name: laycrake
description: Use when the task involves the Layrcake growth MCP — find_leads, enrich, verify_email, find_companies, find_intent, find_posts, or campaign tools — for B2B lead search, contact enrichment, email verification, or "find me N leads / customers / beta users" requests. Covers the cost model, exact-filter quirks (LinkedIn industry taxonomy, title pollution), budget ceilings, idempotency keys, X-handle reach verification, and the user's GTM approval rules. For the ICP/scoring framework itself, also load marketing/prospecting.
---

# Layrcake — lead search, enrichment & outreach data (growth MCP)

Layrcake is the user's prospecting/outreach data source (growth MCP server,
`mcp_growth_laycrake__*` tools). This skill covers how to drive it correctly:
costs, filter quirks, the proven pipeline, and the non-negotiable GTM rules.
The ICP definition / qualification / scoring framework lives in
`marketing/prospecting` — load both for end-to-end lead-gen tasks.

## Non-negotiable rules (user GTM playbook)

1. **Budget every paid call** (`budget_credits`) and put **idempotency keys**
   (8–120 chars) on paid verbs. Ceilings are honored on the default key.
2. **Report the running total.** Every response carries
   `layrcake.credits_charged` — read it and tell the user. `get_usage` /
   `get_me` are free; check the balance before starting and confirm total
   spend at the end.
3. **Never create or launch a campaign without explicit user instruction.**
   Drafts never send; real sends need a human at the approval URL. Anything a
   prospect could see is human-gated (GTM rule R3).
4. **Empty results and misses are free** — probing calls are cheap; don't
   fear them.

## Cost model

| Verb | Cost |
| --- | --- |
| get_me / get_usage / get_replies | free |
| find_leads | 0.25 cr per returned lead (3 cr minimum when any lead returns) |
| enrich | 5 cr on hit, miss free (a separate mobile-phone search adds ~17 cr) |
| verify_email | 1.25 cr |
| find_companies / find_intent / find_posts / research | higher; prices drift between docs and reality — use `dry_run: true` (free, shows the plan) before committing |

Reference scale: a 10-lead verified list costs ≈50 cr (2 pools + ~10 enrich
hits + 1 verify). The free tier holds ~300 cr.

## find_leads — filter mechanics & gotchas

- **Industries must be exact LinkedIn taxonomy names.** Wrong names fail with
  a `details.candidates` suggestion list — e.g. "Venture Capital and Private
  Equity" → `Venture Capital and Private Equity Principals`, "Media
  Production" → `Media Production and Publishing`. Failed calls charge
  nothing: read the suggestion, retry with the exact string.
- **Never use the title "Partner"** (and beware other multi-context titles):
  it matches HR "People Partner", "Partner Alliance Manager", consulting
  "Partner" roles — pool poison.
- **Niche industry beats broad industry lists.** One niche industry
  ("Blockchain Services" for crypto) yields a clean pool; adding broad ones
  ("Software Development", "Technology, Information and Internet") floods the
  pool with generic corporate matches that ignore the audience text. Build
  pools per niche; run a second call with different filters rather than one
  broad call.
- **company_headcount**: omitting `min` silently excludes companies with <10
  employees — solo creators and indies. Set `min: 1` when individuals matter.
- **No follower-count field exists.** Reach is proxied by role/company, then
  confirmed via X verification (below). State this limitation honestly in
  deliverables.
- `route: "broadest"` costs the same and returns the most — use it for pool
  building. Pool at 2–2.5× the requested count; qualification culls hard.

## Working pipeline (proven 2026-10-27, web3 ICP)

1. `get_usage` — balance check.
2. `find_leads` — niche industry, precise titles, `company_headcount
   {min: 1}`, `route: broadest`, `budget_credits`, idempotency key.
   Expect ~0.25 cr/lead.
3. Qualify the pool against the ICP (role/company as the reach proxy); keep
   ~1.2× the target count.
4. `enrich` each keeper (`want: ["work_email", "profile"]`, budget 5) —
   hits 5 cr, misses free. **Enrichment is fresher than search results**:
   roles can differ (search showed old or angel roles; enrich showed current
   exec roles). Record both, trust enrichment for the current role.
5. `verify_email` (1.25 cr) any address whose verdict came back `unknown`;
   trust `valid` and `catch_all_valid` (catch-all = deliverable, but mark it
   in the lead sheet).
6. X-handle reach verification (below).
7. Deliver/store with lineage: source (Layrcake), observed date, email
   status. **Before writing contact PII into any repo, run
   `git check-ignore <path>`** — if the path is tracked, warn the user before
   committing personal data. For EU contacts, note the GDPR preference
   (LinkedIn DM or warm intro over cold email).

## X-handle reach verification (complement)

Layrcake can't see follower counts; the twitterapi MCP can.

- `search_users` works with **1–2 word queries**. 3+ word queries reliably
  return empty — shorten or split. Single brand terms ("hasheur", "stabble",
  "aarna") find public figures whose legal names don't.
- A name hit is not identity: **impersonator clones are rampant** around big
  crypto/KOL accounts. Confirm via `isBlueVerified: true` plus a bio
  cross-check against known facts (company, city, role) and follower scale.
- Record `followers_count` and `can_dm` per handle. DMs closed → plan a
  public reply/mention instead of a DM.
- No personal handle? The **company account** is a legitimate channel and
  often has the bigger following anyway.

## Pitfalls

- Enrichment `work_email_status: "unknown"` — don't trust it blind; 1.25 cr
  resolves it via `verify_email`.
- Verify verdicts are point-in-time — re-verify before any real send.
- Enrichment may show the same person under a different current employer
  than the search hit (fingerprints match) — that's the same lead, not a
  duplicate.
- Follow-up reads: a persona's LinkedIn URL survives an enrich miss — the
  lead stays usable via LinkedIn even without an email.

## References

- `references/web3-icp-recipe.md` — known-good web3/crypto ICP search params,
  industry-name corrections, X-verification query table, and the cost
  transcript from the 2026-10-27 session.
- The user's GTM operating playbook (repo `meta/go-to-market/AGENTS.md` in the
  Accord/Inveigo repos) is the authority on outreach rules, targets.json, and
  approval gates — read it when working there.
- `marketing/prospecting` — ICP framework, qualification scoring, lead-sheet
  output formats. Deliberate split (curator, 2026-10-30): prospecting owns
  the *methodology*, this skill owns *Layrcake MCP mechanics*. If the two
  drift (prospecting's `references/laycrake.md` is a condensed earlier copy
  from the same 2026-10-27 session), THIS skill is authoritative.
