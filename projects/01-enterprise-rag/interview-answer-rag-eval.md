# 面试回答：如何评估 RAG 效果？

## 1 分钟回答

我会把 RAG 评估拆成三层：检索质量、答案质量和引用质量。检索看正确 chunk 是否进入 top_k，答案看是否正确且忠于上下文，引用看 citation 是否命中正确 document 和 chunk。同时必须加入无答案问题，验证系统会不会在资料不足时编造。

在项目 1 里，我准备了 30 条起步评测集，覆盖可答题、无答案题、改写题、多 chunk 题和干扰题。输出指标包括 answer correctness、citation hit rate、refusal quality、latency 和 estimated cost。

## 3 分钟回答

RAG 的问题不只是“模型答得像不像”，而是答案是否来自可信上下文。所以我会先检查 retrieval：用户问题 embedding 后，top_k 里有没有 expected document 或 expected chunk。如果检索没命中，后面的生成再强也救不回来。

第二层是 answer correctness 和 faithfulness：答案是否回答了问题，是否引入了上下文之外的内容。第三层是 citation quality：每个关键结论是否能落到 `document_id:chunk_id`，而不是只返回一个文件名。

我还会单独测无答案问题。比如问“项目里是否说明了支付系统实现”，知识库没有相关内容，系统应该拒答。如果它给出看似合理的答案，就是 hallucination 或 refusal_error。

## 结合项目怎么讲

项目 1 的 API-only MVP 里，`POST /eval/rag` 会读取 30 条 CSV 数据集，自动调用 `/query`，然后输出：

- accuracy
- citation hit rate
- refusal quality
- avg latency
- estimated cost
- failures

本地 demo 初期遇到过一个真实问题：中英文混合问题和泛词会导致误召回。后来我加入中英双语样例、关键词覆盖分数和 stopwords，再用 eval 证明 refusal quality 恢复到 1.0。

## 常见追问

- 如果 answer correctness 高但 citation hit rate 低，说明模型可能答对了但引用不可信，需要收紧 prompt 或引用选择。
- 如果 citation hit rate 高但 answer correctness 低，说明检索命中了，但上下文组织或生成 prompt 有问题。
- 如果无答案问题经常被回答，需要提高阈值、增加拒答 prompt，或分析是否有干扰 chunk。
