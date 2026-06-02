# Project 1: Enterprise Knowledge Base RAG MVP

## Goal

Build the first executable plan for Project 1: an enterprise knowledge base RAG system that can ingest documents, retrieve trusted context, generate cited answers, refuse unsupported questions, and produce basic quality/cost signals for interview-ready demonstration.

## What I Already Know

- The repository defines Project 1 as an enterprise knowledge base RAG system under `projects/01-enterprise-rag/README.md`.
- The shared API contract already defines `POST /documents`, `GET /documents/{id}/status`, `POST /query`, and eval output expectations in `architecture/api-contracts.md`.
- The architecture docs already define provider adapter, data models, observability, RAG flow, and scoring rubric.
- The first implementation should stay narrow: Markdown/TXT ingestion, chunking, embedding, pgvector retrieval, cited answer generation, refusal, and basic evaluation.
- The project is primarily for self-execution and later interview defense, not for a polished production SaaS in the first pass.

## Assumptions

- MVP should prioritize a working backend/API demo before any frontend.
- Frontend is postponed until the later SaaS console phase.
- PDF/web parsing, advanced permissions, Celery async ingestion, rerank, and SaaS UI can be staged after the first RAG loop works.
- Provider adapter work from month 1 is either already available or will be implemented as prerequisite plumbing.

## Requirements

- Support ingestion for at least Markdown and TXT documents.
- Store document metadata and chunk records.
- Split documents into chunks that preserve source, title/path, chunk id, and content.
- Generate embeddings with an OpenAI-compatible embedding provider and store them in Postgres + pgvector.
- Accept a user question and retrieve top_k relevant chunks.
- Generate an answer using retrieved context only.
- Return citations with `document_id`, `chunk_id`, title, score, and quote/snippet.
- Refuse when retrieved context is missing, weak, or unrelated.
- Record `trace_id`, provider, model, latency, token usage, estimated cost, and answer status.
- Build a starter RAG eval dataset with at least 30 questions.
- Produce an eval report with correctness, citation hit rate, refusal quality, latency, cost, and failure samples.
- Provide API-only demo instructions using FastAPI docs, curl, or an API client.

## Acceptance Criteria

- [ ] `POST /documents` accepts Markdown/TXT content or files and returns a document id.
- [ ] `GET /documents/{id}/status` returns status and chunk count.
- [ ] At least 2 sample documents can be indexed successfully.
- [ ] `POST /query` returns answer, citations, usage, latency, and trace id.
- [ ] A known answerable question returns a cited answer with the expected document/chunk.
- [ ] A known unanswerable question refuses instead of inventing an answer.
- [ ] At least 30 eval questions exist in the RAG dataset.
- [ ] Eval output includes citation hit rate and at least 3 categorized failure samples.
- [ ] README/demo script explains how to run the API-only MVP locally.

## Technical Approach

### Pipeline

```text
Document upload/import
-> parse text
-> clean
-> chunk
-> embed
-> store in Postgres + pgvector

Question
-> embed query
-> vector search top_k
-> score threshold
-> build context
-> answer with provider adapter
-> answer + citations + trace
```

### Suggested Backend Modules

```text
backend/app/
├── api/
│   ├── documents.py
│   └── query.py
├── core/
│   ├── config.py
│   ├── errors.py
│   └── tracing.py
├── providers/
├── rag/
│   ├── parser.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── generator.py
│   └── eval_runner.py
└── models/
```

### Data Model

- `documents`: document metadata, source type, status, error message.
- `chunks`: document id, chunk index, title path, content, token count, embedding vector, embedding model.
- `query_traces`: question, provider, model, top_k, latency, usage, cost, answer status.
- `eval_results`: dataset, provider, model, accuracy/correctness, citation hit rate, cost, failures.

### Refusal Strategy

- Refuse if no chunks are retrieved.
- Refuse if top score is below threshold.
- Refuse if retrieved context does not cover key entities in the question.
- Refuse if the prompt cannot attach citations to key claims.

### Evaluation Strategy

Dataset should include:

