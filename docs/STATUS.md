# Status

**Published method version:** 1.2
**Unreleased mainline method:** 1.3 candidate
**Method maturity:** Working standard
**Portable profile:** `saed-standalone`
**Latest tagged source:** `v1.2.1`
**Release state:** Public release
**Mainline state:** Unreleased proportional-verification revision
**Current gate:** Prospective review in one application and one non-application work package

## Established for this release

- Standalone-first method and minimum loop are documented.
- Change rigor and adoption context are independent contracts.
- Neutral profiles, packet templates, comparison, framework mapping, and optional interfaces are present.
- Distribution validation and sanitation checks are included.
- Apache-2.0 is selected for the whole repository; the root `LICENSE` matches
  the official unmodified text, and Section 5 governs inbound contributions.
- `python3 scripts/run_checks.py` passes: 50 mainline-allowlisted files, 11 unit
  tests, and Python syntax validation.
- The publication manifest records source version `1.2.1`, tag `v1.2.1`, and
  `released` status without absorbing later mainline-only files.
- The release procedure verifies the public repository, default branch, tag,
  hosted workflow, tagged archive, and hosted license. Exact OIDs and workflow
  URLs are retained in direct external receipts because embedding them would
  change the immutable source commit they identify.

## Unreleased documentation refinement

- The README now provides an adoption-oriented visual overview and direct paths
  to adoption, comparison, and framework-fit guidance.
- `release/mainline-allowlist.json` owns the exact current source inventory;
  `release/publication-manifest.json` remains the historical `v1.2.1` release
  inventory. `ADR-0003` records the boundary and next-release handoff.
- The public status language distinguishes a versioned working standard from a
  published distribution. This changes no normative SAED 1.2 rule.
- The latest tagged source remains `v1.2.1`; consult `CHANGELOG.md` for changes
  on the main branch after that tag.
- Unreleased mainline defines coherent work-package authority, amendment
  materiality, mutable pre-decision candidates, and risk-based fresh-review
  boundaries. The published `v1.2.1` tag and adopting-project pins are
  unchanged.

## Evidence still open

- External contributor or adopter usability.
- Comparative effectiveness or cross-domain portability.
- Operational and outcome evidence from a real adopting project.

Hosted refs are mutable external facts. Recheck the
[release tag](https://github.com/zrack/spec-anchored-evolutionary-development/tree/v1.2.1),
[Actions history](https://github.com/zrack/spec-anchored-evolutionary-development/actions),
and hosted `LICENSE` before relying on a release pin.

## Continuation point

Run the first external adopter walkthrough, record friction and missing
guidance, and keep effectiveness claims open until comparative field evidence
exists.
