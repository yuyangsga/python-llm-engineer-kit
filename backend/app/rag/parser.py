from __future__ import annotations

import re

from app.core.errors import AppError

SUPPORTED_SOURCE_TYPES = {"markdown", "md", "txt", "text"}


def parse_document(source_type: str, content: str) -> str:
    normalized_type = source_type.lower().strip()
    if normalized_type not in SUPPORTED_SOURCE_TYPES:
        raise AppError(
            error_type="invalid_request",
            message=f"Unsupported source_type '{source_type}'. Use markdown or txt for the MVP.",
            status_code=422,
        )
    cleaned = content.replace("\r\n", "\n").replace("\r", "\n").strip()
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    if not cleaned:
        raise AppError(
            error_type="invalid_request",
            message="Document content is empty after parsing.",
            status_code=422,
        )
    return cleaned
