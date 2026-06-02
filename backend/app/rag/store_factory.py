from __future__ import annotations

from app.core.config import Settings
from app.rag.store import InMemoryRagStore, RagStore


def build_rag_store(settings: Settings) -> RagStore:
    backend = settings.rag_store_backend.lower().strip()
    if backend == "memory":
        return InMemoryRagStore()
    if backend == "postgres":
        from app.rag.postgres_store import PostgresRagStore

        return PostgresRagStore(
            database_url=settings.database_url,
            vector_dimensions=settings.rag_embedding_dimensions,
        )
    raise ValueError("RAG_STORE_BACKEND must be either 'memory' or 'postgres'.")
