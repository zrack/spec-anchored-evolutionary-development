# Spec-Anchored Evolutionary Development

Spec-Anchored Evolutionary Development (SAED) is a standalone, tool-independent method for evolving software from explicit intent without freezing learning or overstating completion.

Its operating rule is simple:

> Specify the intent, evolve the design in bounded slices, preserve material decisions, and make no claim stronger than the evidence.

SAED can be used by one maintainer, a collaborating team, or an organization with formal governance. It does not require an enterprise architecture program, a portfolio system, a particular project generator, or an AI coding tool.

## The minimum standalone loop

```mermaid
flowchart LR
    Need["Authorized need"] --> Route["Choose rigor L1, L2, or L3"]
    Route --> Packet["Baseline a bounded change packet"]
    Packet --> Build["Implement a verifiable slice"]
    Build --> Evidence["Verify and classify evidence"]
    Evidence --> Converge["Converge spec, code, tests, and docs"]
    Converge --> Release["Release and observe when authorized"]
    Release --> Outcome["Validate the outcome"]
    Outcome --> Continue["Accept, amend, defer, or continue"]
```

You need only:

- an authorized project or repository;
- one canonical change packet;
- an explicit rigor decision;
- acceptance evidence appropriate to the risk;
- a visible record of material learning;
- a truthful closeout and continuation point.

Start with the [10-minute quickstart](docs/QUICKSTART.md). The full rules live in the [normative methodology](DEVELOPMENT_METHODOLOGY.md).

## Two independent axes

SAED separates the consequence of a **change** from the operating context of the **adopter**.

| Axis | Values | Decides |
| --- | --- | --- |
| Change rigor | `L1`, `L2`, `L3` | How much specification, review, recovery, and evidence this change needs |
| Adoption context | `independent`, `team`, `governed` | How roles, approvals, storage, and automation are implemented |

The axes do not form a maturity ladder. A solo maintainer can have an `L3` change. A governed organization can use `L1` for a local reversible edit. Adoption context never lowers the rigor required by the change.

## What makes SAED different

Many spec-driven workflows organize the path from requirements to code. SAED focuses on the longer-lived control contract around that work:

- one risk-routed change packet is the governing hub;
- active intent can change, but material learning leaves an amendment trail;
- accepted packets become history rather than silently mutable documentation;
- a feature loop is coupled to a continuing architecture loop;
- verification, exact-release operation, and real-use outcome are different claims;
- optional tools and external systems keep their own authority.

This does not make SAED a replacement for TDD, BDD, continuous delivery, architecture description, security standards, incident response, product discovery, or portfolio management. It composes with them. See [the comparison brief](docs/COMPARISON_BRIEF.md) and [SDLC / framework fit](docs/FRAMEWORK_FIT.md).

## Choose a starting level

| Level | Use when | Minimum record |
| --- | --- | --- |
| `L1` — bounded change | Local, reversible work inside established authority and architecture | Outcome, scope, risk, reversal, acceptance, focused proof |
| `L2` — feature | A meaningful capability, workflow, state, integration, or multi-slice change | Feature brief, architecture delta, phases, evidence plan, amendments, closeout |
| `L3` — structural / high-risk | Authority, security, privacy, money, canonical data, migration, infrastructure, recovery, or high blast radius changes | L2 packet plus decisions, failure analysis, compatibility, rehearsal, recovery, observation, named approvals |

When uncertain, start with the lowest level that appears adequate and escalate as soon as new risk appears.

## Standalone and integrated adoption

The canonical public profile is [`saed-standalone`](profiles/saed-standalone.yaml), pinned to method version `1.2`.

- **Standalone:** use repository issues or Markdown for packets, the existing test system for verification, and release notes or an operations log for observation.
- **Integrated:** map an upstream intake system, project bootstrapper, spec-to-code tool, CI/CD platform, runtime observability, or portfolio registry through the [generic interfaces](docs/INTEGRATION_INTERFACES.md).

Integration is optional. External tools must not become hidden prerequisites or silently take ownership of SAED packet state.

## Repository map

| Path | Purpose |
| --- | --- |
| [`DEVELOPMENT_METHODOLOGY.md`](DEVELOPMENT_METHODOLOGY.md) | Normative SAED 1.2 working standard |
| [`docs/QUICKSTART.md`](docs/QUICKSTART.md) | Smallest useful adoption loop |
| [`docs/ADOPTION_GUIDE.md`](docs/ADOPTION_GUIDE.md) | Independent, team, and governed adoption |
| [`profiles/`](profiles/) | Neutral portable profile and adoption template |
| [`templates/`](templates/) | L1, L2, L3, amendment, and closeout records |
| [`docs/COMPARISON_BRIEF.md`](docs/COMPARISON_BRIEF.md) | Near-neighbor comparison, pros, cons, and evidence gaps |
| [`docs/FRAMEWORK_FIT.md`](docs/FRAMEWORK_FIT.md) | SDLC, TOGAF, and small-project mapping |
| [`docs/INTEGRATION_INTERFACES.md`](docs/INTEGRATION_INTERFACES.md) | Optional upstream and downstream contracts |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Public repository boundaries and extension model |
| [`scripts/`](scripts/) | Dependency-free distribution validation |

## Status and release boundary

SAED `1.2` is publicly released under source tag
[`v1.2.1`](https://github.com/zrack/spec-anchored-evolutionary-development/tree/v1.2.1).
This patch closes the release-state records without changing the method. Local
validation establishes distribution consistency; exact hosted refs and checks
must still be read directly because an immutable source commit cannot
self-record its own commit, tag-object, or workflow-run identity.

The whole repository is licensed under the [Apache License, Version 2.0](LICENSE). The [license decision](LICENSE_DECISION.md) records the scope, Apache-2.0 Section 5 inbound contribution terms, absence of a `NOTICE` file and per-file headers, and the separate trademark boundary. Publication, licensing, external adoption, and method effectiveness remain separate claims.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), and the [Code of Conduct](CODE_OF_CONDUCT.md). Run:

```bash
python3 scripts/run_checks.py
```

Security-sensitive reports should follow [SECURITY.md](SECURITY.md).
