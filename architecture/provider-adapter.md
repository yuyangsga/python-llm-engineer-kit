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
  "model": "claude-sonnet-or-your-default",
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
  "model": "claude-sonnet-or-your-default",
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

## 相关图

- [系统总览](system-overview.md)
- [RAG 数据流](rag-flow.md)
- [Agent 数据流](agent-flow.md)
