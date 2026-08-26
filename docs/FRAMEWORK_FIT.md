# SAED in an SDLC or architecture framework

SAED is a change-governance method inside a delivery lifecycle. It is not a complete software development life cycle (SDLC), enterprise architecture method, project-management system, or operating model.

That narrower scope is useful for small projects: an adopter can preserve explicit connections to larger frameworks without importing their entire organizational structure.

## The connection model

```mermaid
flowchart LR
    Discover["Discover and select"] --> Authorize["Authorize project and outcome"]
    Authorize --> SAED["SAED: govern each system change"]
    SAED --> Build["Engineering and assurance practices"]
    Build --> Release["Release, operate, recover"]
    Release --> Validate["Validate outcome"]
    Validate --> Decide["Continue, change, or stop"]
    Decide --> Discover

    Architecture["Architecture principles and target direction"] -. "constraints" .-> SAED
    SAED -. "verified deltas and decisions" .-> Architecture
    Security["Security, privacy, safety, compliance"] -. "controls and evidence" .-> SAED
    Operations["Telemetry, support, incidents"] -. "runtime evidence" .-> SAED
```

The connecting rule is authority, not document transfer. Each adjacent discipline owns its decisions and evidence; the SAED packet links the pieces that apply to one change.

## SDLC mapping

SDLC labels vary, but the handoffs are stable.

| Common SDLC area | What it owns | SAED connection | Remaining gap |
| --- | --- | --- | --- |
| Strategy / discovery | Problem evidence, alternatives, investment decision | Supplies authorized outcome, constraints, and evidence references | SAED does not find customers, size markets, or prioritize portfolios |
| Initiation / planning | Project identity, capacity, schedule, governance, delivery approach | Establishes entry boundary and adoption profile | SAED does not staff, budget, procure, or schedule programs |
| Requirements / analysis | Stakeholder needs, domain rules, quality attributes | Packet frames outcome, scenarios, invariants, requirements, and acceptance | Specialist elicitation and domain validation remain required |
| Architecture / design | Principles, current and target states, boundaries, decisions | Architecture-impact protocol and architecture loop | SAED does not provide a complete architecture-description language or enterprise repository |
| Construction | Code, configuration, reviews, test design | Authorized slices, bounded parallel lanes, integration, and implementation references | SAED is not an IDE, scheduler, coding standard, or test technique |
| Verification / assurance | Evidence that requirements and controls are satisfied | Traceability plus evidence classes and proof ceiling | Security, safety, accessibility, performance, and compliance need specialist standards |
| Release / transition | Build provenance, change approval, deployment, migration, recovery | Exact-release identity, rollout, recovery, and observation evidence | SAED is not CI/CD, service management, or deployment automation |
| Operations / maintenance | Reliability, support, incidents, cost, change feedback | Operational proof and new-change triggers | SAED is not observability, incident command, SRE, or support management |
| Evaluation / retirement | Outcome evidence, continuation, decommissioning | Validation, closeout, supersession, and zero-delta decisions | Benefits realization, portfolio rebalance, and asset disposal remain external |

### Small-project SDLC

A small independent project can implement the same connections without phase gates:

```text
one-page project authorization
  → adoption profile
  → delivery posture plus L1/L2/L3 packet
  → sequential slice or bounded parallel lanes
  → integrated source control and focused tests
  → release note plus runtime observation
  → outcome review and next decision
```

Logical ownership matters more than separate departments. One maintainer can hold every role, while a high-risk change can still require an independent specialist or reviewer.

## TOGAF fit

