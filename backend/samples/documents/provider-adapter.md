# Provider Adapter Design Notes

## Purpose

Provider adapter exists so business code does not depend directly on a vendor SDK. The same RAG pipeline can call Claude Anthropic for answer generation, OpenAI for code or structured output, OpenAI-compatible providers for domestic model integration, and Ollama for local experiments.

Provider adapter 的核心目的是让业务代码不直接依赖厂商 SDK。RAG pipeline 可以通过统一 adapter 调用 Claude、OpenAI、OpenAI-compatible provider 和 Ollama。

## Unified Request

The unified request contains provider, model, messages, stream, tools, and metadata. Business code should send a single request shape instead of vendor-specific payloads.

统一请求模型包含 provider、model、messages、stream、tools 和 metadata。

## Unified Response

The unified response contains text, tool calls, usage, latency, raw provider id, and standardized errors. Usage should include input tokens, output tokens, and estimated cost when available.

统一响应需要包含 text、tool_calls、usage、latency、raw provider id 和标准错误。usage 应记录 input tokens、output tokens 和 estimated cost。

## Standard Errors

Provider errors are mapped to auth_error, rate_limit, timeout, invalid_request, provider_error, and internal_error. Business code should use these standard error types for retry, fallback, and observability.

标准错误模型包含 auth_error、rate_limit、timeout、invalid_request、provider_error 和 internal_error。

## Streaming

Streaming events should be normalized into message_start, text_delta, tool_call_delta, usage, message_done, and error events. Frontend and API consumers should not parse vendor event formats directly.

业务代码不应该直接解析厂商 streaming 事件，而应该使用统一事件 message_start、text_delta、tool_call_delta、usage、message_done 和 error。

## Default Routing

RAG answer generation should prefer Claude or OpenAI quality models. Embedding can use an OpenAI-compatible provider to show domestic ecosystem compatibility and cost control.

RAG 答案生成默认优先 Claude 或 OpenAI 质量模型。embedding 可以使用 OpenAI-compatible provider 来展示国内生态兼容和成本控制。

## Observability

Every provider call should record trace_id, provider, model, latency, usage, estimated cost, and error type. This lets the system compare quality, latency, and cost across providers.

每次 provider 调用应该记录 trace_id、provider、model、latency、usage、estimated cost 和 error type。
