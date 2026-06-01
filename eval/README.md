# 评测体系

评测是把 AI demo 变成工程项目的关键。本目录用于沉淀数据集模板、评测指标和 provider 对比记录。

## 目录

- [RAG 评测数据模板](rag-eval-dataset-template.csv)
- [Provider 对比模板](provider-comparison-template.csv)
- [成本记录模板](cost-tracking-template.csv)
- [评测报告模板](eval-report-template.md)

## RAG 必测指标

- answer correctness：答案是否正确。
- citation hit rate：引用是否命中正确文档或 chunk。
- faithfulness：答案是否忠于上下文。
- context precision：召回上下文中有多少是有用的。
- context recall：必要上下文是否被召回。
- refusal quality：无法回答时是否正确拒答。

## Provider 必测指标

- answer quality：主观或规则评分。
- latency：首 token 延迟和总延迟。
- token usage：input/output tokens。
- estimated cost：粗略成本。
- error rate：鉴权、限流、超时、格式错误。
- tool compatibility：tool call 是否稳定。
- streaming compatibility：流式事件是否稳定。

## 评测节奏

- 第 2 月：建立 30 条 RAG 问答集。
- 第 3 月：扩展到 50 条，加入 provider 对比和失败样例。
- 第 5 月：在 SaaS 控制台展示评测结果。
- 第 6 月：把评测结论写进项目 one-pager 和面试稿。

