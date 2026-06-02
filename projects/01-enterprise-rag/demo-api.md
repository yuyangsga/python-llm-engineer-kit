# 项目 1 API Demo

第一版是 API-only，不做 Next.js 前端。演示目标是证明文档能入库、问题能检索、答案能引用、无答案能拒答、评测能输出指标。

## 启动

```bash
python -m pip install -e ".[dev]"
python -m uvicorn app.main:app --app-dir backend --reload
```

打开：

```text
http://127.0.0.1:8000/docs
```

默认使用 `RAG_STORE_BACKEND=memory`，方便不启动数据库直接演示。需要持久化时：

```bash
docker compose up -d postgres
```

然后设置：

```env
RAG_STORE_BACKEND=postgres
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/llm_kit
RAG_EMBEDDING_DIMENSIONS=96
```

Postgres 模式会在启动时创建 RAG MVP schema，并启用 pgvector extension。

## 演示步骤

1. 调用 `POST /documents/seed-samples` 导入样例文档。
2. 调用 `GET /documents` 查看文档状态和 chunk 数。
3. 调用 `POST /query` 提问：`citation 必须包含哪些定位信息`。
4. 检查返回的 `answer`、`citations`、`usage`、`latency_ms` 和 `trace_id`。
5. 调用 `POST /query` 提问：`项目里是否说明了支付系统实现`。
6. 检查系统是否返回 `answer_status=refused`。
7. 调用 `POST /eval/rag` 查看 30 条评测集的指标。

## 验收点

- `POST /documents` 支持 Markdown/TXT JSON 入库。
- `POST /documents/upload` 支持文件上传。
- `GET /documents/{id}/status` 返回状态和 chunk 数。
- `POST /query` 返回答案、引用、usage、latency 和 trace。
- `rerank=true` 会返回 `invalid_request`，因为 rerank 不在 MVP。
- `POST /eval/rag` 能输出 citation hit rate 和 refusal quality。
