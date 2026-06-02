# 项目 1：企业知识库 RAG 系统

## 项目目标

构建一个可展示的企业知识库 RAG 系统，支持文档入库、向量检索、答案生成、引用来源、评测和多模型对比。

## 业务场景

面向企业内部制度、技术文档、产品手册和项目文档，帮助用户基于可信来源问答。

## 核心能力

- 文档上传：PDF、Markdown、TXT、网页。
- 文档处理：解析、清洗、chunk、metadata、embedding。
- 检索：pgvector top_k、metadata filter、rerank。
- 生成：Claude/Codex/OpenAI 生成答案，必须带 citations。
- 评测：30-50 条问答集，记录引用命中、faithfulness、context precision/recall。
- 观测：latency、token、cost、provider、失败原因。

## 用户故事

- 作为知识库管理员，我希望上传制度、手册或技术文档，并看到处理状态，避免不知道文档是否已经可查询。
- 作为业务用户，我希望提问后看到答案引用来源，能判断回答是否可信。
- 作为项目维护者，我希望看到检索命中、延迟、token 和成本，方便定位质量和成本问题。
- 作为面试候选人，我希望用固定问题集演示“能回答、能引用、能拒答、能对比 provider”。

## MVP 范围

第一版不要做太大，先完成以下闭环：

1. 支持 Markdown/TXT 两种文档格式。
2. 上传后同步或异步生成 chunks，并写入 Postgres。
3. 使用一个 embedding provider 写入 pgvector。
4. `POST /query` 返回 answer + citations。
5. 无上下文或低分上下文时拒答。
6. 记录 trace_id、latency_ms、input/output tokens。

第二版再补 PDF、网页解析、Celery、rerank、权限、缓存和完整评测。

## 模块拆分

| 模块 | 职责 | 关键输出 |
| --- | --- | --- |
| document loader | 上传、读取、格式识别 | document record |
| parser | PDF/Markdown/TXT/web 解析 | normalized text |
| chunker | 保留标题、段落和 token 边界 | chunk list |
| embedder | 调用 embedding provider | vector + usage |
| retriever | pgvector top_k + filter | candidate chunks |
| reranker | 对候选结果精排 | ranked chunks |
| answer generator | 构造上下文并生成答案 | answer + citations |
| evaluator | 读取数据集并打分 | eval report |
| observability | 记录 trace、latency、cost、error | logs and metrics |

## 推荐数据模型

```text
workspace
- id, name, created_at

document
- id, workspace_id, title, source_type, source_uri
- status: queued|parsing|indexing|indexed|failed
- metadata, error_message, created_at, updated_at

chunk
- id, document_id, chunk_index, title_path
- content, token_count, metadata
- embedding vector, embedding_model

query_trace
- id, workspace_id, question, provider, model
- top_k, rerank_enabled, latency_ms, input_tokens, output_tokens, estimated_cost
- answer_status: answered|refused|failed
```

## 核心接口

| 接口 | 作用 | 最小验收 |
| --- | --- | --- |
| `POST /documents` | 上传文档或提交 URL | 返回 `document_id` 和 `queued/indexed` 状态 |
| `GET /documents/{id}/status` | 查询入库状态 | 能看到 chunk 数、错误原因 |
| `GET /documents` | 列出知识库文档 | 支持按 workspace/filter 查询 |
| `POST /query` | RAG 问答 | 返回 answer、citations、usage、latency |
| `POST /eval/rag` | 执行评测 | 输出准确率、引用命中率、失败样例 |

## 检索与拒答策略

- 先用 top_k 召回 8-12 个候选 chunk，再 rerank 到 3-5 个上下文。
- citation 必须绑定 `document_id` 和 `chunk_id`，不要只返回文件名。
- 如果最高分低于阈值、上下文互相矛盾、或上下文没有覆盖问题关键实体，应拒答。
- 拒答也要记录 trace，方便统计哪些问题是知识库缺口。
- 对每个失败样例标注根因：解析失败、chunk 粒度不合适、embedding 不匹配、rerank 误排、prompt 未约束、provider 幻觉。

## 推荐技术

- Backend：FastAPI、SQLAlchemy/SQLModel、Celery、Redis。
- Storage：Postgres + pgvector。
- LLM：Anthropic Claude、OpenAI/Codex、OpenAI-compatible providers。
- Eval：Ragas、LangSmith 或自建评测脚本。
- Frontend：Next.js、TypeScript、SSE。

## 评测材料

- 问答集模板：`eval/rag-eval-dataset-template.csv`
- Provider 对比：`eval/provider-comparison-template.csv`
- 成本记录：`eval/cost-tracking-template.csv`
- 评测报告：`eval/eval-report-template.md`
- RAG prompt：`prompts/rag-answer.md`

## 演示流程

1. 上传一份技术文档。
2. 等待入库完成并查看 chunk 数量。
3. 提问一个能从文档中回答的问题。
4. 展示答案引用来源。
5. 提问一个文档外问题，展示拒答。
6. 切换 Claude 和 Codex/OpenAI，对比答案、延迟和成本。

## 当前实现入口

- API-only backend：[backend/README.md](../../backend/README.md)
- API demo script：[demo-api.md](demo-api.md)
- 失败复盘：[failure-review-retrieval-threshold.md](failure-review-retrieval-threshold.md)
- 面试回答：[interview-answer-rag-eval.md](interview-answer-rag-eval.md)

第一版不做 Next.js 前端，使用 FastAPI docs、curl 或 API client 演示文档入库、RAG 查询、拒答和 eval。当前后端默认使用 memory store 方便测试，也支持通过 `RAG_STORE_BACKEND=postgres` 切换到 Postgres + pgvector 持久化。

## 里程碑

| 阶段 | 目标 | 完成证据 |
| --- | --- | --- |
| M1 | 文档能入库 | 上传 2 份文档，状态为 indexed，能看到 chunk 数 |
| M2 | 检索能命中 | 固定 10 个问题，top_k 中能命中正确 chunk |
| M3 | 答案能引用 | 每个关键结论带 `[document_id:chunk_id]` |
| M4 | 能拒答 | 文档外问题返回资料不足，不编造答案 |
| M5 | 能评测 | 30-50 条数据集生成一份 eval report |
| M6 | 能对比 | 至少两个 provider 的质量、延迟、成本表 |

## 常见失败案例

- PDF 解析后顺序错乱，导致 chunk 上下文断裂。
- chunk 太大导致引用不精确，chunk 太小导致答案缺少上下文。
- embedding 模型和用户问题语言不匹配，中文问题召回质量差。
- prompt 要求引用不够强，模型输出了没有来源的总结。
- 无答案问题被模型强行回答，需要加入分数阈值和拒答 prompt。
- provider usage 字段不一致，成本统计需要 adapter 标准化。

## 面试亮点

- RAG 如何降低幻觉。
- chunk、embedding、rerank 如何影响召回质量。
- 为什么答案必须带引用。
- 如何设计 RAG 评测集。
- 如何做多模型路由和成本控制。
