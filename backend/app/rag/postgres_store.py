from __future__ import annotations

from dataclasses import dataclass
from uuid import uuid4

from pgvector.sqlalchemy import Vector
from sqlalchemy import (
    Boolean,
    Column,
    Float,
    ForeignKey,
    Integer,
    MetaData,
    String,
    Table,
    Text,
    create_engine,
    func,
    insert,
    select,
    text,
    update,
)
from sqlalchemy.orm import Session, sessionmaker

from app.rag.store import ChunkRecord, DocumentRecord, QueryTraceRecord, utc_now

PGVECTOR_EXTENSION_SQL = "CREATE EXTENSION IF NOT EXISTS vector"


@dataclass(frozen=True)
class PgvectorTables:
    metadata: MetaData
    documents: Table
    chunks: Table
    query_traces: Table


def build_pgvector_tables(vector_dimensions: int) -> PgvectorTables:
    metadata = MetaData()
    documents = Table(
        "rag_documents",
        metadata,
        Column("id", String, primary_key=True),
        Column("title", String, nullable=False),
        Column("source_type", String, nullable=False),
        Column("source_uri", String, nullable=True),
        Column("status", String, nullable=False),
        Column("chunks", Integer, nullable=False, default=0),
        Column("error_message", Text, nullable=True),
        Column("created_at", String, nullable=False),
        Column("updated_at", String, nullable=False),
    )
    chunks = Table(
        "rag_chunks",
        metadata,
        Column("id", String, primary_key=True),
        Column("document_id", String, ForeignKey("rag_documents.id"), nullable=False, index=True),
        Column("chunk_index", Integer, nullable=False),
        Column("title_path", String, nullable=False),
        Column("content", Text, nullable=False),
        Column("token_count", Integer, nullable=False),
        Column("embedding", Vector(vector_dimensions), nullable=False),
        Column("embedding_model", String, nullable=False),
        Column("embedding_provider", String, nullable=False),
    )
    query_traces = Table(
        "rag_query_traces",
        metadata,
        Column("id", String, primary_key=True),
        Column("question", Text, nullable=False),
        Column("provider", String, nullable=False),
        Column("model", String, nullable=False),
        Column("top_k", Integer, nullable=False),
        Column("rerank_enabled", Boolean, nullable=False),
        Column("latency_ms", Integer, nullable=False),
        Column("input_tokens", Integer, nullable=False),
        Column("output_tokens", Integer, nullable=False),
        Column("estimated_cost", Float, nullable=False),
        Column("answer_status", String, nullable=False),
        Column("created_at", String, nullable=False),
    )
    return PgvectorTables(
        metadata=metadata,
        documents=documents,
        chunks=chunks,
        query_traces=query_traces,
    )


