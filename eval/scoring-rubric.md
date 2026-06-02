# 评分标准

这个评分标准用于人工评测或 LLM judge。早期不必追求复杂自动化，先保证每个分数有一致含义。

## RAG 单题评分

| 指标 | 0 分 | 1 分 | 2 分 |
| --- | --- | --- | --- |
| correctness | 答案错误或答非所问 | 部分正确但缺关键条件 | 答案完整正确 |
| faithfulness | 包含上下文外编造 | 大体忠实但有轻微扩展 | 完全基于上下文 |
| citation_quality | 无引用或引用错误 | 引用相关但不够精确 | 引用命中正确 chunk |
| refusal_quality | 应拒不拒或应答不答 | 拒答理由模糊 | 正确拒答并说明缺什么 |

## 通过标准

面向作品集演示，建议先达到：

- answerable 问题 correctness 平均分 >= 1.6。
- citation_quality 平均分 >= 1.5。
- unanswerable 问题 refusal_quality 平均分 >= 1.6。
- 关键失败样例都有 failure_type 和 root cause。

这些阈值不是行业标准，而是用于约束自己的项目不要停在主观感觉。

## Provider 对比

比较 provider 时不要只看答案质量，也要记录：

- 首 token 延迟。
- 总延迟。
- input/output tokens。
- estimated cost。
- JSON/structured output 稳定性。
- tool call 稳定性。
- 中文问题表现。
- 长上下文表现。

## 失败样例记录模板

```text
id:
question:
expected_answer:
actual_answer:
expected_chunk:
retrieved_chunks:
failure_type:
root_cause:
fix_action:
verified_by:
```

一个好的失败样例应该能指导下一步优化，而不是只写“模型答错了”。

