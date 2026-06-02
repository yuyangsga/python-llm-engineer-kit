# 第 4 月：Agent 项目

## 目标

完成文档/数据处理 Agent，展示工具调用、状态机、人机协同、错误恢复和运行轨迹。

## 学习重点

- LangGraph：状态、节点、边、checkpoint、可恢复运行。
- Agent 工具设计：工具 schema、参数校验、执行边界。
- Claude/Codex 分工：Claude 做规划和分析，Codex/OpenAI 做代码类工具任务。
- 人工确认：高风险步骤必须暂停等待确认。

## 每周任务

- Week 1：设计 Agent 任务场景和工具列表。
- Week 2：实现 LangGraph 状态机和事件流。
- Week 3：加入人工确认、失败重试、超时和日志。
- Week 4：补接口测试、演示脚本和项目答辩题。

## 本月产物包

- 一个明确的 Agent 场景，例如 CSV 异常分析报告。
- 工具 schema 列表和至少 3 个可执行工具。
- LangGraph 状态机和 run event stream。
- 人工确认接口和前端/接口演示。
- 工具失败、参数错误、超时、重试的测试样例。
- 一份 Agent run trace，可用于面试回放。

## 容易踩坑

- 把 Agent 做成“模型自由发挥”，缺少工具边界和状态机。
- 工具没有 schema 校验，参数错误直接变成运行时异常。
- 人工确认只是文案提示，后端没有真正暂停执行。
- 失败重试没有上限，导致任务卡死。
- 事件流缺少 payload，无法回放每一步发生了什么。

## 验收标准

- `POST /agent/runs` 能创建任务。
- `GET /agent/runs/{id}/events` 能输出事件流。
- 覆盖工具成功、工具失败、参数错误、人工确认、重试、超时。
- 能讲清普通 workflow、Agent 和 LangGraph 状态机的区别。

