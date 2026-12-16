---
name: create-agentsmd
description: 'Prompt for generating an AGENTS.md file for a repository'
---

# Create a short AGENTS.md

Write an `AGENTS.md` at the repository root, following https://agents.md/.
It sits in every prompt, and agents run every test command it lists, so it stays short.

## Workflow

1. Read the README, package manifest, Makefile, CI config, lint and formatter configs.
2. Collect the commands an agent runs. Copy repo-specific ones verbatim; standard tool commands are fine.
3. Fill in the template. Keep its section order. Delete every line or section that stays empty.
4. Existing `AGENTS.md`: tighten it under the rules. Add only commands it lacks.
5. Run each command. Fix or drop a failing one; never document it.
6. Deploy and destructive commands: copy them from CI, do not run them.
7. Run the checks until they print nothing.

## Template

Bracketed text is a hint. Replace it or delete the line.

```markdown
# AGENTS.md

## Project Overview

- [What the project does.]
- [Main languages and frameworks.]
- [Only non-obvious layout: generated code, duplicate directories, stale files.]

## Setup Commands

- Install dependencies: `[command]`
- Set up environment: copy `[file]` to `[file]`, fill `[variables]`
- Set up the database: `[command]`

## Development Workflow

- Start the dev server: `[command]`
- Watch or hot reload: `[command]`

## Testing Instructions

- Run all tests: `[command]`
- Run one test: `[command]`
- Tests live in `[path]` and are named `[pattern]`.
- Coverage floor: `[number]`%, checked by `[command]`

## Code Style

- Format: `[command]`
- Lint: `[command]`
- [One rule per bullet that lint cannot catch.]

## Build and Deployment

- Build for production: `[command]`
- Build output lands in `[path]`.
- Deploy: `[command]`
- CI config: `[path]`

## Pull Request Guidelines

- Title format: `[format]`
- Before pushing: `[command]`, then `[command]`
```

Add these sections after the template's, only when they apply:

- `## Security`: where secrets live and what never gets committed.
- `## Monorepo`: commands that select one package. The closest `AGENTS.md` wins.
- `## Debugging`: one known error and its fix per bullet.

## Rules

The `AGENTS.md` you write follows these rules.

### Content

- Keep a line only if it changes what an agent does.
- Every command is exact: copied from the repo, or run once.
- Keep blocks a tool maintains between `<!-- -->` markers.
- Agents run every listed test command before finishing. List only checks every change needs.
- Every rule is checkable: a command, a path or a number.
- Name concrete files, tools and numbers. Never "clean", "robust" or "modern".

### Form

- 80 lines at most. Move package details into a nested `AGENTS.md`.
- Bullets, tables and code blocks only. No prose paragraphs.
- One idea per bullet, 15 words at most.
- Two bullet levels at most. No bold.
- Use a table only when a task differs by package or environment.
- Long or multi-step commands go in a code block.
- Lead each section with the command agents run most, package selection first in a monorepo.
- No bracketed hint, empty heading or "none" line in the final file.

## Checks

Run these on the finished file. Tool-managed blocks are exempt. Fix every miss, then rerun.

- `wc -l AGENTS.md` prints 80 or less.
- ``awk '/<!--.*start/{m=1;next} /<!--.*end/{m=0;next} /^```/{c=!c;next} !m && !c && !/^[[:space:]]*($|[-|#|])/' AGENTS.md`` prints nothing: no prose line.
- `awk '/<!--.*start/{m=1;next} /<!--.*end/{m=0;next} !m && /^ *- / && NF > 16' AGENTS.md` prints nothing: no bullet over 15 words.
- `grep -n '\*\*' AGENTS.md` prints nothing: no bold.
- A read against the rules finds nothing left to fix.
