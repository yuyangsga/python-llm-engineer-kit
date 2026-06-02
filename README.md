# Python LLM Engineer Kit

面向国内岗位转岗的 6 个月 LLM 应用工程师学习仓库。主线是大模型应用开发，兼顾 AI 全栈交付和少量平台工程能力。

这个仓库的最终目标是沉淀 3 个可答辩的作品集项目，并配套形成路线图、资料库、评测模板、面试题库和简历表达材料。

## 目标画像

- 目标岗位：LLM 应用工程师为主，AI 全栈工程师和 AI 平台工程师为补充。
- 学习节奏：6 个月，每周 10-15 小时，项目驱动，中文优先。
- 技术主栈：Python、FastAPI、Postgres/pgvector、Redis、Celery、Docker Compose、Next.js、TypeScript。
- 模型策略：Claude 和 Codex/OpenAI 作为主力高质量 API；Qwen、DeepSeek、Z.AI、Ollama、vLLM 作为兼容、低成本和国内生态补充。
- 最终产出：3 个作品集项目、资料库、面试题库、轻量进度追踪、简历/项目答辩材料。

## 从哪里开始

第一次使用建议按这个顺序阅读：

1. [roadmap/start-here-week-01.md](roadmap/start-here-week-01.md)：第 1 周启动指南。
2. [roadmap/README.md](roadmap/README.md)：6 个月路线总入口。
3. [projects/README.md](projects/README.md)：三个作品集项目的关系和交付标准。
4. [architecture/provider-adapter.md](architecture/provider-adapter.md)：第一个工程主线，统一 provider adapter。
5. [roadmap/checklists.md](roadmap/checklists.md)：学习进度和面试补强 checklist。

## 6 个月路线

| 月份 | 主线 | 核心产出 |
| --- | --- | --- |
| 第 1 月 | LLM 应用基础与多模型调用骨架 | Claude + Codex/OpenAI adapter、流式输出、结构化输出、FastAPI + Next.js 联调 |
| 第 2 月 | RAG v1 | 文档上传、解析、切分、embedding、pgvector 检索、引用来源 |
| 第 3 月 | RAG 生产化 | rerank、权限、异步入库、缓存、评测、Docker 部署、观测指标 |
| 第 4 月 | Agent 项目 | LangGraph 状态机、工具调用、人工确认、失败重试、执行轨迹 |
| 第 5 月 | AI SaaS 包装 | 用户空间、知识库管理、Agent 工作台、评测面板、模型配置页 |
| 第 6 月 | 平台与面试冲刺 | Ollama/vLLM、PEFT/LoRA 原理实验、项目答辩、简历打磨 |

详细月度任务见 [roadmap/README.md](roadmap/README.md)。

## 目录导航

| 目录 | 内容 |
| --- | --- |
| [architecture/](architecture/) | 系统总览、provider adapter、统一 API、数据模型、RAG/Agent 数据流、观测与成本记录。 |
| [eval/](eval/) | RAG 评测数据模板、provider 对比、成本记录、评测报告和评分标准。 |
| [interview/](interview/) | 面试题库、项目答辩、回答样例和面试鸭知识点补充。 |
| [portfolio/](portfolio/) | 作品集与简历材料，包括 JD 分析模板和项目表达原则。 |
| [projects/](projects/) | 三个主项目、mini labs、项目 backlog、验收标准和实现 playbook。 |
| [prompts/](prompts/) | RAG、Agent、代码任务和评测 judge 的 prompt 模板。 |
| [resources/](resources/) | 官方文档、课程、论文、provider 学习笔记和中文笔记索引。 |
| [roadmap/](roadmap/) | 6 个月路线、月度计划、周复盘模板、checklist 和岗位能力映射。 |
| [templates/](templates/) | 项目 one-pager、demo script、失败复盘和面试回答模板。 |

## 工具与工作流目录

| 目录 | 内容 |
| --- | --- |
| [.trellis/](.trellis/) | Trellis 工作流、任务、规范、脚本和 workspace 记录。 |
| [.agents/](.agents/) | Trellis 为 AI agent 生成的项目级 skills。 |
| [.codex/](.codex/) | Codex 项目级 hooks、agents 和 Trellis 集成配置。 |

## 关键入口

- 学习路线：[roadmap/README.md](roadmap/README.md)
- 作品集项目：[projects/README.md](projects/README.md)
- 实现 Playbook：[projects/implementation-playbook.md](projects/implementation-playbook.md)
- 架构契约：[architecture/api-contracts.md](architecture/api-contracts.md)
- Provider Adapter：[architecture/provider-adapter.md](architecture/provider-adapter.md)
- 面试材料：[interview/README.md](interview/README.md)
- 资料库：[resources/README.md](resources/README.md)

## 默认 Provider

- `anthropic`：Claude，适合通用问答、RAG 答案生成、长上下文分析。
- `openai`：Codex/OpenAI，适合代码生成、代码审查、Agent 编程任务、结构化输出。
- `openai-compatible`：Qwen、DeepSeek、Z.AI 等兼容接口。
- `ollama`：本地模型实验和低成本兜底。

更多 provider 学习要点见 [resources/provider-notes.md](resources/provider-notes.md)。
