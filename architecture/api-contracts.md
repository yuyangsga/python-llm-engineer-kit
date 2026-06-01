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

