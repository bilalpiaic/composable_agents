# Implementation Plan: Composable Agent Architecture (Reference Feature)

**Branch**: `001-composable-agent` | **Date**: 2025-10-19 | **Spec**: `specs/001-composable-agent/spec.md`
**Input**: Feature specification from `/specs/001-composable-agent/spec.md`

**Note**: This plan is generated via the planning workflow as per `.github/prompts/sp.plan.prompt.md`.

## Summary

Primary requirement: Provide contract-first reference artifacts for composability:
- A2A capability discovery and invocation with pricing/trust metadata
- MCP `POST /execute` reference endpoint
- Manifest validation examples

Technical approach: Python 3.11 + FastAPI for reference HTTP endpoints, OpenAPI contracts authored under `contracts/`, OAuth2 (Client Credentials) for both A2A and MCP with scopes (`a2a.read`, `a2a.invoke`, `mcp.execute`), and a SQLite file-backed registry (`./data/registry.db`) for discovery demo persistence. Testing with pytest; local dev on Linux. Contracts and data-model are produced before any implementation.

## Technical Context

**Language/Version**: Python 3.11  
**Primary Dependencies**: FastAPI, Pydantic v2, Uvicorn, Python stdlib sqlite3 (NEEDS CLARIFICATION: consider SQLAlchemy for migrations if schema grows)  
**Storage**: SQLite file-backed registry at `./data/registry.db` (auto-create schema on startup)  
**AuthN/Z**: OAuth2 Client Credentials; scopes: `a2a.read`, `a2a.invoke`, `mcp.execute` (token service is a stub for demo)  
**Testing**: pytest (contract conformance + minimal unit tests)  
**Target Platform**: Linux server (dev)  
**Project Type**: single  
**Performance Goals**: A2A discovery p95 < 500 ms locally; quickstart < 10 minutes end-to-end  
**Constraints**: Contracts-first; no GraphQL in this feature; no secrets in code; small, testable diffs  
**Scale/Scope**: Reference-only scope; single-process demo servers

NEEDS CLARIFICATION:
- Whether to introduce SQLAlchemy for schema evolution vs. stick to stdlib sqlite3 for simplicity
- Token endpoint shape for OAuth2 Client Credentials in the demo (real vs. mock)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

From constitution:
- Tool-Verified, CLI-First: Using repo scripts (`setup-plan`, `update-agent-context`, `create-phr`).
- Contracts and Tests Before Code: We will author OpenAPI specs and data-model before code; add contract tests later.
- Automatic Knowledge Capture: PHR created for this planning step; ADR suggestion captured for SQLite decision as needed.
- Security and Compliance: OAuth2, no secrets in code, env-based configuration.
- Simplicity/Observability/Versioning: Minimal stack, structured logs in quickstart later; semver for contracts.

Gate evaluation (pre-design): PASS, with two clarifications tracked in research.md.

## Project Structure

### Documentation (this feature)

```
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```
# [REMOVE IF UNUSED] Option 1: Single project (DEFAULT)
src/
├── models/
├── services/
├── cli/
└── lib/

tests/
├── contract/
├── integration/
└── unit/

# [REMOVE IF UNUSED] Option 2: Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   ├── services/
│   └── api/
└── tests/

frontend/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

# [REMOVE IF UNUSED] Option 3: Mobile + API (when "iOS/Android" detected)
api/
└── [same as backend above]

ios/ or android/
└── [platform-specific structure: feature modules, UI flows, platform tests]
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]
Use Option 1: Single project for reference services and contracts.

Real directories for this feature:
- `specs/001-composable-agent/` — plan.md, research.md, data-model.md, contracts/, quickstart.md
- `src/` and `tests/` — to be populated during implementation phase

## Complexity Tracking

*Fill ONLY if Constitution Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

Post-Design Constitution Check (after Phase 1):
- Contracts authored under `contracts/` (OpenAPI) — PASS
- Data model extracted — PASS
- Quickstart drafted — PASS
- Knowledge capture (PHR) — PASS


