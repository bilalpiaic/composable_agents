from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Optional, Set

from fastapi import Depends, HTTPException, Request, status


REQUIRED_SCOPES = {
    "capabilities:read": {"a2a.read"},
    "a2a:invoke": {"a2a.invoke"},
    "mcp:execute": {"mcp.execute"},
}


@dataclass(frozen=True)
class Token:
    subject: str
    scopes: Set[str]


def parse_bearer_token(auth_header: Optional[str]) -> Optional[str]:
    if not auth_header:
        return None
    parts = auth_header.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None
    return parts[1]


def decode_token(token: str) -> Optional[Token]:
    """
    Demo-only decoder:
    - token format: demo::<subject>::<scope1,scope2>
    - example: "demo::svc-a::a2a.read,a2a.invoke"
    """
    if not token or "::" not in token:
        return None
    try:
        prefix, subject, scopes_csv = token.split("::", 2)
    except ValueError:
        return None
    if prefix != "demo":
        return None
    scopes = set(filter(None, (s.strip() for s in scopes_csv.split(","))))
    return Token(subject=subject, scopes=scopes)


async def get_token(request: Request) -> Token:
    header = request.headers.get("Authorization")
    raw = parse_bearer_token(header)
    if not raw:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "unauthorized", "message": "Missing or invalid token"},
        )
    token = decode_token(raw)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"code": "unauthorized", "message": "Missing or invalid token"},
        )
    return token


def require_scopes(required: Iterable[str]):
    required_set = set(required)

    async def _dep(token: Token = Depends(get_token)) -> Token:
        if not required_set.issubset(token.scopes):
            # pick first missing for message clarity
            missing = next(iter(required_set - token.scopes)) if required_set - token.scopes else "unknown"
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "code": "insufficient_scope",
                    "message": f"Required scope {missing} not present",
                },
            )
        return token

    return _dep
