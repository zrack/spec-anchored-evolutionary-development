# Decision: separate change rigor from adoption context

**Decision ID:** `ADR-0002`
**Status:** Accepted
**Date:** 2026-08-02
**Decision authority:** Methodology Maintainer
**Related method version:** 1.2

## Context

Process descriptions often imply that solo or small projects need less rigor and organizations need more. Team size does not determine the consequence of a change. A one-person project can change authentication or canonical data; a governed organization can correct a reversible local defect.

## Decision

SAED defines two independent axes:

- change rigor: `L1`, `L2`, or `L3`;
- adoption context: `independent`, `team`, or `governed`.

Adoption context changes how roles, approvals, storage, and automation are implemented. It never lowers the rigor required by the change.

## Alternatives considered

- A single maturity ladder. Rejected because it conflates organization size with change consequence.
- Team-size-specific methodology variants. Rejected because it duplicates normative rules and invites drift.
- No adoption-context concept. Rejected because role and governance guidance would remain implicitly enterprise-shaped.

## Consequences

- Every packet records both classifications.
- Roles are logical hats in an independent project and may be separated in larger contexts.
- Profiles may strengthen governance but not weaken the proof ceiling or hide an `L3` trigger.

## Review condition

Review after independent routing exercises across unlike adopter contexts.
