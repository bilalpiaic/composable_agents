---
id: 0007
title: Analyze spec-plan-tasks consistency
stage: general
date: 2025-10-19
surface: agent
model: unknown
feature: 001-composable-agent
branch: 001-composable-agent
user: unknown
command: "/.specify/scripts/bash/create-phr.sh --title 'Analyze spec-plan-tasks consistency' --stage general --json"
labels: ["analysis","consistency"]
links:
  spec: {{LINKS_SPEC}}
  ticket: {{LINKS_TICKET}}
  adr: {{LINKS_ADR}}
  pr: {{LINKS_PR}}
files:
{{FILES_YAML}}
tests:
{{TESTS_YAML}}
---

## Prompt

Follow instructions in `.github/prompts/sp.analyze.prompt.md` to perform a read-only analysis across spec.md, plan.md, tasks.md for inconsistencies, ambiguities, and coverage gaps.

## Response snapshot

Performed read-only analysis; found minor ambiguities and coverage gaps; no constitution-breaking conflicts. Produced a structured report with severity, coverage summary, and next actions. Offered to propose concrete remediation edits upon approval.

## Outcome

- ✅ Impact: {{OUTCOME_IMPACT}}
- 🧪 Tests: {{TESTS_SUMMARY}}
- 📁 Files: {{FILES_SUMMARY}}
- 🔁 Next prompts: {{NEXT_PROMPTS}}
- 🧠 Reflection: {{REFLECTION_NOTE}}

## Evaluation notes (flywheel)

- Failure modes observed: {{FAILURE_MODES}}
- Graders run and results (PASS/FAIL): {{GRADER_RESULTS}}
- Prompt variant (if applicable): {{PROMPT_VARIANT_ID}}
- Next experiment (smallest change to try): {{NEXT_EXPERIMENT}}
