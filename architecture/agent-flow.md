# Agent 数据流

```mermaid
flowchart TD
    A["User Goal"] --> B["Planner Claude"]
    B --> C["LangGraph State"]
    C --> D{"Need Tool?"}
    D -->|Yes| E["Tool Call"]
    D -->|No| H["Summarize"]
    E --> F{"High Risk?"}
    F -->|Yes| G["Human Approval"]
    F -->|No| I["Execute"]
    G --> I
    I --> J{"Success?"}
    J -->|No| K["Retry or Repair with Codex/OpenAI"]
    K --> C
    J -->|Yes| C
    C --> H
    H --> L["Final Report + Trace"]
```

## 关键检查点

- 计划是否可执行。
- 工具参数是否通过 schema 校验。
- 高风险操作是否暂停确认。
- 工具失败是否有重试和修复路径。
- 每一步是否写入 trace。
- 最终报告是否包含执行摘要和输出文件。

