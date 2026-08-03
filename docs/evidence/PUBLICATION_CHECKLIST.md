# Publication evidence

This record keeps the `v1.2.1` hosted release evidence separate from current
mainline validation. Unreleased mainline documentation does not rewrite the
historical tag receipt.

## Local evidence

| Evidence | State | Reference |
| --- | --- | --- |
| Required artifact inventory | Passed on current main: 50 mainline-allowlisted files | `release/mainline-allowlist.json`; `python3 scripts/run_checks.py` |
| Tagged `v1.2.1` inventory | Historical manifest matches the 47-file tagged tree when tag metadata is available | `release/publication-manifest.json`; `ADR-0003`; tagged-tree regression test |
| Method/profile/tag version agreement | Passed locally | `scripts/validate_methodology.py` |
| License integrity and scope | Passed locally: Apache-2.0, whole repository, official text SHA-256 `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` | `LICENSE`; `LICENSE_DECISION.md`; `RIGHTS.md`; manifest rights metadata; validator |
| Contribution and trademark boundaries | Passed locally: Apache-2.0 Section 5 inbound terms; Section 6 trademark boundary retained | `CONTRIBUTING.md`; `LICENSE_DECISION.md`; `RIGHTS.md` |
| Notice and header posture | Passed locally: no `NOTICE` file or per-file license headers | Mainline allowlist; validator; unit tests |
| Relative-link validation | Passed locally | `scripts/validate_methodology.py` |
| Public sanitation scan | Passed locally | `scripts/validate_methodology.py`; targeted internal-name scan |
| Unit tests | Passed locally: 11 tests | `tests/test_methodology_contract.py` |
| External source links | 48 of 48 live primary-source URLs returned HTTP 200; the synthetic `example.invalid` fixture was excluded | Direct `curl` readback on 2026-08-02 |

## Hosted release controls

| Evidence | State | Live reference |
| --- | --- | --- |
| Public repository visibility | Verified during publication; recheck live | [Canonical repository](https://github.com/zrack/spec-anchored-evolutionary-development) |
| Default branch identity | Verified during publication; recheck live | [`main`](https://github.com/zrack/spec-anchored-evolutionary-development/tree/main) |
| Hosted checks | Verified during publication; recheck live | [Actions history](https://github.com/zrack/spec-anchored-evolutionary-development/actions) |
| `v1.2.1` tag | Verified during publication; recheck exact target | [`v1.2.1`](https://github.com/zrack/spec-anchored-evolutionary-development/tree/v1.2.1) |
| Hosted license artifact | Verified at the release commit and tag; recheck bytes | [`LICENSE` at `v1.2.1`](https://github.com/zrack/spec-anchored-evolutionary-development/blob/v1.2.1/LICENSE) |
| External usability | Open evidence gap | Contributor or adopter walkthrough |
| Method effectiveness | Unproven | Comparative field pilots |

The immutable source records the control outcome, not self-referential OIDs.
The release owner keeps the exact commit, annotated tag-object, workflow run,
and archive digest in a direct external receipt. Recheck mutable hosted facts
before adoption. Do not infer usability or effectiveness from publication.
