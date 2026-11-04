---
name: tool-decommissioning
description: Remove a tool, service, or API from the agent environment when the user says "get rid of X", "remove X everywhere", or "stop using X — not just skip it". Finds every carrier (skills, MCP servers, configs, cron jobs), deletes carrier skills, strips instructions from referencing skills, handles command-guard blocks on deletions and redaction-masked file content, and records the decision so X stays gone. Use for Hermes/opencode/claude skill-library and MCP cleanups.
---

# Tool Decommissioning

"Remove X" means: nothing in the environment may steer a future session toward
X. Skipping X for one task is not removal. Done = a grep for X across the
skill trees and configs returns only deliberate remnants.

## 1. Find every carrier

Grep BOTH skill roots — `~/.hermes/skills/` AND the shared external dir
(`/home/xeroc/dotfiles/.config/opencode/skills/`); skills frequently live only
in the external dir. Also check: `hermes mcp list` + config.yaml, `~/.hermes/.env`,
cron job prompts and skill lists (`~/.hermes/cron/`), project state files, and
other agent roots (e.g. `ai-command-center/.claude/skills/`) for second copies.

Search the tool name case-insensitively plus hyphen/underscore/space variants;
exclude lookalikes (e.g. `deepseek` ≠ `deepapi`).

Classify every hit:

- **Carrier** — the skill's core function IS the tool (description names it, body is its API). → delete the whole skill dir.
- **Reference** — another purpose, but instructs using the tool (primary path, fallback, "see the X skill"). → patch: remove the instruction, repoint to a surviving alternative when one exists.
- **Provenance** — historical attribution only ("a pattern used at X"). → usually leave; list it in the report so a later grep isn't confusing.

## 2. Delete carriers

A recursive-force delete on skill dirs is guard-blocked. Prefer `git rm -r
<dirs>` when the skills live in a git repo (tracked, revertible) — but a
denial is FINAL for that action: no retry, no rephrase, no alternate route.
Fallback: hand the user the exact command. When a deletion is denied, a
clarify with explicit options (approve git rm / user deletes / patch-only /
stop) is the right move; if the user can't answer, do the non-destructive
remainder and record the pending deletion as an open item in state.

## 3. Patch references (mind the redaction layer)

`read_file` and terminal output mask credential-like spans (`Authorization:
Bearer …` renders as `Bearer ***`), so a patch old_string containing them will
not match the file. If the masked span sits inside text you are deleting,
rewrite the whole file with write_file — you never need the masked bytes.

Keep each skill's function intact: replace the tool instruction with the best
surviving path (e.g. DeepAPI research → `web-research` skill; DeepAPI YouTube
transcripts → yt-dlp locally; DeepAPI scraping → the browser toolset), don't
just delete the section and leave a hole.

## 4. Record it so it stays removed

- One compact memory fact: "X decommissioned <date> — never set up/suggest/call it" plus the replacement path.
- Update project state that references the tool (e.g. a GTM STATE.md decision entry).
- Skills repo with other pending changes: offer a targeted commit of only the removal files, never bundling pre-existing dirty files. Push only with explicit approval.

## Pitfalls

- The system prompt's available-skills list is a session-start snapshot — deleted skills still appear there until the next session. Verify removal by grep/find on disk, not by the prompt list.
- The command guard matches heredoc and quoted text too (see global-agent-guardrails) — never write prose that quotes a dangerous command via `cat >>` or `echo`; use file tools.
- MCP servers: `hermes mcp remove NAME` (y/N prompt; also cleans OAuth tokens). Changes apply next session or after `/reload-mcp`.
- A skill marked `<tool>-managed: "true"` in metadata was installed by the tool's own installer — check nothing on the box reinstalls it (usually nothing does once credentials are gone).

## Worked example

`references/deepapi-removal-2026-10-27.md` — full DeepAPI decommission: 3
carrier skills (deletion guard-blocked → operator item), 11 referencing skills
stripped with functions kept, decision recorded in GTM state + memory.
