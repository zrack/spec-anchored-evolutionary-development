# Spec-Anchored Evolutionary Development

## A bounded, evidence-gated method for evolving software safely

**Version:** 1.4
**Status:** Unreleased working candidate
**Profile:** `saed-standalone`
**Formalized:** 2026-08-02
**Portability:** Tool-, language-, team-size-, and domain-independent

## Executive summary

Spec-Anchored Evolutionary Development (SAED) is a method for turning an authorized need into a verified, observable, and eventually validated software outcome without freezing learning or allowing implementation to rewrite history.

Every meaningful change begins with a bounded packet. The packet states the outcome, scope, non-goals, invariants, acceptance criteria, architecture delta, risks, authority boundary, and evidence plan at the minimum rigor the change requires. Its delivery posture limits the evidence and completion claim appropriate now without weakening consequence-based controls. One work-package authorization normally covers its reversible local implementation, focused verification, repair, documentation, and ordinary commit steps. Bounded parallel lanes may inherit that parent authority; they return evidence to one integrator and do not become separate decision owners. Material discoveries change the active contract through visible amendments; routine findings inside that contract do not require a new packet or approval turn. Accepted packets become historical records. Current architecture is updated from verified implementation, not forecast. Technical verification, operational proof, and outcome validation remain separate claims.

In one sentence:

> Specify the intent, evolve the design in bounded slices, preserve material decisions, and make no claim stronger than the evidence.

SAED combines four disciplines:

1. **Spec anchoring:** intent and acceptance remain a durable reference after implementation.
2. **Evolutionary architecture:** features teach the architecture while project-wide qualities remain protected.
3. **Risk-proportional rigor:** reversible work stays light; consequential work earns deeper review and recovery controls.
4. **Evidence-gated delivery:** the evidence available sets the ceiling on the completion claim.

SAED is a synthesis. Specifications, incremental delivery, architecture decisions, fitness functions, traceability, and outcome measurement all have established precedents. The method's contribution is the operating contract that connects them while preserving their different authorities.

## Scope and boundary

### What SAED governs

- Routing a proposed software change by risk and irreversibility.
- Establishing a bounded, reviewable change contract.
- Assessing and reconciling architecture impact.
- Preserving material learning during implementation.
- Mapping acceptance and risks to evidence.
- Setting an exploration, alpha, beta, or operational delivery posture and its proof ceiling.
- Preserving packet authority and convergence when work executes in parallel lanes.
- Separating local verification, release operation, and real-use validation.
- Closing or continuing the change with an honest state.

### What SAED does not govern by itself

- Which opportunity should receive funding, staff, or a repository.
- Product discovery, market validation, or portfolio prioritization.
- Programming technique, task tracking, or iteration cadence.
- Source control, CI/CD, deployment, observability, or incident tooling.
- Security, privacy, accessibility, legal, financial, safety, or regulatory conformance.
- Authorization to deploy, spend, contact, publish, delete, migrate, or accept risk.

These concerns may supply inputs, controls, or evidence. They do not become SAED merely because a packet links to them.

### Project entry boundary

SAED begins inside an authorized project or repository. Before the first packet, establish at minimum:

- a stable project identity;
- an accountable outcome owner;
- the reason the project is authorized to proceed;
- the canonical repository or equivalent working boundary;
- the adopted methodology and profile versions;
- any separate external-action authorities that apply.

The entry decision may be one sentence in a small project or a formal record in a governed organization. Repository creation is not blanket authorization to implement, deploy, spend, publish, or expand scope.

## The minimum standalone loop

A complete SAED implementation requires no named external platform.

```text
authorized need
  → choose change rigor and delivery posture
  → baseline a bounded packet
  → implement a verifiable slice
  → gather and classify evidence
  → converge intent, code, tests, architecture, and docs
  → release and observe when separately authorized
  → validate the outcome
  → accept, amend, defer, abandon, or continue
```

The smallest acceptable installation has:

1. One place that owns the active packet.
2. One accountable decision owner, even when one person holds all roles.
3. A rigor decision and delivery posture with reasons.
4. Acceptance criteria and a reversal path.
5. Evidence appropriate to the routed risk.
6. A visible record of material changes to intent.
7. A closeout state and continuation point.
8. One explicit work-package authority boundary that distinguishes included
   local delivery steps from separately gated consequential actions.

