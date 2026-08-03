# Publication evidence

## Local evidence

| Evidence | State | Reference |
| --- | --- | --- |
| Required artifact inventory | Passed locally: 47 allowlisted files | `release/publication-manifest.json`; `python3 scripts/run_checks.py` |
| Method/profile/tag version agreement | Passed locally | `scripts/validate_methodology.py` |
| License integrity and scope | Passed locally: Apache-2.0, whole repository, official text SHA-256 `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` | `LICENSE`; `LICENSE_DECISION.md`; `RIGHTS.md`; manifest rights metadata; validator |
| Contribution and trademark boundaries | Passed locally: Apache-2.0 Section 5 inbound terms; Section 6 trademark boundary retained | `CONTRIBUTING.md`; `LICENSE_DECISION.md`; `RIGHTS.md` |
| Notice and header posture | Passed locally: no `NOTICE` file or per-file license headers | Publication manifest; validator; unit tests |
| Relative-link validation | Passed locally | `scripts/validate_methodology.py` |
| Public sanitation scan | Passed locally | `scripts/validate_methodology.py`; targeted internal-name scan |
| Unit tests | Passed locally: 9 tests | `tests/test_methodology_contract.py` |
| External source links | 48 of 48 live primary-source URLs returned HTTP 200; the synthetic `example.invalid` fixture was excluded | Direct `curl` readback on 2026-08-02 |

## External evidence

| Evidence | State | Required observation |
| --- | --- | --- |
| Public repository visibility | Not established locally | Direct hosted repository view |
| Default branch identity | Not established locally | Hosted default branch and commit |
| Hosted checks | Not established locally | CI result on release commit |
| `v1.2.0` tag | Not established locally | Hosted tag and target commit |
| Hosted license artifact | Not established locally | Direct readback of `LICENSE` from the hosted release commit and tag archive |
| External usability | Not tested | Contributor or adopter walkthrough |
| Method effectiveness | Unproven | Comparative field pilots |

The release owner updates evidence states only after direct observation. Do not infer a higher claim from local files.
