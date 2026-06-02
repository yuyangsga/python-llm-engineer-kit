# Quality Guidelines

> Code quality standards for backend development.

---

## Overview

Backend changes should keep the API-only RAG MVP runnable without external provider credentials.

Tests should cover ingestion, status, query with citations, refusal, deferred rerank, and eval.

---

## Forbidden Patterns

- Do not require external LLM keys for unit tests.
- Do not put provider-specific payload parsing in business logic.
- Do not silently answer unanswerable questions when retrieval is below threshold.
- Do not hide MVP limitations such as in-memory storage.

---

## Required Patterns

- Use deterministic demo providers for local tests.
- Keep real provider integrations behind provider interfaces.
- Return `trace_id`, `usage`, `latency_ms`, `answer_status`, provider, and model from `/query`.
- Keep `rerank=false` as the MVP default.

---

## Testing Requirements

Run:

```bash
python -m pytest
```

Required assertions for the RAG MVP:

- `/health` returns 200.
- `POST /documents` indexes Markdown/TXT content.
- `GET /documents/{id}/status` returns chunk count.
- `POST /query` returns citations for answerable questions.
- `POST /query` refuses unanswerable questions.
- `rerank=true` returns `invalid_request`.
- `POST /eval/rag` runs the 30-case starter dataset.

---

## Code Review Checklist

- Are API contracts still aligned with `architecture/api-contracts.md`?
- Do tests run without API keys?
- Are provider defaults and fallback behavior documented?
- Are failure cases categorized instead of hidden?
