# 第 1 月：LLM 应用基础与多模型调用骨架

## 目标

建立 LLM 应用开发的工程底座，完成 Claude + Codex/OpenAI 多模型 adapter，并跑通 FastAPI + Next.js 的最小聊天应用。

## 学习重点

- LLM API 基础：messages/input、system prompt、streaming、tool use、structured outputs。
- Claude Messages API 和 OpenAI Responses API 的差异。
- Provider adapter：统一请求、响应、错误、usage、latency。
- FastAPI 基础服务、SSE 流式输出、Next.js 页面联调。

## 每周任务

- Week 1：阅读 Claude/OpenAI API 文档，整理 provider adapter 设计。
- Week 2：实现最小 chat backend，支持非流式和流式输出。
- Week 3：实现 Next.js chat UI，完成 provider/model 切换。
- Week 4：补 smoke tests、错误处理、README 和演示脚本。

## 本月产物包

- `backend` 最小 FastAPI 服务。
- provider adapter 的请求/响应/错误模型。
- Claude 和 OpenAI/Codex 至少两个 smoke tests。
- SSE 流式输出 demo。
- 一篇中文笔记：Claude Messages API 和 OpenAI Responses API 差异。
- 一份 3 分钟讲解稿：为什么业务层不直接依赖 provider SDK。

## 容易踩坑

- 一开始就追求完整多 provider，导致一个 provider 都没跑通。
- streaming 只在前端拼字符串，没有统一事件模型。
- 没记录 usage 和 latency，后面无法做成本对比。
- `.env.example` 不完整，换机器后无法复现。
- 把 provider 错误原样抛给业务层，后面 fallback 很难做。

## 验收标准

- `POST /chat` 支持 `anthropic` 和 `openai`。
- 支持 SSE 流式输出。
- 能记录 usage、latency、error。
- 能用 3 分钟讲清 Claude Messages API 和 OpenAI Responses API 的差异。

