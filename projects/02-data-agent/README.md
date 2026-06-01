# 项目 2：文档/数据处理 Agent

## 项目目标

构建一个可控的文档/数据处理 Agent，展示工具调用、状态机、人机协同、错误恢复和运行轨迹。

## 业务场景

用户上传 CSV、Excel、Markdown 或 PDF 后，让 Agent 自动分析结构、执行处理步骤、生成报告，并在高风险操作前请求人工确认。

## 核心能力

- 任务创建：`POST /agent/runs`。
- 事件流：`GET /agent/runs/{id}/events`。
- 状态机：任务拆解、工具选择、执行、重试、总结。
- 工具调用：文件读取、数据分析、图表生成、报告生成。
- 人工确认：写文件、覆盖结果、外部调用前暂停。
- 运行轨迹：每一步输入、输出摘要、错误、耗时、provider。

## Claude/Codex 分工

- Claude：需求理解、计划拆解、长上下文分析、报告总结。
- Codex/OpenAI：代码生成、数据处理脚本、错误修复建议。
- OpenAI-compatible/Ollama：低成本实验或非关键步骤。

## 推荐技术

- Backend：FastAPI、LangGraph、Pydantic、Redis。
- Tools：pandas、openpyxl、markdown/pdf parser、matplotlib。
- Frontend：Next.js Agent run timeline。
- Observability：trace_id、step log、tool log、error log。

## Prompt 与评测材料

- Agent planner prompt：`prompts/agent-planner.md`
- Code task prompt：`prompts/code-task.md`
- Provider 对比：`eval/provider-comparison-template.csv`
- 成本记录：`eval/cost-tracking-template.csv`

## 演示流程

1. 上传一份 CSV 数据。
2. 创建分析任务。
3. 展示 Agent 拆解计划。
4. 展示工具调用事件流。
5. 模拟一个工具失败并展示重试。
6. 在写入报告前触发人工确认。
7. 生成最终报告并展示运行轨迹。

## 面试亮点

- Agent 与 workflow 的区别。
- LangGraph 状态机为什么适合生产化 Agent。
- 工具 schema 和参数校验如何设计。
- 如何限制 Agent 的执行边界。
- Claude 和 Codex/OpenAI 如何分工。
