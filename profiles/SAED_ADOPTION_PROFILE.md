# SAED adoption profile

**Project:** Neutral Example Project
**Stable project identity:** `example-project`
**Method version:** `1.4`
**Base profile:** `saed-standalone`
**Local profile version:** `1`
**Adoption context:** `independent`
**Default delivery posture:** `alpha`
**Adoption owner:** Project Maintainer
**Adopted:** YYYY-MM-DD
**Status owner:** Project-relative path or named system

Replace every example before accepting the profile. The adopting project owns the populated copy.

## Purpose and operating context

State the project outcome, users or operators, runtime context, and consequence of failure.

## Project entry

| Field | Value or `not applicable` |
| --- | --- |
| Project authorization reference | |
| Authorized outcome | |
| Decision owner | |
| Evidence references | |
| Repository or working boundary | |
| External-action gates | |

These references preserve lineage. They do not import external scores, lifecycle state, or authorization.

## Canonical domain truths

| Truth | Authority | Allowed writers | Drift detection and repair |
| --- | --- | --- | --- |
| Example | `project-relative/path` | Named role | Check and recovery path |

## Non-negotiable invariants

- `INV-01` —

## Change-rigor routing

### L1 examples

- Localized, reversible work inside established authority and architecture.

### L2 examples

- Meaningful capabilities, workflows, state, or bounded integrations.

### L3 hard triggers

- Project-specific authority, security, privacy, financial, schema, infrastructure, recovery, or high-consequence triggers.

## Delivery postures and proof ceilings

| Posture | Allowed environment and audience | Required evidence now | Deferred or prohibited claim | Promotion condition |
| --- | --- | --- | --- | --- |
| `exploration` | | | | |
| `alpha` | | | | |
| `beta` | | | | |
| `operational` | | | | |

Posture does not hide an `L3` trigger. Record `not applicable` with a reason for
evidence outside the current claim instead of treating it as passed.

## Artifact ownership

| Role | Canonical path or system | Owner |
| --- | --- | --- |
| Roadmap | | |
| Active packet | | |
| Packet status | | |
| Decisions | | |
| Evidence | | |
| Current architecture | | |
| Release record | | |
| Archive | | |

## Required fitness functions

| Invariant or quality | Command or inspection | Frequency | Failure action |
| --- | --- | --- | --- |
| | | | |

## Evidence ladder

Describe required local, integration, browser, migration, accessibility, security, performance, hosted CI, release, recovery, manual, and outcome evidence. Use `not applicable` with a reason rather than silently omitting a relevant class.

## Release, recovery, and observation

- Release identity:
- Rollout stages and stop conditions:
- Backup, rollback, restore, or rebuild proof:
- Operator and observation window:
- Required runtime evidence:

## Outcome validation

- Intended outcome:
- Real-use signal:
- Evidence cutoff:
- Strongest countercase:
- Condition that changes the decision:

## Decision rights

| Decision | Authority | Required evidence |
| --- | --- | --- |
| Packet baseline | | |
| Implementation slice | | |
| Deployment | | |
| External communication | | |
| Spending or credentials | | |
| Destructive operation | | |
| Rights and publication | | |

## Parallel delivery policy

- Maximum concurrent lanes:
- Read-only sharing rule:
- Isolated-write and non-overlapping owned-path rule:
- Base-revision and dependency rule:
- Stale-result and cancellation rule:
- Integrator:
- Integrated verification authority:
- Lane receipt location or system:

Lane completion supplies evidence only. It does not grant merge, deployment,
publication, spending, contact, destructive-operation, or risk-acceptance authority.

## Optional integrations

| Interface | Adapter owner | Schema/version | Failure fallback |
| --- | --- | --- | --- |
| | | | Repository-native SAED path |

## Profile upgrade log

| Date | From | To | Changed rules | Active packets | Decision and evidence |
| --- | --- | --- | --- | --- | --- |

New method versions never silently migrate active packets.
