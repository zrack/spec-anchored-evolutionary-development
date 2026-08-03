# Distribution evaluator

The public evaluator is dependency-free and checks the repository as a shareable standalone methodology rather than as an adopter implementation.

`python3 scripts/run_checks.py` verifies:

- required files and normative sections;
- method, profile, release, and tag version agreement;
- the immutable tagged-release manifest and exact current mainline allowlist;
- relative Markdown links;
- UTF-8 text and common private-data patterns;
- the independent rigor/adoption axes;
- optional-integration semantics;
- unit tests and Python syntax.

It cannot establish hosted CI, repository visibility, tag existence, external adoption, legal sufficiency, third-party rights beyond the inspected source, factual completeness of linked sources, or methodology effectiveness.
