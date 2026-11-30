# Reply-target screening (X tweet pipelines)

Use when a pipeline run may draft a REPLY. `fabian-writing-style` holds the full law in
prose; this is the working checklist, plus the payload-reading shapes that make the
check see the whole parent.

## Pull order (each step can end the hunt)

1. **Search** (task queries). Reject spam on sight; carry every plausible row forward.
2. **Full body** of each candidate: `x2llm tweet <id>`. Article tweets: read
   `plain_text`, not only `text` (see below).
3. **Thread + reply section.** Page with `--cursor` until it returns the same payload
   with `cursor: None`.
4. **Occupancy:** has @xer0c, the founder, or the project account already replied here?
   Search never surfaces our own replies. Any emoji-only or self-thread reply from those
   accounts closes the window. A proposed-but-unapproved reply from this pipeline also
   occupies its parent (two approvals in one thread read as double-dipping).
5. **Window:** is the ask still unanswered? Zero outsider replies keeps it open for at
   least ~41 hours (Aces1974). A thread the participants resolved themselves kills the
   draft even though nobody posted ours.

## Accept classes (the parent must leave its question OPEN)

| Class | Shape | Example |
|---|---|---|
| Literal ask | asks for what the product does | security account describing the exact requirement |
| States the requirement | names the exact mechanism, no question mark | "provable, auditable, revocable, loss-capped" agent spending |
| Category question | asks the domain question, names no answer | "can a dispute layer ever really be fair?" |
| Builder ask | "if you're building X, reach out" | kay_phillips liability map |
| First-person close | "especially interested in how builders approach X" | lewang delivery essay |
| Ask in the reply section | an explicit ask addressed to the author, deflected with a non-answer | 0xprinc inside a f=95 thread |
| **Named gap** | first-person statement of the exact gap, no ask | "I make the owner approve each handoff, partly so a person is on the hook" |

The **named-gap** class (2026-11-26) is the first-person close with the question mark
removed: the author states his workaround and why. It is as strong as an ask, because the
workaround's limit is the reply's payoff. Reply to the ASKER's tweet id, not the root.

## Reject classes (any one ends the candidate)

- **Product-as-answer.** The body names a product as the answer. Also: a HEDGED drop
  ("X is building toward this layer") and a watch-framing close ("keeping a close eye on
  how [product] handles it").
- **Reveal-setup.** The parent promises its own answer ("tomorrow I'll tell you how").
- **Author self-replies carry the walkthrough.** Read them as part of the body.
- **Engagement farm.** Verbatim duplicate replies, every reply tagging one vendor,
  the author answering all praise with a formula ("Exactly."), a memecoin ticker at the
  foot. A standard ad row is NOT a farm tell.
- **Competitor thread.** An ask addressed to a competitor inside its own promo thread
  is not our ask; answering is an off-topic pitch.
- **Founder-occupied.** The founder's answer is already in the thread (pile-on).
- **Statement register, no ask.** An essay or hot take with no question is not a reply
  target; it may be an ORIGINAL hook source instead.
- **Wrong risk class.** Shared vocabulary is not product fit (travel cover vs event-peril
  cover).
- **Stale.** Past the window (roughly 48h for an unanswered explicit ask; far less for
  a busy thread).

A promoted ad row in the reply section is normal. One vendor in every reply is not.

## Payload-reading shapes (`x2llm`)

- **Two text fields.** An article tweet returns a short `text` and a long `plain_text`
  with the body (232 vs 5,291 chars in one pull). Scan the long field for the promo
  check; print the keys once to learn the shape.
- **Reply id → root.** `x2llm tweet <reply-id>` returns the ROOT tweet and its direct
  replies. The reply's own sub-thread is not in the payload, so a sub-reply cannot be
  inspected this way.
- **Reply count ≠ listed replies.** Ad rows and the author's self-replies inflate the
  count. Read authors, not counts.
- **Exhausted vs failed.** Same payload + `cursor: None` = exhausted.
  `{"tweet": null, "replies": []}` with NO error key on a tweet that exists = the pull
  died; retry once.
- **Nested replies field.** In reply objects, `replies` is an INTEGER count, not an
  array. Guard with `isinstance` before iterating.

## Register match

- Parent sentence-case first-person → reply may keep the account's lowercase house
  voice, built on the parent's OWN nouns. Quoting the parent's closing question verbatim
  as the opener is the strongest match.
- Under two lines unless the parent asked for technical detail.
- The insight must stand alone with the drop deleted.
- Parent vocabulary is note-and-keep for STE and for kill sets: "agent" can be both a
  same-day sibling's carrier and the parent's word for the subject. Log the adjacency.