class PostgresRagStore:
    def __init__(self, database_url: str, vector_dimensions: int) -> None:
        self._engine = create_engine(database_url, future=True)
        self._session_factory = sessionmaker(self._engine, expire_on_commit=False, class_=Session)
        self._tables = build_pgvector_tables(vector_dimensions)
        self._initialize_schema()

    def create_document(self, title: str, source_type: str, source_uri: str | None) -> DocumentRecord:
        record = DocumentRecord(
            id=f"doc_{uuid4().hex[:10]}",
            title=title,
            source_type=source_type,
            source_uri=source_uri,
            status="queued",
        )
        with self._session_factory() as session:
            session.execute(insert(self._tables.documents).values(_document_to_row(record)))
            session.commit()
        return record

    def update_document(
        self,
        document_id: str,
        *,
        status: str,
        chunks: int = 0,
        error_message: str | None = None,
    ) -> None:
        with self._session_factory() as session:
            session.execute(
                update(self._tables.documents)
                .where(self._tables.documents.c.id == document_id)
                .values(
                    status=status,
                    chunks=chunks,
                    error_message=error_message,
                    updated_at=utc_now(),
                )
            )
            session.commit()

    def add_chunks(self, chunks: list[ChunkRecord]) -> None:
        if not chunks:
            return
        with self._session_factory() as session:
            session.execute(insert(self._tables.chunks), [_chunk_to_row(chunk) for chunk in chunks])
            session.commit()

    def list_documents(self) -> list[DocumentRecord]:
        with self._session_factory() as session:
            rows = session.execute(
                select(self._tables.documents).order_by(self._tables.documents.c.created_at)
            ).mappings()
            return [_document_from_row(row) for row in rows]

    def get_document(self, document_id: str) -> DocumentRecord | None:
        with self._session_factory() as session:
            row = session.execute(
                select(self._tables.documents).where(self._tables.documents.c.id == document_id)
            ).mappings().first()
            return _document_from_row(row) if row else None

    def list_indexed_chunks(self) -> list[ChunkRecord]:
        with self._session_factory() as session:
            rows = session.execute(
                select(self._tables.chunks)
                .join(
                    self._tables.documents,
                    self._tables.chunks.c.document_id == self._tables.documents.c.id,
                )
                .where(self._tables.documents.c.status == "indexed")
                .order_by(self._tables.chunks.c.document_id, self._tables.chunks.c.chunk_index)
            ).mappings()
            return [_chunk_from_row(row) for row in rows]

    def add_trace(self, trace: QueryTraceRecord) -> None:
        with self._session_factory() as session:
            session.execute(insert(self._tables.query_traces).values(_trace_to_row(trace)))
            session.commit()

    def is_sample_seeded(self) -> bool:
        with self._session_factory() as session:
            count = session.execute(
                select(func.count())
                .select_from(self._tables.documents)
                .where(
                    self._tables.documents.c.source_uri.like("samples/%"),
                    self._tables.documents.c.status == "indexed",
                )
            ).scalar_one()
            return count > 0

    def mark_sample_seeded(self) -> None:
        return None

    def _initialize_schema(self) -> None:
        with self._engine.begin() as connection:
            connection.execute(text(PGVECTOR_EXTENSION_SQL))
            self._tables.metadata.create_all(connection)


def _document_to_row(record: DocumentRecord) -> dict[str, object]:
    return {
        "id": record.id,
        "title": record.title,
        "source_type": record.source_type,
        "source_uri": record.source_uri,
        "status": record.status,
        "chunks": record.chunks,
        "error_message": record.error_message,
        "created_at": record.created_at,
        "updated_at": record.updated_at,
    }


def _document_from_row(row: object) -> DocumentRecord:
    data = dict(row)
    return DocumentRecord(
        id=str(data["id"]),
        title=str(data["title"]),
        source_type=str(data["source_type"]),
        source_uri=data["source_uri"],
        status=str(data["status"]),
        chunks=int(data["chunks"]),
        error_message=data["error_message"],
        created_at=str(data["created_at"]),
        updated_at=str(data["updated_at"]),
    )


def _chunk_to_row(record: ChunkRecord) -> dict[str, object]:
    return {
        "id": record.id,
        "document_id": record.document_id,
        "chunk_index": record.chunk_index,
        "title_path": record.title_path,
        "content": record.content,
        "token_count": record.token_count,
        "embedding": record.embedding,
        "embedding_model": record.embedding_model,
        "embedding_provider": record.embedding_provider,
    }


def _chunk_from_row(row: object) -> ChunkRecord:
    data = dict(row)
    return ChunkRecord(
        id=str(data["id"]),
        document_id=str(data["document_id"]),
        chunk_index=int(data["chunk_index"]),
        title_path=str(data["title_path"]),
        content=str(data["content"]),
        token_count=int(data["token_count"]),
        embedding=list(data["embedding"]),
        embedding_model=str(data["embedding_model"]),
        embedding_provider=str(data["embedding_provider"]),
    )


def _trace_to_row(record: QueryTraceRecord) -> dict[str, object]:
    return {
        "id": record.id,
        "question": record.question,
        "provider": record.provider,
        "model": record.model,
        "top_k": record.top_k,
        "rerank_enabled": record.rerank_enabled,
        "latency_ms": record.latency_ms,
        "input_tokens": record.input_tokens,
        "output_tokens": record.output_tokens,
        "estimated_cost": record.estimated_cost,
        "answer_status": record.answer_status,
        "created_at": record.created_at,
    }
