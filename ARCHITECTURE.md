# Architecture

## Purpose

This repository owns the portable SAED methodology, neutral adoption profile, reusable packet templates, comparative context, and dependency-free distribution checks.

It does not own any adopter's project state, populated profile, packets, code, release evidence, outcomes, or adapters.

## Context

```mermaid
flowchart TB
    Method["SAED working standard"] --> Base["saed-standalone base profile"]
    Base --> Local["Adopter-owned local profile"]
    Local --> Packet["Adopter-owned change packet"]
    Packet --> Code["Implementation and verification"]
    Code --> Release["Release and operational evidence"]
    Release --> Outcome["Outcome evidence"]
    Outcome --> Learning["Local learning"]
    Learning --> Proposal["Portable method proposal"]
    Proposal --> Method

    Optional["Optional external tools"] -. "stable references" .-> Packet
    Packet -. "stable references" .-> Optional
```

## Canonical domains

| Domain | Authority | Boundary |
| --- | --- | --- |
| Portable method | `DEVELOPMENT_METHODOLOGY.md` | Project-specific controls and execution machinery stay in adopting repositories |
| Public orientation | `README.md` and `docs/` | Explanatory text cannot override the normative method |
| Portable base profile | `profiles/saed-standalone.yaml` | A project copies or derives a local profile and then owns it |
| Packet formats | `templates/` | Filled packets become adopter-owned records |
| Optional interface semantics | `docs/INTEGRATION_INTERFACES.md` | Adapter code and external lifecycle state remain external |
| Comparative claims | `docs/COMPARISON_BRIEF.md` and `docs/evidence/` | Positioning is not performance proof |
| Future work | `ROADMAP.md` | Completed work moves to `CHANGELOG.md` |
| Distribution contract | Tagged `release/publication-manifest.json`, current `release/mainline-allowlist.json`, and `scripts/` | Structural validation cannot prove publication or adoption |

## Repository flow

```mermaid
flowchart LR
    Need["Observed method gap"] --> Route["Route L1, L2, or L3"]
    Route --> Packet["Baseline method-change packet"]
    Packet --> Edit["Edit canonical source"]
    Edit --> Check["Run distribution checks"]
    Check --> Review["Compatibility and evidence review"]
    Review --> Version["Version and migration note"]
    Version --> Pilot["Adoption pilot"]
    Pilot --> Decision["Keep, amend, or revert"]
```

Method rules change only from observed failure, repeated need, or evidence-backed simplification. A comprehensive draft is not adoption evidence.

## Extension model

An adopter can extend SAED through:

- a local profile that strengthens routing, evidence, retention, or decision rights;
- mapped existing artifacts rather than renamed duplicates;
- project-specific fitness functions;
- adapters for upstream intake, execution, CI/CD, operations, validation, or registry systems;
- execution adapters that materialize bounded lanes, typed receipts, and integration without taking packet authority;
- specialist standard mappings.

Extensions must preserve standalone operability, version pins, explicit authority, visible amendments, and the proof ceiling.

## Invariants

- One canonical owner exists for each truth.
- Change rigor, adoption context, and delivery posture remain independent.
- Parallel lanes inherit one parent authority and prove only their bounded result;
  one integrator owns convergence and combined-candidate evidence.
- Active packets change materially only through visible amendments.
- Accepted packets are historical.
- Current architecture reflects verified implementation.
- Local verification, release operation, outcome validation, rights, and publication are separate claims.
- Public examples remain neutral and contain no private topology or local identifiers.
- Optional tools do not become hidden dependencies.
- The tagged-release manifest and current mainline allowlist exclude derived,
  local, and private artifacts.

## Failure and recovery

- A missing required artifact, broken relative link, version mismatch, invalid manifest, or private identifier fails local validation.
- A new integration that creates duplicate truth is removed or revised before release.
- A profile upgrade that breaks an adopter is not automatic; the adopter remains pinned until it records a migration.
- Missing hosted, runtime, adoption, rights, or publication evidence remains visible rather than inferred.
- A tagged distribution can be reconstructed from the publication manifest at
  that tag and the tagged source. Unreleased mainline uses its own exact
  allowlist so later files are not attributed to the historical release.
