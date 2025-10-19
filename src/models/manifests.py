from __future__ import annotations

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field, field_validator


class Pricing(BaseModel):
    model: str
    currency: str
    rates: Dict[str, float] = Field(default_factory=dict)
    tiers: Optional[List[Dict[str, Any]]] = None


class TrustMetrics(BaseModel):
    score: float = Field(ge=0.0, le=100.0)
    invocations_30d: int = Field(ge=0)
    success_rate: float = Field(ge=0.0, le=1.0)


class Capability(BaseModel):
    name: str
    description: str
    input_schema: Dict[str, Any] = Field(default_factory=dict)
    output_schema: Dict[str, Any] = Field(default_factory=dict)
    sla: Optional[Dict[str, Any]] = None


class AgentManifest(BaseModel):
    id: str
    version: str
    organization: str
    capabilities: List[Capability]
    pricing: Optional[Pricing] = None
    trust: Optional[TrustMetrics] = None

    @field_validator("capabilities")
    @classmethod
    def names_unique(cls, v: List[Capability]) -> List[Capability]:
        seen = set()
        for c in v:
            if c.name in seen:
                raise ValueError(f"duplicate capability name: {c.name}")
            seen.add(c.name)
        return v
