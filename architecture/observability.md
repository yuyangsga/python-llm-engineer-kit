# 观测与成本记录

LLM 应用的工程可信度来自可观测性。每个项目都应该能回答：这次请求用了哪个模型、花了多久、消耗多少 token、为什么失败、能否复现。

## 必备字段

每次 Chat、RAG、Agent、Eval 请求至少记录：

| 字段 | 含义 |
| --- | --- |
| `trace_id` | 贯穿一次请求的唯一 id |
| `request_type` | `chat/rag/agent/eval` |
| `provider` | provider 名称 |
| `model` | 模型名 |
| `latency_ms` | 总耗时 |
| `time_to_first_token_ms` | 首 token 延迟，流式输出时记录 |
| `input_tokens` | 输入 token |
| `output_tokens` | 输出 token |
| `estimated_cost` | 估算成本 |
| `error_type` | 标准错误类型 |
| `error_message` | 脱敏后的错误摘要 |

## RAG 额外字段

- `document_ids`：参与回答的文档。
- `retrieved_chunk_ids`：召回候选。
- `selected_chunk_ids`：最终放入 prompt 的 chunk。
- `top_k`：召回数量。
- `rerank_enabled`：是否 rerank。
- `answer_status`：`answered/refused/failed`。
- `citation_count`：引用数量。

## Agent 额外字段

- `run_id`：任务 id。
- `step_id`：步骤 id。
- `tool_name`：工具名。
- `tool_latency_ms`：工具耗时。
- `retry_count`：重试次数。
- `approval_required`：是否需要人工确认。
- `approval_status`：`pending/approved/rejected`。

## 日志原则

- 不记录明文 API key、用户隐私文件内容或完整大段上下文。
- 可以记录上下文摘要、chunk id、文件 id 和错误摘要。
- 对 provider 原始错误做脱敏，再映射到标准错误类型。
- 同一个 trace 下的日志要能串起前端请求、后端 pipeline、provider 调用和数据库操作。

## 成本展示

早期项目中成本展示可以是估算值，但要诚实标注：

- `estimated_cost`：根据模型单价和 token 估算。
- `usage_source`：`provider_reported/estimated/missing`。
- `currency`：默认 USD，可在控制台换算成人民币。
- provider 对比时同时展示质量、延迟和成本，不只看单价。

## 面试表达

可以这样讲：

> 我没有只做一个能回答问题的 demo，而是给每次请求记录 trace、latency、token、estimated cost 和 error_type。这样 RAG 回答错的时候，我能判断是检索没命中、引用错了、还是模型在上下文外编造；Agent 失败时也能根据 event stream 回放每一步工具调用。

