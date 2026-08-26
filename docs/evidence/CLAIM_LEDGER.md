# Claim ledger

| Claim ID | Claim | State | Evidence | Missing proof / next test |
| --- | --- | --- | --- | --- |
| `CLM-001` | SAED 1.3 defines a standalone minimum loop and proportional work-package authority | Supported by source | `DEVELOPMENT_METHODOLOGY.md`; `docs/QUICKSTART.md`; ADR-0004 | External usability not tested |
| `CLM-002` | Change rigor, adoption context, and delivery posture are independent | Supported by unreleased source | Method section “Three independent classification dimensions”; profile; unit tests | Reviewer routing and posture agreement not measured |
| `CLM-003` | External integrations are optional | Supported by source | `docs/INTEGRATION_INTERFACES.md`; base profile `integrations_required: false` | Adapter behavior not implemented here |
| `CLM-004` | Public distribution contains no known private identifiers or local paths | Supported by local scan | `python3 scripts/run_checks.py`; mainline allowlist; tagged publication manifest; targeted name scan | Local scanning cannot prove absence from remote history or external systems |
| `CLM-005` | Public source release `v1.3.0` is published | Verified during release; mutable hosted fact | Released manifest and status; direct hosted tag, annotated tag-object, commit, and workflow receipt | Recheck the exact hosted ref before pinning or upgrading |
| `CLM-006` | The whole SAED repository is reusable under Apache-2.0 | Supported by source and hosted license readback | `LICENSE`; `LICENSE_DECISION.md`; `RIGHTS.md`; manifest rights metadata | New third-party material requires its own rights review |
| `CLM-007` | SAED improves delivery outcomes | Unproven | Comparison brief claim boundary | Comparative pilots across unlike projects |
| `CLM-008` | SAED fits within SDLC and TOGAF-style architecture processes | Conceptual mapping | `docs/FRAMEWORK_FIT.md` | No conformance or enterprise adoption claim |
| `CLM-009` | SAED 1.4 mainline defines delivery posture, an alpha-light L2 projection, and parallel-lane convergence semantics | Supported by unreleased source | `DEVELOPMENT_METHODOLOGY.md`; `templates/alpha-light-feature-brief.md`; ADR-0005 | Prospective usability and effectiveness pilots remain open |

## Claim rule

Status wording must follow the proof ceiling. A source definition is not external adoption, local validation is not hosted publication, a tag is not a license, and conceptual framework mapping is not conformance.
