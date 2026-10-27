# Git Reference

Plain git repository (no `.jj/`). Stage-and-commit flow.

## Gather Context

```bash
# What's staged?
git diff --cached --stat
git diff --cached --name-only

# What branch are we on?
git branch --show-current

# Recent commits for style reference
git log --oneline -5
```

## Analyze

```bash
git diff --cached
```

## Execute (on confirmation)

```bash
# multi-line message (quoted delimiter keeps $, backticks, ! verbatim):
git commit -F - <<'EOF'
<type>(<scope>): <subject>

<body>

[Refs: <bean-id>]
EOF

# one-liner:
git commit -m "<message>"
```

If user says "1" or "option 1", use that option directly.

## Locked GPG — commit unsigned, never block

If the commit fails with `gpg failed to sign the data`, retry immediately
without signing and keep going:

```bash
git -c commit.gpgsign=false commit -F - <<'EOF'
<message>
EOF
```

Then TELL the user: commit landed unsigned, unlock the GPG agent, and offer
to sign afterwards:

```bash
# newest commit only:
git commit --amend -S --no-edit

# a range (never rewrite commits already pushed to shared branches):
git rebase --exec 'git commit --amend --no-edit -S' <base-before-the-range>
```

## Notes

- `pre-commit` hooks run automatically on `git commit` and take care of
  consistency (e.g. emoji prefixes) — never add emoji yourself.
