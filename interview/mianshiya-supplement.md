# 面试鸭知识点补充

这份补充参考了面试鸭公开页面的题库覆盖方向，重点吸收“面试知识点结构”，不搬运题解原文。使用时要把每个问题都落回自己的 RAG、Agent、SaaS 控制台项目证据。

参考入口：

- 面试鸭：https://www.mianshiya.com/
- AI 大模型分类：https://www.mianshiya.com/category/ai
- RAG 面试题库：https://www.mianshiya.com/bank/1991427961462456322
- Agent 标签页：https://www.mianshiya.com/tag/Agent

## 可以补强的方向

面试鸭的公开题库覆盖很广，除了 AI 大模型，也有 Java、Python、MySQL、Redis、系统设计、线上问题排查等传统后端主题。对这个仓库最有价值的是两类：

1. AI 应用高频题：LLM 基础、Prompt、RAG、Agent、LangChain、MCP、A2A、向量数据库、微调和模型部署。
2. 工程落地基础：API 设计、数据库索引、缓存、异步任务、容器化、日志追踪、线上排查和安全。

## LLM 应用知识点地图

| 主题 | 必会问题 | 项目证据 |
| --- | --- | --- |
| LLM 基础 | token、上下文窗口、temperature、结构化输出 | provider adapter、prompt 模板 |
| Provider 接入 | Claude/OpenAI/兼容接口差异、streaming、tool call | `architecture/provider-adapter.md` |
| RAG | chunk、embedding、向量检索、rerank、引用、拒答 | 企业知识库 RAG 项目 |
| Agent | planning、tool schema、memory、人机确认、状态机 | 文档/数据处理 Agent |
| MCP/A2A/Skills | 工具生态、Agent 协作、能力封装 | Agent 项目扩展设计 |
| Eval | 正确性、忠实度、引用命中、失败归因 | eval 数据集和报告 |
| Observability | trace、latency、token、cost、error_type | 观测和成本记录 |
| Deployment | Docker、Ollama/vLLM、本地模型、兼容接口 | Mini labs 和第 6 月路线 |

## RAG 高频追问补充

这些问题适合在企业知识库 RAG 项目中逐个沉淀答案：

- 文档解析失败会如何影响召回？如何发现是 parser 问题？
- chunk 按字符、token、标题、语义切分，各有什么优劣？
- overlap 太大或太小分别会造成什么问题？
- embedding 模型如何选择？中文场景要注意什么？
- 向量检索为什么可能召回语义相似但事实错误的 chunk？
- metadata filter 应该在向量检索前、检索中还是检索后做？
- hybrid search 什么时候比纯向量检索更合适？
- rerank 的输入数量怎么选？如何证明 rerank 有收益？
- RAG 中 context window 不够时，如何裁剪上下文？
- 知识库文档更新后，如何处理旧 chunk、旧 embedding 和缓存？
- 用户权限过滤和引用展示之间有什么安全风险？
- 无答案拒答如何评测？怎样避免模型“礼貌性编造”？

## Agent 高频追问补充

这些问题适合在文档/数据处理 Agent 项目中沉淀答案：

- Agent 为什么需要状态机，而不是一次 prompt 调用？
- planner 生成的步骤不可执行时，系统怎么处理？
- 工具 schema 如何设计，才能减少参数错误？
- 工具失败后，什么时候重试，什么时候修复，什么时候终止？
- 人工确认应该放在前端还是后端？为什么？
- Agent memory 是存原始对话、摘要、工具结果，还是状态快照？
- 如何防止 Agent 访问未授权文件或调用高风险工具？
- 如何回放一次 Agent run，让面试官看到每一步发生了什么？
- MCP 能为工具接入解决什么问题？它不能解决什么问题？
- 多 Agent 协作时，如何避免互相传递错误结论？

## 后端工程补强

LLM 工程岗位不只问模型，也会问后端交付。建议把下面知识点和三个项目绑定：

| 后端主题 | 应用到项目 | 面试回答角度 |
| --- | --- | --- |
| HTTP/SSE | Chat streaming、Agent events | 为什么选择 SSE，断线如何处理 |
| FastAPI | API router、依赖注入、错误处理中间件 | 如何组织接口和统一错误 |
| Postgres | documents、chunks、traces、eval results | 索引、事务、查询性能 |
| pgvector | embedding 检索 | 向量索引、top_k、召回质量 |
| Redis | Celery broker、缓存、短期状态 | 哪些数据可以缓存，如何失效 |
| Celery | 文档入库、评测长任务 | 重试、幂等、任务状态 |
| Docker Compose | 本地演示环境 | 环境复现、服务依赖、健康检查 |
| Logging/Tracing | RAG/Agent 调试 | trace_id 如何贯穿全链路 |
| Security | API key、上传文件、工具权限 | 密钥脱敏、路径限制、人工确认 |

## 系统设计练习题

每周可以选 1 个做白板练习：

1. 设计一个多租户企业知识库 RAG 系统，支持权限过滤和引用追踪。
2. 设计一个文档异步入库 pipeline，要求失败可重试、状态可查询。
3. 设计一个多 provider 路由系统，支持质量、成本、延迟和 fallback。
4. 设计一个 Agent run event sourcing 系统，支持暂停、恢复和回放。
5. 设计一个 RAG eval 平台，支持数据集管理、provider 对比和失败归因。
6. 设计一个 AI SaaS 成本看板，展示 token、latency、cost 和 error rate。

## 刷题转项目的方法

看到一个题，不要只写概念答案，按这个模板改写：

```text
题目：
概念回答：
我的项目里对应哪个模块：
我怎么实现：
我记录了什么指标：
失败案例：
如果继续优化，我会做什么：
```

例如“RAG 为什么要 rerank”：

- 概念：向量召回负责粗筛，rerank 负责精排。
- 项目：企业知识库 RAG 的 query pipeline。
- 实现：top_k 先召回 10 个 chunk，再 rerank 到 5 个上下文。
- 指标：对比 rerank 前后的 citation hit rate 和 answer correctness。
- 失败：rerank 增加延迟，如果召回本身没命中，rerank 也救不回来。

## 一周补强安排

每周从面试鸭这类题库里选题时，建议这样安排：

| 天 | 动作 | 输出 |
| --- | --- | --- |
| 周一 | 选 5 个和本周项目相关的问题 | 题目列表 |
| 周二 | 写 1 分钟概念回答 | 简短答案 |
| 周三 | 绑定项目模块和代码证据 | 项目化回答 |
| 周四 | 补一个指标或失败案例 | 可验证证据 |
| 周五 | 模拟追问 | 3 分钟回答 |
| 周末 | 更新 one-pager 或 question bank | 可投递材料 |

这样刷题不会变成背题，而是不断把项目讲得更扎实。