The [TOGAF Standard](https://www.opengroup.org/togaf) provides an enterprise architecture body of knowledge and the Architecture Development Method (ADM). SAED does not implement or claim conformance to TOGAF. It can serve as a repository-level delivery method for changes authorized or constrained by an architecture process.

| TOGAF ADM phase or concern | Typical concern | SAED relationship |
| --- | --- | --- |
| Preliminary | Architecture capability, principles, governance | Supplies project invariants, decision rights, and adoption constraints |
| A — Architecture Vision | Scope, stakeholders, value, authorization | Supplies the project-entry outcome and constraints; SAED begins after authorization |
| B — Business Architecture | Capabilities, organization, value streams, information | Supplies business invariants and acceptance context for relevant packets |
| C — Information Systems Architectures | Data and application architecture | SAED makes the change delta, canonical truth, contracts, compatibility, and evidence explicit |
| D — Technology Architecture | Platforms, infrastructure, technology services | Consequential changes route to `L3` with rollout, recovery, budgets, and observation |
| E — Opportunities and Solutions | Work packages and solution direction | Provides candidate project or change boundaries; SAED decomposes them into governed packets |
| F — Migration Planning | Prioritization, dependencies, transition states | SAED specifies bounded migration slices, rehearsal, fallback, and recovery evidence |
| G — Implementation Governance | Conformance and implementation oversight | Packet traceability, decisions, evidence, and proof ceiling support change-level review |
| H — Architecture Change Management | Monitor change and decide new cycles | SAED's architecture loop returns verified deltas, repeated pressures, and proposed principle or fitness-function changes |
| Requirements Management | Requirements across ADM phases | SAED owns packet-local requirements and amendments; the architecture process keeps its broader authority |

### Bidirectional handoff

**Into SAED:** architecture principles, approved scope, constraints, target direction, capability or work-package identity, required standards, and decision authorities.

**Back from SAED:** accepted architecture decisions, verified current-state changes, measured fitness-function results, exceptions, unresolved risks, release evidence, outcome evidence, and next transition decision.

The same artifact should not become independently editable in both systems. Link stable identifiers and designate one owner for each truth.

## Other framework connections

| Framework or practice | Connection | Boundary |
| --- | --- | --- |
| [C4](https://c4model.com/) / [arc42](https://arc42.org/) | Describe current architecture and the relevant delta | They communicate architecture; SAED governs change and evidence |
| [Architecture Decision Records](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | Preserve significant alternatives, decision, and consequences | An ADR is decision evidence, not release or outcome proof |
| [Evolutionary architecture](https://martinfowler.com/articles/evo-arch-forward.html) | Supplies incremental change and fitness-function discipline | SAED adds bounded packets, amendments, authority, and evidence status |
| [Continuous Delivery](https://continuousdelivery.com/principles/) / [DORA](https://dora.dev/capabilities/continuous-delivery/) | Supplies small batches, pipelines, releasability, and delivery measures | Pipeline success does not automatically establish outcome validation |
| [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) | Supplies secure-development practices and task-level evidence | SAED is not a security standard; adopters must map applicable SSDF tasks |
| [SLSA](https://slsa.dev/spec/v1.2/) | Supplies source and build provenance controls | Provenance does not prove correctness, runtime health, or value |
| [OWASP SAMM](https://owaspsamm.org/about/) | Supplies risk-driven software-assurance maturity | SAED routes one change; SAMM assesses and improves a broader assurance program |
| IT service management | Supplies change enablement, incident, problem, configuration, and service records | Keep service lifecycle state separate from packet status |

## What is still a gap

SAED deliberately leaves these capabilities to adjacent processes:

### Before the project

- product and user discovery;
- strategy, investment, portfolio capacity, and prioritization;
- project authorization, staffing, budget, procurement, and repository creation;
- stakeholder and regulatory identification.

### During delivery

- detailed project scheduling and team cadence;
- programming methods and code-quality standards;
- architecture notation and enterprise repository management;
- requirements-engineering techniques for complex domains;
- CI/CD, environments, secrets, infrastructure, and artifact provenance;
- domain security, privacy, safety, legal, financial, accessibility, and compliance controls;
- independent assurance where consequences require it.

### After release

- service ownership, monitoring, on-call, incident and problem management;
- support, training, communications, and organizational change;
- benefits realization and long-term product analytics;
- portfolio rebalancing, retirement, records disposition, and asset disposal.

### Inside the public method itself

- comparative field evidence that SAED improves outcomes or reduces drift;
- validated cross-domain routing reliability;
- mature installer, IDE integration, or execution engine;
- task-level mappings to specialist assurance standards;
- public contributor and adopter feedback;
- independent adopter and comparative outcome evidence.

These are not reasons to make SAED absorb a whole SDLC. They are connection requirements: the adoption profile names which external capability owns each applicable gap.

## A fit test

SAED is a useful layer when a project needs a durable answer to these questions:

1. What change was authorized and what was not?
2. How much rigor does this particular change require?
3. What changed in the system architecture?
4. Which material discoveries changed the active intent?
5. What evidence supports the current claim?
6. What is still unproven and who owns the next decision?

If an existing SDLC or architecture practice already answers those questions with one coherent authority model, adopt SAED by mapping—not by duplicating—the controls.
