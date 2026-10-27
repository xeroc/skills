# Jujutsu (jj) Reference

`.jj/` present. The working copy IS the current change `@` — there is no
staging area; every pending change is already part of `@` and is snapshotted
on the next jj command.

## Agent safety (non-negotiable)

- Always `--no-pager`
- Always `-m` or `--stdin` for the message. NEVER run bare `jj describe` /
  `jj new` / `jj commit` — they open an editor and hang the session

## Gather Context

```bash
# What's in the working-copy change?
jj --no-pager status
jj --no-pager diff --stat

# Does @ already have a description? (empty output = undescribed)
jj --no-pager log -r @ --no-graph -T 'description'

# Recent commits for style reference
jj --no-pager log --limit 5
```

## Analyze

```bash
jj --no-pager diff
```

The diff covers the ENTIRE change `@` (not just this session's edits) — the
message must match all of it.

## Describe vs New

| State of `@`       | Action                                                 |
| ------------------ | ------------------------------------------------------ |
| empty (no changes) | nothing to commit — tell the user, stop                |
| no description     | `jj describe -m "<message>"` then `jj new`             |
| already described  | `jj describe -m "<message>"` (overwrite) then `jj new` |

`jj describe` REPLACES the description. New working-copy changes amend into
`@` automatically, so when `@` was already described the old message no
longer covers the diff — always regenerate the message from the full
`jj diff`, never append.

## Execute (on confirmation)

```bash
# multi-line message (quoted delimiter keeps $, backticks, ! verbatim):
jj --no-pager describe --stdin <<'EOF'
<type>(<scope>): <subject>

<body>

[Refs: <bean-id>]
EOF

# one-liner:
jj --no-pager describe -m "<message>"

jj --no-pager new   # seal the change, fresh working copy
```

If user says "1" or "option 1", use that option directly.

Skip the `jj new` when the user wants to keep amending the same change.

## Locked GPG — commit unsigned, never block

Signing behavior is `own` (gpg backend). If the key is locked — gpg agent
cannot prompt, sign timeout, `failed to sign` — retry immediately with
signing dropped and keep going:

```bash
jj --config signing.behavior=drop describe --stdin <<'EOF'
<message>
EOF
jj --no-pager new
```

Then TELL the user: the change landed unsigned, unlock the GPG key
(e.g. `gpg --clearsign </dev/null`), and offer to re-sign before pushing —
jj signs when it creates/rewrites the commit, so recreate the change once
signing works again:

```bash
jj new <parent-of-unsigned>
jj squash --from <unsigned-change> --into @   # emptied source auto-abandons
jj describe -m "<original message>"
```

## Colocated repos (`.jj/` + `.git/`) — raw `git commit` is FORBIDDEN

Why: jj snapshots the dirty working copy into an anonymous change on every
jj command. If the same edits are then committed via `git commit`, the real
(described) commit lands as a SIBLING and the earlier snapshot survives as
an undescribed, non-empty head, pinned by `refs/jj/keep/*`. That is one
orphan `(no description set)` side head per git commit, piling up in
`jj log`. Symptom on the next jj run: "Reset the working copy parent to the
new Git HEAD."

GPG: never drop to git for signing. jj signs through its own `signing.*`
config (gpg backend, same key as git) — `jj describe`/`jj commit -m` plus
the colocated auto-export produce signed commits. Verify after export with
`git verify-commit <sha>`.

## Locked GPG — commit unsigned, never block

If signing fails (jj errors with `failed to sign` — the agent passphrase is
not cached), retry the SAME command with signing dropped and keep going:

```bash
jj --config 'signing.behavior="drop"' describe --stdin <<'EOF'
<message>
EOF
```

Then TELL the user: the change landed unsigned, unlock the GPG agent, and
offer to sign afterwards — re-describe with force and the SAME message
rewrites the commit with a signature (verified jj 0.46; change-id kept):

```bash
jj --config 'signing.behavior="force"' describe -r <rev> -m "<same message>"
```

In colocated repos NEVER re-sign via `git rebase --exec 'git commit
--amend -S'` — rewriting the git side desyncs jj and mints duplicate
imported heads. Re-signing goes through jj only.

Read-only git (`log`, `status`, `show`) is fine.

Cleanup if orphan snapshot heads already exist — audit
`jj --no-pager log -r 'heads(all())'` and abandon every head with no
description and no bookmark:

```bash
jj abandon <change-id>...
```

Abandoned changes stay recoverable via `jj op log` (undo) until GC; the
`refs/jj/keep/*` refs reap themselves at `jj util gc`. Never hand-delete
the keep refs — that breaks un-abandon.

## Notes

- Colocated repos: see §Colocated above — mutate only via jj.
- Git hooks (pre-commit) do NOT run under jj — the no-emoji rule from
  SKILL.md must be kept manually.
- Verify afterwards: `jj --no-pager log --limit 3`