Everything else is an implementation choice or domain-specific strengthening.

## Three independent classification dimensions

SAED classifies the change, the adopter, and the current delivery claim separately.

### Axis A: change rigor

| Value | Name | Governing question |
| --- | --- | --- |
| `L1` | Bounded change | Can a localized, reversible change be proved safely with focused evidence? |
| `L2` | Feature | Can a meaningful capability be delivered in coherent slices inside known authority and architecture? |
| `L3` | Structural / high-risk change | Can the system, its authority, and its recovery be changed safely and demonstrated? |

Rigor is selected per change from consequence, irreversibility, uncertainty, and blast radius. It is not derived from line count or team size.

### Axis B: adoption context

| Value | Typical implementation | Governing question |
| --- | --- | --- |
| `independent` | One maintainer, repository files, logical role hats | How can one accountable person keep intent, evidence, and authority explicit? |
| `team` | Shared review, pull requests, named packet and evidence owners | How will collaborators prevent duplicate truth and silent decisions? |
| `governed` | Formal decision rights, separated duties, policy mappings, durable audit records | How will organizational controls strengthen rather than distort the packet? |

Adoption context is not a maturity score. An independent maintainer can route an `L3` migration. A governed organization can route a spelling fix as `L1`. Context may strengthen review or retention, but it must never lower the rigor required by the change.

### Dimension C: delivery posture

| Value | Intended boundary | Governing question |
| --- | --- | --- |
| `exploration` | Disposable learning with no release or compatibility promise | What can be learned safely before committing to a durable solution? |
| `alpha` | A smallest usable slice in a controlled, reversible boundary | What is the least evidence needed to demonstrate this slice without overstating readiness? |
| `beta` | Representative use with growing compatibility and operational obligations | What must be demonstrated before broader use or promotion? |
| `operational` | Supported release with applicable recovery, observation, and outcome obligations | What evidence supports operation and the claims made to real users or operators? |

Delivery posture is a proof-and-readiness boundary, not a safety waiver. An
`alpha` change involving real credentials, sensitive or live data, money,
destructive migration, public release, or another consequential boundary still
routes to the rigor that consequence requires. A posture may defer evidence that
is genuinely inapplicable to the current claim; it may not relabel missing
required evidence as complete.

### Classification record

Every packet records all three values:

```yaml
method: saed
method_version: "1.4"
profile: saed-standalone
adoption_context: independent
change_rigor: L2
delivery_posture: alpha
routing_reason: "Introduces a controlled, rebuildable workflow with no live data or release claim."
```

## The two-loop operating model

SAED runs a change loop and an architecture loop.

```mermaid
flowchart LR
    Need["Need or risk"] --> Route["Route rigor"]
    Route --> Specify["Specify bounded intent"]
    Specify --> Delta["Assess architecture delta"]
    Delta --> Slice["Implement a slice"]
    Slice --> Verify["Verify and gather evidence"]
    Verify --> Converge["Converge records"]
    Converge --> Release["Release and observe"]
    Release --> Validate["Validate outcome"]
    Validate --> Need

    Constitution["Project invariants"] --> Specify
    Constitution --> Delta
    Delta --> Decisions["Decisions and fitness functions"]
    Decisions --> Current["Current architecture"]
    Verify --> Current
    Current --> Delta
```

The **change loop** turns a need into a bounded result. The **architecture loop** protects system-wide invariants and converts repeated learning into current architecture, decisions, or executable fitness functions.

Feature work without the architecture loop accumulates locally reasonable contradictions. Architecture work without the change loop becomes detached from demonstrated needs.

## Core principles

### 1. Start with the outcome

Describe what should become possible, safer, faster, clearer, or more trustworthy before committing to a requested interface or implementation.

### 2. Use the minimum adequate rigor

Process cost must be proportional to consequence, irreversibility, and uncertainty. Rigor exists to improve decisions and evidence, not to maximize documents.

### 3. Treat the packet as a bounded change contract

The packet authorizes the defined outcome and scope at its stated authority
level. Unless the packet says otherwise, authorization to build a bounded,
reversible local work package includes its normal planning, implementation,
focused tests, in-scope repair, documentation, staging, and ordinary local
commit. Do not manufacture a new approval gate for each of those mechanics.

