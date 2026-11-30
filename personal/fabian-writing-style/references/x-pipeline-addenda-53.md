# x-pipeline-addenda-53 (2026-11-22 am, Tributary referral-topology run)

Numbered successor to x-pipeline-addenda-52; highest number wins.
Full run record: cron-tweet-pipeline.md, "Referral-chain ancestor-topology
original + wrapper delivery (Tributary run, 2026-11-22T07:10)". This file
carries the reusable laws and standing notes only.

## 1. Ledger header offsets are CHARACTER positions — slice in python, never as sed line numbers

Observed 2026-11-22T07:10 (Tributary am): the standard ledger-slicing recipe
(python finditer over `^## ` headers) returns `m.start()` CHARACTER offsets;
feeding them to `sed -n 'START,ENDp'` as LINE numbers returns EMPTY output —
no error, just nothing — which reads like "entry missing" and invites a wrong
conclusion about the ledger's state. Law: use the offsets to slice the text
inside python itself (`txt[o1:o2]`), never convert them to sed/tail line
numbers. A sed on the ledger with a five-digit "line range" is always this
bug; an empty sed result on a header you just listed is the tell.

## 2. Motion-verb exhaustion → requirement-voice escape hatch

When beat 1 of a mechanism draft wants a movement metaphor for money
(reach / follow / trace / walk / ride / run up / land / go), the verb family
is near-always hot across three pipelines drafting daily. This run killed,
in sequence, each on its own grep: reach (acc closer "the coins reach the
wallet." ~2d), follow/follows (acc draft kill-set ~2d), traces (acc "the
trace is the recourse" 0-3d), walks (rip "walks away" ~2d + own C-1 "walk it
to the tokens" 9d), line as a path noun (own "milestones stand in line." 2d),
strangers (acc "a stranger's bytes" ~2d + falsifiable precision), needs (own
closer 1d), and the relative-clause frame "the accounts a X routes through"
(own 11-18 opener, 4d — a SYNTACTIC frame collision, not a word collision).
Escape hatch: flip beat 1 to REQUIREMENT VOICE — "a X must be a [source's
verbatim noun phrase]" — copular, static, and it puts the source comment's
own contrast ("a real ancestor chain, not arbitrary accounts") in the
load-bearing slot instead of a verb. The 11-22 draft landed there at 141
chars with every killed verb absent. Log each killed verb's grep in the
rationale so the next run inherits the cold-verb list.

## 3. Wrapper-count lineages drift — label the lineage, never "correct" one count to the other

The per-pipeline pending files count their OWN consecutive wrapper runs:
trib pm 11-21 wrote "FORTY-SECOND" while addenda-52's cross-pipeline
standing note had acc pm 11-21 = "FORTY-FIFTH". Both are true — they count
from different starting points and drift apart. Law: write "<N>th
consecutive wrapper run in the <pipeline> lineage" plus the addenda
cross-pipeline count when citing it; never reconcile, never inherit a bare
number. The addenda standing note keeps one lineage's count explicitly
labeled; each pipeline's pending file keeps its own.

## Standing notes updated (2026-11-22T07:10)

- Wrapper delivery mode: trib am 11-22 = FORTY-THIRD in the trib lineage.
  addenda-52's "the run after counts FORTY-SIXTH" refers to the ACC lineage's
  next run, not trib's (law 3 exists because these diverged). Zero send
  attempts throughout.
- Reply-target streaks: trib 78 (this run), rip 78, acc 7 — re-count per
  pipeline at each run.
- Negation ledger: Nov 22 budget OPEN — the trib am referral-topology draft
  is negation-free; pm runs may take it.
- Tributary banks: referral chain-topology CONSUMED 11-22 am, spent
  unposted (carriers retire if posted: a real ancestor chain / names the
  next one up / ends early / ends at a zero key). NEW remainder banks:
  head-binding-to-payer, duplicate detection, depth cap as its own axis,
  distribution-time re-validation (all recorded in the tributary skill's
  referral section). Referral family SIX members (10-21, 10-28, 11-01,
  11-08, 11-14, 11-22) — next ~Nov 28+; gateway-residual balancing item
  stays behind split-surface + share-vocab cooling. All other Tributary
  banks unchanged from the 11-21 pm entry's fresh-left list (composable
  ~Nov 23+, milestone ~Nov 24+, mint ~Nov 25+, build-guard ~Nov 25-26, fee
  ~Nov 28).
- Founder live surface unchanged from addenda-52 (Nov 21 11:15 GRH RT set
  until ~Nov 23-25; FanBe + standing London/Breakpoint/Olympia sets);
  @tributaryso baseline still the Nov 4 announcement; @riprapxyz baseline
  still the Nov 4 founder post.
