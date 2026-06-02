from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from fastapi import HTTPException


@dataclass(frozen=True)
class AppError(Exception):
    error_type: str
    message: str
    status_code: int = 400
    retryable: bool = False
    provider: str | None = None


def app_error_to_http(error: AppError, trace_id: str | None = None) -> HTTPException:
    detail: dict[str, Any] = {
        "trace_id": trace_id,
        "error": {
            "type": error.error_type,
            "message": error.message,
            "retryable": error.retryable,
            "provider": error.provider,
        },
    }
    return HTTPException(status_code=error.status_code, detail=detail)