Deployment, publication, external contact, spending, credentials, live data,
destructive migration, protected-branch merge, and acceptance of consequential
risk remain separately authorized. A new owner decision is also required when
the outcome, scope, invariant, architecture boundary, risk class, proof ceiling,
or authority boundary materially changes.

### 4. Name each canonical truth

State which artifact or system owns intent, executable behavior, current architecture, release identity, observed operation, and outcome evidence. A cache, generated view, summary, or index must declare its authority and repair path.

### 5. Make the architecture delta explicit

State what changes in boundaries, state, contracts, permissions, transactions, deployment, operations, and system qualities—and what deliberately does not.

### 6. Prefer reversible evolution

Use previews, idempotency, compatibility, feature flags, comparison modes, rebuildability, fallback, backup, and rollback in proportion to risk. Irreversibility is a decision, not an accident.

### 7. Deliver independently verifiable slices

Each slice has a purpose, entry condition, deliverable, evidence, fallback, stopping point, and coherent end state.

### 8. Preserve behavior before retiring paths

Refactors, migrations, and cutovers demonstrate contract, data, security, and operational parity before old behavior is removed.

### 9. Let learning change active intent visibly

Material discoveries amend the active packet with the reason, authority, affected IDs, and consequences. Do not rewrite the record until it appears to have predicted the result.

### 10. Separate planned, implemented, operated, validated, and historical truth

Different artifacts have different jobs. No status label or dashboard may silently merge those states.

### 11. Make claims no stronger than evidence

Tests do not prove deployment. Deployment health does not prove user value. Confidence language does not repair missing proof.

### 12. Close the loop

Reconcile the packet, implementation, tests, architecture, operations, documentation, and remaining validation. A well-supported zero-delta decision is a legitimate closeout.

## Three levels of change rigor

Choose the lowest level that fully governs the change. Escalate whenever new scope or risk appears. Never remain at a lower level merely because work has started.

### L1: bounded change

Use `L1` when all are true:

- behavior is localized and readily reversible;
- no canonical data authority changes;
- no durable public contract, schema, authorization, privacy, financial, compliance, destructive, infrastructure, or consequential external-provider boundary changes;
- the blast radius is understood and contained.

The record may live in an issue, pull request, commit context, or short file. It contains:

- intended outcome, scope, and non-goals;
- affected area;
- two to five acceptance checks;
- primary risk and reversal path;
- focused verification plan.

Exit requires acceptance evidence, relevant regression checks, no hidden scope expansion, and documentation updated where present truth changed.

### L2: feature

Use `L2` for a meaningful capability inside established architectural and authority boundaries. Common triggers include:

- a new user or operator workflow;
- a new endpoint, persistent state, feature flag, or bounded integration;
- work across modules or surfaces;
- important product, business-rule, or usability decisions;
- more than one independently useful delivery slice;
- technical shipment that will remain open for real-use validation.

The feature packet contains:

- stable ID, status, owners, baseline, dependencies, and supersession links;
- problem, current state, outcome, scope, non-goals, assumptions, and constraints;
- scenarios, invariants, requirements, and acceptance criteria;
- architecture delta and affected domains;
- bounded slices with entry, evidence, fallback, and stop points;
- verification, rollout, reversal, observation, and validation plans;
- open decisions, amendments, traceability, and closeout.

Exit requires evidence for every critical criterion, explicit handling of unresolved questions, current architecture and documentation reconciliation, and agreement among the packet, status owner, release record, and archive.

### L3: structural / high-risk change

Any one of these normally routes to `L3`:

- authentication, authorization, tenancy, security, privacy, or public-data exposure;
- financial, accounting, legal, compliance, retention, or audit truth;
- migration, backfill, destructive change, or canonical ownership change for
  existing or preservation-obligated data;
- consequential payment, identity, market, infrastructure, or external-provider contract;
- shared, persistent, or live deployment topology, storage, database, worker,
  or release mechanism with dependents, credentials, external cost, or recovery
  obligations;
- shared architectural decomposition or cross-domain state with established dependents;
- irreversible or high-blast-radius operation;
- performance, reliability, or safety criticality with explicit budgets or objectives.

An `L3` packet includes all `L2` content plus, as relevant:

- architecture decision records for hard-to-reverse choices;
- system, trust, data, transaction, and deployment views;
- threat, privacy, misuse, and failure-mode analysis;
- compatibility, migration, backfill, backup, rollback, restore, or rebuild design;
- observability, budgets, stop conditions, accountable operators, and observation windows;
- staged release, production-faithful rehearsal, or canary plan;
- named decision rights and append-only amendments.

