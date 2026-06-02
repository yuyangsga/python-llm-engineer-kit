# Project 1: pgvector Persistence

## Goal

Replace the RAG MVP's demo-only in-memory persistence with an optional Postgres + pgvector-backed store while preserving the current API contract, deterministic local tests, and API-only demo flow.

## What I Already Know

- Project 1 already has a FastAPI RAG MVP with document ingestion, chunking, embeddings, retrieval, cited answers, refusal, and a 30-case eval dataset.
- The current storage boundary lives in `backend/app/rag/store.py` as `InMemoryRagStore`.
- Existing API contracts in `.trellis/spec/backend/rag-api-mvp.md` must not change.
- `architecture/data-models.md` defines the target shapes for documents, chunks, query traces, and eval results.
- The previous backend database guideline explicitly says pgvector should replace the store implementation without changing API schemas.
- Tests must still run without API keys or Docker.

## Assumptions

- This task should add real persistence as an optional backend, not remove the in-memory test/demo backend.
- Local development should use Docker Compose for Postgres + pgvector.
- Schema initialization can be simple and explicit for the MVP; Alembic migrations can be deferred until the next production-hardening pass.
- Retrieval can keep the current Python lexical/vector scoring first. Persisting vectors in pgvector is the key step for this task; SQL-side vector search can be a later optimization.

## Research References

- [`research/pgvector-sqlalchemy.md`](research/pgvector-sqlalchemy.md) — Use SQLAlchemy + Psycopg 3 + pgvector-python, keep session scope explicit, and use the official pgvector Docker image for local setup.

## Requirements

- Add a Postgres + pgvector store implementation for documents, chunks, and query traces.
- Preserve `InMemoryRagStore` as the default for tests and no-Docker local runs.
- Add config for `RAG_STORE_BACKEND=memory|postgres`, `DATABASE_URL`, and vector dimensions.
- Add Docker Compose for local Postgres + pgvector.
- Add a schema initialization path that enables the `vector` extension and creates required tables.
- Wire the FastAPI app to select the store backend from settings.
- Keep all existing API request/response schemas unchanged.
- Keep `POST /documents`, `GET /documents/{id}/status`, `GET /documents`, `POST /query`, and `POST /eval/rag` behavior intact.
- Add tests for store backend selection and persistence behavior without requiring Docker.
- Update backend README/demo docs with Postgres setup and the explicit memory fallback.

## Acceptance Criteria

- [ ] `python -m pytest` passes without Docker and without provider keys.
- [ ] With default settings, the backend still uses in-memory storage.
- [ ] With `RAG_STORE_BACKEND=postgres`, app startup creates/uses a pgvector-capable Postgres store.
- [ ] Schema setup includes `CREATE EXTENSION IF NOT EXISTS vector`.
- [ ] Persisted document records include title, source type, source URI, status, error message, chunk count, and timestamps.
- [ ] Persisted chunk records include document id, chunk index, title path, content, token count, embedding provider/model, and embedding vector.
- [ ] Persisted query traces include provider/model, top_k, rerank flag, latency, usage, estimated cost, and answer status.
- [ ] API responses remain compatible with the existing RAG MVP contract.
- [ ] README documents memory mode, Postgres mode, Docker Compose startup, and schema initialization.

## Definition of Done

- Tests added or updated for store selection and persistence mapping.
- Existing RAG API tests still pass.
- Docs updated for setup and local demo.
- `.trellis/spec/backend/` updated if new database conventions or contracts emerge.
- No generated database artifacts or local volumes committed.

## Technical Approach

### Store Boundary

- Introduce a shared `RagStore` protocol or base interface.
- Keep `InMemoryRagStore` compatible with that interface.
- Add `PostgresRagStore` with SQLAlchemy sessions and ORM/table models.
- Keep API routers unchanged; `create_app()` should construct the correct store from settings.

### Schema

- Use SQLAlchemy declarative models for:
  - `rag_documents`
  - `rag_chunks`
  - `rag_query_traces`
- Enable pgvector with raw SQL during schema initialization.
- Use `VECTOR(<embedding_dimensions>)` for chunk embeddings.

### Local Runtime

- Add `docker-compose.yml` service for pgvector Postgres.
- Default tests use memory mode.
- Postgres mode is opt-in through environment variables.

## Decision (ADR-lite)

**Context**: The RAG MVP works but loses data on restart and does not yet satisfy the project roadmap's Postgres + pgvector persistence goal.

**Decision**: Add optional Postgres + pgvector persistence while keeping memory mode as the default test backend.

**Consequences**: The API becomes closer to a real production architecture without making local tests depend on Docker. A later task can add Alembic, SQL-side vector ranking, metadata filters, and HNSW/IVFFlat index tuning.

## Out of Scope

- Alembic migrations.
- Async ingestion/Celery.
- SQL-side hybrid retrieval optimization.
- Rerank.
- Workspace permissions and multi-tenant authorization.
- PDF/web ingestion.
- Frontend changes.

## Implementation Plan

### PR1: Database Plumbing

- Add dependencies and settings.
- Add Docker Compose.
- Add SQLAlchemy database module and schema initializer.

### PR2: Store Implementation

- Add store protocol.
- Implement `PostgresRagStore`.
- Wire app store selection.

### PR3: Tests And Docs

- Add persistence/selection tests.
- Keep existing RAG API tests green.
- Update backend README and project demo docs.

## Technical Notes

- Current store: `backend/app/rag/store.py`
- Current app wiring: `backend/app/main.py`
- Current settings: `backend/app/core/config.py`
- Current tests: `backend/tests/test_rag_api.py`
- Existing RAG API spec: `.trellis/spec/backend/rag-api-mvp.md`
- Existing database guideline: `.trellis/spec/backend/database-guidelines.md`
