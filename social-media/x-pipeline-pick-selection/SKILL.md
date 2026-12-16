---
name: x-pipeline-pick-selection
description: "Pick-selection doctrine for the scheduled X/Twitter draft pipelines (@tributaryso, @riprapxyz, Accord, @xer0c) when every fresh-left menu item looks blocked or collision-prone. Covers splitting a banked fact into mechanism vs receipt, deciding when an own old closer still blocks a construction, and screening figure stacks against sibling drafts. Use when a pipeline run's menu is all-blocked, when a candidate's natural payoff lands on a spent sibling draft, or when the figure/unit nouns in a draft are same-week carriers elsewhere. Complements fabian-writing-style (style + echo laws) and the per-account skills (bank state)."
version: 1.0.0
triggers:
  - x pipeline pick selection
  - menu all blocked
  - payoff collision
  - mechanism vs receipt
  - banked pick draftable
  - fresh-left menu
---

# X Pipeline Pick Selection

Doctrines for choosing WHICH fact to draft when the fresh-left menu is
date-blocked or every candidate collides with a spent sibling draft. This
skill does not carry style (that is `fabian-writing-style`) or per-account
bank state (that is `tributary` / `riprap` / `accord`). It carries the
selection moves that let a run draft something clean instead of parking.

## 1. Split a banked fact into MECHANISM and RECEIPT

A banked pick often fuses two separable claims: the generic mechanism
("a field fits because the account has room") and the specific receipt
("the empty value equals the bytes every live account already holds").
When the mechanism half is a spent sibling carrier (same week, same
surface) but the receipt half has zero ever-run draft hits, draft ONLY
the receipt. The mechanism stays implied; the adjacency is logged.

Receipt test: grep the receipt's distinctive tokens (verb + figure
stack) against the ledger's quoted draft spans and every pending body.
Zero hits on the receipt = draftable now; the mechanism's spent date
does not bind it. Observed 2026-11-29 (Tributary ADR-0024 carve): riprap
had drafted "a new field eats it" six days earlier; the carve drafted
clean on "decodes the date as empty" + the 88/79 figure pair.

## 2. An own OLD closer still blocks the CONSTRUCTION, not the window

The rotation window (~1 week) governs token reuse. It does not govern a
construction shape the same account already shipped in the same claim
family. "zero now reads as unset" (31 days old) still killed every
"reads as" phrasing for the new expiry-None draft because the account,
the field family, and the reads-as frame all matched. Change the verb,
not just the date: "decodes" replaced "reads". Audit the candidate's
predicate shape against the family's spent openers and closers
(extends addenda-65 law 2 to closers).

## 3. Figure stacks: drop the unit NOUN when it is a same-week carrier

When a draft must show sizes (9 / 88 / 79 / 128) but the unit noun
("bytes") is a 2-day carrier in another draft on the same account, show
the figures and omit the noun: "88 before, 79 after" / "holds at 128".
Readers of an engineering feed already know the unit. The STE checker
will flag a dropped-noun figure line as fine; the kill set, not the
word list, is the binding constraint.

## 4. Negation budget is a DAILY ledger, not a per-draft rule

If a sibling pipeline's same-day draft already spent a negation
("no stake out"), every later draft that day goes negation-free by
construction (grep: no / not / never / none / nothing / without).
Rebuild the closer as a positive temporal ("left them as they were")
rather than a denied one.

## 5. A reservation is RELEASED by the pick it was held for

Bank notes carry "X reserved" to keep a token for a designated future pick
("treasury reserved" for the settle_pool reload pick). When THAT pick drafts, the
reservation is satisfied: the word is available to it and to no one else that day.
The reservation never OBLIGES the word — the 2026-11-29 riprap draft was the
designated pick and still chose the plain "the pool" over "treasury", because the
member-voiced register prefers the gloss. Read a reservation as (a) who it is for,
(b) whether this run IS that pick, (c) whether the plain word reads better anyway.

