from __future__ import annotations

import logging
import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from .auth import Token, require_scopes
from .registry import Capability as DbCapability, Registry


class ErrorModel(BaseModel):
    code: str
    message: str


class PricingModel(BaseModel):
    model: Optional[str] = None
    currency: Optional[str] = None
    rates: Optional[Dict[str, float]] = None


class TrustModel(BaseModel):
    score: Optional[float] = None
    invocations_30d: Optional[int] = None
    success_rate: Optional[float] = None


class CapabilityModel(BaseModel):
    name: str
    description: str
    input_schema: Optional[Dict[str, Any]] = None
    output_schema: Optional[Dict[str, Any]] = None
    sla: Optional[Dict[str, Any]] = None
    pricing: Optional[PricingModel] = None
    trust: Optional[TrustModel] = None


class A2AContext(BaseModel):
    timeout: Optional[int] = Field(None, description="milliseconds")


class A2ABilling(BaseModel):
    max_cost: Optional[float] = None


class A2AMessage(BaseModel):
    sender: str
    recipient: str
    intent: str
    payload: Dict[str, Any]
    context: Optional[A2AContext] = None
    billing: Optional[A2ABilling] = None


class MCPExecuteRequest(BaseModel):
    capability: str
    action: str
    parameters: Dict[str, Any]
    timestamp: Optional[datetime] = None


class MCPExecuteResponse(BaseModel):
    result: Optional[Any] = None
    timestamp: datetime
    error: Optional[Dict[str, Any]] = None


class OAuthTokenRequest(BaseModel):
    grant_type: str = "client_credentials"
    scope: Optional[str] = None  # space-delimited per RFC6749


class OAuthTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = 3600


def _setup_logging() -> None:
    level_name = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(name)s %(message)s")


def create_app() -> FastAPI:
    _setup_logging()
    app = FastAPI(title="Composable Agent Reference APIs", version="0.1.0")
    registry = Registry()

    # seed a demo capability for discovery
    registry.upsert_capability(
        DbCapability(
            name="echo",
            description="Echo back the input payload",
            input_schema="{}",
            output_schema="{}",
            p95_latency_ms=50,
        )
    )

    @app.get(
        "/capabilities",
        response_model=List[CapabilityModel],
        responses={
            401: {"model": ErrorModel, "description": "Unauthorized"},
            403: {"model": ErrorModel, "description": "Forbidden"},
        },
    )
    async def list_capabilities(token: Token = Depends(require_scopes(["a2a.read"]))):
        caps = registry.list_capabilities()
        result: List[CapabilityModel] = []
        for c in caps:
            sla = {"p95_latency_ms": c.p95_latency_ms} if c.p95_latency_ms is not None else None
            result.append(
                CapabilityModel(
                    name=c.name,
                    description=c.description,
                    input_schema={},
                    output_schema={},
                    sla=sla,
                    pricing=PricingModel(model="demo", currency="USD", rates={"per_invocation": 0.0}),
                    trust=TrustModel(score=0.99, invocations_30d=1, success_rate=1.0),
                )
            )
        return result

    @app.post(
        "/a2a/invoke",
        responses={
            200: {"description": "Invocation result"},
            400: {"description": "Bad Request"},
            401: {"model": ErrorModel, "description": "Unauthorized"},
            403: {"model": ErrorModel, "description": "Forbidden"},
            408: {"model": ErrorModel, "description": "Request Timeout"},
        },
    )
    async def a2a_invoke(msg: A2AMessage, token: Token = Depends(require_scopes(["a2a.invoke"]))):
        # simple timeout emulation
        if msg.context and msg.context.timeout is not None and msg.context.timeout <= 0:
            raise HTTPException(
                status_code=status.HTTP_408_REQUEST_TIMEOUT,
                detail={"code": "timeout", "message": "Operation exceeded context.timeout"},
            )
        # enforce billing.max_cost (demo: require it to be >= 0.0; reject if max_cost == 0)
        if msg.billing and msg.billing.max_cost is not None and msg.billing.max_cost <= 0:
            raise HTTPException(
                status_code=status.HTTP_402_PAYMENT_REQUIRED,
                detail={"code": "billing_limit", "message": "Billing limit exceeded or zero budget"},
            )
        # demo behavior: echo back
        return {"echo": msg.payload}

    @app.post(
        "/execute",
        response_model=MCPExecuteResponse,
        responses={
            400: {"description": "Bad Request"},
            401: {"model": ErrorModel, "description": "Unauthorized"},
            403: {"model": ErrorModel, "description": "Forbidden"},
            404: {"description": "Unknown capability"},
        },
    )
    async def execute(req: MCPExecuteRequest, token: Token = Depends(require_scopes(["mcp.execute"]))):
        # capability validation
        if not registry.capability_exists(req.capability):
            from .errors import unknown_capability
            raise unknown_capability(req.capability)
        # simplistic: return timestamp and echo result; also audit log
        ts = datetime.now(timezone.utc)
        try:
            audit_line = f"{ts.isoformat()} capability={req.capability} action={req.action} subject={token.subject}\n"
            audit_path = os.getenv("MCP_AUDIT_LOG", "./data/mcp_audit.log")
            with open(audit_path, "a", encoding="utf-8") as fh:
                fh.write(audit_line)
        except Exception:  # best-effort audit
            logging.getLogger(__name__).warning("Audit log write failed", exc_info=True)
        return MCPExecuteResponse(result={"ok": True, "capability": req.capability}, timestamp=ts)

    @app.post("/oauth/token", response_model=OAuthTokenResponse)
    async def oauth_token(req: OAuthTokenRequest):
        scopes_csv = ",".join((req.scope or "").split()) if req.scope else ""
        token = f"demo::client::{scopes_csv}"
        return OAuthTokenResponse(access_token=token)

    return app


app = create_app()
