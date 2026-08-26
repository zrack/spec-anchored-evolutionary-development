# SAED contributor map

## Read first

1. `DEVELOPMENT_METHODOLOGY.md` for the normative method.
2. `README.md` and `docs/QUICKSTART.md` for the public adoption boundary.
3. `ARCHITECTURE.md`, `GOVERNANCE.md`, and the relevant decision record.
4. `docs/evidence/CLAIM_LEDGER.md` before making a capability or release claim.

## Operating contract

- Treat this repository as the portable, standalone SAED authority. Project-specific adapters belong in adopting repositories.
- Keep all three dimensions independent: change rigor is `L1`, `L2`, or `L3`; adoption context is `independent`, `team`, or `governed`; delivery posture is `exploration`, `alpha`, `beta`, or `operational`.
- Keep alpha ceremony light without weakening consequence routing or external-action authority.
- Let bounded parallel lanes inherit one parent packet. Require pinned inputs,
  explicit dependencies and owned paths, typed receipts, one integrator, and
  verification of the combined candidate.
- Preserve one accountable owner, stable packet identity, bounded scope, acceptance evidence, and a continuation point for nontrivial work.
- Make material changes to an active packet through a visible amendment. Accepted packets are historical records.
- Separate specification review, implementation verification, operational proof, and outcome validation.
- Keep examples neutral. Do not commit personal names, private URLs, local machine paths, credentials, or non-public case material.
- Use relative links for repository files and primary sources for comparative claims.
- Before closeout, run `python3 scripts/run_checks.py`.
- Report unavailable hosted, runtime, human, legal, or publication evidence separately from local validation.

## Documentation ownership

- `DEVELOPMENT_METHODOLOGY.md`: normative portable method
- `README.md`: public orientation and entry points
- `docs/QUICKSTART.md`: minimum standalone adoption
- `docs/ADOPTION_GUIDE.md`: context-specific adoption guidance
- `docs/INTEGRATION_INTERFACES.md`: optional generic handoffs
- `docs/COMPARISON_BRIEF.md`: comparative positioning and sources
- `docs/FRAMEWORK_FIT.md`: SDLC and architecture-framework mapping
- `ARCHITECTURE.md`: this repository's current structure and boundaries
- `ROADMAP.md`: future work only
- `CHANGELOG.md`: released and completed changes
- `docs/evidence/`: sources, claims, publication checks, and provenance
