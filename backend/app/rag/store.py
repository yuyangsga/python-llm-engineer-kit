from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Protocol
from uuid import uuid4


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class DocumentRecord:
    id: str
    title: str
    source_type: str
    source_uri: str | None
    status: str
    chunks: int = 0
    error_message: str | None = None
    created_at: str = field(default_factory=utc_now)
    updated_at: str = field(default_factory=utc_now)


@dataclass
class ChunkRecord:
    id: str
    document_id: str
    chunk_index: int
    title_path: str
    content: str
    token_count: int
    embedding: list[float]
    embedding_model: str
    embedding_provider: str


@dataclass
class QueryTraceRecord:
    id: str
    question: str
    provider: str
    model: str
    top_k: int
    rerank_enabled: bool
    latency_ms: int
    input_tokens: int
    output_tokens: int
    estimated_cost: float
    answer_status: str
    created_at: str = field(default_factory=utc_now)


class RagStore(Protocol):
    def create_document(self, title: str, source_type: str, source_uri: str | None) -> DocumentRecord:
        ...

    def update_document(
        self,
        document_id: str,
        *,
        status: str,
        chunks: int = 0,
        error_message: str | None = None,
    ) -> None:
        ...

    def add_chunks(self, chunks: list[ChunkRecord]) -> None:
        ...

    def list_documents(self) -> list[DocumentRecord]:
        ...

    def get_document(self, document_id: str) -> DocumentRecord | None:
        ...

    def list_indexed_chunks(self) -> list[ChunkRecord]:
        ...

    def add_trace(self, trace: QueryTraceRecord) -> None:
        ...

    def is_sample_seeded(self) -> bool:
        ...

    def mark_sample_seeded(self) -> None:
        ...


class InMemoryRagStore:
    def __init__(self) -> None:
        self.documents: dict[str, DocumentRecord] = {}
        self.chunks: dict[str, ChunkRecord] = {}
        self.query_traces: dict[str, QueryTraceRecord] = {}
        self._sample_seeded = False

    def create_document(self, title: str, source_type: str, source_uri: str | None) -> DocumentRecord:
        record = DocumentRecord(
            id=f"doc_{uuid4().hex[:10]}",
            title=title,
            source_type=source_type,
            source_uri=source_uri,
            status="queued",
        )
        self.documents[record.id] = record
        return record

    def update_document(self, document_id: str, *, status: str, chunks: int = 0, error_message: str | None = None) -> None:
        record = self.documents[document_id]
        record.status = status
        record.chunks = chunks
        record.error_message = error_message
        record.updated_at = utc_now()

    def add_chunks(self, chunks: list[ChunkRecord]) -> None:
        for chunk in chunks:
            self.chunks[chunk.id] = chunk

    def list_documents(self) -> list[DocumentRecord]:
        return sorted(self.documents.values(), key=lambda item: item.created_at)

    def get_document(self, document_id: str) -> DocumentRecord | None:
        return self.documents.get(document_id)

    def list_indexed_chunks(self) -> list[ChunkRecord]:
        indexed_document_ids = {doc.id for doc in self.documents.values() if doc.status == "indexed"}
        return [chunk for chunk in self.chunks.values() if chunk.document_id in indexed_document_ids]

    def add_trace(self, trace: QueryTraceRecord) -> None:
        self.query_traces[trace.id] = trace

    def is_sample_seeded(self) -> bool:
        return self._sample_seeded

    def mark_sample_seeded(self) -> None:
        self._sample_seeded = True
