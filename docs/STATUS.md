# Status

**Published method version:** 1.3
**Mainline method candidate:** 1.4
**Method maturity:** Working standard
**Portable profile:** `saed-standalone`
**Latest tagged source:** `v1.3.0`
**Release state:** Public release
**Mainline state:** Unreleased alpha-light and parallel-delivery candidate
**Current gate:** Prospective alpha-light and parallel-lane pilots in one application and one non-application work package

## Established for this release

- Standalone-first method and minimum loop are documented.
- Change rigor and adoption context are independent contracts.
- Neutral profiles, packet templates, comparison, framework mapping, and optional interfaces are present.
- Distribution validation and sanitation checks are included.
- Apache-2.0 is selected for the whole repository; the root `LICENSE` matches
  the official unmodified text, and Section 5 governs inbound contributions.
- `python3 scripts/run_checks.py` validates the exact mainline allowlist,
  distribution contract, unit suite, and Python syntax.
- The publication manifest records method version `1.3`, source version
  `1.3.0`, tag `v1.3.0`, and `released` status.
- The release procedure verifies the public repository, default branch, tag,
  hosted workflow, tagged archive, and hosted license. Exact OIDs and workflow
  URLs are retained in direct external receipts because embedding them would
  change the immutable source commit they identify.

## Established in 1.3

- The README now provides an adoption-oriented visual overview and direct paths
  to adoption, comparison, and framework-fit guidance.
- `release/mainline-allowlist.json` and `release/publication-manifest.json`
  agree on the exact `v1.3.0` release inventory. The earlier `v1.2.1`
  inventory remains preserved in Git history and ADR-0003 records why tagged
  and changing mainline inventories are kept separate.
- The public status language distinguishes a versioned working standard from a
  published distribution.
- SAED 1.3 defines coherent work-package authority, amendment
  materiality, mutable pre-decision candidates, and risk-based fresh-review
  boundaries. One work-package authorization normally carries reversible local
  work through an ordinary commit; consequential actions remain separately
  authorized.

## Unreleased 1.4 candidate

- Delivery posture is independent from change rigor and adoption context.
- A compact alpha-light `L2` projection uses package acceptance and one
  integrated alpha checkpoint while preserving consequential gates.
- Greenfield infrastructure and schema routing now considers real dependents,
  preservation obligations, external consequence, reversibility, and claim scope.
- Parallel workers or agents inherit one parent packet, return bounded receipts,
  converge through one integrator, and require verification of the combined candidate.
- The historical `v1.3.0` tag and publication manifest remain unchanged.

## Evidence still open

- External contributor or adopter usability.
- Comparative effectiveness or cross-domain portability.
- Operational and outcome evidence from a real adopting project.
- Prospective evidence that alpha-light and parallel lanes reduce delay without
  losing decision-changing findings or reconstructability.

Hosted refs are mutable external facts. Recheck the
[release tag](https://github.com/zrack/spec-anchored-evolutionary-development/tree/v1.3.0),
[Actions history](https://github.com/zrack/spec-anchored-evolutionary-development/actions),
and hosted `LICENSE` before relying on a release pin.

## Continuation point

Run one application and one unlike alpha-light/parallel-delivery pilot. Record
time to first usable slice, owner turns, artifact volume, material findings,
false blockers, lane conflicts, integration rework, and reconstruction burden.
Keep effectiveness claims open until comparative field evidence exists.
