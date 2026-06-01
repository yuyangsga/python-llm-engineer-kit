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

