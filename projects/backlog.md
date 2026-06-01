# 项目 Backlog

Backlog 按优先级组织。每个阶段先完成 P0，再考虑 P1/P2。

## P0：共同基础

- [ ] 初始化 Python 后端项目结构。
- [ ] 初始化 Next.js 前端项目结构。
- [ ] 配置 `.env.example` 和本地环境变量读取。
- [ ] 实现 provider adapter 接口。
- [ ] 实现 Claude provider smoke test。
- [ ] 实现 Codex/OpenAI provider smoke test。
- [ ] 实现统一错误模型。
- [ ] 实现 usage、latency、trace_id 记录。
- [ ] 实现 FastAPI health check。
- [ ] 写基础 README 启动说明。

## P0：企业知识库 RAG

- [ ] 文档上传接口。
- [ ] 文档解析和 chunk。
- [ ] embedding 入库。
- [ ] pgvector 检索。
- [ ] RAG prompt。
- [ ] answer + citations。
- [ ] 无答案拒答。
- [ ] 30 条问答集。
- [ ] 基础 eval 脚本。

## P1：RAG 生产化

- [ ] Celery 异步入库。
- [ ] 入库状态查询。
- [ ] rerank。
- [ ] metadata filter。
- [ ] workspace 权限。
- [ ] provider 质量/延迟/成本对比。
- [ ] Docker Compose。
- [ ] 失败案例复盘。

## P0：文档/数据处理 Agent

- [ ] Agent run 创建接口。
- [ ] Agent event SSE。
- [ ] LangGraph 状态机。
- [ ] 文件读取工具。
- [ ] 数据分析工具。
- [ ] 报告生成工具。
- [ ] 人工确认。
- [ ] 工具失败重试。
- [ ] run trace。

## P1：AI SaaS 控制台

- [ ] 知识库管理页。
- [ ] RAG Chat 页。
- [ ] Agent 工作台。
- [ ] Eval 面板。
- [ ] Provider 配置页。
- [ ] 成本统计页。
- [ ] 演示数据。
- [ ] 项目截图和 demo script。

## P2：平台和原理加分项

- [ ] Ollama 本地模型实验。
- [ ] vLLM OpenAI-compatible 服务实验。
- [ ] LoRA/PEFT 小实验。
- [ ] Prompt caching 或上下文缓存实验。
- [ ] 简单压测。
- [ ] CI 检查。

