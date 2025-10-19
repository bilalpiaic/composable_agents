<!--
Sync Impact Report
- Version: 0.0.0 → 1.0.0
- Modified principles: Template placeholders replaced with concrete principles
	- [PRINCIPLE_1_NAME] → Spec-Driven Development (SDD)
	- [PRINCIPLE_2_NAME] → Tool-Verified, CLI-First Execution
	- [PRINCIPLE_3_NAME] → Contracts and Tests Before Code
	- [PRINCIPLE_4_NAME] → Automatic Knowledge Capture (PHRs, ADRs)
	- [PRINCIPLE_5_NAME] → Security, Secrets, and Compliance
	- [PRINCIPLE_6_NAME] → Simplicity, Observability, and Versioning
- Added sections: Additional Constraints and Standards; Development Workflow and Quality Gates
- Removed sections: Template guidance comments
- Templates reviewed for alignment:
	- ✅ .specify/templates/plan-template.md (Constitution Check referenced; aligns)
	- ✅ .specify/templates/spec-template.md (user stories, acceptance; aligns)
	- ✅ .specify/templates/tasks-template.md (tasks structure; aligns; tests optional per spec)
- Deferred TODOs:
	- TODO(RATIFICATION_DATE): Original adoption date not known; set when governance history is available
-->

# Composable Agent Architecture Constitution

## Core Principles

### Spec-Driven Development (SDD)
All work starts from a written specification and plan. Every change is small, testable,
and traceable to a spec item. Maintain artifacts under `specs/<feature>/` with
plan.md → research.md → data-model.md → contracts/ → quickstart.md. Prefer the
smallest viable diff and avoid unrelated refactors.

### Tool-Verified, CLI-First Execution
Agents MUST use repository-provided scripts and MCP/CLI integrations as the
authoritative source of truth. Prefer running scripted commands and capturing
outputs over assumptions. Do not invent APIs or contracts. Use `.specify/scripts`
for setup, planning, PHR creation, and context updates.

### Contracts and Tests Before Code
Define contracts (OpenAPI/JSON Schema) and acceptance criteria before
implementation. Use a TDD mindset where feasible: write minimal failing tests for
changed behavior, then implement (Red-Green-Refactor). Contract tests are
REQUIRED for public endpoints or breaking schema changes. Keep tests fast and
deterministic.

### Automatic Knowledge Capture (PHRs, ADRs)
Create a Prompt History Record (PHR) for every user prompt and major action using
the provided script. Route to `docs/prompts/` for pre-feature work and to
`specs/<feature>/prompts/` for feature contexts. When a significant architectural
decision is detected, suggest an ADR and document it upon approval. Maintain end-to-end
traceability from prompt → plan → tasks → code.

### Security, Secrets, and Compliance
Never hardcode secrets or tokens. Use environment variables and documented
configuration. Apply least privilege and explicit capability grants. Ensure
auditable interactions and preserve logs for critical operations. Follow privacy
and data handling obligations appropriate to the domain.

### Simplicity, Observability, and Versioning
Prefer simple designs (YAGNI). Provide structured logs and, where applicable,
basic metrics/tracing for reference services. Use semantic versioning for docs
and contracts. Breaking changes MUST include migration notes and communication.

## Additional Constraints and Standards

- Reference stacks prioritize developer accessibility and reproducibility. For example,
	Python 3.11 and FastAPI may be used for HTTP reference services; adjust per feature.
- Use containers where practical to ensure reproducible environments on Linux.
- Documentation MUST be kept near the code. Update quickstarts when behavior changes.
- Do not exfiltrate secrets or make network calls unless explicitly required and documented.

## Development Workflow and Quality Gates

1. Authoring: Create/extend spec → run planning script → produce plan and research.
2. Design: Define data-model.md and contracts/ before writing code.
3. Implementation: Follow smallest-diff principle; keep commits logically scoped.
4. Knowledge Capture: Create PHRs automatically after meaningful work; propose ADRs when significant decisions occur.
5. Quality Gates (must be PASS before merge):
	 - Build (if applicable)
	 - Lint/Typecheck
	 - Tests (unit/integration/contract as applicable)
6. Security: Verify no secrets in code; configuration via env and docs.

## Governance

- This constitution supersedes informal practices where conflicts arise.
- Amendments require: a PR with a Sync Impact Report (like above), a clear version bump
	per semantic versioning, and reviewer approval. Migration notes are required for
	breaking changes in contracts or workflows.
- Compliance: Reviewers verify alignment with principles and quality gates. Exceptions
	MUST be justified and recorded.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): Original adoption date unknown | **Last Amended**: 2025-10-19

# [PROJECT_NAME] Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### [PRINCIPLE_1_NAME]
<!-- Example: I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### [PRINCIPLE_3_NAME]
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
[PRINCIPLE_3_DESCRIPTION]
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### [PRINCIPLE_4_NAME]
<!-- Example: IV. Integration Testing -->
[PRINCIPLE_4_DESCRIPTION]
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### [PRINCIPLE_5_NAME]
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
[PRINCIPLE_5_DESCRIPTION]
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

### [PRINCIPLE_6_NAME]


[PRINCIPLE__DESCRIPTION]

## [SECTION_2_NAME]
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->

[SECTION_2_CONTENT]
<!-- Example: Technology stack requirements, compliance standards, deployment policies, etc. -->

## [SECTION_3_NAME]
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->

[SECTION_3_CONTENT]
<!-- Example: Code review requirements, testing gates, deployment approval process, etc. -->

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

[GOVERNANCE_RULES]
<!-- Example: All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance -->

**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->
