# pgvector + SQLAlchemy Research

## Sources

- pgvector Python README: https://github.com/pgvector/pgvector-python
- SQLAlchemy Session Basics: https://docs.sqlalchemy.org/en/20/orm/session_basics.html
- pgvector Docker image: https://hub.docker.com/r/pgvector/pgvector

## Findings

- `pgvector-python` supports SQLAlchemy and SQLModel, including `VECTOR(dimensions)` columns and SQLAlchemy distance methods such as `l2_distance` and `cosine_distance`.
- The pgvector SQLAlchemy setup requires enabling the Postgres extension with `CREATE EXTENSION IF NOT EXISTS vector` before using vector columns.
- pgvector supports HNSW and IVFFlat indexes. For the first persistence task, table creation and exact search are enough; approximate indexes can be added after retrieval behavior is stable.
- SQLAlchemy recommends keeping session lifecycle outside domain objects. A module-level engine/session factory plus per-operation sessions keeps transaction scope explicit.
- The official pgvector Docker image provides a Postgres image with vector similarity search support, so local setup can use Compose without requiring users to install the extension manually.

## Repo Fit

- The current backend already has a store boundary with `DocumentRecord`, `ChunkRecord`, and `QueryTraceRecord`, so a `PostgresRagStore` can replace `InMemoryRagStore` without changing API routers.
- Existing retrieval combines vector and lexical scoring in Python. For a narrow first version, the Postgres store can persist vectors and return indexed chunks while preserving the current retriever behavior. A later task can push vector ordering into SQL with pgvector distance operators.
- Tests must continue to run without Docker or provider keys, so `InMemoryRagStore` should remain the default unless `RAG_STORE_BACKEND=postgres` is configured.

## Recommendation

Use SQLAlchemy + Psycopg 3 + pgvector-python for the first persistence pass:

- Add `RAG_STORE_BACKEND=memory|postgres`.
- Add `DATABASE_URL` for Postgres.
- Add a small schema initializer for local/demo use.
- Keep API response schemas unchanged.
- Keep in-memory store as test default.
