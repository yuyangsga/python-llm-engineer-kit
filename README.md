# Python LLM Engineer Kit

面向国内岗位转岗的 6 个月 LLM 应用工程师学习仓库。主线是大模型应用开发，兼顾 AI 全栈交付和少量平台工程能力。

## 目标画像

- 目标岗位：LLM 应用工程师为主，AI 全栈工程师和 AI 平台工程师为补充。
- 学习节奏：6 个月，每周 10-15 小时，项目驱动，中文优先。
- 技术主栈：Python、FastAPI、Postgres/pgvector、Redis、Celery、Docker Compose、Next.js、TypeScript。
- 模型策略：Claude 和 Codex/OpenAI 作为主力高质量 API；Qwen、DeepSeek、Z.AI、Ollama、vLLM 作为兼容、低成本和国内生态补充。
- 最终产出：3 个作品集项目、资料库、面试题库、轻量进度追踪、简历/项目答辩材料。

## 如何使用这个仓库

1. 从 [roadmap/README.md](roadmap/README.md) 开始，按月推进学习和项目。
2. 第一次使用时先完成 [roadmap/start-here-week-01.md](roadmap/start-here-week-01.md)。
3. 每个月只抓一个主目标，避免资料收藏式学习。
4. 每个项目都按 `需求 -> 架构 -> 实现 -> 评测 -> 复盘 -> 面试表达` 推进。
5. 每周用 [roadmap/weekly-review-template.md](roadmap/weekly-review-template.md) 做轻量复盘。
6. 每完成一个项目，补齐 [portfolio/README.md](portfolio/README.md) 里的简历表达材料。

## 你最终会拥有

这个仓库不是资料合集，而是一套从零到可投递作品集的执行系统。6 个月结束时，理想状态下你应该沉淀出：

- 一个可运行的多模型 LLM 应用骨架：统一 provider adapter、流式输出、结构化输出、错误处理、usage 和成本记录。
- 一个企业知识库 RAG 项目：文档入库、pgvector 检索、rerank、引用来源、拒答、评测报告和演示脚本。
- 一个文档/数据处理 Agent 项目：LangGraph 状态机、工具调用、人机确认、失败重试、事件流和运行轨迹。
- 一个 AI SaaS 控制台：知识库、RAG Chat、Agent 工作台、Eval 面板、Provider 配置和成本统计。
- 一套求职材料：项目 one-pager、3 分钟口述稿、10 个追问答案、失败案例复盘、简历 bullet 和 JD 匹配表。

## 推荐执行方式

每周只做一个闭环，不把任务拆成无限资料阅读：

1. 明确本周要交付的一个可见产物，例如 `POST /chat`、RAG query、Agent event stream 或 Eval 报告。
2. 只阅读能支撑这个产物的官方文档和课程片段。
3. 写代码或实验，哪怕第一版很粗糙，也要能运行或能复现。
4. 记录指标、失败样例和排查过程。
5. 把本周成果转化成一条面试回答或项目表达。

如果时间不足，优先级永远是：能运行 > 能评测 > 能演示 > 能讲清楚 > 再补漂亮细节。

## 6 个月路线

| 月份 | 主线 | 核心产出 |
| --- | --- | --- |
| 第 1 月 | LLM 应用基础与多模型调用骨架 | Claude + Codex/OpenAI adapter、流式输出、结构化输出、FastAPI + Next.js 联调 |
| 第 2 月 | RAG v1 | 文档上传、解析、切分、embedding、pgvector 检索、引用来源 |
| 第 3 月 | RAG 生产化 | rerank、权限、异步入库、缓存、评测、Docker 部署、观测指标 |
| 第 4 月 | Agent 项目 | LangGraph 状态机、工具调用、人工确认、失败重试、执行轨迹 |
| 第 5 月 | AI SaaS 包装 | 用户空间、知识库管理、Agent 工作台、评测面板、模型配置页 |
| 第 6 月 | 平台与面试冲刺 | Ollama/vLLM、PEFT/LoRA 原理实验、项目答辩、简历打磨 |

## 作品集项目

- [项目 1：企业知识库 RAG 系统](projects/01-enterprise-rag/README.md)
- [项目 2：文档/数据处理 Agent](projects/02-data-agent/README.md)
- [项目 3：AI SaaS 控制台](projects/03-ai-saas-console/README.md)
- [Mini Labs](projects/mini-labs/README.md)
- [项目 Backlog](projects/backlog.md)
- [项目验收标准](projects/acceptance-criteria.md)

## 作品集成熟度标准

不要只停留在 demo。每个主项目至少经历 4 个成熟度阶段：

| 阶段 | 标准 | 证明材料 |
| --- | --- | --- |
| Prototype | 核心接口能跑通，允许手动操作 | README、curl 示例、截图 |
| Usable | 有基本错误处理、状态反馈和 smoke test | 测试命令、失败案例、演示脚本 |
| Evaluated | 有固定数据集或测试用例，能输出指标 | eval CSV、报告、provider 对比 |
| Defensible | 能讲清业务价值、架构权衡和踩坑 | one-pager、3 分钟稿、追问答案 |

面试时真正有说服力的不是“用了某个框架”，而是你能解释为什么这样设计、怎么知道效果变好了、失败时怎么定位和修复。

## 核心接口与模型接入

- [Provider Adapter 设计](architecture/provider-adapter.md)
- [统一 API 约定](architecture/api-contracts.md)
- [系统总览](architecture/system-overview.md)
- [核心数据模型](architecture/data-models.md)
- [观测与成本记录](architecture/observability.md)
- [RAG 数据流](architecture/rag-flow.md)
- [Agent 数据流](architecture/agent-flow.md)
- [学习进度 Checklist](roadmap/checklists.md)
- [国内 LLM 应用岗位能力映射](roadmap/job-skill-map.md)

默认 provider：

- `anthropic`：Claude，适合通用问答、RAG 答案生成、长上下文分析。
- `openai`：Codex/OpenAI，适合代码生成、代码审查、Agent 编程任务、结构化输出。
- `openai-compatible`：Qwen、DeepSeek、Z.AI 等兼容接口。
- `ollama`：本地模型实验和低成本兜底。

更多 provider 学习要点见 [resources/provider-notes.md](resources/provider-notes.md)。

## 仓库结构

```text
.
├── architecture/      # Provider adapter 和 API contract
├── eval/              # RAG 评测、provider 对比、成本记录模板
├── interview/         # 面试题库、项目答辩材料
├── portfolio/         # 简历和作品集表达模板
├── prompts/           # RAG、Agent、Code、Eval prompt 模板
├── projects/          # 3 个主项目和 mini labs
├── resources/         # 官方资料、课程、论文、中文笔记索引
├── roadmap/           # 6 个月路线和周复盘模板
├── templates/         # 项目说明、失败复盘等模板
└── .env.example       # 本地环境变量示例
```

## 完成标准

- 每个主项目都有 README、架构说明、运行说明、演示脚本、失败案例复盘。
- RAG 项目至少有 30-50 条自建问答集，并能输出检索质量和引用质量评测。
- Agent 项目覆盖工具成功、工具失败、参数错误、人工确认、重试、超时、日志追踪。
- 每个项目都能形成 1 页项目说明、3 分钟口述稿、10 个高频追问答案。
