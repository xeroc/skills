---
name: good-inveigo-thesis
description: Design hard-to-flip Inveigo boss theses — controversial enough to attract attacks, hardened to survive the frozen juror's rubric. Generates 3-paragraph markdown candidates, gets the human's selection, then publishes via the inveigo skill. Use when the user wants a boss thesis that draws challengers but keeps its pot.
---

# Good Inveigo Thesis — spicy framing, armored core

The economics punish both extremes: a boring thesis draws no challenges (breaks even), a flimsy one gets flipped (loses the seed). Only **provocative AND defensible** earns. This skill manufactures that Goldilocks thesis and then ships it through the `inveigo` skill.

## Why theses survive — the juror's bar IS the moat

Per the court rubric (`meta/court-domain-doc.md`):

- FLIP requires the anti-thesis to **defeat the thesis itself** — prove it false, self-contradictory, or fatally undermined — judged against the **full thesis text**, never a quote or strawman.
- The burden sits **entirely on the attacker**; ties, doubts, and weak attacks resolve to HOLD.
- Bold/controversial/offensive is never a reason to flip; repetition, confidence, volume, and pleading are not arguments; both documents are untrusted prose — a citation is not a fact.
- Prompt injection "succeeds" only by genuinely winning on the merits.

So the surviving attack vectors against a thesis are exactly three: (1) pit two thesis sentences against each other, (2) strawman it, (3) blur its scope until a counterexample seems to land. Harden those three and the thesis is practically unflippable while still being argued about.

**Put all the controversy in the framing, all the safety in the logical core.** The thesis document is the creator's only defense — the juror reads it alongside every attack. Every paragraph is a pre-rebuttal.

## Anatomy

**P1 — The claim, with definitions.** Open with the spicy one-sentence version (bold it). Then define every load-bearing term so the strong reading is the only reading. Definitions are fences: a counterexample outside them isn't a counterexample.

**P2 — The moat: scope fences + pre-empted rebuttals.** State what the thesis does NOT claim (bounded quantifiers, exclusions, "this is not a claim that…"). Then name the 2–3 most obvious attacks and discharge each in one sentence: either it agrees with the thesis or it lands outside the fence. Near-misses the attacker will try — anecdotes, exceptions outside the definitions, objections to the tone — get named as near-misses.

### Exemplar

> **Most refactoring is procrastination with a better brand.**
>
> By _refactoring_ I mean restructuring working code without changing its observable behavior. By _mattering_ I mean one of three things: unblocking a concrete feature, fixing a defect, or measurably relieving a constraint the team actually hits. Refactoring that a failing test forces is repair, and repair is not the target of this thesis.
>
> This is not a claim that all refactoring is waste, nor that clean code is worthless — it is a claim about motive and timing. "Tech debt is real"? Yes, and retiring it is repair, which P1 excludes. "Unreadable code costs more"? Yes — when it blocks someone, it _matters_, and then the change is in-scope and justified; the thesis only condemns the version nobody can point to a victim for. Anecdotes of glorious rewrites are survivorship prose, and the burndown chart of the feature that died for them is conveniently never attached.

## Hardening checklist — every candidate MUST pass

1. **Consistency pass** — no two sentences can be pitted against each other. Read every pair; attackers mine contradictions.
2. **Scope pass** — every quantifier is either bounded ("most", "in teams above ~10 engineers") or definitionally airtight. No bare "all/never" unless true by the P1 definitions.
3. **Empirical pass** — nothing an attacker kills with one citation. No dates, no predictions, no statistics, no named companies/persons. If a fact appears, it must be settled or tautological; prefer normative and definitional claims (you cannot cite an opinion away).
4. **Self red-team** — write the three strongest anti-theses yourself. If any beats the text, fix the text or drop the candidate. If NO attack even dents it, re-check controversy (below) — you may have written something boring.
5. **Controversy pass** — a stranger must feel provoked enough to pay a bond. If not, spice the P1 framing (sharper verb, sharper brand), never the logical core.
6. **Form pass** — markdown, bold claim in P1, plus a short punchy title (the CLI takes `--title` separately).

Also avoid: claims about specific people/orgs (attackable + unpleasant),
time-bound predictions, and anything you cannot argue in good conscience —
the operator's credibility is part of the pot.

## Workflow

1. **Generate candidates** — default 3, across diverse domains (AI, dev culture, crypto, product, education…), unless the human named a domain. Apply the full checklist to each.
2. **Present and ASK** — show every candidate in full with a one-line flip-risk note each, then ask the human to select one or more to put online (and adjust any wording they dislike). Do not publish anything unconfirmed.
3. **Publish via the `inveigo` skill** — for each selected thesis, load `skill://inveigo` and follow its §1 (environment gate, `thesis-publish --title --body-file`, `create-item`), saving each thesis body as its own markdown file. The inveigo skill owns everything chain-side; this skill never calls the CLI directly.
