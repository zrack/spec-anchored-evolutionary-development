# Adoption guide

SAED adoption is a mapping exercise, not a repository makeover. Preserve existing practices that already own a truth or produce valid evidence.

## The adoption sequence

1. Establish the project-entry boundary and accountable owner.
2. For the alpha-light pilot, pin the unreleased SAED `1.4` candidate and a
   local profile derived from `saed-standalone`; otherwise use tagged `v1.3.0`.
3. Declare the adoption context and current delivery posture.
4. Declare canonical domain truths, packet status authority, and external-action gates.
5. Map existing artifacts to SAED roles.
6. Pilot one real `L2` change; use the alpha-light projection when its boundary is true.
7. Exercise `L3` only on a real structural or high-risk change.
8. Add consistency automation after the mapping is trusted.
9. Review what improved decisions and what created ceremony.

## Choose the adoption context

### Independent

Use this when one maintainer holds most responsibilities.

Recommended shape:

- one packet file or issue per meaningful change;
- logical hats for outcome, specification, architecture, implementation, evidence, and operation;
- a dated baseline and amendments in the packet;
- focused local tests plus a release/observation note when applicable;
- outside review for irreversible, unfamiliar, security-sensitive, or high-consequence work.

The failure mode is self-approval becoming invisible. Write down which decision is being made and what evidence supports it, even when the same person changes hats.

### Team

Use this when several collaborators edit intent, implementation, or evidence.

Recommended shape:

- one named packet steward and one authoritative status;
- review of baselines, material amendments, architecture decisions, and closeout;
- implementation references and acceptance evidence linked from the packet;
- explicit handoffs among outcome, implementation, evidence, and operation owners;
- automated warnings for broken links, duplicate IDs, or stale status.

The failure mode is duplicate editable truth across a tracker, generated specs, pull requests, and documentation. Decide which one owns each statement before integrating tools.

### Governed

Use this when organizational policy, audit, regulation, separation of duties, or formal lifecycle gates apply.

Recommended shape:

- map control requirements to packet IDs and evidence rather than copying policy text;
- preserve policy, architecture, release, and SAED statuses as separate state machines;
- name exception authority, retention, evidence integrity, and audit boundaries;
- use independent review where consequence—not organizational habit—requires it;
- keep `L1` lightweight for genuinely local and reversible work.

The failure mode is turning every change into the heaviest organizational gate. Governance strengthens relevant changes; it does not erase risk-proportional routing.

## Choose the delivery posture

Delivery posture describes the claim being pursued now. It does not describe
team size and never grants an exception from consequence-based routing.

| Posture | Use | Keep now | Defer until applicable |
| --- | --- | --- | --- |
| `exploration` | Disposable learning | Owner, hypothesis, boundary, timebox, learning signal | Durable design, release, compatibility, and outcome claims |
| `alpha` | Controlled first usable slice | Compact packet, critical invariant, focused checks, reset path, known gaps | Production operations and broad outcome evidence |
| `beta` | Representative use | Fuller L2 evidence, compatibility, usability, and operational readiness as relevant | Untriggered specialist or production controls |
| `operational` | Supported release | All applicable release, recovery, observation, and outcome controls | Nothing required solely for ceremony |

An alpha-light `L2` uses package acceptance and one integrated alpha checkpoint.
If real credentials, sensitive or live data, money, destructive migration,
public release, or another consequential boundary appears, reroute immediately.

## Configure parallel delivery only when useful

One accountable packet owner may coordinate several workers or agents. Give
each child lane a parent ID, objective, base revision, dependencies, owned paths
or read-only scope, permission, acceptance check, and stop condition. Concurrent
writers use isolated workspaces and non-overlapping paths. One named integrator
reconciles receipts and verifies the combined candidate.

Do not activate every installed specialist. Start with the smallest sufficient
set, fan out independent work, and add a reviewer or domain authority when the
risk justifies it. Lane completion is evidence, not merge, deployment,
publication, or risk-acceptance authority.

## Map existing artifacts

| Existing artifact | Likely SAED role | Mapping question |
| --- | --- | --- |
| Issue or ticket | L1 note or packet index | Does it own intent and status or only work tracking? |
| Product or feature brief | L2 packet | Does it include architecture, evidence, amendment, and closeout semantics? |
| Design document | Packet section or architecture decision | Is it change intent or present-tense architecture? |
| Architecture decision record | Significant decision evidence | Which packet and acceptance criteria does it support? |
| Test suite | Implementation verification | Which acceptance or invariant can each critical check falsify? |
| CI/CD pipeline | Build and release evidence | Does it identify the exact artifact and environment? |
| Runbook / telemetry | Operational proof | What window and recovery claim does it support? |
| Research or analytics | Outcome validation | Is the evidence real-use, proxy, or hypothesis? |
| Roadmap | Future intent | Does it avoid claiming shipped or validated state? |

## Tailor routing without weakening it

Write project-specific examples for every level. Add hard triggers required by the domain. A local profile may make some work stricter but may not:

- downgrade authority, canonical-data, security, privacy, financial, migration, infrastructure, or recovery consequences without rationale;
- call local verification a deployment;
- call operational health outcome validation;
- use an approval label as evidence;
- hide material changes to active intent.

## Pilot review

After a pilot, measure both benefit and cost:

- time to create and maintain the packet;
- material amendments and how quickly they were recorded;
- contradictions found during convergence;
- unsupported completion claims caught;
- critical criteria with valid evidence;
- recovery evidence captured;
- shipped-but-unvalidated changes still visible;
- reviewer judgment on clarity versus ceremony.
- time from authorization to the first working user- or operator-visible slice;
- number of owner approval turns that changed scope, risk, or authority versus
  turns that only advanced a mechanical step;
- governance artifact volume and maintenance time relative to implementation
  and useful verification; and
- whether legacy checks rejected an authorized state because the adoption
  contract was not reconciled with the delivery decision.
- parallel elapsed time, ownership conflicts, stale or discarded results,
  integration rework, and whether the combined candidate was independently verified.

A zero-delta result is legitimate: if existing practice already supplies the same discipline, keep it and document the mapping instead of adding files.

If a pilot generates repeated packet successors or owner turns without a
material contract change, consolidate the evidence before continuing. Preserve
the findings, then replace the repeated gates with one coherent work-package
authority and one risk-matched review boundary.

## Upgrade the profile

An adopting project pins its version. To move from one SAED version to another:

1. Compare required fields, routing triggers, status meanings, decision rights, and evidence rules.
2. Identify local profile and automation changes.
3. Decide whether active packets remain pinned or migrate.
4. Record the decision and compatibility evidence.
5. Change the profile only after review.

Installing a newer public version does not silently rewrite active project contracts.
