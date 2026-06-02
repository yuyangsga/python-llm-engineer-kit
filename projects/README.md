# 作品集项目

这个目录负责三个主项目和项目交付标准。学习节奏看 [roadmap/](../roadmap/)，具体实现顺序看 [实现 Playbook](implementation-playbook.md)。

三个主项目要形成递进关系：先做可靠 RAG，再做可控 Agent，最后包装成可展示的 AI SaaS 控制台。

## 项目列表

- [01 企业知识库 RAG 系统](01-enterprise-rag/README.md)
- [02 文档/数据处理 Agent](02-data-agent/README.md)
- [03 AI SaaS 控制台](03-ai-saas-console/README.md)
- [Mini Labs](mini-labs/README.md)
- [实现 Playbook](implementation-playbook.md)
- [项目 Backlog](backlog.md)
- [项目验收标准](acceptance-criteria.md)

## 三个项目的递进关系

| 项目 | 证明能力 | 关键难点 | 面试表达重点 |
| --- | --- | --- | --- |
| 企业知识库 RAG | 能把 LLM 接到真实知识源，控制幻觉 | 检索质量、引用可信度、评测闭环 | chunk/rerank/faithfulness/拒答 |
| 文档/数据处理 Agent | 能做可控自动化和工具调用 | 状态机、人工确认、失败恢复 | workflow vs Agent、工具边界、trace |
| AI SaaS 控制台 | 能把 AI 能力产品化交付 | 前后端状态、权限、配置、观测 | 产品体验、成本展示、演示路径 |

建议不要三个项目并行开坑。先把 RAG 做到可演示，再把其中的文档处理、评测、观测能力复用到 Agent 和 SaaS 控制台。

## 每个项目必须包含

- 项目目标和业务场景。
- 架构图或模块说明。
- 接口说明和数据流。
- 运行说明。
- 测试和评测说明。
- 失败案例复盘。
- 3 分钟口述稿和 10 个高频追问。

## 统一质量门槛

- 能运行：至少本地 Docker Compose 或清晰本地启动步骤。
- 能演示：有 demo script、截图或录屏计划。
- 能评测：有固定数据集或测试用例。
- 能答辩：能讲清问题、方案、指标、权衡和失败案例。

## 作品集成熟度

不要只停留在 demo。每个主项目至少经历 4 个成熟度阶段：

| 阶段 | 标准 | 证明材料 |
| --- | --- | --- |
| Prototype | 核心接口能跑通，允许手动操作 | README、curl 示例、截图 |
| Usable | 有基本错误处理、状态反馈和 smoke test | 测试命令、失败案例、演示脚本 |
| Evaluated | 有固定数据集或测试用例，能输出指标 | eval CSV、报告、provider 对比 |
| Defensible | 能讲清业务价值、架构权衡和踩坑 | one-pager、3 分钟稿、追问答案 |

面试时真正有说服力的不是“用了某个框架”，而是你能解释为什么这样设计、怎么知道效果变好了、失败时怎么定位和修复。
