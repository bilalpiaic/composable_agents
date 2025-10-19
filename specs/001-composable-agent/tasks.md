# Tasks: Composable Agent Architecture (Reference Feature)

Date: 2025-10-19
Branch: 001-composable-agent

## Phase 1 — Setup

- [X] T001 Initialize Python project structure in repo root (src/, tests/) per plan.md
- [X] T002 Add pyproject.toml with FastAPI, Uvicorn, Pydantic, pytest dependencies at repo root
- [X] T003 Create .env.example with auth and DB configs (TOKEN_ISSUER, DB_PATH=./data/registry.db) at repo root
- [X] T004 Create data/ directory and ensure .gitkeep at data/.gitkeep for SQLite path

## Phase 2 — Foundational

- [ ] T005 Implement OAuth2 Client Credentials stub token endpoint in src/cli/token_server.py
- [ ] T006 Implement common OAuth2 auth middleware/util enforcing scopes in src/lib/auth.py
- [ ] T007 Implement SQLite registry module with auto schema and WAL in src/lib/registry.py
- [ ] T008 Wire structured logging utility in src/lib/logging.py

## Phase 3 — User Story 1 (P1): Discover and compose via A2A

Goal: A2A discovery and single capability invocation with pricing/trust metadata.
Independent Test: GET /capabilities → returns capability with pricing/trust; POST /a2a/invoke → executes capability; enforce billing.max_cost.

- [ ] T009 [US1] Map contracts to FastAPI routes: GET /capabilities in src/services/a2a_api.py
- [ ] T010 [US1] Implement Capability/Agent models and DTOs from data-model in 
src/models/a2a.py
- [ ] T011 [US1] Implement capability discovery service using registry in src/services/a2a_service.py
- [ ] T012 [US1] Implement POST /a2a/invoke honoring billing.max_cost in src/services/a2a_api.py
- [ ] T013 [US1] Add examples/docs alignment with OpenAPI under specs/001-composable-agent/contracts/openapi.yaml

## Phase 4 — User Story 2 (P2): Run local MCP execute

Goal: Run a minimal MCP execute endpoint with typed request/response and audit log.
Independent Test: POST /execute → returns result+timestamp; invalid capability → 4xx error.

- [ ] T014 [US2] Map contract to FastAPI route: POST /execute in src/services/mcp_api.py
- [ ] T015 [US2] Implement MCP request/response models in src/models/mcp.py
- [ ] T016 [US2] Implement execute handler with capability validation in src/services/mcp_service.py
- [ ] T017 [US2] Implement local audit logging of MCP requests in src/services/mcp_audit.py

## Phase 5 — User Story 3 (P3): Manifest validation

Goal: Validate Skill/Subagent/MCP manifests against schemas; report errors precisely.
Independent Test: Valid manifest passes; broken manifest yields path-specific error.

- [ ] T018 [US3] Add JSON Schemas or Pydantic models for manifests in src/models/manifests.py
- [ ] T019 [US3] Implement validation CLI/script in src/cli/validate_manifests.py
- [ ] T020 [US3] Provide example manifests and broken variants under specs/001-composable-agent/examples/

## Phase 6 — Polish & Cross-Cutting

- [ ] T021 Add quickstart runner script to start services in src/cli/serve.py
- [ ] T022 Ensure 401/403/4xx error bodies match OpenAPI and include insufficient_scope when applicable in src/lib/errors.py
- [ ] T023 Provide retry/backoff for SQLite locked DB and documented recovery command in src/lib/registry.py
- [ ] T024 Align OpenAPI examples with actual responses and re-generate docs in specs/001-composable-agent/contracts/

## Phase 7 — Remediation (from analysis)

- [ ] T025 Add contract test for GET /capabilities in tests/contract/test_capabilities_contract.py
- [ ] T026 Add contract test for POST /a2a/invoke in tests/contract/test_a2a_invoke_contract.py
- [ ] T027 Add contract test for POST /execute in tests/contract/test_mcp_execute_contract.py
- [ ] T028 [US1] Return pricing and trust fields in GET /capabilities per OpenAPI in src/services/a2a_service.py and verify example matches
- [ ] T029 Write validation instructions in docs/validation.md and link from specs/001-composable-agent/quickstart.md
- [ ] T030 Add OpenAPI 401/403 example bodies (insufficient_scope) under specs/001-composable-agent/contracts/openapi.yaml
- [ ] T031 Validate presence of 401/403 examples in tests/contract/test_security_examples.py
- [ ] T032 [US1] Enforce A2A request timeout and map to a clear error in src/services/a2a_api.py

## Dependencies (story order)

- US1 → US2 → US3 (US1 independent; US2 independent of US3; US3 independent of APIs)

### Task dependencies

- T025 must be implemented before T009
- T026 must be implemented before T012
- T027 must be implemented before T014

## Parallel execution examples

- [ ] T006 [P] Implement auth util (src/lib/auth.py) can run in parallel with T007 registry
- [ ] T010 [P] [US1] Implement DTOs (src/models/a2a.py) can run in parallel with T009 route stub
- [ ] T015 [P] [US2] Implement MCP models (src/models/mcp.py) can run parallel with T014 route stub
- [ ] T018 [P] [US3] Manifest model work can run parallel with API tasks

## Implementation strategy

- MVP first: Deliver Phase 3 (US1) end-to-end so discovery/invoke works with SQLite and OAuth2.
- Then implement US2 MCP execute; finally US3 validation.
- Keep diffs small; wire quickstart and examples as artifacts stabilize.