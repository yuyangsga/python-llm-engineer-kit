# Database Guidelines

> Database patterns and conventions for this project.

---

## Overview

The first RAG MVP uses `InMemoryRagStore` for local API demos and tests. This is a deliberate MVP choice so the pipeline can run without Postgres credentials.

The store boundary must preserve the future Postgres + pgvector shape: documents, chunks, query traces, and eval results.

---

## Query Patterns

- Keep storage access behind store/service methods.
- Do not let API routers read or write store internals directly.
- Retrieval code should consume `ChunkRecord` objects and remain independent from the concrete store backend.
- When pgvector is added, replace the store implementation rather than changing API schemas.

---

## Migrations

No migrations exist yet. When Postgres + pgvector is introduced, create migrations for:

- `documents`
- `chunks`
- `query_traces`
- `eval_results`
- pgvector extension and vector indexes

---

## Naming Conventions

Use snake_case names aligned with `architecture/data-models.md`:

- `document_id`
- `chunk_id`
- `title_path`
- `embedding_model`
- `estimated_cost`
- `answer_status`

---

## Common Mistakes

### Common Mistake: Treating In-Memory Store As Production Storage

**Symptom**: Tests pass but data disappears on restart.

**Cause**: `InMemoryRagStore` is for local demo and test only.

**Fix**: Add a pgvector-backed store before claiming production persistence.

**Prevention**: Keep README and demo docs explicit about the MVP storage limit.

---

## Scenario: Optional Postgres + pgvector Store

### 1. Scope / Trigger

- Trigger: Project 1 persists RAG documents, chunks, and query traces beyond process memory.
- Scope: `backend/app/rag/store.py`, `backend/app/rag/postgres_store.py`, `backend/app/rag/store_factory.py`, `backend/app/core/config.py`, `.env.example`, and local Docker Compose.

### 2. Signatures

- `RagStore.create_document(title, source_type, source_uri) -> DocumentRecord`
- `RagStore.update_document(document_id, status, chunks=0, error_message=None) -> None`
- `RagStore.add_chunks(chunks) -> None`
- `RagStore.list_documents() -> list[DocumentRecord]`
- `RagStore.get_document(document_id) -> DocumentRecord | None`
- `RagStore.list_indexed_chunks() -> list[ChunkRecord]`
- `RagStore.add_trace(trace) -> None`
- `RagStore.is_sample_seeded() -> bool`
- `RagStore.mark_sample_seeded() -> None`

### 3. Contracts

- `RAG_STORE_BACKEND=memory` uses `InMemoryRagStore`; this remains the default for tests.
- `RAG_STORE_BACKEND=postgres` uses `PostgresRagStore`.
- `DATABASE_URL` must be a SQLAlchemy-compatible Postgres URL, such as `postgresql+psycopg://postgres:postgres@localhost:5432/llm_kit`.
- `RAG_EMBEDDING_DIMENSIONS` controls the `Vector(dimensions)` column shape and should match the active embedding provider output.
- Postgres startup must run `CREATE EXTENSION IF NOT EXISTS vector` before creating chunk tables.

### 4. Validation & Error Matrix

- Unknown `RAG_STORE_BACKEND` -> fail fast during app/store construction.
- Missing or unreachable Postgres in `postgres` mode -> startup/store initialization failure, not silent fallback.
- `memory` mode -> never requires Docker or database credentials.
- Vector dimension mismatch -> database insert failure; fix the env/model pairing rather than coercing vectors silently.

### 5. Good/Base/Bad Cases

- Good: `RAG_STORE_BACKEND=postgres` with Docker Compose running persists indexed documents across API restarts.
- Base: no env override uses memory store and all unit tests pass without Docker.
- Bad: Postgres mode silently falling back to memory; this hides persistence failures and invalidates demos.

### 6. Tests Required

- Assert default settings select `InMemoryRagStore`.
- Assert invalid store backend fails fast.
- Assert pgvector schema metadata includes document, chunk, and query trace tables.
- Assert pgvector schema initialization includes `CREATE EXTENSION IF NOT EXISTS vector`.
- Re-run existing RAG API tests to prove API responses did not change.

### 7. Wrong vs Correct

#### Wrong

```python
if settings.rag_store_backend == "postgres":
    try:
        return PostgresRagStore(...)
    except Exception:
        return InMemoryRagStore()
```

This makes a broken persistent demo look successful while losing data on restart.

#### Correct

```python
if settings.rag_store_backend == "postgres":
    return PostgresRagStore(...)
```

Postgres mode should either persist data or fail clearly.
