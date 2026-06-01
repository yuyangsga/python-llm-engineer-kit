# 系统总览

下面是三个主项目共享的目标架构。实际实现时可以分阶段裁剪，但模块边界尽量保持一致。

```mermaid
flowchart LR
    U["User"] --> FE["Next.js Console"]
    FE --> API["FastAPI API"]
    API --> AD["Provider Adapter"]
    AD --> CLAUDE["Claude / Anthropic"]
    AD --> OPENAI["Codex / OpenAI"]
    AD --> COMPAT["OpenAI-Compatible Providers"]
    AD --> LOCAL["Ollama / vLLM"]

    API --> DB["Postgres + pgvector"]
    API --> REDIS["Redis"]
    API --> WORKER["Celery Worker"]
    WORKER --> DB
    WORKER --> AD

    API --> OBS["Trace / Usage / Cost Logs"]
    API --> EVAL["Eval Runner"]
    EVAL --> DB
    EVAL --> OBS
```

## 模块边界

- Frontend：只关心页面状态、SSE 事件、用户操作，不直接处理 provider 差异。
- API：负责鉴权、业务流程、数据模型、统一接口。
- Provider Adapter：屏蔽 Claude、Codex/OpenAI、OpenAI-compatible、Ollama 的差异。
- Worker：处理文档解析、embedding、评测、长任务。
- Eval：固定数据集、指标、失败样例和 provider 对比。
- Observability：统一记录 trace、latency、token、cost、error。

