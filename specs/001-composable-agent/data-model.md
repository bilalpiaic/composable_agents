# Data Model: Composable Agent Architecture (Reference Feature)

Date: 2025-10-19
Branch: 001-composable-agent

## Entities

### Capability
- name: string (unique within Agent)
- description: string
- input_schema: JSON Schema (object)
- output_schema: JSON Schema (object)
- sla: object (e.g., p95 latency)

### Agent
- id: string (DID)
- version: string
- organization: string
- capabilities: Capability[]
- pricing: Pricing
- trust: TrustMetrics

### Pricing
- model: string (e.g., per_invocation, per_1k_tokens)
- currency: string (ISO 4217)
- rates: object { per_invocation?: number, per_1k_tokens?: number }
- tiers: array (optional)

### TrustMetrics
- score: number (0-100)
- invocations_30d: integer
- success_rate: number (0-1)

### A2AMessage
- sender: string (DID)
- recipient: string (DID)
- intent: string
- payload: object
- context: object { timeout?: integer(ms) }
- billing: object { max_cost?: number }
- authorization: string (Bearer token)

### MCPExecuteRequest
- capability: string
- action: string
- parameters: object
- timestamp: string (ISO8601)
- authorization: string (Bearer token)

### MCPExecuteResponse
- result: object | string
- timestamp: string (ISO8601)
- error?: object { code: string, message: string }

## Validation Rules
- Enforce billing.max_cost when provided; reject with clear error if exceeded (FR-007).
- Validate capability existence before execute; return 4xx with structured error for invalid capability (SC-003).
- OAuth2 scopes required per endpoint: a2a.read for discovery; a2a.invoke for invocation; mcp.execute for MCP (FR-011).

## Persistence Notes (SQLite)
- File: ./data/registry.db (relative to repo root)
- On startup: create tables if not exists
- Use WAL mode to improve concurrency; handle locked DB with retry/backoff; document recovery for corruption