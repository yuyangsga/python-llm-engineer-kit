# 回答样例起步库

这里不是标准答案，而是帮助你把项目经历讲得更具体。后续每做完一个模块，都应该用自己的真实数据替换示例。

## 为什么需要 Provider Adapter？

**1 分钟版本**

Provider adapter 的核心价值是让业务层不直接依赖某个厂商 SDK。Claude、OpenAI、OpenAI-compatible provider 在 messages、streaming、tool call、usage 和错误格式上都有差异。如果业务代码直接解析这些差异，后面切模型、做 fallback、统计成本都会很乱。所以我会把请求、响应、流式事件、错误类型和 usage 统一成内部模型，业务层只处理 `LLMRequest`、`LLMResponse` 和标准错误。

**结合项目**

在 RAG 项目里，答案生成可以默认用 Claude；代码类 Agent 任务可以走 OpenAI/Codex；国内生态演示可以接 Qwen 或 DeepSeek；本地实验可以接 Ollama/vLLM。业务层不需要改 query pipeline，只改 provider 配置。

**追问准备**

- streaming 怎么统一？
- tool call 怎么统一？
- usage 缺失怎么办？
- provider 限流怎么 fallback？

## RAG 为什么必须带引用？

**1 分钟版本**

RAG 的目标不是让回答看起来更像答案，而是让回答可验证。引用能把模型结论绑定到具体文档和 chunk，用户可以判断答案是否来自可信来源。没有引用时，即使答案正确，也很难区分是基于知识库回答还是模型凭常识猜的。

**结合项目**

我的 RAG 项目会要求每个关键结论带 `[document_id:chunk_id]`。评测时不仅看 answer correctness，还看 citation hit rate 和 faithfulness。如果没有可靠上下文，系统应该拒答并说明缺少什么信息。

**追问准备**

- 引用命中但答案错怎么办？
- 答案正确但引用错怎么办？
- chunk 太大或太小时引用有什么问题？

## Agent 和 Workflow 的区别是什么？

**1 分钟版本**

Workflow 是预先定义好的固定流程，适合规则明确、路径稳定的任务。Agent 更适合目标明确但步骤不完全固定的任务，它需要根据状态选择工具、处理失败、必要时请求人工确认。生产里我不会让 Agent 完全自由行动，而是用 LangGraph 这类状态机把可变部分限制在可观测、可回放、可中断的边界内。

**结合项目**

文档/数据处理 Agent 中，读取 CSV、分析字段、生成报告这些工具是确定的，但具体步骤由 planner 根据用户 goal 生成。写文件或外部请求属于高风险动作，必须进入 `waiting_for_approval` 状态。

**追问准备**

- 如何限制工具权限？
- 工具失败怎么重试？
- 为什么不用纯 prompt？
- 状态机怎么持久化？

## 如何评估 RAG 效果？

**1 分钟版本**

我会把评估拆成检索质量、答案质量和引用质量。检索看正确 chunk 是否进入 top_k，答案看 correctness 和 faithfulness，引用看 citation hit rate。还要加入无答案问题，检查系统是否会拒答。最后结合 latency、token 和 estimated cost 做 provider 对比。

**结合项目**

项目里会构造 30-50 条问答集，标注 expected document、expected chunk hint 和 answerable。失败样例会归因到 parse_error、chunk_error、retrieval_miss、rerank_error、citation_miss、hallucination 或 refusal_error。

**追问准备**

- 评测集怎么构造？
- LLM judge 是否可靠？
- context precision/recall 怎么解释？
- 指标变好但用户体验没变好怎么办？

