# Addenda from the 2026-12-02T08:16 Accord run (min-jury-size fixed / appeal-cap retunable)

Same pattern as `addenda-2026-11-30-accord-run.md` and
`addenda-2026-12-01-tributary-run.md`: drafting laws from one run that the
owning doctrine skill could not absorb (curator-refused, `created_by=None`
— third observation, see §6). Each law is written to be lifted into
`fabian-writing-style/references/x-pipeline-addenda-66.md` by hand.

Run record: cron-tweet-pipeline.md, "Min-jury-size fixed / appeal-cap
retunable original + wrapper delivery (Accord run, 2026-12-02T08:16Z, first
run of Dec 2)".
State lines: acc lineage wrapper count after this run = sixty-second (the
next acc run counts sixty-third); reply-target zero streak = 21st acc.
Negation ledger Dec 2: TAKEN by rip am ("no wallet holds it"); trib am +
acc am spent zero.

## 1. The quoted-fragment grep layer — and its in-run-kill false positive

The contextual ever-run grep the doctrine mandates has a concrete
implementable shape beyond `scripts/token_grep.py`: collect every `"..."`
span (12-400 chars) from the ledger into a fragment list (draft text lives
as quoted fragments inside Draft-shape bullets; TWEET-block parsers return
0 hits for every token — the 10-27 false-clean), then word-boundary-match
each candidate carrier inside that list and print line-numbered context
for inspection. It works, with two hard rules:

(a) The layer is MIXED. Beside shipped draft text it holds source quotes
   (code comments, ADR sentences), bank notes and kill-note prose — every
   hit is line-inspected and classified before it spends anything. The
   layer's convenience invites skip-inspection; the standing doctrine
   stands.

(b) NEW false-positive family — the IN-RUN KILL fragment. A phrase a run
   drafted and then killed before shipping sits in the layer and reads as
   a spent carrier. Observed: "is the part that" had exactly 1 hit = the
   acc 11-30 pm entry's KILLED v1 opener ("destructor is the part that
   touches an account a juror staked for"); the shipped draft used a
   different construction, so the phrase was fresh. This is the quote
   layer's sibling of the 10-27 dropped-beat class: check the hit's own
   entry for shipped-vs-killed status before treating it as spent. A
   killed fragment is fresh under a different construction; log the
   adjacency.

Line-number windows over the layer (e.g. "L<=265" as a stand-in for the
0-2d inbox) are a PROXY for recency — the entry headers' dates are the
authority; re-derive the window from the header list at read time, never
from a remembered line count (the ledger grows at the top, so every run
shifts the numbers).

## 2. Drafting one half of a split bank re-dates the other half AND near-payoff remainders

When a banked pick decomposes (the multi-part-pick law) and one half
drafts, the undrafted sibling half does not keep its old date untouched:
it now sits behind the drafted half's printed vocabulary. Observed: the
11-28 bank "(b) min_jury_size + aggregation sit OUTSIDE UpdatePayload"
drafted its min_jury_size half; the aggregation half stayed fresh but
moved ~Dec 5+ behind the new draft's UpdatePayload / appeal-cap
vocabulary.

One ring further out the same run: the ADR-0019 remainder "(c) trades
appeal depth against finality speed" became 0d-adjacent to the new
draft's PAYOFF (appeal depth as the cost of panel size) and re-dated
~Dec 9+ — a remainder whose payoff lands on the freshly drafted payoff is
payoff-collision-adjacent even with fully disjoint tokens. After drafting
from a split bank, re-screen both rings: the sibling half, then every
remainder whose payoff touches the drafted payoff.

## 3. Register-reject: in-domain explainer addressed to a non-builder audience

A parent can sit squarely in the domain (disputes/chargebacks in agentic
commerce, f=69, 21 replies) and still be a reject on AUDIENCE + ASK-STATE:
a card-rails explainer addressed to merchants ("know these before you
pitch one"), whose in-thread domain asks are already closed by the author
("what does a dispute even look like on an x402 payment?" -> "Oh we are
far from there !") or vendor-occupied ("i'm building something for this
exact problem"). A reply from the founder handle there is a pitch into a
merchant essay. Log it as a reject, not a watch row — the ask-state is
closed, not pending; a watch row needs an ask that can still open.

## 4. Worked arithmetic as the draft's payoff — show the pair, not the formula

The ladder bound `(J+1)·2^v − 1 ≤ MAX_JURORS` is a paper formula; the
tweetable form is the worked pair read off the constants by hand
(J=5 -> two appeals, J=3 -> three), with the ONE digit printed being the
bound itself (31) and every count word spelled. The formula, the 2N+1
shape and the "3 → 7 → 15 → 31" sequence all stayed out: each is a
carrier the lineage reserved or spent (ladder = 78-hit reservation,
"up to 31" = the 11-29 am size-range carrier — here "31" is the ladder
top, a different referent and claim, adjacency logged). Verify each
arithmetic claim against the repo's own test before shipping
(update_litesvm.rs `max_appeals_update_rechecked_against_ladder` pins the
J=5 / max_appeals=3 rejection).

## 5. Closer-verb swaps: keep a clean verb unspent when a zero-hit substitute exists

"raise it" was clean as a cap verb (0 draft-text hits in that sense) but
was swapped for "turn it up" (0 hits anywhere) purely to keep "raise"
unspent for a later draft. Same move as the 10-30 menu-token reservation
law, applied at drafting time to a verb: when a zero-hit substitute costs
nothing, spend it and reserve the natural verb. Check the substitute's
own prior use first ("turn the crank" idiom = the 10-21 bank, different
construction — adjudicated, not assumed).

## 6. Curator boundary (third observation)

Same refusal as 11-30 §6 and 12-01 §7, now for BOTH `fabian-writing-style`
and `simplified-technical-english` in the review pass ("not agent-created
(created_by=None)"). The in-session tool path remains the one that works:
a run that learns a law writes it to the doctrine addenda DURING the run
(the SKILL is at the 100k limit — the references/ addenda file is the
growth path); the review pass parks it here. STE note parked for the
doctrine skill: a plain-word GLOSS standing in for a source field (a code
identifier replaced by its everyday word for register reasons) lands on
the CHECK list where the identifier would have passed silently — the
gloss is still source vocabulary, note-and-keep (observed 12-02: 0 errors,
0 warnings, 14 CHECK words incl. the gloss "cap" for a retunable cap
field).
