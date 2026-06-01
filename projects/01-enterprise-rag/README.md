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

## 面试亮点

- RAG 如何降低幻觉。
- chunk、embedding、rerank 如何影响召回质量。
- 为什么答案必须带引用。
- 如何设计 RAG 评测集。
- 如何做多模型路由和成本控制。
