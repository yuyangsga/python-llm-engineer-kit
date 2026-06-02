# RAG API MVP Contracts

> Executable backend contracts for Project 1's API-only enterprise RAG MVP.

---

## Scenario: API-Only RAG MVP

### 1. Scope / Trigger

- Trigger: Project 1 introduces FastAPI ingestion, retrieval, generation, eval, provider, and environment contracts.
- Scope: `backend/app/api/*`, `backend/app/rag/*`, `.env.example`, and sample/eval data.
- Storage: `InMemoryRagStore` is allowed only for local demo and tests; keep its records shaped like future Postgres + pgvector tables.

### 2. Signatures

- `GET /health` -> `{"status": "ok"}`
- `POST /documents` with `DocumentCreateRequest` -> `DocumentCreateResponse`
- `POST /documents/upload` multipart `title`, `source_type`, `file` -> `DocumentCreateResponse`
- `GET /documents/{document_id}/status` -> `DocumentStatusResponse`
- `GET /documents` -> `DocumentListResponse`
- `POST /documents/seed-samples` -> `DocumentListResponse`
- `POST /query` with `QueryRequest` -> `QueryResponse`
- `POST /eval/rag` with `EvalRequest` -> `EvalResponse`

### 3. Contracts

Request fields:

- `DocumentCreateRequest.title`: non-empty string.
- `DocumentCreateRequest.source_type`: `markdown` or `txt` for the MVP.
- `DocumentCreateRequest.content`: non-empty string.
- `QueryRequest.question`: non-empty string.
- `QueryRequest.top_k`: integer from 1 to 20, default `5`.
- `QueryRequest.rerank`: boolean, default `false`; `true` is reserved and must fail.

Response fields:

- Query responses must include `answer`, `citations`, `usage`, `latency_ms`, `trace_id`, `answer_status`, `provider`, and `model`.
- Citations must include `document_id`, `chunk_id`, `title`, `score`, and `quote`.
- Eval responses must include `items`, `accuracy`, `citation_hit_rate`, `refusal_quality`, `avg_latency_ms`, `estimated_cost`, and `failures`.

Environment keys:

- `DEFAULT_RAG_PROVIDER`, `DEFAULT_GENERATION_MODEL`
- `DEFAULT_EMBEDDING_PROVIDER`, `DEFAULT_EMBEDDING_MODEL`
- `OPENAI_COMPATIBLE_BASE_URL`, `OPENAI_COMPATIBLE_API_KEY`
- `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`
- `RAG_DEMO_PROVIDER_FALLBACK`, `RAG_RETRIEVAL_SCORE_THRESHOLD`
- `RAG_STORE_BACKEND`, `DATABASE_URL`, `RAG_EMBEDDING_DIMENSIONS`

### 4. Validation & Error Matrix

- Empty `title`, `content`, or `question` -> FastAPI/Pydantic validation error.
- Unknown `document_id` -> `invalid_request`, HTTP 404.
- Unsupported `source_type` -> `invalid_request`, HTTP 422.
- `rerank=true` -> `invalid_request`, HTTP 422.
- Provider failure without fallback -> provider-specific `AppError` when adapters are expanded.
- Retrieval below `RAG_RETRIEVAL_SCORE_THRESHOLD` -> successful response with `answer_status="refused"` and no citations.

### 5. Good/Base/Bad Cases

- Good: seed sample documents, ask an answerable RAG question, receive `answer_status="answered"` with at least one citation.
- Base: ask an unrelated question, receive `answer_status="refused"` with empty citations.
- Bad: send `rerank=true`; the API must reject it instead of silently ignoring or enabling rerank.

### 6. Tests Required

- `/health` returns 200 and `{"status": "ok"}`.
- `POST /documents` indexes Markdown/TXT content and returns an indexed document with chunk count.
- `GET /documents/{id}/status` returns matching status and chunk count.
- `POST /query` returns citations, trace id, usage, provider, and model for answerable questions.
- `POST /query` refuses unrelated questions without citations.
- `POST /query` with `rerank=true` returns `invalid_request`.
- `POST /eval/rag` runs the 30-case starter dataset and returns citation/refusal metrics.

### 7. Wrong vs Correct

#### Wrong

```python
if payload.rerank:
    payload.rerank = False
```

Silently ignoring `rerank=true` hides an unsupported feature and makes eval results ambiguous.

#### Correct

```python
if payload.rerank:
    raise app_error_to_http(
        AppError(
            error_type="invalid_request",
            message="Rerank is reserved for later productionization. Use rerank=false for the MVP.",
            status_code=422,
        )
    )
```

Deferred features should fail clearly while keeping the public contract ready for later expansion.
