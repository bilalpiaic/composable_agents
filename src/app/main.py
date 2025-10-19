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


class CapabilityModel(BaseModel):
    name: str
    description: str
    input_schema: Optional[Dict[str, Any]] = None
    output_schema: Optional[Dict[str, Any]] = None
    sla: Optional[Dict[str, Any]] = None


class A2AMessage(BaseModel):
    sender: str
    recipient: str
    intent: str
    payload: Dict[str, Any]
    class Context(BaseModel):
        timeout: Optional[int] = Field(None, description="milliseconds")

    class Billing(BaseModel):
        max_cost: Optional[float] = None

    context: Optional[Context] = None
    billing: Optional[Billing] = None


class MCPExecuteRequest(BaseModel):
    capability: str
    action: str
    parameters: Dict[str, Any]
    timestamp: Optional[datetime] = None


class MCPExecuteResponse(BaseModel):
    result: Optional[Any] = None
    timestamp: datetime
    error: Optional[Dict[str, Any]] = None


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
        # simplistic: return timestamp and echo result
        ts = datetime.now(timezone.utc)
        return MCPExecuteResponse(result={"ok": True, "capability": req.capability}, timestamp=ts)

    class OAuthTokenRequest(BaseModel):
        grant_type: str = "client_credentials"
        scope: Optional[str] = None  # space-delimited per RFC6749

    class OAuthTokenResponse(BaseModel):
        access_token: str
        token_type: str = "bearer"
        expires_in: int = 3600

    @app.post("/oauth/token", response_model=OAuthTokenResponse)
    async def oauth_token(req: OAuthTokenRequest):
        scopes_csv = ",".join((req.scope or "").split()) if req.scope else ""
        token = f"demo::client::{scopes_csv}"
        return OAuthTokenResponse(access_token=token)

    return app


app = create_app()
