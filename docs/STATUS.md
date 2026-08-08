# Status

**Published method version:** 1.3
**Method maturity:** Working standard
**Portable profile:** `saed-standalone`
**Latest tagged source:** `v1.3.0`
**Release state:** Public release
**Mainline state:** Matches the `v1.3.0` release source
**Current gate:** Prospective review in one application and one non-application work package

## Established for this release

- Standalone-first method and minimum loop are documented.
- Change rigor and adoption context are independent contracts.
- Neutral profiles, packet templates, comparison, framework mapping, and optional interfaces are present.
- Distribution validation and sanitation checks are included.
- Apache-2.0 is selected for the whole repository; the root `LICENSE` matches
  the official unmodified text, and Section 5 governs inbound contributions.
- `python3 scripts/run_checks.py` passes: 52 mainline-allowlisted files, 11 unit
  tests, and Python syntax validation.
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

## Evidence still open

- External contributor or adopter usability.
- Comparative effectiveness or cross-domain portability.
- Operational and outcome evidence from a real adopting project.

Hosted refs are mutable external facts. Recheck the
[release tag](https://github.com/zrack/spec-anchored-evolutionary-development/tree/v1.3.0),
[Actions history](https://github.com/zrack/spec-anchored-evolutionary-development/actions),
and hosted `LICENSE` before relying on a release pin.

## Continuation point

Run the first external adopter walkthrough, record friction and missing
guidance, and keep effectiveness claims open until comparative field evidence
exists.
