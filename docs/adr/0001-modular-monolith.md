# ADR-0001: Modular Monolith Architecture

## Status

Accepted.

## Context

AgroNexus contains multiple business domains including
authentication, catalog, inventory, orders, payments
and logistics.

The project is maintained by a small development team
and requires transactional consistency.

## Decision

Maintain Django as a modular monolith.

Expose business capabilities through a REST API shared
by web and future mobile applications.

Introduce asynchronous workers only when justified by
business and operational requirements.

## Consequences

Positive:

- Simpler deployment and maintenance.
- Lower infrastructure complexity.
- Consistent database transactions.
- Easier integration testing.
- Reduced operational costs.

Trade-offs:

- Backend modules share a deployment lifecycle.
- Independent scaling is limited.
- Domain boundaries require architectural discipline.

## Alternatives considered

- Microservices.
- Distributed event-driven architecture.
- Kubernetes-based orchestration.

These alternatives may be reconsidered when measurable
scalability or organizational requirements justify them.
