# Provider 学习笔记

## Claude

重点关注：

- Messages API 的请求结构。
- system prompt 和 user/assistant messages 的组织方式。
- streaming 事件如何映射到统一 SSE。
- tool use 的输入输出格式。
- usage 统计如何落库。
- 长上下文任务中的 prompt 组织。

适合放在项目里的场景：

- RAG 答案生成。
- 长文档总结。
- Agent 规划与报告生成。
- 复杂需求分析。

## Codex/OpenAI

重点关注：

- Responses API 的输入输出结构。
- tools/function calling。
- structured outputs。
- 代码生成和代码审查 prompt。
- streaming 事件如何映射到统一 SSE。
- usage 和成本记录。

适合放在项目里的场景：

- 代码生成。
- 代码审查。
- 数据处理脚本生成。
- Agent 中的编程类工具任务。

## OpenAI-Compatible

重点关注：

- base URL 和模型名配置。
- API key 管理。
- 错误格式差异。
- usage 字段差异。
- streaming 兼容性差异。

适合放在项目里的场景：

- 国内岗位生态展示。
- 成本对比。
- provider fallback。

## Ollama/vLLM

重点关注：

- 本地模型部署。
- OpenAI-compatible endpoint。
- 吞吐和延迟。
- 显存占用。
- 与商用 API 的质量边界。

适合放在项目里的场景：

- 本地实验。
- 私有化部署讨论。
- 平台工程面试加分项。

