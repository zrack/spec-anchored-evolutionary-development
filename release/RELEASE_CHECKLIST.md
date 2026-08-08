# Release checklist

## Local source gate

- [x] `python3 scripts/run_checks.py` passes.
- [x] At release, the publication manifest exactly matched the `v1.3.0` tagged
  tree. The mainline allowlist records the same release inventory.
- [x] All public Markdown links resolve locally or use an explicit external URL.
- [x] Examples contain no personal names, private topology, credentials, or machine paths.
- [x] Method, profile, changelog, status, and tag versions agree.
- [x] Comparison claims stay inside the evidence boundary.
- [x] Root `LICENSE` matches the official unmodified Apache-2.0 text and the
  validator's pinned SHA-256 digest.
- [x] Manifest rights metadata states whole-repository Apache-2.0 scope,
  Section 5 inbound terms, no `NOTICE`, no per-file headers, and no trademark
  grant.
- [x] No new material requires a `NOTICE` file or a separate third-party rights
  record.

## Hosted source gate

- [x] Default branch is `main`.
- [x] Hosted `main` matches the locally validated source commit at release.
- [x] Required hosted checks pass on that commit.
- [x] Repository visibility and canonical URL are observed directly.
- [x] Tag `v1.3.0` resolves to the intended source commit.
- [x] The tagged archive contains only files on the publication allowlist.
- [x] The hosted release commit and tagged archive contain the exact validated
  `LICENSE` file.

## Claim gate

- [x] “Published” is used only after hosted repository evidence exists.
- [x] “Released” identifies tag `v1.3.0`; the direct external receipt identifies
  the exact source commit and annotated tag object.
- [x] “Licensed” describes this source's Apache-2.0 terms separately from
  publication, adoption, and effectiveness.
- [x] “Adopted” requires external adopter evidence.
- [x] Effectiveness claims require comparative field evidence.

## Continuation

Recheck hosted publication evidence before adoption, then record the first
external walkthrough, comparison revalidation, or method pilot. The tag is not
proof of adoption or effectiveness.
