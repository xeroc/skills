# Cron shell-chain pitfalls (from the 2026-11-02T14:11 Tributary run)

Recorded as a support file because SKILL.md (100,758 chars) and
references/cron-tweet-pipeline.md (521,387 chars) both exceed skill_manage's
100,000-char patch limit — inline curation is blocked until the curator splits
them. Fold both into SKILL.md's cron-mechanics pitfall family when that split
lands, then delete this file.

## (a) Separator-less marker echo kills the grep — false-clean class

A section-marker chain written `echo ===MARKER=== grep ...` WITHOUT the `;`
between echo and grep swallows the grep as literal echo arguments and prints
the pattern as text. The empty-looking output reads exactly like a zero-hit
grep result. On an ever-run freshness grep this is a false-clean that can spend
a live carrier.

- Observed 2026-11-02T14:11: a `echo ===FRESHLEFT=== grep -n "Fresh left"
  "$L" | head -8` chain "returned" nothing while line 59 of the ledger
  verifiably reads "Fresh left:" — the grep had not run.
- Tell: the grep's own pattern words appear verbatim in the output line.
- Rule: always `;` between a marker echo and the command; whenever a pattern
  prints as text, re-run separated and quoted before trusting the result.

## (b) Glob-captured checker path breaks python3

A checker path captured as `CK=$(ls ~/.hermes/skills/*/NAME/scripts/x.py)` can
come back unusable — empty (no match) or multi-line (several category copies of
the same skill) — and the quoted `"$CK"` then dies at python3 with a
directory-style `can't find '__main__' module` error.

- Observed 2026-11-02T14:10. Fix applied in-run: invoke the just-discovered
  full path directly
  (/home/xeroc/.hermes/skills/writing/simplified-technical-english/scripts/ste_check.py
  — ran 0 errors 0 warnings).
- Rule: echo the captured value before using it, or hardcode the discovered
  full path in the same command.

## (c) printf %-substitution corrupts apostrophes — checker runs on wrong bytes

Building the draft text in shell with `printf '...%s...' "'"` to smuggle
apostrophes corrupted the text: "operator's own" came out "operator'
own" (the substitution replaced the "'s" instead of supplying the
apostrophe). The STE checker and the char count then ran on bytes that
differ from the actual draft — a false result class adjacent to the
"never report checker numbers that were not produced" law.

- Observed 2026-11-03T14:45 (riprap run): 0 errors / 0 warnings and a
  175-char count were computed on corrupted text; caught on read-back.
- Rule: a checker result is valid only for the EXACT draft bytes.
  Compose the draft with write_file (or a fully quoted heredoc) and run the
  checker on that file — never on a shell re-assembly with
  %-substitution for apostrophes.

## (d) Generated list literals corrupt around write_file content — two sub-classes, opposite disk states

Check which sub-class you are in BEFORE acting; the right move differs.

**Sub-class 1: the corruption reaches the disk.** write_file renders a
token-list assignment — `TOKENS = [` and a `list(...)` constructor alike — as
`TOKENS=***` or a truncated `list(S...s()`: the file dies on SyntaxError at
that line. The write_file lint pass reports "ok" on at least two of the broken
files, so only EXECUTION catches this class.

- Observed 2026-11-08T07:03 (Tributary run), 4 hits in a row.
- Reliable construction: build token lists from a string —
  `TOKENS = _raw.split()` then `TOKENS.append("...")`; the split + append
  form never corrupted in the same run.
- Do NOT patch the corrupted line: read_file's display truncates
  long lines with "..." so the anchor you eyeball is not the bytes
  on disk (a patch against the displayed text failed to match).
  Rewrite the whole script with write_file instead.

**Sub-class 2: display-only artifact, disk is CORRECT.** The conversation
transcript renders `["` as `***`, but the file on disk is valid and the script
RUNS. Observed 2026-11-12T14:20 (Tributary run): transcript displayed
`TOKENS=*** "layout"...` while disk held `TOKENS = ["header", "layout", ...`
and python3 executed it clean. The danger inverts here: patching to "fix" the
phantom corruption fuzzy-matches the REAL bytes and silently edits valid
content — the 11-12 patch dropped the leading "header" token from the list,
caught only because the patch tool's returned diff context printed the true
before/after lines, then restored with a second patch.

- Rule: if the script executed, the disk is fine — do nothing to the
  rendered `***`. After any patch near a `***`-rendered line, read the
  patch's returned diff (it shows the real on-disk bytes, unlike the call
  display) and verify the intended content survived; compose old_string only
  from a verified read-back, never from the corrupted display.

## (e) pending_rewrite.py takes PENDING first, FRAGMENT second — opposite of ledger_append.py

The two sibling scripts have OPPOSITE positional orders: ledger_append.py
is `ENTRY_FILE [LEDGER_PATH]` (entry first, documented in SKILL.md);
pending_rewrite.py is `PENDING FRAGMENT` (argv[1]=pending, argv[2]=fragment).
Swapping them does not print a usage message — the script parses the
PENDING FILE as the fragment and exits
`fragment missing sections: ['POST', 'RATIONALE', 'STATE', 'TWEET']`
even though the real fragment is well-formed on disk.

- Observed 2026-11-17T07:46 (riprap run): first invocation with the
  fragment first failed listing all four sections; parse_fragment run
  directly on the actual fragment parsed clean (all five sections) — the
  error was the argument order, not the file.
- Tell: ALL sections reported missing at once, including ones verifiably
  present in the fragment file.
- Rule: invoke as `pending_rewrite.py <pending> <fragment>`; on the
  all-sections-missing exit, check argument order before touching the
  fragment.

NOTE for the curator: SKILL.md cannot gain a pointer line to this file until
the size limit is resolved — when splitting SKILL.md, link
references/cron-shell-pitfalls.md from the cron-mechanics section.
