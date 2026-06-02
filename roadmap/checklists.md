# 学习进度 Checklist

## 第 1 月

- [ ] 读完 Claude Messages API 核心文档。
- [ ] 读完 OpenAI Responses API 核心文档。
- [ ] 写出 provider adapter 统一请求/响应模型。
- [ ] 跑通 `POST /chat` 非流式输出。
- [ ] 跑通 `POST /chat` SSE 流式输出。
- [ ] 记录 usage、latency、error。
- [ ] 完成 FastAPI + Next.js 最小 chat demo。
- [ ] 写一篇中文笔记：Claude Messages API 和 OpenAI Responses API 的差异。

## 第 2 月

- [ ] 设计 document/chunk/embedding 数据模型。
- [ ] 支持 PDF/Markdown/TXT 至少两种格式。
- [ ] 完成 chunk 和 embedding 入库。
- [ ] 使用 pgvector 完成 top_k 检索。
- [ ] `POST /query` 返回 answer + citations。
- [ ] 实现无答案拒答。
- [ ] 建立 30 条 RAG 问答集。
- [ ] 写一篇中文笔记：chunk 策略如何影响 RAG 效果。

## 第 3 月

- [ ] 加入 Celery/Redis 异步入库。
- [ ] 加入 rerank。
- [ ] 加入基础权限或 workspace 隔离。
- [ ] 加入缓存策略。
- [ ] 完成 RAG eval 脚本。
- [ ] 输出 provider 质量/延迟/成本对比。
- [ ] Docker Compose 一键启动。
- [ ] 写项目失败案例复盘。

## 第 4 月

- [ ] 设计 Agent 状态机。
- [ ] 实现 `POST /agent/runs`。
- [ ] 实现 `GET /agent/runs/{id}/events`。
- [ ] 至少实现 3 个工具。
- [ ] 实现人工确认。
- [ ] 实现工具失败和重试。
- [ ] 记录 Agent run trace。
- [ ] 写一篇中文笔记：Agent 和 workflow 的区别。

## 第 5 月

- [ ] 完成控制台信息架构。
- [ ] 完成知识库管理页面。
- [ ] 完成 RAG Chat 页面。
- [ ] 完成 Agent 工作台。
- [ ] 完成 Eval 面板。
- [ ] 完成 Provider 配置页。
- [ ] 完成成本和延迟统计展示。
- [ ] 准备完整演示路径。

## 第 6 月

- [ ] 完成 Ollama mini lab。
- [ ] 完成 vLLM mini lab。
- [ ] 完成 LoRA/PEFT 小实验。
- [ ] 整理 Transformer/RAG/Agent 面试题。
- [ ] 每个项目完成 one-pager。
- [ ] 每个项目完成 3 分钟口述稿。
- [ ] 每个项目完成 10 个追问答案。
- [ ] 完成简历 bullet 和作品集入口。

## 横向面试补强

- [ ] 根据面试鸭等题库补充 30 个 AI 大模型/RAG/Agent 高频追问。
- [ ] 每周把 5 个刷题问题改写成项目化回答。
- [ ] 补齐 FastAPI、HTTP/SSE、Postgres、Redis、Celery、Docker 的后端基础题。
- [ ] 准备 5 个系统设计题：RAG、多 provider、Agent run、Eval、成本看板。
- [ ] 每个主项目至少准备 1 个真实失败案例，用于行为面试。
- [ ] 面试回答中避免只背概念，必须绑定项目模块、指标和权衡。

