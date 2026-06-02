# 统一 API 约定

这些接口是三个项目共同遵循的最小 contract。具体实现可以扩展字段，但不要破坏这里的核心输入输出。

## Chat

`POST /chat`

请求：

```json
{
  "provider": "anthropic",
  "model": "default",
  "messages": [
    {"role": "user", "content": "解释 RAG 的核心流程"}
  ],
  "stream": true,
  "tools": []
}
```

验收：

- 支持 provider/model/messages/stream/tools。
- 支持 SSE 流式输出。
- 返回 usage、latency、trace_id。

非流式返回建议：

```json
{
  "trace_id": "trace_001",
  "provider": "anthropic",
  "model": "default",
  "text": "解释内容",
  "usage": {
    "input_tokens": 100,
    "output_tokens": 50,
    "estimated_cost": 0.0
  },
  "latency_ms": 1200
}
```

流式 SSE 建议：

```text
event: message_start
data: {"trace_id":"trace_001","provider":"anthropic","model":"default"}

event: text_delta
data: {"text":"RAG"}

event: usage
data: {"input_tokens":100,"output_tokens":50,"estimated_cost":0.0}

event: message_done
data: {"latency_ms":1200}
```

## RAG Documents

`POST /documents`

请求：上传 PDF、Markdown、TXT、网页链接或结构化文本。

返回：

```json
{
  "document_id": "doc_001",
  "status": "queued"
}
```

`GET /documents/{id}/status`

返回：

```json
{
  "document_id": "doc_001",
  "status": "indexed",
  "chunks": 128,
  "errors": []
}
```

## RAG Query

`POST /query`

请求：

```json
{
  "question": "项目中的 provider adapter 为什么需要统一错误模型？",
  "provider": "anthropic",
  "top_k": 5,
  "rerank": true
}
```

返回：

```json
{
  "answer": "回答正文",
  "citations": [
    {
      "document_id": "doc_001",
      "chunk_id": "chunk_010",
      "title": "Provider Adapter 设计",
      "score": 0.86,
      "quote": "短引用或定位片段"
    }
  ],
  "usage": {},
  "latency_ms": 0
}
```

验收：

- 回答必须带引用来源。
- 检索不到可靠上下文时必须拒答或说明不确定。
- 评测时记录引用命中、faithfulness、context precision/recall。

## Agent Runs

`POST /agent/runs`

请求：

```json
{
  "goal": "读取 CSV 并生成一份异常数据报告",
  "planner_provider": "anthropic",
  "code_provider": "openai",
  "require_human_approval": true
}
```

返回：

```json
{
  "run_id": "run_001",
  "status": "queued"
}
```

`GET /agent/runs/{id}/events`

返回 SSE 事件：

```text
event: step_started
data: {"step_id":"s1","name":"inspect_file"}

event: tool_call
data: {"tool":"read_csv","arguments":{}}

event: human_approval_required
data: {"reason":"需要写入输出文件"}
```

验收：

- 记录每次工具调用、参数、输出摘要、错误和重试。
- 支持人工确认。
- 支持 provider 切换。

## Eval

Eval 可以是 CLI 或 API。最小输出：

```json
{
  "dataset": "rag_eval_v1",
  "items": 50,
  "accuracy": 0.78,
  "citation_hit_rate": 0.82,
  "avg_latency_ms": 2100,
  "estimated_cost": 1.23,
  "failures": [
    {"id": "q12", "reason": "citation_miss"}
  ]
}
```

## 标准错误响应

所有接口遇到 provider 或业务错误时，建议返回统一结构：

```json
{
  "trace_id": "trace_001",
  "error": {
    "type": "rate_limit",
    "message": "Provider rate limit exceeded.",
    "retryable": true,
    "provider": "anthropic",
    "raw_error_id": "optional"
  }
}
```

错误类型：

| type | 是否重试 | 处理方式 |
| --- | --- | --- |
| `auth_error` | 否 | 检查 API key 或 key alias |
| `rate_limit` | 是 | 退避重试或切换 provider |
| `timeout` | 是 | 缩短上下文或重试 |
| `invalid_request` | 否 | 检查 schema/messages/tools |
| `provider_error` | 视情况 | 记录 raw error 摘要 |
| `internal_error` | 否 | 检查应用日志 |

## Trace 约定

- 每个请求都生成 `trace_id`。
- 前端展示错误时带上 `trace_id`，方便定位。
- RAG 的检索、rerank、生成都使用同一个 `trace_id`。
- Agent 的 run events 使用 `run_id`，同时关联触发 provider 调用的 `trace_id`。
- Eval 每条样本也要记录 trace，方便复查失败样例。

