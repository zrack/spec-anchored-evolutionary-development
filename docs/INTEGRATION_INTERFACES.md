# Optional integration interfaces

SAED is complete without external integrations. This document defines generic handoffs for projects that already use upstream intake, project bootstrap, spec-to-code tooling, CI/CD, observability, or portfolio systems.

## Interface principles

1. Exchange stable references, not copied mutable truth.
2. Declare the owner of every state and field.
3. Pin method and schema versions.
4. Fail closed when required identity or evidence is missing.
5. Keep planning, implementation, deployment, publication, spending, contact, and destructive actions separately authorized.
6. Preserve a manual or repository-native path when an integration is unavailable.

## Authority map

| Concern | Canonical owner | SAED treatment |
| --- | --- | --- |
| Opportunity evidence and selection | Upstream intake or human decision | Input reference; not copied into packet status |
| Project authorization and repository creation | Project owner or bootstrap process | Entry contract; not blanket build authority |
| Change intent and acceptance | SAED packet | Canonical while active; historical after acceptance |
| Executable behavior | Source and runtime | Evidence target, not overwritten by the packet |
| Current architecture | Project architecture record | Reconciled from verified implementation |
| Build and test result | CI or test system | Referenced implementation evidence |
| Release identity and runtime observation | Delivery and operations systems | Referenced operational evidence |
| Outcome evidence | Product, support, research, or operator record | Referenced validation evidence |
| Portfolio or registry state | External registry | Exported outcome reference; never SAED packet authority |

## Interface A: project entry

An upstream process may hand off:

```json
{
  "schema": "saed.project-entry/1",
  "project_id": "example-project",
  "decision_id": "ENTRY-017",
  "authorized_outcome": "A bounded, testable outcome statement",
  "decision_owner": "Outcome owner",
  "decided_at": "2026-08-02T00:00:00Z",
  "evidence_refs": ["https://example.invalid/evidence/17"],
  "constraints": ["No external release without separate authorization"],
  "method": {"name": "saed", "version": "1.4", "profile": "saed-standalone"},
  "delivery_posture": "alpha"
}
```

The project validates identity and scope, then creates its own packet. It does not import upstream scores or lifecycle state as delivery evidence.

## Interface B: execution system

A specification generator, coding agent, task manager, or IDE may read the packet and return implementation references. It must not silently edit the canonical packet or infer authorization from task completion.

Minimum return:

```json
{
  "schema": "saed.execution-result/1",
  "packet_id": "EXAMPLE-FEAT-004",
  "slice_id": "SLICE-02",
  "source_revision": "immutable revision",
  "changed_paths": ["project-relative/path"],
  "test_refs": ["ci://run/123"],
  "discoveries": ["A material assumption changed"],
  "requested_amendments": ["DEC-03"],
  "claim": "implementation-verification-pending"
}
```

### Parallel execution result

The `saed.execution-result/1` object remains valid for a single slice. An
execution system that fans out parallel work uses `saed.execution-result/2` and
returns one typed receipt per lane:

```json
{
  "schema": "saed.execution-result/2",
  "packet_id": "EXAMPLE-ALPHA-004",
  "lane_id": "LANE-02",
  "objective": "Implement the bounded export domain function",
  "base_revision": "immutable revision",
  "dependencies": ["LANE-01"],
  "owned_paths": ["project-relative/path"],
  "permission": "isolated-write",
  "source_revision": "immutable result revision",
  "acceptance": [{"id": "AC-01", "result": "passed", "evidence_ref": "ci://run/123"}],
  "discoveries": [],
  "requested_amendments": [],
  "residual_risk": ["Integrated behavior has not been verified"],
  "continuation": "Return receipt to the named integrator",
  "claim": "lane-verified-integration-pending"
}
```

The adapter rejects or marks stale a modifying receipt whose base revision,
shared assumption, dependency, or owned-path boundary no longer matches the
parent packet. Lane success never advances authoritative packet status by
itself. One named integrator reconciles receipts and supplies combined evidence
for the integrated candidate.

## Interface C: release and operation

A delivery system may supply:

```json
{
  "schema": "saed.release-evidence/1",
  "packet_id": "EXAMPLE-FEAT-004",
  "source_revision": "immutable revision",
  "artifact_digest": "sha256:...",
  "environment": "named environment",
  "released_at": "2026-08-02T00:00:00Z",
  "observation_window": {"start": "...", "end": "..."},
  "checks": [{"id": "AC-02", "result": "passed", "evidence_ref": "..."}],
  "recovery": {"method": "rollback", "evidence_ref": "..."}
}
```

This can support operational proof only for the identified artifact, environment, and observation window.

## Interface D: outcome and registry export

After closeout, a project may export a compact immutable reference:

```json
{
  "schema": "saed.outcome-reference/1",
  "project_id": "example-project",
  "packet_id": "EXAMPLE-FEAT-004",
  "method_version": "1.4",
  "technical_state": "shipped",
  "validation_state": "open",
  "release_ref": "release://v2.4.0",
  "outcome_evidence_refs": [],
  "continuation": "Review real-use evidence after the observation window"
}
```

The receiver owns its registry lifecycle. It may link this reference but must not mutate the project packet or reinterpret `validation_state: open` as accepted value.

## Compatibility and failure behavior

- Unknown major schema versions are rejected.
- Missing required identifiers prevent automated state changes.
- Stale references remain visible and do not silently fall back to cached claims.
- Partial handoffs record the missing field and a continuation condition.
- Retries are idempotent by project ID, packet ID, schema version, and immutable revision.
- Parallel lane retries are additionally idempotent by lane ID and base revision.
- Conflicting modifying lanes stop at integration; they never resolve canonical truth by last writer wins.
- An unavailable integration reverts to the repository-native SAED loop; it does not block unrelated local work unless required evidence or authority is genuinely external.

## Adapter ownership

Adapters belong with the system that implements them. The public method owns only these semantics. An adapter may add fields, controls, and stronger validation, but it must preserve the proof ceiling, explicit authority, versioning, and standalone path.
