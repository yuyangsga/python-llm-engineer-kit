from __future__ import annotations

from time import perf_counter
from uuid import uuid4

from app.core.config import Settings
from app.core.errors import AppError, app_error_to_http
from app.core.tracing import new_trace_id
from app.rag.chunker import chunk_text
from app.rag.embeddings import build_embedding_provider
from app.rag.eval_runner import load_eval_cases
from app.rag.parser import parse_document
from app.rag.providers import build_answer_provider
from app.rag.retriever import retrieve_top_k
from app.rag.samples import load_sample_documents
from app.rag.schemas import (
    Citation,
    DocumentCreateResponse,
    DocumentListResponse,
    DocumentStatusResponse,
    DocumentSummary,
    EvalFailure,
    EvalRequest,
    EvalResponse,
    QueryRequest,
    QueryResponse,
    Usage,
)
from app.rag.store import ChunkRecord, InMemoryRagStore, QueryTraceRecord


class RagService:
    def __init__(self, settings: Settings, store: InMemoryRagStore) -> None:
        self.settings = settings
        self.store = store

    def ingest_document(
        self,
        *,
        title: str,
        source_type: str,
        content: str,
        source_uri: str | None = None,
    ) -> DocumentCreateResponse:
        document = self.store.create_document(title=title, source_type=source_type, source_uri=source_uri)
        try:
            self.store.update_document(document.id, status="indexing")
            parsed = parse_document(source_type=source_type, content=content)
            parsed_chunks = chunk_text(parsed)
            embedding_provider = build_embedding_provider(self.settings)
            embeddings = embedding_provider.embed_texts([chunk.content for chunk in parsed_chunks])
            chunk_records = [
                ChunkRecord(
                    id=f"chunk_{uuid4().hex[:10]}",
                    document_id=document.id,
                    chunk_index=chunk.chunk_index,
                    title_path=chunk.title_path,
                    content=chunk.content,
                    token_count=chunk.token_count,
                    embedding=embeddings.vectors[index],
                    embedding_model=embeddings.usage.model,
                    embedding_provider=embeddings.usage.provider,
                )
                for index, chunk in enumerate(parsed_chunks)
            ]
            self.store.add_chunks(chunk_records)
            self.store.update_document(document.id, status="indexed", chunks=len(chunk_records))
            return DocumentCreateResponse(document_id=document.id, status="indexed", chunks=len(chunk_records), errors=[])
        except AppError as error:
            self.store.update_document(document.id, status="failed", error_message=error.message)
            raise app_error_to_http(error)
        except Exception as error:  # pragma: no cover - defensive provider failure path
            self.store.update_document(document.id, status="failed", error_message=str(error))
            raise app_error_to_http(
                AppError(error_type="internal_error", message=str(error), status_code=500),
            )

    def get_document_status(self, document_id: str) -> DocumentStatusResponse:
        document = self.store.get_document(document_id)
        if document is None:
            raise app_error_to_http(
                AppError(error_type="invalid_request", message=f"Document '{document_id}' not found.", status_code=404)
            )
        return DocumentStatusResponse(
            document_id=document.id,
            title=document.title,
            status=document.status,
            chunks=document.chunks,
            errors=[document.error_message] if document.error_message else [],
        )

    def list_documents(self) -> DocumentListResponse:
        return DocumentListResponse(
            documents=[
                DocumentSummary(
                    document_id=document.id,
                    title=document.title,
                    source_type=document.source_type,
                    source_uri=document.source_uri,
                    status=document.status,
                    chunks=document.chunks,
                )
                for document in self.store.list_documents()
            ]
        )

    def query(self, payload: QueryRequest) -> QueryResponse:
        if payload.rerank:
            trace_id = new_trace_id()
            raise app_error_to_http(
                AppError(
                    error_type="invalid_request",
                    message="Rerank is reserved for later productionization. Use rerank=false for the MVP.",
                    status_code=422,
                ),
                trace_id=trace_id,
            )

        trace_id = new_trace_id()
        started_at = perf_counter()
        embedding_provider = build_embedding_provider(self.settings)
        query_embedding = embedding_provider.embed_texts([payload.question])
        retrieved = retrieve_top_k(
            chunks=self.store.list_indexed_chunks(),
            query_embedding=query_embedding.vectors[0],
            query_text=payload.question,
            top_k=payload.top_k,
        )
        selected = [
            item for item in retrieved if item.score >= self.settings.retrieval_score_threshold
        ]
        if not selected:
            answer_text = "资料不足，无法基于当前知识库回答这个问题。"
            answer_status = "refused"
            citations: list[Citation] = []
            provider = payload.provider or self.settings.default_rag_provider
            model = payload.model or self.settings.default_generation_model
            usage = Usage(
                input_tokens=query_embedding.usage.input_tokens,
                output_tokens=len(answer_text.split()),
                estimated_cost=0.0,
            )
        else:
            answer_provider = build_answer_provider(self.settings, payload.provider, payload.model)
            answer = answer_provider.generate(payload.question, selected)
            answer_text = answer.text
            answer_status = "answered"
            provider = answer.provider
            model = answer.model
            citations = [
                Citation(
                    document_id=item.chunk.document_id,
                    chunk_id=item.chunk.id,
                    title=item.chunk.title_path,
                    score=round(item.score, 4),
                    quote=item.chunk.content[:240],
                )
                for item in selected[: min(5, payload.top_k)]
            ]
            usage = Usage(
                input_tokens=query_embedding.usage.input_tokens + answer.usage.input_tokens,
                output_tokens=answer.usage.output_tokens,
                estimated_cost=answer.usage.estimated_cost,
            )

        latency_ms = int((perf_counter() - started_at) * 1000)
        self.store.add_trace(
            QueryTraceRecord(
                id=trace_id,
                question=payload.question,
                provider=provider,
                model=model,
                top_k=payload.top_k,
                rerank_enabled=payload.rerank,
                latency_ms=latency_ms,
                input_tokens=usage.input_tokens,
                output_tokens=usage.output_tokens,
                estimated_cost=usage.estimated_cost,
                answer_status=answer_status,
            )
        )
        return QueryResponse(
            answer=answer_text,
            citations=citations,
            usage=usage,
            latency_ms=latency_ms,
            trace_id=trace_id,
            answer_status=answer_status,
            provider=provider,
            model=model,
        )

    def seed_sample_documents(self) -> None:
        if self.store.is_sample_seeded():
            return
        for title, source_type, content in load_sample_documents():
            self.ingest_document(title=title, source_type=source_type, content=content, source_uri=f"samples/{title}.md")
        self.store.mark_sample_seeded()

    def run_eval(self, payload: EvalRequest) -> EvalResponse:
        if payload.seed_samples:
            self.seed_sample_documents()

        cases = load_eval_cases(payload.dataset_path)
        failures: list[EvalFailure] = []
        answered_correct = 0
        citation_hits = 0
        refusal_hits = 0
        answerable_count = 0
        unanswerable_count = 0
        total_latency = 0
        total_cost = 0.0

        for case in cases:
            response = self.query(
                QueryRequest(
                    question=case.question,
                    provider=payload.provider,
                    model=payload.model,
                    top_k=payload.top_k,
                    rerank=payload.rerank,
                )
            )
            total_latency += response.latency_ms
            total_cost += response.usage.estimated_cost
            actual_citations = [citation.document_id for citation in response.citations]
            document_hit = _expected_document_hit(case.expected_document, response.citations, self.store)

            if case.answerable:
                answerable_count += 1
                if response.answer_status == "answered":
                    answered_correct += 1
                if document_hit:
                    citation_hits += 1
                if response.answer_status != "answered" or not document_hit:
                    failures.append(
                        EvalFailure(
                            id=case.id,
                            question=case.question,
                            reason="citation_miss" if response.answer_status == "answered" else "refusal_error",
                            expected_document=case.expected_document,
                            actual_citations=actual_citations,
                        )
                    )
            else:
                unanswerable_count += 1
                if response.answer_status == "refused":
                    refusal_hits += 1
                else:
                    failures.append(
                        EvalFailure(
                            id=case.id,
                            question=case.question,
                            reason="hallucination",
                            expected_document=case.expected_document,
                            actual_citations=actual_citations,
                        )
                    )

        return EvalResponse(
            dataset=payload.dataset_path,
            items=len(cases),
            accuracy=round(answered_correct / answerable_count, 4) if answerable_count else 0.0,
            citation_hit_rate=round(citation_hits / answerable_count, 4) if answerable_count else 0.0,
            refusal_quality=round(refusal_hits / unanswerable_count, 4) if unanswerable_count else 0.0,
            avg_latency_ms=round(total_latency / len(cases), 2) if cases else 0.0,
            estimated_cost=round(total_cost, 6),
            failures=failures[:10],
        )


def _expected_document_hit(expected_document: str, citations: list[Citation], store: InMemoryRagStore) -> bool:
    if expected_document == "N/A":
        return not citations
    expected = expected_document.lower()
    for citation in citations:
        document = store.get_document(citation.document_id)
        if document and (
            expected in document.title.lower()
            or (document.source_uri and expected in document.source_uri.lower())
            or expected in document.id.lower()
        ):
            return True
    return False
