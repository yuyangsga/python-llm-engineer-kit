# 第 3 月：RAG 生产化

## 目标

把 RAG 从 demo 推到准生产形态，补齐 rerank、权限、异步任务、缓存、评测、部署和观测。

## 学习重点

- rerank：召回与精排的分工。
- 权限：用户空间、知识库空间、文档可见性。
- 异步任务：Celery/Redis 处理文档入库。
- 评测：Ragas/LangSmith、自建问答集、失败样例归因。
- 观测：latency、token、cost、retrieval hit、citation hit。

## 每周任务

- Week 1：加入异步任务、入库状态和失败重试。
- Week 2：加入权限模型、缓存和 rerank。
- Week 3：加入 RAG 评测脚本和 provider 对比。
- Week 4：Docker Compose 一键启动，补部署文档和项目复盘。

## 验收标准

- RAG 评测集达到 30-50 条。
- 输出 citation hit rate、faithfulness、context precision/recall。
- 能对比 Claude、Codex/OpenAI、国产兼容模型的质量、延迟和成本。
- 项目能通过 Docker Compose 启动。

