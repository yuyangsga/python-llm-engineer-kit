# Error Handling

> How errors are handled in this project.

---

## Overview

Backend API errors should follow the standard error response described in `architecture/api-contracts.md`.

Route functions should not hand-craft error payloads. Raise or convert `AppError` through `app_error_to_http`.

---

## Error Types

`backend/app/core/errors.py` defines:

```python
AppError(
    error_type: str,
    message: str,
    status_code: int = 400,
    retryable: bool = False,
    provider: str | None = None,
)
```

---

## Error Handling Patterns

- Service methods should catch domain errors and convert them at API boundary.
- Provider failures should map to standard error types such as `provider_error`, `timeout`, or `rate_limit` when provider-specific adapters are expanded.
- Validation failures should use `invalid_request`.

---

## API Error Responses

```json
{
  "trace_id": "trace_001",
  "error": {
    "type": "invalid_request",
    "message": "Rerank is reserved for later productionization.",
    "retryable": false,
    "provider": null
  }
}
```

---

## Common Mistakes

### Common Mistake: Silently Enabling Deferred Features

`rerank=true` is not supported in the MVP. Correct behavior is returning `invalid_request`, not silently ignoring the flag.
