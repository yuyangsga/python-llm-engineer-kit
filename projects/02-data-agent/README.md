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

## 用户故事

- 作为运营或数据用户，我希望上传 CSV/Excel 后自动得到异常分析和摘要报告。
- 作为项目维护者，我希望 Agent 每一步都有事件和 trace，出错时能回放。
- 作为安全负责人，我希望写文件、覆盖结果、外部请求等动作必须人工确认。
- 作为面试候选人，我希望演示 Agent 不只是“聊天”，而是可控工具编排。

## MVP 范围

第一版建议只做 CSV 分析任务：

1. 用户提交 goal 和文件路径。
2. Planner 生成 3-6 个步骤。
3. 工具支持 `read_csv`、`profile_dataframe`、`generate_report`。
4. 通过 SSE 输出 step_started、tool_call、tool_result、approval_required、run_completed。
5. 写报告前触发人工确认。
6. 工具失败时最多重试 1-2 次，并记录失败原因。

后续再扩展 Excel、Markdown、PDF、图表生成、外部 API 和更复杂的人机协同。

## 状态机设计

```text
queued
-> planning
-> waiting_for_approval optional
-> executing_tool
-> repairing optional
-> summarizing
-> completed|failed|cancelled
```

每个状态转换都应该写入事件表，并包含 `run_id`、`step_id`、`event_type`、`payload`、`created_at`。

## 推荐工具列表

| 工具 | 输入 | 输出 | 风险 |
| --- | --- | --- | --- |
| `read_csv` | file_path, encoding | columns, row_count, preview | low |
| `profile_dataframe` | dataframe_ref | schema, missing values, outliers | low |
| `plot_chart` | dataframe_ref, chart_spec | image/output path | medium |
| `generate_report` | analysis_result, format | markdown/report path | medium |
| `write_file` | path, content, overwrite | saved path | high |
| `http_request` | method, url, body | response summary | high |

高风险工具不一定不能用，但必须有确认、日志和边界。比如 `write_file` 只能写入项目 outputs 目录，不能覆盖任意路径。

## 推荐数据模型

```text
agent_run
- id, goal, status, planner_provider, code_provider
- require_human_approval, created_at, updated_at

agent_step
- id, run_id, name, status, tool_name
- input_summary, output_summary, error_message
- retry_count, started_at, completed_at

agent_event
- id, run_id, step_id, event_type
- payload_json, created_at

tool_call
- id, run_id, step_id, tool_name
- arguments_json, result_summary, error_type, latency_ms
```

## 事件流格式

```text
event: run_started
data: {"run_id":"run_001","goal":"分析 CSV 异常数据"}

event: step_started
data: {"step_id":"s1","name":"inspect_input"}

event: tool_call
data: {"tool":"read_csv","arguments":{"file_path":"data/sample.csv"}}

event: human_approval_required
data: {"step_id":"s4","reason":"需要写入报告文件","proposed_path":"outputs/report.md"}
```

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

## 里程碑

| 阶段 | 目标 | 完成证据 |
| --- | --- | --- |
| M1 | 能创建 run | `POST /agent/runs` 返回 run_id |
| M2 | 能输出事件 | SSE 可看到计划、工具调用和结果 |
| M3 | 能调用工具 | 至少 3 个工具有 schema 和测试 |
| M4 | 能人工确认 | 写报告前暂停，确认后继续 |
| M5 | 能失败恢复 | 模拟参数错误或文件缺失，进入重试/修复 |
| M6 | 能回放 | 根据 trace 复述一次完整任务 |

## 常见失败案例

- Planner 编造不存在的工具，需要把可用工具 schema 放入 prompt 并严格校验。
- 工具参数缺字段，需要 Pydantic 校验和错误回传。
- Agent 反复重试同一个失败步骤，需要限制重试次数和终止条件。
- 事件流只记录成功路径，导致失败后无法定位。
- 把所有任务都交给 LLM，缺少确定性 workflow，稳定性变差。
- 人工确认只做前端提示，后端没有真正阻断高风险工具执行。

## 面试亮点

- Agent 与 workflow 的区别。
- LangGraph 状态机为什么适合生产化 Agent。
- 工具 schema 和参数校验如何设计。
- 如何限制 Agent 的执行边界。
- Claude 和 Codex/OpenAI 如何分工。
