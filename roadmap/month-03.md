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

## 本月产物包

- Celery/Redis 异步入库 pipeline。
- rerank 和 metadata filter。
- workspace 或最小权限隔离。
- RAG eval runner 和 provider 对比表。
- Docker Compose 本地一键启动。
- 一份失败案例复盘，最好来自真实解析、检索或引用问题。

## 容易踩坑

- 加异步任务后没有状态查询，用户不知道失败在哪里。
- rerank 只凭感觉加入，没有对比前后指标。
- 权限过滤放在生成阶段，导致检索阶段泄露不该看的 chunk。
- Docker Compose 能启动数据库，但应用环境变量不完整。
- 评测报告只写平均分，没有失败样例和根因。

## 验收标准

- RAG 评测集达到 30-50 条。
- 输出 citation hit rate、faithfulness、context precision/recall。
- 能对比 Claude、Codex/OpenAI、国产兼容模型的质量、延迟和成本。
- 项目能通过 Docker Compose 启动。

