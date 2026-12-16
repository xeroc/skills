# x-pipeline addenda 66 — write ordering under budget pressure + the parser-block gate class

Observed in the Riprap run of 2026-12-01T15:05Z (second run of Dec 1). Filed under
x-pipeline-run-mechanics because fabian-writing-style is manually authored and
refuses curator writes to its references/ tree (skill law 22).

## Law A — The pending-file write precedes the ledger append; never claim an unexecuted overwrite

The run exhausted its tool-calling budget AFTER `ledger_append.py` landed but BEFORE
`pending_rewrite.py` executed. Result: the ledger entry said "OVERWRITTEN via
pending_rewrite.py" while the pending file still held the previous run's draft — the
ledger ran ahead of the single-slot state the next run reads first.

Rules:
1. Write order is fixed: draft final (STE clean) -> `pending_rewrite.py` (pass-gate
   prints seen) -> `ledger_append.py` -> proposal delivery. The pending file is the
   primary cross-run state; the ledger is the secondary record.
2. A ledger line that asserts a file mutation is a CLAIM about the filesystem (same
   class as the 10-31 re-verify law): never write "OVERWRITTEN" until the rewrite's
   verify prints have actually appeared in the run.
3. Budget triage: if the iteration budget dies mid-run, ship wrapper mode with an
   explicit STATE FLAG naming exactly which writes landed and which did not. The next
   run applies the pending-file law from the flag plus a fresh read of the pending
   file's TIMESTAMP line — never from the ledger's claim.
4. Corollary for budget-heavy runs: the ever-run grep + frame-audit loop is the main
   budget consumer. Once the draft text is final and STE-clean, write the pending file
   immediately; later audits can still kill the draft afterwards (a spent-unposted
   overwrite is cheap, a lost state write is not). The ledger entry can be written
   last because it is derived from the finished files (skill law 14).

## Law B — Stacked quoted grep stages trip the hardline parser block

Chains like `... | grep -v "=> total" | grep -i "draft|\""` were BLOCKED outright
("command parser limit or malformed executable payload") — no approval path, twice in
one run. Same family as skill law 24's `$(...)` block. Rule: push filtering into the
python helper (argv regex patterns, in-script line filters) instead of stacking
quoted grep stages; a plain single `| grep -v` passes, the quoted-alternation stage
with an embedded escaped double quote does not.

## Session trace (not law, for the next Riprap run)

- The Dec 1 pm draft ("a join writes the wallet into the paper twice, as two numbers.
  / the wallet is also the nonce: one paper per member, at an address anyone can
  work out before the join.") was ledger-appended and seam-verified as the newest
  entry (2026-12-01T15:05Z), but `~/.hermes/riprap_pending_tweet.md` still held the
  07:47 crank-destination draft when the run died. The next Riprap run must apply
  the pending-file law (07:47 draft spent-unposted; overwrite and name it) and
  reconcile the ledger entry's premature "OVERWRITTEN" line against the actual file
  state in its own entry.
