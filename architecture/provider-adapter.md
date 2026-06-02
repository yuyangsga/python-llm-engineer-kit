# Provider Adapter 设计

目标：让三个作品项目都通过同一层 adapter 接入 Claude、Codex/OpenAI、OpenAI-compatible 和 Ollama，避免业务代码直接绑定某个厂商 SDK。

## Provider 列表

| Provider | 默认用途 | 推荐能力 |
| --- | --- | --- |
| `anthropic` | RAG 答案生成、长上下文分析、通用问答 | Messages API、streaming、tool use、usage |
| `openai` | Codex/OpenAI 代码任务、结构化输出、Agent 编程任务 | Responses API、tools、structured outputs、streaming |
| `openai-compatible` | Qwen、DeepSeek、Z.AI 等国内生态接入 | Chat/Responses 兼容封装、成本对比 |
| `ollama` | 本地低成本实验、离线 fallback | 本地 chat、embedding、简单工具实验 |

## 统一请求模型

```json
{
  "provider": "anthropic",
  "model": "configured-default-model",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "总结这份文档"}
  ],
  "stream": true,
  "tools": [],
  "metadata": {
    "project": "enterprise-rag",
    "trace_id": "optional"
  }
}
```

## 统一响应模型

```json
{
  "provider": "anthropic",
  "model": "configured-default-model",
  "text": "回答正文",
  "tool_calls": [],
  "usage": {
    "input_tokens": 1200,
    "output_tokens": 300,
    "estimated_cost": 0.0
  },
  "latency_ms": 1800,
  "raw_id": "provider-response-id"
}
```

## 路由默认值

- 通用问答和 RAG 答案生成：优先 `anthropic`。
- 代码生成、代码审查、脚手架生成：优先 `openai`，使用 Codex/OpenAI 相关模型。
- 国内岗位生态演示：加入 `openai-compatible`，至少接入一个国产模型。
- 成本兜底和本地实验：使用 `ollama` 或 `vllm`。

## Adapter 验收

- 每个 provider 至少有一个 smoke test。
- 同一业务层只依赖统一请求/响应模型。
- 统一记录文本输出、流式事件、tool call、usage、latency、error。
- provider 错误必须被标准化为：`auth_error`、`rate_limit`、`timeout`、`invalid_request`、`provider_error`。
- 所有项目都必须能通过配置切换 provider，不改业务逻辑。

## 学习重点

- Claude：Messages API、streaming、tool use、prompt caching、usage 统计。
- OpenAI/Codex：Responses API、structured outputs、function calling、code generation、streaming。
- OpenAI-compatible：base URL、模型名、鉴权头、错误兼容、token 统计差异。
- 本地模型：Ollama/vLLM 的部署、吞吐、延迟和能力边界。

## 推荐接口形态

业务层不要直接调用厂商 SDK。推荐暴露一个很薄的抽象：

```python
class LLMProvider:
    async def complete(self, request: LLMRequest) -> LLMResponse:
        ...

    async def stream(self, request: LLMRequest) -> AsyncIterator[LLMStreamEvent]:
        ...
```

统一事件可以包括：

| 事件 | 含义 |
| --- | --- |
| `message_start` | provider 已开始响应 |
| `text_delta` | 增量文本 |
| `tool_call_delta` | 工具调用增量 |
| `tool_call_done` | 工具调用参数完整 |
| `usage` | token 和成本信息 |
| `message_done` | 响应完成 |
| `error` | 标准化错误 |

## 错误处理策略

- `auth_error`：不重试，提示检查 key 或 provider alias。
- `rate_limit`：指数退避，可切换低成本 fallback。
- `timeout`：允许短重试，记录 provider/model 和请求大小。
- `invalid_request`：不重试，优先检查 messages、tools、schema。
- `provider_error`：记录 raw error 摘要，不把敏感 header 写入日志。

业务层只根据标准错误类型做决策，不解析厂商原始错误。

## 成本估算策略

成本字段允许先粗略估算，但必须统一来源：

1. adapter 从 provider 响应中提取 input/output tokens。
2. 根据配置表里的模型单价估算 cost。
3. 如果 provider 不返回 usage，记录 `usage_source=missing`，不要伪造精确值。
4. 成本用于趋势和对比，不在早期项目里追求财务级准确。

## 相关图

- [系统总览](system-overview.md)
- [RAG 数据流](rag-flow.md)
- [Agent 数据流](agent-flow.md)
