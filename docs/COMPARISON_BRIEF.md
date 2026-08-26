# Where SAED fits: from spec-driven coding to evidence-governed evolution

**Brief ID:** `SAED-CMP-001`
**Method:** Spec-Anchored Evolutionary Development 1.4 mainline candidate
**Research window:** 2026-08-02 / 2026-08-03 UTC
**Status:** Primary-source positioning brief; no comparative performance claim
**Revalidation:** Major neighboring-method release, material SAED rule change, or 12 months

## Executive answer

SAED is a **risk-proportional, repository-centered method for governing how an authorized software change evolves from intent through architecture, implementation, release evidence, and outcome validation**. Specification generation, coding-agent execution, project cadence, deployment, security standards, and enterprise architecture remain companion concerns.

Its unit of control is the bounded change packet. Its most consequential rule is the **proof ceiling**: specification review, implementation verification, exact-release operation, and real-use validation are different claims and require different evidence.

The individual ingredients are established. The distinguishable synthesis is:

1. Three rigor levels selected by consequence and irreversibility.
2. A reviewed specification anchor that changes through visible amendments while active.
3. Historical flow-forward after acceptance rather than silent retrospective editing.
4. A change loop coupled to a continuing whole-system architecture loop.
5. Explicit evidence classes and a ceiling on completion claims.
6. Tool-independent adoption with optional interfaces and separate external authorities.
7. Independent classification of change rigor, adoption context, and delivery posture.
8. Bounded parallel-lane and convergence semantics while scheduling machinery remains external.

SAED covers more of the change lifecycle than a spec-to-code workflow and less than an end-to-end engineering operating system. Its narrow execution scope is also its main limitation.

## Claim boundary

This brief supports a positioning claim, not a superiority claim.

- It compares publisher-maintained documentation and public repository sources.
- It does not prove every extension, private deployment, or team convention behaves like the documented default.
- Repository attention and release activity are not measures of quality or effectiveness.
- An undocumented control may still exist in an adopter's process.
- SAED has no comparative cross-project field evidence establishing faster delivery, fewer defects, better security, or stronger outcomes.

## The comparison frame

| Dimension | Question |
| --- | --- |
| Unit of control | Does a test, example, spec, task, packet, build, decision, or time-box move through the method? |
| Intent authority | Which artifact owns what should be built and for how long? |
| Change handling | Can implementation learning change intent, and is the decision history retained? |
| Risk routing | Does rigor vary by consequence, irreversibility, uncertainty, or blast radius? |
| Architecture | Is architecture one planning phase, a continuing feedback loop, or external? |
| Verification | What does a passing check establish? |
| Release | Does the method identify and observe an exact release and recovery path? |
| Outcome | Does it distinguish technical shipment from real-use evidence? |
| Decision rights | Are planning, implementation, deployment, publication, and other external actions separate? |
| Tool dependence | Is it an operating method, open tool, agent system, or managed product? |

Two approaches called “spec-driven” can make very different choices on these dimensions.

## The niche in one map

```mermaid
flowchart LR
    Discover["Discover and shape"] --> Select["Select and authorize"]
    Select --> Packet["SAED packet: route risk, govern intent and evidence"]
    Packet --> Execute["Specification and implementation tools"]
    Execute --> Assure["Tests, architecture, security, provenance"]
    Assure --> Release["Release, observe, recover"]
    Release --> Outcome["Validate real-use outcome"]
    Outcome --> Decide["Continue, change, or stop"]
    Decide --> Discover

    Packet -. "governs claims across" .-> Execute
    Packet -. "governs claims across" .-> Assure
    Packet -. "governs claims across" .-> Release
    Packet -. "governs claims across" .-> Outcome
```

## What “spec-anchored” means here

