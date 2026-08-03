# Contributing

Contributions should make the method clearer, more testable, more portable, or less bureaucratic without weakening its authority and evidence boundaries.

## Before proposing a change

1. Read `DEVELOPMENT_METHODOLOGY.md`, `ARCHITECTURE.md`, and `GOVERNANCE.md`.
2. Search existing issues and decisions for the same concern.
3. State the observed failure, repeated need, or evidence-backed simplification.
4. Route the methodology change as `L1`, `L2`, or `L3` under the method's versioning rules.
5. Identify compatibility impact for existing `1.2` adopters.

## Contribution contract

For a nontrivial change, provide:

- a stable work-package or issue reference;
- outcome, non-goals, and exact affected paths;
- changed normative statements and why they are necessary;
- test and validation evidence;
- migration or compatibility notes;
- residual risk and continuation point.

Keep examples neutral. Do not include personal names, private repositories, machine paths, credentials, unpublished case material, or private organizational topology.

## Local checks

Run:

```bash
python3 scripts/run_checks.py
```

The command validates required files and sections, versions, the tagged-release manifest, the exact current mainline allowlist, relative links, profile semantics, JSON/YAML-adjacent text constraints, and public sanitation. When the pinned Git tag is available locally, it also compares the historical manifest with that tagged tree. The command then runs the unit tests.

Local success is not hosted CI, external adoption, legal advice, or publication evidence.

## Pull request focus

Explain:

- which truth changed and which canonical artifact owns it;
- whether the change is normative or explanatory;
- how it affects `L1`, `L2`, `L3`, or an adoption context;
- which sources or pilots support the change;
- what an adopter must do to upgrade;
- which checks ran and what remains unproven.

Add a concise `Unreleased` changelog entry for normative behavior, contributor requirements, compatibility, security, rights, or release-process changes.

## Rights

This repository is licensed under the Apache License, Version 2.0. Under
Section 5, unless you explicitly state otherwise, any Contribution you
intentionally submit for inclusion in the Work is under Apache-2.0 without
additional terms or conditions. A separate executed agreement controls when
one exists. Material submitted under different terms is not accepted unless
the maintainer records a compatible rights basis.

By submitting material, you represent that you have the right to submit it.
Contributions remain subject to review and acceptance. Mark communication that
you do not intend as a contribution conspicuously as `Not a Contribution`. Do
not add third-party text, diagrams, templates, or assets without a documented
compatible rights basis.

The license does not grant trademark rights beyond the narrow descriptive use
allowed by Apache-2.0 Section 6.