Exit requires no unresolved critical safety or authority decision, complete risk ownership, demonstrated recovery, exact-release attribution, staged and observable rollout, and explicit remaining outcome validation.

### Special routing cases

- **Spike:** time-boxed learning with evidence and a decision; it does not silently become production code.
- **Emergency:** containment may precede a complete record; capture evidence immediately and route permanent remediation normally.
- **Large repetitive change:** may remain `L1` or `L2` when reversible and bounded.
- **Small consequential diff:** remains `L3` when it changes authority, truth, or recovery.
- **Downgrade:** an apparent `L3` trigger may be downgraded only with written rationale before implementation.

A brand-new disposable component, empty rebuildable schema, synthetic dataset,
or local preview may remain `L2` when it has no real users, live or sensitive
data, external authority, compatibility obligation, established dependent,
irreversible effect, or operational claim. The packet records that boundary and
the condition that would force rerouting. The same category of change may become
`L3` after state, users, dependents, or preservation obligations exist.

## Delivery postures and the alpha-light projection

Posture changes packet depth and the claim being pursued; it does not replace
`L1`, `L2`, or `L3`. `exploration` may use the spike route. `alpha` commonly
uses a compact `L2` projection for the first meaningful workflow. `beta` and
`operational` progressively activate the evidence needed for broader use,
compatibility, release, recovery, and outcome claims.

### Alpha-light L2

Use the alpha-light projection only when the work is controlled, bounded, and
readily reset or rebuilt. Its packet contains:

- stable packet identity, delivery posture, accountable owner, and proof ceiling;
- one smallest usable outcome or user hypothesis, scope, and non-goals;
- the critical invariant, consequence triggers, and external-action boundary;
- owned paths and any parallel-lane boundaries;
- two to five observable acceptance checks and the cheapest evidence capable of
  falsifying them;
- reset, rebuild, or reversal path; known gaps; and one continuation condition.

It has two routine decision checkpoints:

1. **Package acceptance:** accept the thin outcome, authority boundary, lane
   ownership, acceptance checks, proof ceiling, and stop conditions.
2. **Integrated alpha checkpoint:** demonstrate the reconciled usable slice,
   run focused checks, record known gaps, and decide to continue, promote,
   reroute, or stop.

Planning, bounded research, implementation, in-scope repair, focused
verification, documentation, staging, and ordinary local commits occur inside
those checkpoints without separate owner gates. Full release, recovery,
operational, outcome, publication, or specialist-assurance evidence may be
recorded as `not applicable to this posture` with a reason when the relevant
boundary is not being crossed. A real consequence or expanded claim activates
the applicable control immediately.

## Delivery lifecycle

### 1. Route

Record `L1`, `L2`, or `L3`, the adoption context, the delivery posture, and why the selected rigor and posture are adequate.

### 2. Frame

Describe the observed problem, affected person or operator, current state, intended outcome, and evidence that would change the decision. Separate observation, inference, hypothesis, and requested solution.

### 3. Specify

Define scope, non-goals, scenarios, invariants, requirements, acceptance criteria, unresolved questions, and authorization boundaries.

### 4. Assess the architecture delta

Evaluate authority, state, boundaries, contracts, security, transactions, system qualities, operations, and recovery. Escalate when the delta is broader than the original route.

### 5. Baseline

Record the reviewed starting contract before meaningful implementation when practical. A baseline makes later learning legible; it is not a freeze.

### 6. Plan bounded slices

For each slice name purpose, entry condition, deliverable, evidence, fallback, stopping point, and dependencies. A slice ends in a coherent state.

### 7. Implement

Build the minimum code and documentation required by the authorized slice. Preserve unrelated work and established boundaries unless the packet explicitly changes them.

### 8. Verify

Demonstrate acceptance and invariant preservation. Start with focused checks, then add regression, migration, performance, security, accessibility, recovery, or operational evidence required by the routed risk.

Place review at the smallest coherent decision boundary. Ordinary second-pass
review is sufficient for familiar, reversible work. Use a fresh-context or
independent reviewer when consequence, unfamiliarity, uncertainty, separation
of duties, or susceptibility to builder assumptions justifies the extra cost.
Review the working behavior and its highest-risk claims, not every intermediate
administrative artifact.

