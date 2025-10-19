from __future__ import annotations

from fastapi import HTTPException, status


def unauthorized():
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail={"code": "unauthorized", "message": "Missing or invalid token"},
    )


def insufficient_scope(scope: str):
    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail={"code": "insufficient_scope", "message": f"Required scope {scope} not present"},
    )


def request_timeout():
    return HTTPException(
        status_code=status.HTTP_408_REQUEST_TIMEOUT,
        detail={"code": "timeout", "message": "Operation exceeded context.timeout"},
    )


def unknown_capability(name: str):
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"code": "unknown_capability", "message": f"Unknown capability: {name}"},
    )
