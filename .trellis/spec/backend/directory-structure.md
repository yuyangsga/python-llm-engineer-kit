# Directory Structure

> How backend code is organized in this project.

---

## Overview

The backend currently lives under `backend/app` and is an API-only FastAPI service for the enterprise RAG MVP.

---

## Directory Layout

```text
backend/app/
├── api/        # FastAPI routers and request dependencies
├── core/       # config, errors, tracing
├── rag/        # parser, chunker, embeddings, retrieval, providers, service
└── main.py     # app factory and router registration
```

---

## Module Organization

- API routers should stay thin and delegate business logic to service classes.
- RAG business logic belongs in `backend/app/rag/`.
- Provider boundary code belongs in `backend/app/rag/embeddings.py` or `backend/app/rag/providers.py`.
- Shared request/response schemas belong in `backend/app/rag/schemas.py`.
- Do not put parsing, retrieval, provider calls, or eval logic directly in route functions.

---

## Naming Conventions

- Use snake_case file names.
- Router files should match endpoint groups, such as `documents.py`, `query.py`, and `evals.py`.
- Keep module names domain-specific rather than generic names such as `utils.py` unless the helper is truly cross-domain.

---

## Examples

- `backend/app/api/documents.py` delegates ingestion to `RagService`.
- `backend/app/rag/service.py` orchestrates ingestion, query, and eval.
- `backend/app/rag/retriever.py` owns retrieval scoring.