### 9. Converge

Compare packet, decisions, tasks, implementation, tests, current architecture, and documentation. Resolve each contradiction at the artifact that owns the truth. Record specified-versus-shipped differences.

### 10. Release and observe

Release only when separately authorized. Record exact version or commit, environment, rollout decision, recovery path, operator, stop conditions, and observation window appropriate to the risk.

### 11. Validate

Determine whether the released behavior produces the intended outcome in real use. Product validation may remain open after technical shipment. Weak or absent outcome evidence must not authorize expansion automatically.

### 12. Close and learn

Update current architecture, operating guidance, roadmap, release summary, evidence, and packet status. Preserve a continuation condition. Convert repeated local lessons into project rules or fitness functions; propose a portable method change only with evidence that it generalizes.

## Architecture impact protocol

Every `L2` and `L3` packet answers these questions. `L1` answers the relevant subset.

### Authority and state

- What is canonical?
- Who or what may mutate it?
- Does this create a cache, projection, index, import area, or second record?
- How are staleness, drift, duplication, and repair handled?

### Boundaries and dependencies

- Which component or capability owns the behavior?
- Does dependency direction remain clear?
- Is a new abstraction justified by demonstrated pressure?

### Contracts and compatibility

- Which API, schema, event, file, UI, or operator contract changes?
- What remains compatible?
- How are old callers, mixed versions, and partially migrated state handled?

### Security and decision rights

- Which identity, ownership, authorization, privacy, consent, or audit boundary applies?
- Are controls enforced at the authoritative boundary?
- Which decisions require specialized human authority?

### Change and recovery

- Can the change be previewed, replayed, rebuilt, reversed, or rolled back?
- What happens after interruption or partial failure?
- What must be backed up, restored, reconciled, or cleaned up?

### System qualities

- Which performance, reliability, accessibility, operability, maintainability, and cost expectations apply?
- Which need measured baselines or budgets?
- Which degradation states must be visible?

### Documentation

- Which current architecture, diagram, runbook, setup, support, user, roadmap, and release records change?
- Which statements remain planned rather than present?

### Fitness functions

Repeated invariants should become executable checks where practical: dependency rules, authority scopes, contract parity, migration idempotency, restore rehearsal, canonical-versus-derived comparison, performance budgets, accessibility checks, or release identity and rollback checks.

Fitness functions protect decisions after judgment; they do not replace judgment.

## Traceability and change control

### Stable identifiers

Assign identifiers only to material statements that need evidence or decision history:

- `<PROJECT>-<TYPE>-NNN`: repository-unique packet identity;
- `INV-*`: invariant;
- `REQ-*`: requirement;
- `AC-*`: acceptance criterion;
- `DEC-*`: material decision or amendment;
- `RISK-*`: significant risk.

The short families are scoped to one packet. A cross-project reference combines project ID, packet ID, and local ID. Do not number every paragraph.

### Minimum traceability

| ID | Promise or decision | Implementation | Evidence | Status |
| --- | --- | --- | --- | --- |
| `AC-01` | Observable result | File, task, change, or release | Test, inspection, or runtime record | Planned / Passed / Deferred |

Link to evidence instead of copying long logs into the packet.

### Baselines and amendments

- Baseline the reviewed packet before meaningful implementation when practical.
- Preserve original intent and append an amendment for every material change.
- Record date, authority, discovery, decision, reason, affected IDs, and scope/evidence/recovery consequences.
- Correcting wording without changing meaning needs no amendment.
- Once accepted, the packet is historical. Later intent uses a linked follow-on or superseding packet.

### Amendment materiality and candidate lifecycle

An amendment is required when learning changes a decision-relevant promise:
the outcome, scope or non-goals, invariant, critical acceptance criterion,
architecture or data boundary, material risk, recovery strategy, proof ceiling,
or authority. Record the change once in the active packet or one linked
amendment; do not create planning, implementation, acceptance, staging, and
commit successors for the same unchanged decision.

A defect found before the candidate decision boundary is repaired and
reverified inside the authorized work package when the repair stays within
scope and risk. Record the finding in the change or closeout history. The
working candidate remains mutable until it is deliberately presented for a
decision.

An immutable successor is required only when the earlier object has already
served as accepted decision, release, audit, regulatory, or other protected
evidence. Preserve its identity and verdict, then create one successor for the
changed decision. A draft hash or reviewer request does not by itself turn all
working files into permanent evidence.

