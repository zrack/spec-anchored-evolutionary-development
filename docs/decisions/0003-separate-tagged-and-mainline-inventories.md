# Decision: separate tagged-release and mainline inventories

**Decision ID:** `ADR-0003`
**Status:** Accepted
**Date:** 2026-08-03
**Decision authority:** Methodology Maintainer
**Related source release:** `v1.2.1`

## Context

The `v1.2.1` publication manifest records an immutable tagged distribution. A
later README refinement adds source files before the next release. Adding those
files to the historical manifest would make a current local check pass while
falsely attributing them to the older tag.

## Decision

Keep two explicit inventories while mainline is ahead of the latest tag:

- `release/publication-manifest.json` remains scoped to the released tag and
  retains the exact file list present at `v1.2.1`.
- `release/mainline-allowlist.json` owns the exact current source inventory,
  names its base release, and records `unreleased` state.
- Local validation compares the working tree with the mainline allowlist. When
  Git metadata and the pinned tag are available, it also compares the
  historical publication manifest with the tagged tree.

At a later release, the release owner reviews the mainline inventory, creates
the new tag-scoped manifest and release identity, and rebases the mainline
record after publication.

## Alternatives considered

- Add mainline-only files to the `v1.2.1` manifest. Rejected because the
  manifest would no longer describe its named tag.
- Require a new source tag for every documentation edit. Rejected because an
  unreleased branch state is legitimate and should be represented honestly.
- Stop exact-inventory validation between releases. Rejected because sanitation
  and public-boundary checks should continue to cover every current file.

## Consequences

- Tagged release evidence and current local validation remain separate claims.
- Mainline carries one additional inventory file until the next release.
- A checkout without the historical tag can still validate current source; the
  tagged-tree regression check reports only when that evidence is available.
- The next release procedure must promote the reviewed mainline inventory
  without rewriting the old tag's record.

## Review condition

Review this split during the next patch release and after the first external
contributor walkthrough.
