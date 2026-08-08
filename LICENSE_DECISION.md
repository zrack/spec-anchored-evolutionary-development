# License decision

**Decision owner:** Methodology Maintainer

**Status:** Accepted

**Decision date:** 2026-08-02

**SPDX identifier:** `Apache-2.0`

## Decision

The Apache License, Version 2.0 applies to the whole Spec-Anchored
Evolutionary Development repository, including methodology text, documentation,
profiles, templates, scripts, tests, and repository configuration. The
unmodified official terms are in [`LICENSE`](LICENSE).

This is one repository-wide license. There is no separate documentation
license, code license, or adopter-specific rights layer.

## Contribution terms

Inbound contributions use Apache-2.0 Section 5. Unless a contributor
explicitly states otherwise, a Contribution intentionally submitted for
inclusion in the Work is submitted under Apache-2.0 without additional terms or
conditions. A separate executed contribution agreement controls only when one
exists. No separate contributor license agreement is required by this project
at this time.

An explicitly different submission is not accepted into the repository unless
the maintainer records a compatible rights basis. Contributors must have the
right to submit their work and must identify third-party material.

## Distribution posture

- The root `LICENSE` file is the single full license copy for the distribution.
- No `NOTICE` file is included because the current repository has no required
  attribution notices or bundled third-party material that calls for one.
- Per-file license headers are not used. The root license and this recorded
  whole-repository scope carry the license statement.
- If future content requires attribution, notice, or different terms, it must
  be reviewed before inclusion and the distribution metadata must change with
  it.

## Trademark boundary

Apache-2.0 Section 6 does not grant permission to use the Licensor's trade
names, trademarks, service marks, or product names except for reasonable and
customary use in describing the origin of the Work. This repository grants no
additional trademark permission and does not claim that a separate trademark
policy has been established.

## Release effect

The rights decision is complete in this source tree and applies to public
release `v1.3.0`. Licensing remains separate from repository visibility,
hosted checks, adoption, and effectiveness. Hosted refs and workflow results
require direct observation; the immutable source does not self-authenticate
those mutable facts.
