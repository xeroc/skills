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

- Observed 2026-11-02T14:11: a `echo ===FRESHLEFT=*** grep -n "Fresh left"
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
  Compose the draft with write_file (or a fully quoted heredoc) and run
  the checker on that file — never on a shell re-assembly with
  %-substitution for apostrophes.

NOTE for the curator: SKILL.md cannot gain a pointer line to this file until
the size limit is resolved — when splitting SKILL.md, link
references/cron-shell-pitfalls.md from the cron-mechanics section.