- direct factual questions,
- multi-chunk synthesis questions,
- numeric/rule detail questions,
- paraphrased questions,
- unanswerable questions,
- distractor questions.

Failure types:

- `parse_error`
- `chunk_error`
- `retrieval_miss`
- `rerank_error`
- `citation_miss`
- `hallucination`
- `refusal_error`
- `provider_error`

## Implementation Plan

### PR1: Backend Skeleton And Provider Plumbing

- Create FastAPI backend skeleton.
- Add config loading and `.env.example` parity.
- Add health check.
- Add provider adapter interface if not already implemented.
- Add basic smoke tests.
- Expose interactive API documentation through FastAPI's built-in docs.

### PR2: Document Ingestion MVP

- Implement Markdown/TXT parser.
- Implement chunker.
- Add document/chunk persistence.
- Add sample documents.
- Verify chunk count and source metadata.

### PR3: Retrieval And Answer Generation

- Add OpenAI-compatible embedding and pgvector storage.
- Implement query embedding and top_k retrieval.
- Add answer generator using RAG prompt.
- Return citations and refusal.

### PR4: Eval And Demo Packaging

- Add 30-question starter dataset.
- Add eval runner/report.
- Add demo script.
- Add one failure review and interview answer.

## Out Of Scope For MVP

- Full SaaS frontend.
- Minimal Next.js frontend.
- Complex user/workspace permissions.
- PDF and web parsing.
- Celery async ingestion.
- Advanced rerank.
- Production deployment hardening.
- Large-scale benchmark.

## Open Questions

- None. MVP scope decisions are recorded below.

## Decisions

### Delivery Surface

**Context**: The first version needs to prove the RAG pipeline before product UI polish.

**Decision**: Build Project 1 MVP as API-only. Demonstration will use FastAPI docs, curl, or an API client.

**Consequences**: The implementation can focus on ingestion, retrieval, citations, refusal, eval, and observability. Frontend work is deferred to the AI SaaS console project.

### Provider Defaults

**Context**: The MVP should show both domestic ecosystem compatibility and stable answer quality.

**Decision**: Use an OpenAI-compatible provider for embeddings. Use Claude/OpenAI for answer generation through the provider adapter.

**Consequences**: The RAG pipeline can demonstrate provider separation: embedding can be optimized for cost/domestic availability, while answer generation can use higher-quality models. Provider usage, latency, and cost must be logged separately.

### Ingestion Mode

**Context**: The MVP needs fast feedback while developing parser, chunking, embedding, and pgvector storage.

**Decision**: Implement document ingestion synchronously first, while keeping status fields such as `queued`, `indexing`, `indexed`, and `failed` in the data model.

**Consequences**: The first version is easier to debug and demonstrate. Celery/Redis async ingestion can be added later without changing the public status contract.

### Rerank Scope

**Context**: Rerank can improve retrieval quality but adds latency, cost, provider complexity, and another evaluation variable.

**Decision**: Do not include rerank in MVP. Keep `rerank=false` in the API contract and reserve a rerank step in the query pipeline for later productionization.

**Consequences**: MVP remains focused on baseline retrieval quality, citations, refusal, and eval. Later rerank work can be justified with before/after citation hit rate and answer correctness.

## Final MVP Summary

**Delivery surface**: API-only.

**Default provider split**: OpenAI-compatible embedding; Claude/OpenAI answer generation.

**Ingestion mode**: synchronous first, with status fields preserved.

**Rerank**: deferred; expose/accept `rerank=false` only.

**Primary success condition**: two sample documents can be indexed, answerable questions return cited answers, unanswerable questions refuse, and a 30-question eval dataset produces measurable quality/cost output.

## Technical Notes

- Project description: `projects/01-enterprise-rag/README.md`
- API contract: `architecture/api-contracts.md`
- Data models: `architecture/data-models.md`
- Observability: `architecture/observability.md`
- RAG flow: `architecture/rag-flow.md`
- Prompt: `prompts/rag-answer.md`
- Eval templates: `eval/`