### Specified versus shipped

Every `L2` and `L3` closeout records what shipped as planned, changed through amendment, was deferred, was abandoned or superseded, and remains in operational or real-use validation.

## Evidence model and proof ceiling

| Evidence class | Question | Examples |
| --- | --- | --- |
| Specification quality | Is the proposed change coherent and testable? | Review, consistency check, architecture analysis |
| Implementation verification | Did the implementation satisfy the stated behavior? | Unit, contract, integration, browser, static, migration, security, performance checks |
| Operational proof | Did the exact release operate and recover in its intended environment? | Release identity, runtime smoke, monitoring, restore, rollback, rehearsal |
| Outcome validation | Did the change solve the intended problem in real use? | Observed use, task completion, interviews, support outcomes, measured signal |

The **proof ceiling** permits a claim only at the highest class directly supported:

- local checks support local verification;
- a hosted test environment supports only the state observed there;
- exact-release runtime evidence supports an operational claim for that environment and window;
- real-user or operator evidence supports outcome validation.

Rights, publication, regulatory, and independent-assurance claims have their own authorities. They are never inferred from technical proof.

### Review boundary and evidence identity

Default evidence identity to the repository commit, reviewed diff, test output,
and linked source artifacts. Add custom manifests, byte-level inventories,
environment-tree identities, or append-only receipts only when the routed risk
requires them. Prefer semantic identities such as runtime version, lockfile,
schema, and protected inputs over volatile host metadata.

Fresh context is a bias-control technique, not an authority state. It can
challenge a candidate, but it cannot authorize implementation, release, or
external action. One strong review of a coherent candidate is normally more
useful than repeated reviews of planning, staging, and bookkeeping steps.

### Zero-delta outcome

Research, comparison, or convergence may show that no change is justified. The result is valid when the evaluated alternative, countercase, missing proof, and condition for continuation are explicit.

## Status model

| Status | Meaning |
| --- | --- |
| Proposed | Need recorded; specification incomplete |
| Clarifying | Material questions or evidence gaps are being resolved |
| Build Ready | Scope, critical decisions, acceptance, and authorization support the next slice |
| Active | An authorized implementation slice is in progress |
| Verifying | Implementation exists; required evidence is incomplete |
| Shipped / Validate | Technical release is complete; outcome validation remains open |
| Accepted | Required technical and outcome evidence is satisfied for the defined scope |
| Deferred | Intentionally postponed with a resumption condition |
| Superseded | Replaced by a linked record |
| Abandoned | Will not proceed; reason preserved |
| Archived | Historical; not the active contract |

The normal path is:

```text
Proposed → Clarifying → Build Ready → Active → Verifying
         → Shipped / Validate → Accepted → Archived
```

Work may move backward when evidence or risk invalidates a gate. `Deferred`, `Superseded`, and `Abandoned` may be entered when the reason and continuation or replacement are recorded. `Archived` describes document lifecycle; it does not prove validation.

One project artifact owns authoritative packet status. Indexes and dashboards derive from or reconcile against it.

## Roles and decision rights

Roles are logical responsibilities. One person may hold every role in an independent project, and one accountable owner may coordinate several bounded workers or agents.

| Role | Responsibility |
| --- | --- |
| Outcome owner | Problem, priority, tradeoffs, and validation standard |
| Spec steward | Packet, traceability, amendments, and closeout |
| Architecture authority | System impact, invariants, boundaries, and hard-to-reverse decisions |
| Implementer or lane worker | Authorized slice or lane and reported discoveries |
| Evidence reviewer | Whether proof supports the claimed state |
| Integrator | Dependency order, reconciliation, combined candidate, and integrated evidence |
| Operator or domain authority | Specialized release, recovery, security, financial, legal, or production decisions |

Planning is not implementation authorization. Implementation is not deployment authorization. Deployment is not publication, spending, contact, destructive cleanup, or expansion authorization.

## Parallel delivery and convergence

Accountability is singular where a decision requires one owner; execution need
not be sequential. A parent packet may fan out bounded child lanes when doing so
reduces elapsed time or improves independent inquiry without creating competing
truth.

Each lane records:

- lane ID and parent packet ID;
- objective and expected output;
- pinned input or base revision;
- dependencies and owned paths or read-only scope;
- permission as `read-only` or `isolated-write`;
- lane-local acceptance check and evidence to return;
- stop, cancellation, and escalation conditions;
- result, discoveries, residual risk, and continuation in a typed receipt.

