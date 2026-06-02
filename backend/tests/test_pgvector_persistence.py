import pytest

from app.core.config import Settings, get_settings
from app.rag.postgres_store import PGVECTOR_EXTENSION_SQL, build_pgvector_tables
from app.rag.store import InMemoryRagStore
from app.rag.store_factory import build_rag_store


class FakePostgresStore:
    def __init__(self, database_url: str, vector_dimensions: int) -> None:
        self.database_url = database_url
        self.vector_dimensions = vector_dimensions


def test_default_store_backend_is_memory(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("RAG_STORE_BACKEND", raising=False)
    get_settings.cache_clear()

    settings = get_settings()

    assert settings.rag_store_backend == "memory"
    assert isinstance(build_rag_store(settings), InMemoryRagStore)
    get_settings.cache_clear()


def test_postgres_store_backend_uses_database_url_and_dimensions(monkeypatch: pytest.MonkeyPatch) -> None:
    import app.rag.postgres_store as postgres_store

    monkeypatch.setattr(postgres_store, "PostgresRagStore", FakePostgresStore)
    settings = Settings(
        rag_store_backend="postgres",
        database_url="postgresql+psycopg://postgres:postgres@localhost:5432/llm_kit",
        rag_embedding_dimensions=384,
    )

    store = build_rag_store(settings)

    assert isinstance(store, FakePostgresStore)
    assert store.database_url == settings.database_url
    assert store.vector_dimensions == 384


def test_invalid_store_backend_fails_fast() -> None:
    settings = Settings(rag_store_backend="sqlite")

    with pytest.raises(ValueError, match="RAG_STORE_BACKEND"):
        build_rag_store(settings)


def test_pgvector_schema_mapping_contains_required_tables_and_columns() -> None:
    tables = build_pgvector_tables(vector_dimensions=96)

    assert set(tables.metadata.tables) == {"rag_documents", "rag_chunks", "rag_query_traces"}
    assert {
        "id",
        "title",
        "source_type",
        "source_uri",
        "status",
        "chunks",
        "error_message",
        "created_at",
        "updated_at",
    }.issubset(tables.documents.columns.keys())
    assert {
        "id",
        "document_id",
        "chunk_index",
        "title_path",
        "content",
        "token_count",
        "embedding",
        "embedding_model",
        "embedding_provider",
    }.issubset(tables.chunks.columns.keys())
    assert {
        "id",
        "question",
        "provider",
        "model",
        "top_k",
        "rerank_enabled",
        "latency_ms",
        "input_tokens",
        "output_tokens",
        "estimated_cost",
        "answer_status",
        "created_at",
    }.issubset(tables.query_traces.columns.keys())
    assert "VECTOR" in str(tables.chunks.c.embedding.type).upper()


def test_pgvector_schema_enables_extension_before_table_creation() -> None:
    assert PGVECTOR_EXTENSION_SQL == "CREATE EXTENSION IF NOT EXISTS vector"
