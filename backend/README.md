# Enterprise RAG MVP Backend

API-only backend for Project 1: Enterprise Knowledge Base RAG.

## Install

From the repository root:

```bash
python -m pip install -e ".[dev]"
```

## Run

```bash
python -m uvicorn app.main:app --app-dir backend --reload
```

Open FastAPI docs:

```text
http://127.0.0.1:8000/docs
```

## Demo Flow

Seed sample documents:

```bash
curl -X POST http://127.0.0.1:8000/documents/seed-samples
```

Ask an answerable question:

```bash
curl -X POST http://127.0.0.1:8000/query \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"citation 必须包含哪些定位信息\",\"top_k\":5,\"rerank\":false}"
```

Ask an unanswerable question:

```bash
curl -X POST http://127.0.0.1:8000/query \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"项目里是否说明了支付系统实现\",\"top_k\":5,\"rerank\":false}"
```

Run eval:

```bash
curl -X POST http://127.0.0.1:8000/eval/rag \
  -H "Content-Type: application/json" \
  -d "{\"seed_samples\":true}"
```

## Provider Behavior

The backend keeps provider boundaries explicit:

- Embedding defaults to `DEFAULT_EMBEDDING_PROVIDER=openai-compatible`.
- If `OPENAI_COMPATIBLE_BASE_URL` and `OPENAI_COMPATIBLE_API_KEY` are configured, embeddings call `/embeddings`.
- Without provider credentials, a deterministic demo embedding provider is used so tests and local demos work offline.
- Answer generation uses Claude/OpenAI when configured, otherwise a deterministic context-grounded demo answer provider is used.

## MVP Limits

- Vector storage is in-memory for local API MVP tests and demos.
- The code keeps a retrieval/store boundary so Postgres + pgvector can replace the in-memory store later.
- Rerank is intentionally deferred. `rerank=true` returns `invalid_request`.
