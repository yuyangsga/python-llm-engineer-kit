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
