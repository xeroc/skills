# DeepAPI decommission — 2026-10-27 (worked example)

Operator instruction: "get rid of whatever asks you to use DeepAPI, I am not
going to use it. Not just skip — remove whatever makes you want to use it."

## Carriers (delete; recursive-force delete was guard-blocked → handed to operator)

- `research/deepapi` — router skill: "use DeepAPI for all web searches and
  scraping instead of built-in tools" (metadata `deepapi-managed: "true"`;
  nothing reinstalls it — no `~/.deepapi/`, no key in env)
- `research/deep-research` — deep research via `POST /v1/research/deep`
- `personal/online-shopping` — shopping research built entirely on DeepAPI
  endpoints (no local mechanism without it)

## References (patched, function kept)

- `research/web-research` references/fetch-fallbacks.md — DeepAPI dropped from
  the sanctioned-fetch options, list renumbered
- `agents/launch-subagent` — web-data guidance → `web-research` skill
- `dev/browser-harness` — routing check → built-in browser toolset
- `dev/risky-changes` — research step → `web-research` skill (full rewrite)
- `agents/pi-web-search` — DeepAPI ranked-results section deleted
- `marketing/marketing-council` (2 spots) + `marketing/prospecting`
  references/demand-signals.md — deep-research → web-research
- `agents/agent-self-scheduling` — health-check example URL → api.github.com/zen
- `agents/global-agent-guardrails` — DeepAPI repo provenance pointer dropped
- `tools/youtube-transcript` — rewritten as yt-dlp-only (captions only)
- `research/research-prompt` — "run via DeepAPI" line → `web-research`

## Left intentionally

- `dev/create-readonly-db-role` — "A pattern used at DeepAPI." (pure
  provenance, no usage instruction)

## Records

- GTM STATE.md decision D2 + AGENTS.md step 0.2 struck REMOVED (inveigo repo
  meta/go-to-market/)
- Memory: "DeepAPI decommissioned 2026-10-27 — never set up/suggest/call it;
  browser toolset is the canonical fetch path"

## Verification

`grep -rni deepapi` across the skills tree returns only the 3 carrier dirs
(pending operator deletion) + the one provenance line. Also confirmed: no
`~/.deepapi/`, no key in env, no cron references, no MCP server entry, no
references in other agent roots (ai-command-center checked).

## Technique notes

- Redaction masking (`Bearer ***` in read output) made three of the files
  un-patchable across their curl blocks → full-file rewrites via write_file
  instead; masked bytes were all inside deleted sections.
- The session-log append via `cat >>` heredoc was denied because the entry
  prose quoted the denied delete command — see
  global-agent-guardrails `references/denial-false-positives.md`.
