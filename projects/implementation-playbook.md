# 实现 Playbook

这份 playbook 用来把文档规划落到代码。原则是先跑通一条窄链路，再横向扩展。

## 推荐仓库落地结构

真正进入编码阶段时，可以在根目录逐步增加：

```text
backend/
├── app/
│   ├── api/              # FastAPI routers
│   ├── core/             # settings, logging, errors
│   ├── providers/        # anthropic/openai/openai-compatible/ollama adapters
│   ├── rag/              # parsing, chunking, retrieval, query pipeline
│   ├── agent/            # LangGraph state, tools, run events
│   ├── evals/            # RAG eval runner and provider comparison
│   └── models/           # database models
├── tests/
└── pyproject.toml

frontend/
├── app/                  # Next.js App Router pages
├── components/
├── lib/
└── package.json

docker-compose.yml
```

这个结构只是建议，不要求一次建完。第 1 月只需要 `backend/app/providers` 和最小 `POST /chat`；第 2-3 月再补 `rag`、数据库和 eval；第 4 月补 `agent`；第 5 月补前端控制台。

## 阶段 0：初始化工程

目标：让仓库从文档态进入可运行态。

交付：

- `backend/`：FastAPI 项目骨架。
- `frontend/`：Next.js 项目骨架，可暂缓。
- `.env.example`：和代码读取的配置完全一致。
- `GET /health`：健康检查。
- `README`：本地启动命令和最小 curl。

不要一开始就接数据库、队列、前端和全部 provider。第一个可运行接口比完整架构更重要。

## 阶段 1：Provider Adapter

目标：业务代码只依赖统一模型，不直接依赖厂商 SDK。

交付：

- `LLMRequest`、`LLMResponse`、`LLMStreamEvent`。
- Anthropic provider。
- OpenAI provider。
- 标准错误类型。
- `POST /chat` 非流式和流式。
- smoke tests：成功、缺 key、timeout/mock error。

验收问题：

- 如果把默认 provider 从 Claude 换成 OpenAI，业务层需要改代码吗？
- streaming event 是否统一？
- usage 缺失时是否能安全记录？

## 阶段 2：RAG MVP

目标：文档能入库，问题能检索，答案能引用。

交付：

- 文档上传或本地导入。
- Markdown/TXT parser。
- chunker。
- embedding 写入 pgvector。
- top_k 检索。
- RAG prompt。
- answer + citations。
- 无答案拒答。

验收问题：

- top_k 是否命中 expected chunk？
- citation 是否定位到 chunk，而不是只定位到文件？
- 文档外问题是否拒答？

## 阶段 3：RAG 生产化

目标：从 demo 变成准生产项目。

交付：

- Celery/Redis 异步入库。
- document status。
- rerank。
- metadata filter。
- workspace 隔离。
- eval runner。
- provider comparison。
- Docker Compose。

验收问题：

- 入库失败时用户能看到原因吗？
- rerank 前后是否有指标对比？
- 权限过滤是否发生在检索阶段？

## 阶段 4：Agent MVP

目标：证明可控工具调用，而不是自由聊天。

交付：

- `POST /agent/runs`。
- `GET /agent/runs/{id}/events`。
- LangGraph 状态机。
- 3 个工具。
- 人工确认。
- 失败重试。
- run trace。

验收问题：

- Agent 是否会编造不存在的工具？
- 高风险工具是否真的被后端阻断？
- 失败后能否根据 trace 回放？

## 阶段 5：SaaS 控制台

目标：把 RAG、Agent、Eval 包装成可展示产品。

交付：

- Dashboard。
- Knowledge Bases。
- RAG Chat。
- Agent Workspace。
- Eval Panel。
- Provider Config。
- Cost/Observability。

验收问题：

- 面试官 5 分钟内能看懂核心能力吗？
- 页面是否覆盖空态、加载态和错误态？
- 演示路径是否稳定，有无兜底方案？

## 每阶段收尾

每个阶段结束时，至少补齐：

- README 或运行说明。
- smoke test 或 eval 样例。
- demo script。
- failure review。
- interview answer。

## 每次迭代的交付清单

每完成一个阶段，至少更新这些材料：

- README：运行步骤、接口示例、环境变量、常见错误。
- Demo Script：演示目标、准备数据、操作步骤、兜底方案。
- Eval：固定数据集或 smoke tests，不依赖临场发挥。
- Failure Review：记录一个真实失败，而不是只写成功路径。
- Interview Answer：把本阶段最难的技术点写成 1 分钟回答。
