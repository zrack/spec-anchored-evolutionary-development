# ADR-0005 — Add alpha-light and parallel delivery semantics

**Decision ID:** `ADR-0005`
**Work-package ID:** `SAED-METHOD-005`
**Status:** Accepted for mainline pilot
**Date:** 2026-08-25
**Owner / decision authority:** Methodology Maintainer
**Change class:** `L2`
**Delivery posture:** `alpha`
**Evidence cutoff:** 2026-08-25

## Outcome

SAED can govern a first usable alpha without importing production ceremony and
can preserve authority and evidence when bounded workers or agents execute in
parallel.

## Scope and owned paths

- Normative delivery posture, alpha-light, routing, and parallel-convergence rules.
- Portable profiles, packet templates, execution interfaces, adoption guidance,
  architecture, status, claims, validation, and public orientation.
- Exact changed paths are the reviewed files in the `SAED-METHOD-005` commit.

## Non-goals

- No scheduler, model, agent vendor, source-control workflow, or task engine.
- No public claim that alpha-light or parallel delivery improves outcomes.
- No change to the immutable `v1.3.0` publication manifest or tag.
- No relaxation of authority, live-data, security, privacy, money, destructive,
  deployment, rights, publication, or other consequential controls.

## Dependencies and authority boundary

The change depends on the published 1.3 proportional-work-package rule and the
sanitized internal pilot that exposed gate multiplication. Mainline may define
the 1.4 candidate. Release identity, tagging, publication, external claims, and
adopter migration remain separately authorized.

## Decision

1. Add `delivery_posture` as an independent classification dimension with
   `exploration`, `alpha`, `beta`, and `operational` values.
2. Add a compact alpha-light `L2` projection with package acceptance and one
   integrated alpha checkpoint as its routine decision boundaries.
3. Qualify greenfield infrastructure and schema routing by real dependents,
   preservation obligations, external consequence, reversibility, and proof
   claim instead of category alone.
4. Define parent packets, bounded child lanes, typed receipts, non-overlapping
   ownership, stale-result invalidation, one integrator, and integrated proof.
5. Keep the candidate opt-in and require prospective pilots before release.

## Acceptance checks

- `AC-01` — The method distinguishes change rigor, adoption context, and delivery posture.
- `AC-02` — The alpha-light projection cannot conceal an `L3` trigger or external authority.
- `AC-03` — Parallel lane completion cannot authorize merge, deployment, publication, or risk acceptance.
- `AC-04` — The integrated candidate, not isolated lane success, owns completion evidence.
- `AC-05` — The historical `v1.3.0` release manifest remains unchanged.
- `AC-06` — Distribution, sanitation, link, unit, and syntax checks pass.

## Risks and reviewer focus

- A maturity label could become an unsafe downgrade; review every hard trigger.
- More fields could recreate the ceremony being removed; keep the alpha packet compact.
- Parallel lanes could create competing truth; review path ownership, staleness,
  integration authority, and combined verification.
- An unreleased candidate could be mistaken for a tag; keep release wording explicit.

## Evidence and proof ceiling

The internal application and Foundry retrospectives support the diagnosis that
gate multiplication delayed working behavior while risk-based review found real
defects. They do not establish comparative effectiveness. Local checks establish
only source consistency for the candidate.

## Continuation

Bind the candidate explicitly in the private internal profile, pilot it in one
application and one unlike work type, and measure time to first usable slice,
owner turns, artifact volume, material findings, false blockers, parallel
conflicts, integration rework, and reconstruction burden. Release only after a
separate decision reviews that evidence.

