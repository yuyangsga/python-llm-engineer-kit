# 国内 LLM 应用岗位能力映射

这个文件用于把学习任务和招聘 JD 对齐。每个月结束时回来检查一次，避免学偏。

## 岗位关键词

| JD 关键词 | 能力含义 | 对应产出 |
| --- | --- | --- |
| RAG / 知识库问答 | 检索增强生成、引用、评测、权限 | 企业知识库 RAG 系统 |
| Agent / 工具调用 | 任务拆解、状态机、工具 schema、人机协同 | 文档/数据处理 Agent |
| Prompt Engineering | system prompt、few-shot、结构化输出、拒答 | Prompt 模板和项目 prompt 版本记录 |
| 多模型接入 | Claude、OpenAI/Codex、国产模型、本地模型 | Provider adapter |
| 向量数据库 | embedding、pgvector、metadata filter、rerank | RAG 检索模块 |
| 工程化落地 | FastAPI、异步任务、缓存、Docker、CI | 三个项目的运行和部署文档 |
| 评测与观测 | eval dataset、trace、latency、token、cost | Eval 面板和评测报告 |
| 私有化/本地化 | Ollama、vLLM、OpenAI-compatible endpoint | Mini labs |
| 前端交付 | Next.js、流式输出、控制台、状态管理 | AI SaaS 控制台 |

## 能力等级

| 等级 | 描述 | 证明材料 |
| --- | --- | --- |
| L1 了解 | 能解释概念和典型场景 | 中文笔记、面试题回答 |
| L2 会用 | 能基于文档做出 demo | mini lab、接口 demo |
| L3 可交付 | 能做成可运行项目 | 项目 README、测试、Docker Compose |
| L4 可优化 | 能评测、定位问题、做权衡 | eval 报告、失败复盘、指标对比 |

## 月度能力目标

- 第 1 月：多模型接入 L2，FastAPI + SSE L2。
- 第 2 月：RAG L2-L3，pgvector L2，引用答案 L2。
- 第 3 月：RAG L3-L4，评测与观测 L3。
- 第 4 月：Agent L2-L3，工具调用和状态机 L3。
- 第 5 月：AI 全栈交付 L3，产品化展示 L3。
- 第 6 月：项目答辩 L4，平台和原理 L2-L3。

## 简历关键词池

- Claude、OpenAI Responses API、Codex/OpenAI、OpenAI-compatible。
- FastAPI、Next.js、Postgres、pgvector、Redis、Celery、Docker Compose。
- RAG、embedding、rerank、citation、faithfulness、context precision/recall。
- LangGraph、Agent、tool calling、human-in-the-loop、trace。
- token usage、latency、estimated cost、evaluation、observability。

