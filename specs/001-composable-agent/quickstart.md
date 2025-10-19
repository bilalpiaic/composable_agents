# Quickstart: Composable Agent Reference

This quickstart runs local reference endpoints for A2A discovery/invoke and MCP execute, using OAuth2 (demo) and a SQLite-backed registry.

## Prerequisites
- Python 3.11+

## Steps
1) Install dependencies (to be defined during implementation).
2) Start the reference server (to be defined during implementation).
3) Obtain a demo token (stub endpoint):
   - POST /oauth/token → returns access_token with requested scopes
4) Call endpoints:
   - GET /capabilities with scope a2a.read
   - POST /a2a/invoke with scope a2a.invoke (billing.max_cost enforced)
   - POST /execute with scope mcp.execute

## Notes
- SQLite DB is at ./data/registry.db; created on first run. If DB lock occurs, retry or stop the process using the file. For corruption, follow the recovery steps in research.md.
- OpenAPI contract is at `specs/001-composable-agent/contracts/openapi.yaml`.
 - Manifest validation instructions: see `docs/validation.md`.