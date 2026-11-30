# x-pipeline-addenda-38 (2026-11-19 pm, Tributary static-syscalls run)

Numbered successor to x-pipeline-addenda-37; highest number wins.
Full run record: cron-tweet-pipeline.md, "Static-syscalls murmur32
call-minus-one original + wrapper delivery (Tributary run,
2026-11-19T14:12)".
This file carries the reusable laws and standing notes only.

## 1. Heredoc-into-python3 joins the inline -c quoting-death class — every throwaway script goes to a timestamped /tmp file via write_file

`python3 - <<'EOF'` died with SyntaxError: the list opener (`NAME = [`)
arrived mangled at the interpreter while the same content shape sent
through write_file + `python3 /tmp/<ts>_script.py` ran clean in the same
run. Extends the two known shell-script classes (inline `python3 -c`
quoting death on real line breaks; the pipe-to-interpreter approval
gate): in cron sessions, write grep/slice/render scripts to timestamped
/tmp files first — never heredoc, never inline -c. Also note a rejected
patch on a hard-wrapped file can garble the LIST-opener line the same
way; on any syntax complaint, rewrite the whole file instead of patching
the fragment. Observed 2026-11-19T14:10, trib pm run.

## 2. Source-verbatim symbol dodge: print the source's own symbol form when the spelled-out word collides

The ADR's literal payload is `call -1`. Spelling it "minus one" collided
twice (acc 11-14 draft-text definition-minus at 5d + acc am 0d rationale
prose "minus"). The source's verbatim symbol form is echo-clean under
the technical-value digit exemption (the sha256 precedent: digits inside
a mechanism's own name/value pass), and it does NOT trip figure-register
rotation — that law blocks figure-LED drafts, and a receipt detail
inside a mechanism-led draft is not figure-led (murmur32 rode along the
same day after a 1200/100 figure draft, adjudicated clean). Reach for
the verbatim symbol before inventing a spelled or glossed variant.
Observed 2026-11-19T14:12, trib pm run.

## 3. An interleave pull completes OTHER families' intervenor bars — log which bar your draft closes

The composable siblings' bank was gated on "6+ other-family intervenors
since the 11-18 dual-role member"; this run's build-guard draft was
itself the 6th. When your pick's run crosses another family's intervenor
bar, record it in the fresh-left ("window opened BY this run") so the
next run re-derives at pick time instead of re-counting. The drafting
run owns the count, the same law as inherited counts. Observed
2026-11-19T14:12, trib pm run.

## Standing notes updated (2026-11-19T14:13)

- Wrapper delivery mode counts RUNS: 11-19 trib pm = THIRTY-FIRST
  consecutive wrapper run; the run after it counts thirty-second. Zero
  send attempts throughout.
- Reply-target streaks: rip 73; trib 73; acc 2.
- Negation budget Nov 19: "never" x1 taken by acc am (source-verbatim);
  trib pm shipped negation-free; rip pm / acc pm pending at write time.
- @tributaryso banks after 14:12: static-syscalls CallDepthExceeded
  canary CONSUMED (unposted-proposal class; carriers: the loader
  resolves / the compiler / murmur32 hashes / the old kind / the new
  target / call sites / land on -1 / the vm throws calldepthexceeded;
  closer family error-name-flat minted). Build-guard family FOUR
  members run, no banked members remain. NEW undated ADR-0035
  remainders: Mollusk canary-test half / murmur32 name-hashing half /
  -z-defs + platform-tools halves (constructions owed, vocabulary
  shared with the spent 11-13 member). Composable siblings' intervenor
  bar MET as of this run (~Nov 20-21+ windows live).
- GIT MINE unchanged (Accord, HEAD 6677c114 Nov 15) — re-log on new
  commits.
