# 第 1 周启动指南

目标：不要一开始就陷入资料海。第 1 周只做三件事：确认环境、读最关键的 API 文档、写出 provider adapter 的最小设计。

## Day 1：仓库熟悉与目标确认

- 阅读 `README.md`、`roadmap/README.md`、`architecture/provider-adapter.md`。
- 在 `roadmap/checklists.md` 勾出第 1 月任务。
- 用自己的话写 5 行目标：6 个月后希望用什么项目去面试。

## Day 2：Claude API

- 阅读 Anthropic Messages API 和 tool use 文档。
- 记录 Claude 请求结构、streaming 事件、usage 字段。
- 在 `resources/chinese-notes-index.md` 增加一条笔记计划。

## Day 3：Codex/OpenAI API

- 阅读 OpenAI Responses API、structured outputs、code generation。
- 记录 Responses API 如何表达 input、tools、streaming、output text。
- 对比 Claude Messages API，列出 5 个 adapter 需要屏蔽的差异。

## Day 4：Provider Adapter 设计草稿

- 根据 `architecture/provider-adapter.md` 写出伪代码或类图。
- 明确统一请求、统一响应、统一错误、usage、latency。
- 决定默认路由：RAG 用 Claude，代码任务用 Codex/OpenAI。

## Day 5：最小后端设计

- 设计 `POST /chat` 的请求和响应。
- 设计 SSE 事件格式。
- 列出 smoke test：
  - Claude 非流式。
  - Claude 流式。
  - OpenAI/Codex 非流式。
  - OpenAI/Codex 流式。
  - 缺少 API key 的错误。

## Weekend：第一个可运行目标

- 建一个最小 FastAPI 服务。
- 跑通一个 provider。
- 写 README：如何配置 `.env`、如何启动、如何调用接口。

## 第 1 周结束验收

- 能讲清 Claude Messages API 和 OpenAI Responses API 的差异。
- 能画出 provider adapter 的数据流。
- 能解释为什么业务代码不能直接依赖厂商 SDK。
- 有一个可运行或接近可运行的 `POST /chat` 骨架。

