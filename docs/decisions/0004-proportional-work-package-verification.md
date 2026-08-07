# ADR-0004 — Verify coherent work packages proportionally

**Decision ID:** `ADR-0004`
**Status:** Accepted for unreleased mainline
**Date:** 2026-08-07
**Decision authority:** Methodology Maintainer
**Related evidence:** `docs/evidence/WORK-PACKAGE-PROPORTIONALITY-PILOT.md`

## Context

An internal application pilot used exact candidate manifests, fresh-context
review, explicit owner gates, and immutable successor records. The approach
caught material chronology, environment, ledger-path, metadata-classification,
fixture-versus-canonical, and commit-evidence defects. It also split an
unchanged local delivery path into many planning, acceptance, implementation,
review, staging, and commit decisions. Governance displaced the user-visible
product slice, and an earlier lifecycle checker later rejected product source
that had been explicitly authorized under the revised delivery direction.

The existing method already required risk-proportional rigor and warned against
ceremony, but it did not define what one work-package authorization normally
covers, when a candidate becomes immutable, or where fresh-context review
belongs.

## Decision

SAED will:

1. treat one bounded work-package authorization as covering normal reversible
   local planning, implementation, focused verification, in-scope repair,
   documentation, staging, and ordinary local commit;
2. require a new owner decision only for a material contract change or a
   consequential authority boundary;
3. keep working candidates mutable until a coherent decision boundary;
4. require immutable successors only for evidence already used by an accepted
   decision, release, audit, regulatory, or equivalent protected process;
5. place fresh-context or independent review according to risk at coherent
   candidate boundaries rather than every mechanical step; and
6. treat increasing governance without working behavior, risk reduction, or
   better decisions as a rerouting signal.

## Alternatives considered

- Retain every gate and improve automation: rejected because faster ceremony
  would still place verification around bookkeeping rather than the product
  decision.
- Remove packets and fresh review: rejected because the pilot demonstrated
  several material catches and preserved important proof ceilings.
- Apply the change only to independent adopters: rejected because gate
  multiplication is a risk-routing failure in any adoption context.

## Consequences

- Product and application pilots should reach coherent working behavior sooner.
- Important findings remain visible, but most pre-decision repairs do not spawn
  successor packets or owner turns.
- High-risk, external, regulated, irreversible, or policy-bound work may still
  require exact manifests, independent review, and separated authority.
- Existing packets remain pinned to their adopted method version unless a
  project records migration.

## Evidence and review condition

The evidence comes from one internal pilot and does not prove cross-domain
effectiveness. Review the rule after another application work package and one
non-application work package. Measure decision-changing findings, false
blockers, owner turns, time to working behavior, and reconstruction burden.
