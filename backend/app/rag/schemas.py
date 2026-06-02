from __future__ import annotations

from pydantic import BaseModel, Field


class DocumentCreateRequest(BaseModel):
    title: str = Field(min_length=1)
    source_type: str = Field(default="markdown")
    content: str = Field(min_length=1)
    source_uri: str | None = None


class DocumentCreateResponse(BaseModel):
    document_id: str
    status: str
    chunks: int
    errors: list[str] = []


class DocumentStatusResponse(BaseModel):
    document_id: str
    title: str
    status: str
    chunks: int
    errors: list[str] = []


class DocumentSummary(BaseModel):
    document_id: str
    title: str
    source_type: str
    source_uri: str | None
    status: str
    chunks: int


class DocumentListResponse(BaseModel):
    documents: list[DocumentSummary]


class QueryRequest(BaseModel):
    question: str = Field(min_length=1)
    provider: str | None = None
    model: str | None = None
    top_k: int = Field(default=5, ge=1, le=20)
    rerank: bool = False


class Citation(BaseModel):
    document_id: str
    chunk_id: str
    title: str
    score: float
    quote: str


class Usage(BaseModel):
    input_tokens: int
    output_tokens: int
    estimated_cost: float


class QueryResponse(BaseModel):
    answer: str
    citations: list[Citation]
    usage: Usage
    latency_ms: int
    trace_id: str
    answer_status: str
    provider: str
    model: str


class EvalRequest(BaseModel):
    dataset_path: str = "backend/samples/eval/project-1-rag-eval-dataset.csv"
    seed_samples: bool = True
    provider: str | None = None
    model: str | None = None
    top_k: int = 5
    rerank: bool = False


class EvalFailure(BaseModel):
    id: str
    question: str
    reason: str
    expected_document: str
    actual_citations: list[str]


class EvalResponse(BaseModel):
    dataset: str
    items: int
    accuracy: float
    citation_hit_rate: float
    refusal_quality: float
    avg_latency_ms: float
    estimated_cost: float
    failures: list[EvalFailure]
