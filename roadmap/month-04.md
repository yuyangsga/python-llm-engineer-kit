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

## 验收标准

- `POST /agent/runs` 能创建任务。
- `GET /agent/runs/{id}/events` 能输出事件流。
- 覆盖工具成功、工具失败、参数错误、人工确认、重试、超时。
- 能讲清普通 workflow、Agent 和 LangGraph 状态机的区别。

