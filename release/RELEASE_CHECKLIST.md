# Release checklist

## Local source gate

- [ ] `python3 scripts/run_checks.py` passes.
- [ ] Publication manifest exactly matches the repository allowlist.
- [ ] All public Markdown links resolve locally or use an explicit external URL.
- [ ] Examples contain no personal names, private topology, credentials, or machine paths.
- [ ] Method, profile, changelog, status, and tag versions agree.
- [ ] Comparison claims stay inside the evidence boundary.
- [ ] Root `LICENSE` matches the official unmodified Apache-2.0 text and the
  validator's pinned SHA-256 digest.
- [ ] Manifest rights metadata states whole-repository Apache-2.0 scope,
  Section 5 inbound terms, no `NOTICE`, no per-file headers, and no trademark
  grant.
- [ ] No new material requires a `NOTICE` file or a separate third-party rights
  record.

## Hosted source gate

- [ ] Default branch is `main`.
- [ ] Hosted `main` matches the locally validated source commit.
- [ ] Required hosted checks pass on that commit.
- [ ] Repository visibility and canonical URL are observed directly.
- [ ] Tag `v1.2.0` resolves to the intended source commit.
- [ ] The tagged archive contains only files on the publication allowlist.
- [ ] The hosted release commit and tagged archive contain the exact validated
  `LICENSE` file.

## Claim gate

- [ ] “Published” is used only after hosted repository evidence exists.
- [ ] “Released” identifies the exact tag and commit.
- [ ] “Licensed” describes this source's Apache-2.0 terms without implying that
  a hosted repository, release, or tag has been observed.
- [ ] “Adopted” requires external adopter evidence.
- [ ] Effectiveness claims require comparative field evidence.

## Continuation

Record hosted publication evidence, the next external walkthrough, comparison
revalidation, or method pilot rather than treating the tag as proof of
adoption.