Parallel execution follows these rules:

1. Child lanes inherit the parent outcome, invariants, proof ceiling, and
   authority boundary. They do not each open a full SAED packet.
2. Read-only lanes may share a working boundary. Concurrent modifying lanes use
   isolated workspaces and non-overlapping mutable paths unless one declared
   integrator owns the shared edit.
3. A shared invariant, interface, architecture assumption, risk class, or
   authority boundary that changes makes affected lane results stale and returns
   the decision to the parent packet.
4. Lane completion is evidence, not merge, deployment, publication, spending,
   contact, or risk-acceptance authority.
5. One named integrator reduces the lane receipts, resolves conflicts at the
   canonical owner, and produces one coherent candidate.
6. Verification evaluates the integrated candidate and its highest-risk claims;
   successful isolated lanes do not prove combined behavior.
7. Closeout records the integrated result, discarded or stale lane output, and
   remaining validation. Prompts, hidden reasoning, credentials, and raw private
   context are not required receipts.

Tools may implement lanes as tasks, agents, branches, worktrees, queues, or
human assignments. SAED owns the semantics above, not the scheduling machinery.

## Artifact ownership

| Artifact role | Owns |
| --- | --- |
| Project constitution | Durable principles and non-negotiable invariants |
| Roadmap | Future uncertainty, sequence, and deferral |
| Change packet | Intent, scope, architecture delta, acceptance, amendments, and closeout |
| Architecture decision | One significant choice, alternatives, and consequences |
| Slice or task plan | Ordered work, dependencies, evidence, and stopping points |
| Evidence record | Commands, results, release identity, exceptions, and observations |
| Current architecture | Verified present-tense structure and contracts |
| Changelog or release notes | Concise shipped outcomes |
| Archive | Historical accepted, superseded, abandoned, or deferred context |

Projects may use any filenames or tools. Preserve the ownership boundaries even when roles share one file.

## Adoption contexts

### Independent

- Use one repository issue or Markdown packet as the hub.
- Hold roles as named hats and note when changing hats for consequential decisions.
- Request an independent review when the risk, uncertainty, or irreversible consequence exceeds one person's evidence.
- Keep automation small: link checks, test commands, status checks, and release identity may be enough.

### Team

- Name the packet owner, evidence reviewer, and architecture decision authority.
- Use pull-request or equivalent review for baselines, material amendments, and closeout.
- Declare which tracker or artifact owns status.
- Automate traceability and stale-state warnings only after the team trusts the mapping.

### Governed

- Map required organizational policies and controls to packet requirements and evidence.
- Preserve separation of duties where the consequence warrants it.
- Record retention, audit, access, and exception rules in the adoption profile.
- Keep lifecycle and policy statuses separate from SAED packet status.
- Avoid making all work inherit the heaviest gate; route each change by actual risk.

## Adoption profile

Every adopting project pins:

- `method_version` and profile ID;
- adoption context;
- delivery posture and its proof ceiling;
- canonical domain truths and non-negotiable invariants;
- local `L1`, `L2`, and `L3` examples;
- artifact paths and status owner;
- fitness functions and evidence ladder;
- release, recovery, observation, and validation expectations;
- decision rights and external-action gates;
- the parallel-lane and integration policy when concurrent delivery is used.

The public base profile is `saed-standalone`. A local profile may strengthen the method. It must not conceal an `L3` trigger, weaken the proof ceiling, redefine evidence into confidence, or replace amendments with retrospective rewriting.

Method upgrades are explicit and preview-first. Active packets retain their original version unless a recorded decision migrates them.

## Optional integration interfaces

SAED may accept references from an upstream intake or project-authorization process, use a specification or implementation system, gather proof from CI/CD and operations, and export a compact outcome reference to a registry or portfolio view.

Every integration must preserve:

1. stable identifiers rather than copied mutable state;
2. one authority for each truth;
3. explicit version and compatibility behavior;
4. fail-closed handling of missing or stale evidence;
5. separate authorization for external actions;
6. standalone operability when the integration is absent.

The portable interface model is defined in `docs/INTEGRATION_INTERFACES.md`. No interface is required to adopt SAED.

## Anti-bureaucracy rules

