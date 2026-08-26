# SAED quickstart

This quickstart installs the minimum standalone method in an existing project. It does not require a new toolchain. The mainline instructions target the unreleased 1.4 candidate; adopters requiring an immutable release should use the `v1.3.0` tag until 1.4 is separately released.

## 1. Pin the method

Create or copy an adoption profile and record:

```yaml
method: saed
method_version: "1.4"
profile: saed-standalone
adoption_context: independent
delivery_posture: alpha
status_owner: "path or system that owns packet state"
```

Choose `independent`, `team`, or `governed` for the adoption context and
`exploration`, `alpha`, `beta`, or `operational` for the delivery posture. Neither
choice lowers the rigor required by a consequential change.

## 2. Route one real change

Ask:

- Does it alter authority, canonical data, security, privacy, money, migration, infrastructure, recovery, or a consequential external contract? Use `L3`.
- Does it add a meaningful capability, workflow, persistent state, bounded integration, or multiple delivery slices? Use `L2`.
- Is it localized, reversible, and inside existing authority and architecture? Use `L1`.

If new risk appears, escalate immediately.

## 3. Open the packet

Copy the matching template:

- [`templates/level-1-change-note.md`](../templates/level-1-change-note.md)
- [`templates/alpha-light-feature-brief.md`](../templates/alpha-light-feature-brief.md), a compact `L2` projection for a controlled first usable slice
- [`templates/level-2-feature-brief.md`](../templates/level-2-feature-brief.md)
- [`templates/level-3-structural-addendum.md`](../templates/level-3-structural-addendum.md), used with the L2 brief

For a first `L2` pilot, answer at least:

1. What outcome is authorized?
2. What is in and out of scope?
3. What must remain true?
4. What changes in the architecture?
5. Which observable checks define acceptance?
6. Which slice can be built and reviewed first?
7. How will it be reversed?
8. What proof would support release and real-use validation?
9. Which local build, test, repair, documentation, and ordinary commit actions
   are covered by this work package, and which consequential actions remain
   separate human gates?
10. Can any work run in bounded parallel lanes, who owns each path, and who
    integrates and verifies the combined candidate?

## 4. Baseline before meaningful implementation

Record the reviewed starting revision, date, and decision authority. Baseline means “this is the shared starting contract,” not “learning is forbidden.”

When implementation changes a decision-relevant promise, add an
[amendment](../templates/amendment.md). Repair an in-scope defect and rerun its
evidence without opening a new packet or approval turn. Do not silently rewrite
the original decision path.

## 5. Build one coherent slice

Implement only the authorized slice. Gather the smallest evidence capable of falsifying its acceptance criteria and important risks.

Keep the working candidate mutable until the coherent slice is ready for its
decision review. Use fresh context when risk or builder assumptions justify it,
not as a mandatory review of every intermediate artifact.

For an alpha-light packet, package acceptance and the integrated alpha
checkpoint are the two routine decisions. Child lanes inherit the parent packet;
they return typed evidence and do not create their own approval chain.

Keep these claims separate:

- specification reviewed;
- implementation verified locally;
- exact release observed in its intended environment;
- outcome validated in real use.

## 6. Converge and close

Compare packet, code, tests, current architecture, operating docs, and release record. Resolve contradictions at the canonical owner.

Complete the [closeout record](../templates/closeout.md). If outcome evidence is still open, use `Shipped / Validate`, not `Accepted`.

Record one continuation point: the next proof, review date, follow-on packet, or explicit stop condition.

## A complete small example

```text
Packet: DEMO-FEAT-004
Adoption context: independent
Change rigor: L2
Outcome: Operators can export a filtered result set without altering stored records.
Non-goal: Scheduled exports.
Invariant: Export never mutates canonical data.
AC-01: A selected filter produces a valid file containing exactly the visible records.
AC-02: An empty result produces an explained, non-destructive outcome.
Slice 1: Domain export function and focused tests.
Slice 2: User control and browser verification.
Reversal: Remove the additive control and export module; no data migration required.
Closeout: Locally verified; release and real-use validation not yet evidenced.
Continuation: Observe the exact release with two consenting operators.
```

The example is `L2` because it adds a durable workflow across domain and interface surfaces. A single maintainer using the `independent` context does not reduce that rigor.

## Do not adopt more than you need

Do not rename sound existing issues, tests, architecture records, runbooks, or releases. Map them to SAED artifact roles first. Add a new artifact only when the current system lacks an authority or decision trail the risk requires.

One accepted packet should normally carry a reversible local slice through
implementation, focused verification, in-scope repair, documentation, staging,
and ordinary local commit. Ask again when the contract or consequence changes,
not merely because the next mechanical step has a different verb.
