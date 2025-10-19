# Feature Specification: Composable Agent Architecture (Reference Feature)

**Feature Branch**: `001-composable-agent`  
**Created**: 2025-10-19  
**Status**: Draft  
**Input**: User description: "Composable Agent Architecture reference feature"

## Clarifications

### Session 2025-10-19

- Q: Security/auth for A2A and MCP → A: OAuth2 for both
- Q: Contracts format for discovery → A: OpenAPI only
- Q: Registry persistence for discovery mock → A: SQLite file-backed registry

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.
  
  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - Discover and compose capabilities via A2A (Priority: P1)

A developer or framework can discover a remote provider agent’s capabilities, including pricing and trust, and invoke one capability via A2A.

**Why this priority**: Demonstrates the core value of composability and economic integration.

**Independent Test**: Using the provided contracts and quickstart mock server, fetch `/capabilities`, then POST one A2A message to execute a capability and receive a response.

**Acceptance Scenarios**:

1. Given a running capability discovery endpoint, When the consumer requests `/capabilities`, Then the response includes at least one capability with pricing and trust fields.
2. Given pricing constraints in the request’s billing section, When an A2A invocation exceeds `max_cost`, Then the provider responds with a cost negotiation or error.

---

### User Story 2 - Run a local reference MCP server (Priority: P2)

A developer can run a minimal FastAPI MCP execute endpoint and call `POST /execute` with a typed request to receive a typed response and audit log.

**Why this priority**: Validates the integration layer that skills/subagents depend on.

**Independent Test**: Start the mock MCP server; send a sample execute request; verify response shape and local audit log entry.

**Acceptance Scenarios**:

1. Given the MCP server is running, When `POST /execute` is sent with a valid capability and action, Then a 200 response includes `result` and `timestamp` fields.
2. Given an invalid capability, When the request is sent, Then the server returns 4xx with an error code and message.

---

### User Story 3 - Define and validate manifests (Priority: P3)

A developer can validate Skill/Subagent/MCP manifests against provided schemas and see validation errors.

**Why this priority**: Ensures portability and correctness of core abstractions.

**Independent Test**: Use provided JSON Schemas or Pydantic models to validate example YAML manifests.

**Acceptance Scenarios**:

1. Given a valid Skill manifest, When validated, Then it passes with no errors.
2. Given a Subagent manifest with a missing required field, When validated, Then the validator reports the exact missing path.

---

[Add more user stories as needed, each with an assigned priority]

### Edge Cases

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right edge cases.
-->

- A2A invocation times out (e.g., no response within `context.timeout`).
- Billing `max_cost` below provider’s minimum price.
- MCP execute receives an unknown capability or action.
- Manifest version mismatch (e.g., schema version not supported).
- SQLite database file is locked (e.g., concurrent writer); requests receive a clear 503/429-style error with retry guidance.
- SQLite database corruption detected; system refuses to serve discovery with a 5xx and provides a documented reset/migration path.

## Requirements *(mandatory)*

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right functional requirements.
-->

### Functional Requirements

- **FR-001**: Provide OpenAPI contracts for A2A capability discovery and invocation fields (including billing and trust metadata).
- **FR-002**: Provide OpenAPI contract for MCP `POST /execute` with typed request/response and error taxonomy.
- **FR-003**: Supply example Skill, Subagent, and MCP manifests and schemas for validation.
- **FR-004**: Provide a quickstart to run the reference MCP server and an A2A discovery mock.
- **FR-005**: Log and audit MCP requests in a local file during the demo.
- **FR-006**: Include pricing and trust fields in capability discovery.
- **FR-007**: Enforce cost ceilings in A2A invocation (`billing.max_cost`) with clear error on violation.
- **FR-008**: Provide validation instructions and scripts for manifests.
- **FR-009**: Use OpenAPI only for A2A discovery and MCP execute in this feature; no GraphQL. Document that GraphQL may be considered later as an extension.

- **FR-010**: Use a SQLite file-backed registry for the discovery mock. Defaults: `./data/registry.db` (relative to repo root). On startup, auto-create schema if missing. Clearly handle locked/corrupt DB states with actionable errors and a documented recovery command.

Security & Auth (resolved):
- **FR-011**: Secure both A2A endpoints and MCP `/execute` with OAuth2 (Client Credentials). Define scopes: `a2a.read`, `a2a.invoke`, `mcp.execute`.
- **FR-012**: OpenAPI MUST document OAuth2 security scheme, token endpoint, required scopes, and 401/403 error responses (including `insufficient_scope`).

### Key Entities *(include if feature involves data)*

- **Capability**: name, description, input_schema, output_schema, sla
- **Agent**: id (DID), version, organization, capabilities[], pricing, trust
- **Pricing**: model, currency, rates { per_invocation, per_1k_tokens }, tiers[]
- **TrustMetrics**: score, invocations_30d, success_rate
- **A2AMessage**: sender, recipient, intent, payload, context.timeout, billing; Authorization: Bearer token (OAuth2)
- **MCPExecuteRequest**: capability, action, parameters, timestamp; Authorization: Bearer token (OAuth2)
- **MCPExecuteResponse**: result, timestamp, error?

## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: Quickstart can be completed end-to-end in < 10 minutes on Linux.
- **SC-002**: A2A discovery returns capability list with pricing/trust in < 500 ms locally.
- **SC-003**: MCP `POST /execute` responds with 200 and a valid result for a happy-path request; returns a 4xx with a structured error for invalid capability.
- **SC-004**: Schemas validate example manifests with 100% pass rate; intentionally broken manifests yield ≥1 precise validation error.
- **SC-005**: With a valid OAuth2 token and scope, A2A discovery and MCP execute succeed; missing/insufficient scopes produce 401/403 with clear error bodies.
- **SC-006**: Discovery registry entries persist across process restarts (insert → restart → read returns same entries).