- Route by risk, not diff size or organizational rank.
- Keep one packet hub; link evidence instead of duplicating it.
- Higher levels inherit lower-level content.
- Assign IDs only to decision-relevant claims.
- Reuse valid evidence with source and verification date.
- Automate completeness and consistency, not design judgment.
- Introduce new checks as warnings before blocking when practical.
- Time-box spikes and retain only decision-relevant output.
- Do not backfill history to create an appearance of compliance.
- Split a packet when sections have different owners or lifecycles, not because a template is long.
- Let bounded lanes inherit one parent packet; do not create a full packet or owner gate per agent task.
- No artifact may conceal missing authorization, evidence, or critical risk.
- One authorized work package should reach working behavior before spawning
  successor governance artifacts, unless an actual safety or authority blocker
  prevents implementation.
- Do not split planning, implementation, verification, repair, staging, and an
  ordinary local commit into separate owner decisions when scope and risk are
  unchanged.
- If process artifacts or approval turns are growing while no user-visible
  behavior, risk reduction, or decision quality improves, stop, consolidate
  the record, and reroute the work at lower ceremony or higher explicit risk.

## Common failure modes

### Retrospective specification

The packet is rewritten after implementation until it appears predictive.

**Control:** baseline and preserve material amendments plus specified-versus-shipped closeout.

### Mini-waterfall

The packet designs a distant complete system and postpones feedback.

**Control:** thin coherent slices, exposed hypotheses, time-boxed spikes, and review of working behavior.

### Brief bloat

One packet becomes an encyclopedia for a subsystem.

**Control:** keep it as the change hub; move present-state architecture, operations, and future work to their owners.

### Duplicate truth

The packet, tracker, architecture, tests, and release notes disagree.

**Control:** declare authority and reconcile at closeout.

### Verification theater

Large test counts or checklists substitute for evidence of the actual risk.

**Control:** map each critical criterion and risk to evidence capable of falsifying it.

### Gate multiplication

Every local mechanic becomes a separately frozen packet, fresh review, owner
acceptance, authorization receipt, and successor even though outcome, scope,
risk, and authority have not changed. Delivery stops while governance continues
to generate internally consistent evidence about itself.

**Control:** authorize one coherent work package, keep the candidate mutable
until its decision boundary, repair in-scope findings without new authority,
and reserve separate gates for material contract changes or consequential
external actions.

### Agent fan-out without convergence

Several workers complete plausible local tasks from stale or conflicting
assumptions, and their receipts are treated as a finished product.

**Control:** pin lane inputs, assign non-overlapping ownership, invalidate stale
results when shared assumptions change, reduce through one integrator, and
verify the combined candidate.

### Architecture by feature

Each change is locally sensible while the whole system duplicates state, concepts, or controls.

**Control:** architecture-impact review and recurring convergence into invariants and fitness functions.

### AI-generated certainty

Generated packets contain invented facts, implied authorization, or vague acceptance.

**Control:** source inspection, explicit uncertainty, human decision rights, and evidence-bearing criteria. SAED remains executable without AI.

## Versioning the methodology

Changes to SAED follow SAED:

- editorial clarification requires review;
- a required field, status, rigor trigger, or blocking gate is an `L2` methodology change;
- decision rights, evidence authority, release controls, or completion meaning are an `L3` methodology change;
- additional rigor needs an observed failure or repeated need;
- ceremony without improved decisions or evidence should be removed.

### Version history

| Version | Date | Change |
| --- | --- | --- |
| 1.4 candidate | 2026-08-25 | Added delivery posture, an alpha-light L2 projection, consequence-qualified greenfield routing, and a tool-neutral parallel-lane and convergence contract. |
| 1.3 | 2026-08-07 | Made work-package authority cover normal reversible local delivery, defined amendment materiality and candidate mutability, placed fresh review at coherent risk-based decision boundaries, and added controls against gate multiplication. |
| 1.2 | 2026-08-02 | Made standalone adoption the canonical public boundary; separated change rigor from independent/team/governed adoption context; defined the minimum standalone loop and generic optional interfaces. |
| 1.1 | 2026-08-02 | Added the project-entry boundary, release observation, status transitions, versioned adoption profiles, and public-example sanitation. |
| 1.0 | 2026-08-02 | Formalized three rigor levels, architecture-impact controls, traceability, evidence classes, lifecycle states, and reusable packets. |
