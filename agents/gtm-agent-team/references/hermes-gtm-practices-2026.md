# Hermes-as-GTM-platform — distilled practices from three 2026 practitioner sources

Condensed knowledge bank from the 2026-10-27 session (user asked: "setting up Hermes for GTM — best practice"). This is the PLATFORM layer (running Hermes itself as the GTM agent: scheduling, skills, memory, approval gates) — a complement to this skill's architecture layer (Python agent teams). Use when designing or reviewing Hermes-based GTM automation.

## Sources

1. Jay Mount Consulting — "Hermes Agent for GTM Teams: What It Does and How to Use It" (2026-09-29). Consultant intro: capabilities, cost, security, team rollout.
2. The Boring Marketer (Vibe Marketer newsletter) — "You don't need a 24/7 agent. Here's how I use Hermes for marketing" (2026-06-16). Practitioner system, three worked workflows.
3. VibeMarketer_ X long-form article (2026-08-13). Body not fetchable (x.com wall) — metadata + reply-thread themes only. Same author as source 2; the newsletter is the fetchable companion.

## The eight practices

1. Match run type to the job — don't default to always-on. Types: always-on / scheduled / on-demand / event-triggered. Cost logic: an hourly job = 168 model calls/week; a weekly digest = 1. Hermes mapping: scheduled → cronjob tool / `hermes cron`; on-demand → chat via the gateway; event-triggered → `hermes webhook subscribe`.
2. First job: one read-only, scheduled digest to a private channel. Competitor watch is the canonical starter — read-only means nothing breaks and quality is easy to judge. Hermes ships a bundled competitor news monitor skill.
3. Human approval gate on everything outbound. "Keep a person between its drafts and anything a prospect sees."
4. Context is the foundation, loaded by the human: ICP + offer + voice + sales process as skills/memory BEFORE automating. Memory stays small (facts/preferences); procedures live as skills; snapshots (competitor states, post history) accumulate over time.
5. Skills are the compounding asset: after a multi-step job works, or after a correction, the method is written as a SKILL.md and reused. Review what the agent writes — they're plain files; fix wrong steps.
6. Stepwise autonomy — validate each layer before adding depth: read-only → scheduled drafts + approval → event-triggered + approval → autonomy inside guardrails only once a layer has proven itself. Checkpointed state (sessions, /goal, cron context chaining) makes long workflows resumable instead of restart-from-zero.
7. Sandbox everything that reads the outside world. Nous security policy: "the only security boundary against an adversarial LLM is the operating system." Jobs reading open web / inbound email / multi-user channels → `terminal.backend: docker` + own accounts for the agent. Hermes is single-tenant: separate profiles per team/brand.
8. Ops discipline: server not laptop (a $5 VPS suffices; the model bill is the variable), model pin per job (cheap model for scan/draft, strong model for final synthesis), add jobs one at a time. Do not run Hermes 4 models inside the agent (chat-tuned, not tool-calling).

## The Boring Marketer's three worked workflows

| Workflow | Type | Pipeline | Approval |
|---|---|---|---|
| X content agent | scheduled (daily) | cron → X API trends → pattern extraction (hooks/formats/voice) → draft using brand voice + post history in memory → 1 review → publish via API | one review before post |
| Competitor research | on-demand | trigger with name/URL → headless browser nav (JS-heavy pages) → markdown extraction → social/mention pull → diff vs saved snapshots → structured digest | n/a (read-only) |
| Outreach sequences | event + scheduled | ICP/offer/process as skill → daily Apollo prospect query → sequence drafts in approved voice → daily digest → human approves → Smartlead sends | daily digest approval |

His stated ROI: 4-5x on replaced tasks. Foundation quote: "ICP, offer, and sales process loaded into memory as a skill — the foundation everything runs on."

## X article signals (body was unfetchable)

306k views / 490 likes / 1,811 bookmarks — a 3.7x bookmark:like ratio (reference material). Reply-thread themes: stepwise autonomy ("each layer validated before adding depth", GTO-tree analogy), checkpointed state keeping outbound workflows resumable, "the agent OS that keeps learning after the chat ends".

## Mapping to this user's setup (as of 2026-10)

Already implemented by the existing X pipelines + reply scout: practices 1, 3, 4, and steps 1-2 of 6 (scheduled cron, TG approval gate, voice/post-history context, API publishing). Gaps identified at the time: working fetch layer for scraping jobs, weekly per-project competitor digest, per-project GTM context skills (ICP/offer/voice per project), per-job model pinning.