[GitHub Spec Kit's persistence taxonomy](https://github.github.com/spec-kit/concepts/spec-persistence.html) already uses *spec-anchored* for retaining a specification after implementation. SAED does not claim to have invented the term.

Spec Kit names flow-back, flow-forward, and living-spec choices. SAED makes one hybrid policy normative:

- **Active packet — controlled flow-back:** material learning changes the reviewed contract through a dated amendment naming authority, reason, affected IDs, and consequences.
- **Accepted packet — flow-forward history:** later intent uses a linked follow-on or superseding packet.
- **Multiple authorities:** the packet owns intent and acceptance; implementation owns executable behavior; current architecture owns present structure; release records own what ran; observations own what happened.

The packet is an anchor, not a claim that prose is the only truth.

## Reviewed GitHub landscape

The revision list is a reproducibility aid, not a ranking. It records the public repository state inspected during the research window.

| System | Reviewed source | Distribution context |
| --- | --- | --- |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | [`d1e86f6`](https://github.com/github/spec-kit/commit/d1e86f638277a99b82715c22c90558cd58d3cffd), 2026-07-31 | Open agentic SDD workflow; MIT |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | [`45cca5d`](https://github.com/Fission-AI/OpenSpec/commit/45cca5db6137ed209117cc70510eb3e057fb981b), 2026-07-31 | Open change-folder workflow; MIT |
| [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | [`770d425`](https://github.com/bmad-code-org/BMAD-METHOD/commit/770d4259853b9600680745bb2c710bee82604cb4), 2026-08-02 | Broad agent-method ecosystem; repository license includes MIT terms and trademark notice |
| [Kiro](https://github.com/kirodotdev/Kiro) | [`e8daa05`](https://github.com/kirodotdev/Kiro/commit/e8daa058590dd58efb14f6d41ddb3ba1a26cfba3), 2026-06-22 | Managed product plus public repository and separate product terms |
| [AWS AI-DLC](https://github.com/awslabs/aidlc-workflows) | `main` [`114ef4d`](https://github.com/awslabs/aidlc-workflows/commit/114ef4d0ae6082e63ff0c7d14a910e3195163235); `v2` [`6b26408`](https://github.com/awslabs/aidlc-workflows/commit/6b26408177d530a6f468ae1f5870220538106884) | Open AI-native lifecycle workflows; MIT-0 |
| [Tessl SDD tile](https://github.com/tesslio/spec-driven-development-tile) | [`b8fdff7`](https://github.com/tesslio/spec-driven-development-tile/commit/b8fdff700a5df98386d82d29f1ef3dc783092daf), 2026-03-30 | Compact spec-and-test workflow; MIT |

The systems differ materially in age, breadth, audience, and product model. The list is a bounded sample of near-neighbors, not an exhaustive market map.

## Coverage matrix

`Core` means required in the documented default, `partial` means narrower coverage, `optional` means available through a mode or module, and `outside` means another system is expected. These labels are descriptive, not scores.

| System | Primary unit | Persistence / change policy | Risk routing | Continuing architecture | Execution system | Operational proof | Outcome proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SAED 1.4 candidate** | Risk-routed packet | Core: material active amendments, historical after acceptance | Core: `L1`/`L2`/`L3` plus delivery posture | Core: architecture loop and fitness functions | Partial: lane and convergence semantics; machinery external | Core semantics; machinery external | Core semantics; measurement external |
| **Spec Kit** | Feature artifact set | Optional team-selected persistence model | Partial: short and full paths | Partial: constitution, plan, extensions | Core | Outside core path | Outside core path |
| **OpenSpec** | Change folder and delta specs | Core: live edits, archive merge, retained history | Partial consequence-aware review | Optional design artifact | Core | Outside core path | Outside core path |
| **Kiro Specs** | Requirements, design, and tasks | Core in-place refinement and synchronization | Partial quick vs standard path | Partial design/testing strategy | Core managed experience | Outside specs path | Outside specs path |
| **Tessl tile** | Approved spec clauses and linked tests | Core spec/code reconciliation | Outside | Outside | Core skill workflow | Outside | Outside |
| **BMAD-METHOD** | Progressive planning/build artifacts | Partial append-only memory and re-derived specs | Core adaptive entry and readiness | Optional architecture workflow | Core | Optional modules | Outside default process learning |
| **AWS AI-DLC** | Adaptive lifecycle stage/work unit | Partial context and human validation | Core adaptive stages | Optional selected stages | Core | Partial operations scope | Outside required real-use proof |

## Near-neighbor analysis

### GitHub Spec Kit

[Spec Kit](https://github.github.com/spec-kit/index.html) provides an extensible intent-driven path commonly summarized as `Spec → Plan → Tasks → Implement`. Its [recommended workflow](https://github.github.com/spec-kit/quickstart.html) adds constitution, clarification, quality checks, cross-artifact analysis, and convergence where needed.

**Stronger than SAED at:** installable artifact generation, agent integration, task derivation, and implementation convergence.

**Different from SAED:** persistence policy is selectable rather than one required active/amended/historical contract; the core workflow does not require SAED's risk/irreversibility route or stratified release and outcome claims.

**Composition:** use Spec Kit to generate and execute feature artifacts; use a SAED profile for rigor, amendment authority, architecture fitness, release evidence, validation, and closeout. Declare one status owner.

### OpenSpec

[OpenSpec](https://github.com/Fission-AI/OpenSpec) uses change-local proposal, delta specification, design, and task artifacts, then archives accepted deltas into current domain specs. Its [editing guidance](https://openspec.dev/docs/editing-changes) distinguishes refining an existing intent from starting a fundamentally new change.

**Stronger than SAED at:** lightweight brownfield change folders, explicit `ADDED`/`MODIFIED`/`REMOVED` deltas, and merge into current specifications.

**Different from SAED:** a change is a live plan rather than a baselined contract with a required authority/reason amendment for every material change; architecture, exact-release proof, recovery, and outcome states are lighter or external.

**Composition:** reuse OpenSpec folders and deltas; add a baseline reference, material amendment log, rigor route, evidence class, exact-release record, and closeout.

### Kiro Specs

[Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/) connect requirements, design, tasks, implementation, and verification. [Quick Spec](https://kiro.dev/docs/specs/quick-spec/) removes approval gates for well-understood work.

**Stronger than SAED at:** guided managed experience, requirements/design/task generation, integrated execution, and synchronization.

**Different from SAED:** quick versus standard is not the same as consequence/irreversibility routing; in-place refinement does not create SAED's durable amendment-and-authority trail; PR readiness is not exact-release or real-use proof.

**Composition:** keep Kiro as the execution experience and the repository-owned packet as the authority for amendments, evidence classes, and closeout.

### Tessl SDD tile

The [Tessl SDD tile](https://github.com/tesslio/spec-driven-development-tile) links specification clauses directly to implementation targets and tests, then checks drift and conformance.

**Stronger than SAED at:** compact, mechanical requirement-to-test linkage.

**Different from SAED:** it concentrates on functional specification and verification rather than risk routing, architecture continuity, recovery, decision rights, or outcome evidence.

**Composition:** use its links inside a packet when clause-level traceability is worth the maintenance cost.

### BMAD-METHOD

The [BMAD workflow map](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/workflow-map.md) spans analysis, planning, architecture, implementation, review, course correction, and retrospective. Its canonical spec and append-only memory mechanisms cover substantially more agent orchestration than SAED.

**Stronger than SAED at:** broad discovery-to-build workflows, multi-agent roles, execution, and optional specialist modules.

**Different from SAED:** it is a larger AI-method ecosystem; advanced assurance and release controls are modular; breadth can create competing artifact and status authorities if combined without a map.

**Composition:** map one canonical BMAD change record to one packet, decide which owns status, and reuse modules as evidence sources rather than maintaining two editable histories.

### AWS AI-Driven Development Life Cycle

[AWS AI-DLC](https://github.com/awslabs/aidlc-workflows) spans adaptive inception, construction, and operations with human validation at important decisions. Simple work may skip stages; complex work receives requirements, architecture, testing, and approvals.

**Stronger than SAED at:** end-to-end AI-led workflow, adaptive orchestration, platform-ready rules, and explicit operations scope.

**Different from SAED:** AI-DLC is AI-native; SAED is AI-optional. Adaptive stage selection is not the same contract as change rigor plus a proof ceiling.

**Composition:** use AI-DLC for execution and SAED as an assurance/closeout profile only after eliminating duplicate gates.

## Established practices around the niche

| Practice | What it contributes | What SAED adds—and does not replace |
| --- | --- | --- |
| [TDD](https://agilealliance.org/glossary/tdd/) | Red-green-refactor feedback and focused regression protection | Packet scope, architecture, release, and outcome lineage; SAED does not require test-first work |
| [BDD](https://cucumber.io/docs/bdd/) / [ATDD](https://agilealliance.org/glossary/atdd/) | Collaborative examples and executable acceptance behavior | Risk routing, amendment history, architecture delta, release identity, outcome state |
| [Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/) | Small batches, automation, deployability, and runtime feedback | Why/scope/decision lineage and claim ceiling; SAED is not a pipeline |
| [Evolutionary architecture](https://martinfowler.com/articles/evo-arch-forward.html) | Guided incremental change and fitness functions | Change packet, amendment, authority, evidence, and closeout semantics |
| [ADRs](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | Context, alternatives, decision, consequences, supersession | The packet remains the change hub; an ADR is not implementation proof |
| [C4](https://c4model.com/) / [arc42](https://arc42.org/) | Architecture views and description structure | Delivery governance; SAED does not replace architecture notation |
| [Shape Up](https://basecamp.com/shapeup/1.1-chapter-02) | Shaped problems, appetite, boundaries, and circuit breakers | Risk rather than time routing, evidence classes, and architecture lineage |
| [Working Backwards](https://aws.amazon.com/executive-insights/content/product-management-at-amazon/) | Customer problem and intended experience before investment | Delivery inside an authorized project; SAED does not replace discovery |
| [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) | Secure-development practices for integration into an SDLC | A general packet; SAED makes no SSDF conformance claim without a task mapping |
| [SLSA](https://slsa.dev/spec/v1.2/) | Source/build controls and provenance | Intent, correctness, runtime, and outcome; provenance proves none of these alone |
| [OWASP SAMM](https://owaspsamm.org/about/) | Risk-driven assurance maturity | Change-level linkage; SAED does not claim security maturity |

## Where SAED is meaningfully different

### The packet is the governing unit

The packet links problem, outcome, scope, non-goals, invariants, architecture delta, decisions, risks, acceptance, amendments, evidence, release state, and closeout. Those roles may live in existing artifacts; one hub and one declared authority matter more than one physical file.

### Evolution is permitted but leaves a trail

Pure flow-back can hide drift. Pure flow-forward can fragment context. A continuously mutable spec can erase rationale. SAED changes the active contract visibly, then preserves it after acceptance.

### Architecture is a second loop

Every meaningful change assesses the delta. Repeated lessons become current architecture, decisions, project invariants, or executable fitness functions.

### Completion is stratified

SAED asks four separate questions:

1. Is the proposed change coherent and testable?
2. Did the implementation satisfy it?
3. Did the exact release operate and recover?
4. Did the change produce the intended real-use outcome?

A lower answer never implies a higher one.

### Adoption context does not dilute change rigor

One maintainer and a governed organization implement roles differently. They still route the same consequential change by the same risk logic.

## Advantages

- Explicit language for reviewed, verified, operated, and validated states.
- Visible correction of active intent without frozen plans or erased history.
- Lightweight handling for local reversible work and deep recovery controls for consequential work.
- Architecture continuity across feature delivery.
- Tool and AI neutrality.
- Composition with specialist engineering and assurance practices.
- Valid zero-delta closeout when evidence does not justify change.

## Costs and failure modes

- More records than a lightweight issue-to-code path for `L2` and `L3` work.
- Anchoring bias if teams defend the baseline after evidence invalidates it.
- Mini-waterfall behavior if packets become exhaustive future designs.
- Duplicate truth when combined with another spec system carelessly.
- Approval queues and larger batches if every change inherits high-consequence gates.
- Evidence theater when tests do not target actual risk.
- Packet and identifier bloat.
- Emergency friction without a contain-first exception.
- No mature installer, IDE, agent orchestrator, or delivery engine.
- No comparative field proof of benefit.

The anti-bureaucracy rules are therefore part of the method, not optional style advice.

## Strongest countercase

A mature team can compose most intended outcomes from existing practices:

```text
a spec workflow
  + BDD / ATDD and TDD
  + ADRs and architecture views
  + evolutionary fitness functions
  + continuous delivery and observability
  + provenance and secure-development controls
  + release and outcome reviews
```

That composition may provide stronger objective assurance with less ceremony. If SAED adds stale packets, duplicate status, queues, or larger batches without catching meaningful contradictions or unsupported claims, it is a net loss.

SAED's testable hypothesis is narrower: a shared routing, packet, amendment, authority, and evidence vocabulary reduces cross-artifact contradiction at acceptable cost, particularly in mixed human-agent delivery. Comparative pilots must test that claim.

## Practical fit

Use SAED as an overlay when:

- a change crosses architecture, authority, security, privacy, financial, migration, recovery, or consequential integration boundaries;
- several people or agents can silently diverge across artifacts;
- tests, deployment, operational health, and real-world outcome must remain distinct;
- the project must preserve why intent changed;
- existing practices are individually strong but their handoffs contradict.

Prefer a lighter mapped method when:

- work is local, reversible, and adequately governed by an existing issue, focused checks, and review;
- the output is a disposable spike whose result is evidence and a decision;
- an existing method already preserves intent, decisions, architecture, release evidence, and outcome status coherently.

Do not use SAED alone for discovery, portfolio decisions, programming-level test design, CI/CD, deployment automation, observability, incident response, or domain conformance.

## Evidence gaps and research roadmap

| Gap | Decisive next proof |
| --- | --- |
| Cross-domain portability | Publish complete `L2` and `L3` pilots in unlike project types |
| Comparative benefit | Compare packet cost, contradictions found, unsupported claims caught, and resolution time against existing practice |
| Routing reliability | Have independent reviewers classify the same changes and record disagreements |
| Evidence quality | Audit critical acceptance, broken trace links, release identity, recovery, and outcome measures |
| Emergency behavior | Rehearse containment, evidence capture, and permanent remediation |
| Tool composition | Pilot one spec-tool adapter and one repository-native adoption; measure duplicate-truth burden |
| Assurance mapping | Publish explicit, non-claiming task mappings to selected standards |
| Public adoption | Observe an external contributor trial against the verified Apache-2.0 release |

Publish negative and zero-delta findings.

## Primary sources

### Spec-driven and agentic systems

- GitHub Spec Kit: [overview](https://github.github.com/spec-kit/index.html), [workflow](https://github.github.com/spec-kit/quickstart.html), [SDD concept](https://github.github.com/spec-kit/concepts/sdd.html), [persistence models](https://github.github.com/spec-kit/concepts/spec-persistence.html), [repository](https://github.com/github/spec-kit).
- OpenSpec: [repository](https://github.com/Fission-AI/OpenSpec), [getting started](https://openspec.dev/docs/getting-started), [editing changes](https://openspec.dev/docs/editing-changes), [reviewing changes](https://openspec.dev/docs/reviewing-changes).
- Kiro: [Specs](https://kiro.dev/docs/specs/), [Feature Specs](https://kiro.dev/docs/specs/feature-specs/), [Quick Spec](https://kiro.dev/docs/specs/quick-spec/), [repository](https://github.com/kirodotdev/Kiro).
- Tessl: [official guide](https://docs.tessl.io/use/spec-driven-development-with-tessl), [repository](https://github.com/tesslio/spec-driven-development-tile).
- BMAD-METHOD: [repository](https://github.com/bmad-code-org/BMAD-METHOD), [workflow map](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/workflow-map.md), [`bmad-spec`](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/src/bmm-skills/plan/bmad-spec/SKILL.md), [architecture workflow](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/src/bmm-skills/plan/bmad-architecture/SKILL.md), [course correction](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/src/bmm-skills/ship/bmad-correct-course/SKILL.md).
- AWS AI-DLC: [repository](https://github.com/awslabs/aidlc-workflows), [version 2 branch](https://github.com/awslabs/aidlc-workflows/tree/v2), [introduction](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/), [worked lifecycle](https://aws.amazon.com/blogs/devops/building-with-ai-dlc-using-amazon-q-developer/).

### Engineering, architecture, delivery, and assurance

- [Agile Alliance TDD](https://agilealliance.org/glossary/tdd/), [Cucumber BDD](https://cucumber.io/docs/bdd/), [Agile Alliance ATDD](https://agilealliance.org/glossary/atdd/).
- [Continuous Delivery principles](https://continuousdelivery.com/principles/), [DORA continuous delivery](https://dora.dev/capabilities/continuous-delivery/), [DORA metrics](https://dora.dev/guides/dora-metrics/).
- [Evolutionary architecture](https://martinfowler.com/articles/evo-arch-forward.html), [fitness functions](https://martinfowler.com/articles/fitness-functions-data-products.html), [C4](https://c4model.com/), [arc42](https://arc42.org/), [AWS ADR guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html).
- [Shape Up](https://basecamp.com/shapeup/1.1-chapter-02), [Working Backwards](https://aws.amazon.com/executive-insights/content/product-management-at-amazon/).
- [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final), [SLSA 1.2](https://slsa.dev/spec/v1.2/), [OWASP SAMM](https://owaspsamm.org/about/).

## Conclusion

SAED occupies a narrow space between spec-driven construction and delivery assurance. Its honest reason to exist is boundary discipline: one routed packet, visible evolution, architecture feedback, and no claim stronger than evidence. Its honest reason not to exist in a project is equally clear: if existing practices already create that discipline, another named layer is unnecessary.
