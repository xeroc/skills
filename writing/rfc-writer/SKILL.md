---
name: rfc-writer
description: Draft short, skimmable RFCs as a basis for discussion (Minto Pyramid, EARS, RFC 2119, Writing for Busy Readers, plain language). Not for ADRs or final specs
---

# RFC Writer

## Purpose

- Write RFCs that start a discussion.
- An RFC later feeds specs, ADRs and code.
- Do NOT write ADRs or final specs with this skill.
  - Use "Proposed decision", never "Decision".
  - Record open points; do not close them.

## Prerequisite: `sembr-reformat`

- Load the `sembr-reformat` skill with the Skill tool BEFORE drafting.
- If it is not available:
  - Stop.
  - Tell the user it is missing.
  - Do not imitate it by hand.
- Apply it to the finished Markdown (step 6).

## Workflow

1. **Load** `sembr-reformat`.
2. **Collect inputs.** Ask only for what is missing:
   - Problem or trigger
   - Readers (who must respond?)
   - Ask: approve, give feedback, or choose an option
   - Deadline for responses
   - Known constraints and options
3. **Build the pyramid (Minto)** before writing prose:
   - Governing thought: one sentence, the recommendation.
   - Key line: 3–5 arguments that support it.
     - Mutually exclusive, collectively exhaustive (MECE).
     - Same type in each group (all reasons, or all steps).
   - Support: facts and data under each argument.
   - Intro as SCQA:
     - Situation → Complication → Question → Answer.
     - The Answer is the governing thought.
4. **Draft** with the template below.
5. **Write requirements** in EARS and RFC 2119 (rules below).
6. **Reformat** with `sembr-reformat`.
7. **Run the checklist.** Fix issues before you hand the RFC over.

## Template

```markdown
# RFC-<nnn>: <title>

**Status:** Draft | **Owner:** … | **Feedback by:** …

## TL;DR

- Proposal: <governing thought>
- Why: <1–2 strongest arguments>
- Ask: <approve / feedback / pick option> by <date>

## Problem

- Situation: …
- Complication: …
- Question: …

## Requirements

The key words MUST, MUST NOT, SHOULD, SHOULD NOT and MAY
are to be read as described in BCP 14 (RFC 2119, RFC 8174).

- R1: When <trigger>, the <system> MUST <response>.
- R2: The <system> SHOULD <response>.

## Options

| Option | Pros | Cons |
| ------ | ---- | ---- |

## Proposed decision & consequences

- Proposed: …
- Consequences: …
- Follow-ups: specs / ADRs to write later

## Open questions

- Q1: … (owner: …)
```

- Keep the section order. Leave out an empty section rather than fill it.
- Rationale may use 2–3 short sentences. Everything else uses bullets or tables.

## Requirements: EARS + RFC 2119

- One requirement per bullet, with an ID (R1, R2, …).
- Use exactly one EARS pattern per requirement:
  - Ubiquitous: `The <system> MUST <response>.`
  - Event: `When <trigger>, the <system> MUST <response>.`
  - State: `While <state>, the <system> MUST <response>.`
  - Unwanted: `If <condition>, then the <system> MUST <response>.`
  - Optional: `Where <feature>, the <system> MUST <response>.`
  - Combine only When/While/Where; keep this order.
- RFC 2119 keywords:
  - UPPERCASE only when they carry normative meaning (RFC 8174).
  - Lowercase "must" / "should" elsewhere, or reword.
  - Never use "will", "needs to", or "ideally" in requirements.
- Each requirement MUST be testable. No "fast", "user-friendly" or "robust" without a number.
- State the what, not the how. Put implementation ideas under Options.

## Writing rules

### Writing for Busy Readers

- **Less is more:** fewer words and fewer ideas. Cut anything that does not support the pyramid.
- **Make reading easy:** short, common words. One idea per bullet.
- **Design for navigation:** fixed headings, with the most important point first in every section.
- **Use enough formatting, but no more:**
  - Bold sparingly: at most one bold phrase per section.
  - At most 2 levels of bullets.
  - Use tables for comparisons.
- **Tell readers why they should care:** the TL;DR says what changes for them.
- **Make responding easy:** one clear ask, one deadline, numbered open questions.

### Plain language

- Active voice, present tense.
- Name the actor: "The API returns…", not "It is returned…".
- Bullets ≤ ~15 words. Sentences ≤ ~20 words.
- Define each acronym once. Drop it if it is used only once.
- No filler: "in order to", "basically", "it should be noted that".
- Concrete numbers, names and dates instead of vague words.

## Checklist

- [ ] `sembr-reformat` loaded and applied
- [ ] TL;DR alone tells a reader the proposal, the reason and the ask
- [ ] Governing thought is one sentence; key line has 3–5 MECE arguments
- [ ] Every requirement has an ID, one EARS pattern and an UPPERCASE RFC 2119 keyword
- [ ] Every requirement is testable
- [ ] No ADR language: "Proposed", never "Decided"
- [ ] No bullet over ~15 words; no paragraph over 3 sentences
- [ ] Deadline and owners are filled in
