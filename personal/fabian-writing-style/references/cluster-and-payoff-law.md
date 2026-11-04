# Cluster spacing, banked-payoff protection, constraint discharge

Promoted from ledger observations 2026-11-02 (Tributary run 07:14, CF-002
draft) after SKILL.md hit its size ceiling. Read alongside the cluster
adjacency and payoff-collision law in SKILL.md; this file extends both.

## Same-file adjacency at one day

Precedent: CF-012 (2026-11-01 14:11) and CF-002 (2026-11-02 07:14) both
live in `programs/tributary/src/instructions/gateway/update_gateway_referral_settings.rs`
and drafted on consecutive days.

Conditions that made it clean (all four required):

1. The prior run ITSELF banked the sibling as in-window ("in-window but
   its natural closer is...") — the adjacency was adjudicated with full
   ledger context before the pick, not discovered at drafting time.
2. Disjoint claim family: tautology-guard own-bug register vs write-scope
   separation register. Different beat structures, different register.
3. Zero shared carriers — the second draft reused none of the first
   draft's tokens (no tiers / guard / is_empty / [u16;3] / defaults /
   allocation / what varies / update-broke phrasing).
4. The file adjacency is named in the rationale of the second draft.

This narrows the 4-day same-file baseline (CF-005, CF-016) when the
prior run pre-cleared the pick; without condition 1, the 3-4 day family
baseline still governs.

## Banked-sibling payoff protection

The payoff-collision law applied from the BANKING side: while one sibling
of a banked pair drafts, the banked sibling's payoff vocabulary is
off-limits as carriers in the drafted sibling.

Observed: the CF-002 draft claimed the copy mechanics (two caller bits,
two copied bits, frozen-at-create) and deliberately avoided `masks` and
`write sites` — the nouns that carry the banked drift-test angle's
payoff (the fail-loudly mask-equality test across both flag-write sites).
Both nouns were also soft-adjacent through a sibling rationale and the
banking note itself. The drift-test stays draftable ~1 week later with
its payoff untouched.

Rule: when a menu pick has a banked same-source sibling, enumerate the
sibling's payoff nouns BEFORE phrasing beats and add them to the kill
vocabulary — the drafted sibling must leave the banked one's central
claim unspent, not just avoid its own cluster's spent tokens.

## Banked construction constraints are verified across the whole draft

A menu pick banked with a construction constraint ("needs a
non-capability-negation closer", CF-002) must have the constraint
discharged and VERIFIED over the full drafted text, not just the closer:
the CF-002 draft shipped with zero negation words anywhere (no never /
cannot / no-X-verbs-Y in any beat), because a negation-free closer over
negation-heavy beats still reads as the banned family.

## Hot unit-noun dodge

When the pick's natural unit-noun is a hot carrier ("byte" sat hot from
Accord 10-27 packet draft + founder live 10-28), the narrower technical
noun dodges it without precision loss: the 11-02 draft said "bits" and
"flags", never "byte". Prefer the dodge over claiming the technical-name
exemption for a noun whose family is actively rotating.
