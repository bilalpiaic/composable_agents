# Research: Composable Agent Architecture (Reference Feature)

Date: 2025-10-19
Branch: 001-composable-agent

## Unknowns and Decisions

### 1) ORM vs stdlib for SQLite schema evolution
- Decision: Start with Python stdlib `sqlite3` to minimize dependencies.
- Rationale: Scope is a reference demo with simple schema; migrations not required in Phase 1.
- Alternatives considered: SQLAlchemy (heavier, provides migrations and models), Alembic (migrations). Can be revisited if schema grows.

### 2) OAuth2 token endpoint shape for demo
- Decision: Provide a stub token endpoint documented in OpenAPI returning static tokens with scopes for demo only.
- Rationale: Keeps focus on reference contracts; avoids external IdP setup.
- Alternatives considered: Integrate a real OAuth server (Keycloak/ORY Hydra) — heavier setup, not necessary for reference demo.

## Best Practices Collected

- OpenAPI first: Author spec and use it to drive request/response models and examples.
- SQLite reliability: Use WAL mode for fewer writer lock conflicts; handle `database is locked` with retry/backoff; document recovery for corruption.
- Security docs: Clearly document scopes in securitySchemes; include 401/403 examples and `insufficient_scope` error bodies.
- Testing: Add minimal contract conformance tests (e.g., jsonschema validation against OpenAPI examples) and a persistence test for SC-006.

## Consolidated Summary

- SQLite via stdlib `sqlite3`; WAL mode; clear error handling; recovery path documented.
- OAuth2 via stub token endpoint sufficient for demo; scopes enforced in reference endpoints.
- Proceed to design data model and OpenAPI contracts.
