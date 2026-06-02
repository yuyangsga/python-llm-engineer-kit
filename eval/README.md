# 评测体系

评测是把 AI demo 变成工程项目的关键。本目录用于沉淀数据集模板、评测指标和 provider 对比记录。

## 目录

- [RAG 评测数据模板](rag-eval-dataset-template.csv)
- [Provider 对比模板](provider-comparison-template.csv)
- [成本记录模板](cost-tracking-template.csv)
- [评测报告模板](eval-report-template.md)
- [评分标准](scoring-rubric.md)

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

## 数据集构造建议

一份有价值的 RAG 数据集不要只包含“标准答案题”，至少覆盖以下类型：

| 类型 | 占比建议 | 目的 |
| --- | --- | --- |
| 直接事实题 | 30% | 检查基础召回和答案正确性 |
| 多段综合题 | 20% | 检查跨 chunk 上下文拼接 |
| 数字/规则题 | 15% | 检查精确引用和细节保真 |
| 同义改写题 | 15% | 检查 embedding 语义召回 |
| 无答案题 | 15% | 检查拒答能力 |
| 干扰题 | 5% | 检查是否被相似但错误的 chunk 误导 |

每条数据都要标注 `answerable`、`expected_document` 和 `expected_chunk_hint`。这样才能区分“模型答错”和“检索没命中”。

## 失败归因

评测报告里建议使用统一失败类型：

- `parse_error`：文档解析损坏、顺序错乱或表格丢失。
- `chunk_error`：chunk 粒度不合适、标题丢失或上下文断裂。
- `retrieval_miss`：正确 chunk 没进入 top_k。
- `rerank_error`：正确 chunk 被 rerank 排到后面。
- `citation_miss`：答案正确但引用缺失或引用错。
- `hallucination`：上下文不足但模型编造。
- `refusal_error`：应该回答却拒答，或应该拒答却回答。
- `provider_error`：鉴权、限流、超时、格式错误。

