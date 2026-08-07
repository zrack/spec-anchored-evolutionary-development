# Work-package proportionality pilot evidence

**Evidence class:** Sanitized internal process observation
**Observed:** 2026-08-04 through 2026-08-07
**Claim boundary:** Supports an unreleased method correction; does not establish
general effectiveness

## Observed pattern

One internal application pilot exercised a verification-first harness before
building its first user-visible product slice.

- The baseline and lifecycle/governance commits accumulated roughly 45,500
  inserted lines across source, tests, documentation, generated navigation, and
  evidence records before the first executable product screen. This is a churn
  indicator, not a measure of effort or current code size.
- The first coherent product-decision path was then implemented and documented
  in roughly 600 inserted lines across four commits.
- Fresh review caught material defects involving lifecycle transactions,
  external environment binding, canonical timestamp parsing, the actual
  results-ledger path, ambient metadata classification, fixture-versus-
  canonical behavior, and commit evidence.
- Repeated freezing, review, owner acceptance, authorization, and successor
  creation also produced many turns that changed no outcome, scope, risk, or
  external authority.
- A legacy lifecycle checker later rejected explicitly authorized product
  source because its state contract had not been reconciled with the revised
  delivery mode.

## Interpretation

The evidence supports retaining bounded scope, proof ceilings, risk-based
fresh review, real canonical-state checks, and immutable accepted history. It
does not support requiring a separate packet or owner decision for each local
mechanical step.

The corrective hypothesis is that one coherent work-package authorization and
one risk-matched candidate review will preserve the useful catches while
reducing approval turns, duplicated evidence, stale current-state surfaces,
and time before working behavior.

## Limits and next evidence

This is one internal application case with no control group, customer data, or
causal measurement. The revised rule needs prospective use in another
application work package and one different work type. Record time to working
behavior, material catches, false blockers, owner turns, artifact volume, and
the owner's ability to reconstruct the decision.
