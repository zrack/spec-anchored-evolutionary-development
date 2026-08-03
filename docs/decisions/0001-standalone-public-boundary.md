# Decision: standalone public boundary

**Decision ID:** `ADR-0001`
**Status:** Accepted
**Date:** 2026-08-02
**Decision authority:** Methodology Maintainer
**Related method version:** 1.2

## Context

The portable methodology must be understandable and usable by contributors who do not have access to any origin environment, internal tool, portfolio system, or private implementation.

## Decision

The public repository is the canonical portable method and uses the `saed-standalone` base profile. It contains no adopter-specific manifests or named private integration topology. External systems are represented only through generic optional interfaces.

Adapters, populated profiles, internal case studies, and private delivery mappings remain in the adopting environments that own them.

## Alternatives considered

- Publish an existing implementation repository in place. Rejected because history and current-state artifacts can reveal private topology and create two competing method authorities.
- Make an integrated toolchain the canonical public path. Rejected because it would turn optional systems into hidden prerequisites.
- Document no integrations. Rejected because explicit generic boundaries help adopters compose existing tools without transferring authority.

## Consequences

- Public examples and contracts remain neutral.
- The release manifest is an exact allowlist.
- The method must remain usable with repository files and existing tests alone.
- Integration code and lifecycle state remain outside this repository.

## Review condition

Revisit only if external adopter evidence demonstrates that standalone use is incomplete or generic interfaces cannot preserve authority.
