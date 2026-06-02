# 作品集项目

三个主项目要形成递进关系：先做可靠 RAG，再做可控 Agent，最后包装成可展示的 AI SaaS 控制台。

## 项目列表

- [01 企业知识库 RAG 系统](01-enterprise-rag/README.md)
- [02 文档/数据处理 Agent](02-data-agent/README.md)
- [03 AI SaaS 控制台](03-ai-saas-console/README.md)
- [Mini Labs](mini-labs/README.md)
- [实现 Playbook](implementation-playbook.md)
- [项目 Backlog](backlog.md)
- [项目验收标准](acceptance-criteria.md)

## 每个项目必须包含

- 项目目标和业务场景。
- 架构图或模块说明。
- 接口说明和数据流。
- 运行说明。
- 测试和评测说明。
- 失败案例复盘。
- 3 分钟口述稿和 10 个高频追问。

## 三个项目的递进关系

| 项目 | 证明能力 | 关键难点 | 面试表达重点 |
| --- | --- | --- | --- |
| 企业知识库 RAG | 能把 LLM 接到真实知识源，控制幻觉 | 检索质量、引用可信度、评测闭环 | chunk/rerank/faithfulness/拒答 |
| 文档/数据处理 Agent | 能做可控自动化和工具调用 | 状态机、人工确认、失败恢复 | workflow vs Agent、工具边界、trace |
| AI SaaS 控制台 | 能把 AI 能力产品化交付 | 前后端状态、权限、配置、观测 | 产品体验、成本展示、演示路径 |

建议不要三个项目并行开坑。先把 RAG 做到可演示，再把其中的文档处理、评测、观测能力复用到 Agent 和 SaaS 控制台。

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

## 统一质量门槛

- 能运行：至少本地 Docker Compose 或清晰本地启动步骤。
- 能演示：有 demo script、截图或录屏计划。
- 能评测：有固定数据集或测试用例。
- 能答辩：能讲清问题、方案、指标、权衡和失败案例。

## 每次迭代的交付清单

每完成一个阶段，至少更新这些材料：

- README：运行步骤、接口示例、环境变量、常见错误。
- Demo Script：演示目标、准备数据、操作步骤、兜底方案。
- Eval：固定数据集或 smoke tests，不依赖临场发挥。
- Failure Review：记录一个真实失败，而不是只写成功路径。
- Interview Answer：把本阶段最难的技术点写成 1 分钟回答。
