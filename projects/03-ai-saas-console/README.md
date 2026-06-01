# 项目 3：AI SaaS 控制台

## 项目目标

把 RAG 和 Agent 能力整合成一个 AI SaaS 控制台，展示全栈交付、权限、模型配置、成本统计、项目管理、部署和可观测性。

## 核心页面

- 登录/用户空间：基础账号和 workspace。
- 知识库管理：文档上传、入库状态、检索测试。
- Chat/RAG：多模型问答、引用展示、拒答展示。
- Agent 工作台：任务创建、事件流、人工确认、运行历史。
- Eval 面板：数据集、评测结果、失败样例。
- Provider 配置：Claude、Codex/OpenAI、OpenAI-compatible、Ollama。
- 成本与观测：token、latency、estimated cost、error rate。

## 推荐技术

- Frontend：Next.js App Router、TypeScript、SSE。
- Backend：FastAPI、Postgres、Redis、Celery。
- Auth：先做简单 session/JWT，后续再考虑第三方登录。
- Deploy：Docker Compose 本地一键启动，云部署作为加分项。

## 演示流程

1. 进入控制台首页。
2. 创建 workspace 和知识库。
3. 上传文档并查看入库状态。
4. 在 Chat/RAG 页面提问并查看引用。
5. 运行 Agent 任务并查看事件流。
6. 打开 Eval 面板查看质量指标。
7. 打开 Provider 面板查看模型配置和成本统计。

## 面试亮点

- 如何把 AI demo 做成可维护产品。
- 前后端如何处理流式输出。
- 如何做用户空间和权限边界。
- 如何展示成本、延迟和失败率。
- 如何设计面向求职的作品集演示路径。

