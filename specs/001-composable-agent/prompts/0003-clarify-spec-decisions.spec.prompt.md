---
id: 0003
title: Clarify spec decisions
stage: spec
date: 2025-10-19
surface: agent
model: unknown
feature: 001-composable-agent
branch: 001-composable-agent
user: unknown
command: "/.specify/scripts/bash/create-phr.sh --title 'Clarify spec decisions' --stage spec --json"
labels: ["spec","clarifications"]
links:
  spec: specs/001-composable-agent/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-composable-agent/spec.md
  - specs/001-composable-agent/prompts/0003-clarify-spec-decisions.spec.prompt.md
tests:
  - none
---

## Prompt

Run clarification loop before planning. Ask targeted questions and integrate accepted answers into the spec.

Q1: Security/auth for A2A and MCP? → Answer: OAuth2 for both (Client Credentials) with scopes a2a.read, a2a.invoke, mcp.execute.

Q2: Contracts format for discovery? → Answer: OpenAPI only for this feature (no GraphQL).

Q3: Registry persistence for discovery mock? → Answer: SQLite file-backed registry.

## Response snapshot

Updated `specs/001-composable-agent/spec.md`:
- Clarifications section includes SQLite decision.
- Resolved FR-010 to use SQLite file-backed registry with default `./data/registry.db`, auto schema creation, and error handling guidance.
- Added Edge Cases for SQLite lock and corruption.
- Added SC-006 for persistence across restarts.

## Outcome

- ✅ Impact: Ambiguities resolved; spec now implementation-ready for planning.
- 🧪 Tests: N/A at this stage; measurable SC-006 added for persistence verification.
- 📁 Files: Spec updated; PHR recorded under feature prompts.
- 🔁 Next prompts: Proceed to `/sp.plan`.
- 🧠 Reflection: Capturing decisions early reduces rework during planning.

## Evaluation notes (flywheel)

- Failure modes observed: Patch context drift resolved by targeted edits.
- Graders run and results (PASS/FAIL): None
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): None—move to planning.