## 6. "MINED OUT" on a file names the beats its author remembers, not the file

A ledger note "FILE.rs — MINED OUT" summarizes the drafts the author had in mind.
Decompose it by BEAT before honouring it: list the cited drafts, write each claim as a
step in the mechanism's sequence (what moves, when, relative to what), and look for the
ORDER or PATH fact between them. Observed 2026-11-29 (riprap): `settle_pool.rs` was
logged mined out over the fee ECONOMICS (11-07), the GUARDS (11-16) and the RATIO
(10-30); the float-sweep-before-the-split fact had zero draft-text hits and drafted
clean. Grep the ORDER tokens, never the file name — the file name is where the
"mined" note lives, the tokens are where the answer lives.

## 7. ADR file locator

ADR files are `NNNN-slug.md` under `apps/docs/adr/`. A glob shaped like
`ADR-0024*` returns "No such file" with exit 0 — a silent miss, not an
error class. Locate by numbered prefix: `ls apps/docs/adr/ | grep -i 0024`.

## 8. A banked pick's NAME carries no collision information; its SOURCE COMMENT does

A fresh-left entry is a label invented at banking time ("claimant-never-signs
~Dec 2+"). The date on it is a freshness claim about that LABEL. The fact the
draft would actually ship is the source comment the label points at, and that
comment can be the same claim a sibling instruction's draft landed on days
later — without sharing a single token with the label. Observed 2026-12-02
(riprap): the banked `claim_payout.rs` pick read fresh by name; its comment
("cranking someone else's claim pays that someone, never the cranker") was
the 12-01 am crank-destination draft ("the crank pays the payee the deposit
fixed. whoever sends it.") at one day, same account. Killed on the screen;
re-dated ~Dec 5+.

Screen order when a directive hands you several dated picks:
1. Read each pick's source comment (not its name) against the 0–2d DRAFT texts
   of the same account — one grep per comment's claim words.
2. The survivor gets the full source-verify read; the dead pick gets a
   re-date and a one-line reason in the fresh-left list.
3. Reading both sources first sinks the verify read into the dead pick
   (the 10-28 sunk-verify lesson).

A hit on this screen is a PAYOFF collision, not a token collision — different
words, same claim. Token probes (`scripts/token_probe.py`) cannot see it;
only reading the comment against the spent draft's claim does.

## 9. Shared nouns with 0–1d drafts are adjudicated per REFERENT, and logged

A short draft will share its topic nouns with yesterday's drafts on the same
account (key / address / wallet / pool / signs). That is draftable when each
shared noun denotes a different thing and the construction differs — but the
adjudication is the receipt. Write one line per shared noun: what the
sibling's noun denoted, what mine denotes, how the constructions differ. A
shared noun with no logged line is the gap a later audit finds. Worked
example 2026-12-02 (riprap): "key" = the legacy payments delegate (trib 0d)
vs the ownership authority (mine); "signs" = bare SVO ("the program signs
the pull") vs "only dissolve signs with it" (with-PP, 0 hits anywhere).

## Pitfalls

- Do not treat a banked pick's "undated, behind X territory" note as a
  block on BOTH halves. Decompose first; one half is often free.
- Do not reuse an old own closer's verb because the date window passed.
  Same account + same claim family + same predicate shape = collision.
- A 0-hit figure stack does not clear its unit noun; grep the noun too.
- `grep` with a bad glob exits 0 and prints "No such file" — read the
  output, not the exit code, when locating by pattern.

## References

- `references/session-notes.md` — dated receipts for each law above
  (which runs produced them, which tokens were killed, what drafted clean).
- `scripts/token_probe.py TOKEN [TOKEN ...]` — the ever-run freshness
  grep: ledger quoted spans + pending TWEET bodies + prose mentions,
  printed as separate counts with samples (`--regex` for alternations).
  Run it on every candidate token before phrasing beats.
