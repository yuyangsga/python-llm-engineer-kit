# 面试题库

## LLM 基础

- Transformer 的 self-attention 是怎么工作的？
- Q/K/V 分别代表什么？
- tokenizer 为什么会影响成本和上下文长度？
- temperature、top_p、max tokens 如何影响输出？
- structured outputs 相比普通 JSON prompt 有什么价值？
- Claude Messages API 和 OpenAI Responses API 的主要差异是什么？

## Provider Adapter

- 为什么需要统一 provider adapter？
- 如何抽象 Claude、Codex/OpenAI、OpenAI-compatible、Ollama？
- 如何统一流式事件？
- 如何统一 tool call？
- 如何记录 token、latency、cost？
- provider 出错时如何做降级和重试？

## RAG

- RAG 解决了什么问题？
- chunk size 和 overlap 如何选择？
- embedding 检索和 rerank 的区别是什么？
- 为什么 RAG 答案必须带引用？
- 如何判断 RAG 回答是否幻觉？
- 如何设计 30-50 条 RAG 评测集？
- 无答案问题应该如何处理？

## Agent

- Agent 和普通 workflow 的区别是什么？
- LangGraph 的状态机解决了什么问题？
- 工具 schema 如何设计？
- 如何限制 Agent 权限？
- 为什么高风险工具调用需要人工确认？
- 工具失败、超时、参数错误如何处理？
- Claude 和 Codex/OpenAI 在 Agent 中如何分工？

## 后端与部署

- FastAPI 如何实现 SSE？
- Celery/Redis 适合处理哪些异步任务？
- Postgres/pgvector 的数据模型如何设计？
- 如何做 Docker Compose 一键启动？
- 如何记录 trace_id、latency、error rate？
- 如何估算和控制 LLM API 成本？

## 项目答辩压力题

- 你的 RAG 项目和直接把文档塞进长上下文相比有什么优势？
- 如果用户问的问题跨多个文档，你怎么保证引用完整？
- 如果 citation hit rate 很高但 answer correctness 很低，可能是什么原因？
- 如果 answer correctness 很高但 citation hit rate 很低，怎么修？
- 你怎么判断 rerank 值得加，而不是增加复杂度？
- Agent 工具失败以后，什么时候重试，什么时候终止？
- 你如何防止 Agent 执行越权操作？
- 如果 provider 限流，系统怎么降级？
- 如果国产 OpenAI-compatible provider 的 streaming 格式不稳定，你怎么兼容？
- SaaS 控制台里哪些数据应该实时流式展示，哪些可以异步刷新？

## 系统设计题

- 设计一个支持多租户的企业知识库 RAG 系统。
- 设计一个多 provider fallback 和成本控制方案。
- 设计一个 Agent run 的事件溯源和回放机制。
- 设计一个 RAG eval pipeline，从数据集到失败归因。
- 设计一个 provider adapter，兼容 Claude Messages API 和 OpenAI Responses API。

## AIGC 与 Agent 新热点

- MCP 解决什么问题？和普通 function calling 有什么区别？
- A2A 协议为什么会出现？多 Agent 协作里最难的工程问题是什么？
- 大模型 Skills 和传统工具调用有什么区别？
- Agent memory 应该存什么，不应该存什么？
- Agent planning 失败时，如何判断是 prompt 问题、工具问题还是状态机问题？
- 如何设计一个安全的工具权限系统，防止 Agent 越权读写文件？
- 多模态模型进入企业应用后，RAG 和 Agent 架构要做哪些变化？
- 长上下文模型普及后，RAG 还有没有必要？
- 如何在 prompt caching、检索缓存、结果缓存之间做选择？
- 如果模型支持原生 structured output，为什么仍然需要后端 schema 校验？

## 后端基础补强

- FastAPI 的依赖注入和中间件适合解决什么问题？
- SSE、WebSocket、HTTP streaming 分别适合哪些场景？
- Postgres 索引失效有哪些常见原因？
- pgvector 的向量索引和普通 B-tree 索引有什么差异？
- Redis 在 RAG/Agent 项目里适合做哪些缓存，不适合缓存什么？
- Celery 任务失败后如何做重试、死信和幂等？
- Docker Compose 本地能跑，不代表生产可用，还缺哪些能力？
- 如何排查一次接口延迟突然升高？
- 如何设计 trace_id，让前端错误、后端日志和 provider 调用能串起来？
- API key、用户上传文件和 prompt 日志分别有哪些安全风险？

## 行为面试转化题

- 讲一次你在项目里定位复杂 bug 的经历。
- 讲一次你在质量和成本之间做权衡的经历。
- 讲一次你把 demo 产品化的经历。
- 讲一次你主动补齐短板的经历。
- 讲一次你如何把不确定需求拆成可执行任务。

