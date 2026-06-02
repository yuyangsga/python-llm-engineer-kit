# Enterprise RAG System Notes

## Business Goal

The enterprise RAG system answers questions from trusted internal documents such as policies, technical manuals, product notes, and project documents. The answer must be grounded in retrieved context.

企业 RAG 系统的业务目标是基于可信内部文档回答问题，答案必须来自检索上下文。

## Document Ingestion

The MVP supports Markdown and TXT documents. Ingestion parses text, cleans it, splits it into chunks, generates embeddings, and stores document and chunk metadata.

MVP 支持 Markdown 和 TXT 文档。文档入库流程包括解析、清洗、切分、embedding 和存储。

## Chunk Strategy

Chunks should preserve title path, source document, chunk index, content, and token count. Chunk size should be large enough to keep useful context but small enough to cite precise evidence.

chunk 应该保留 title path、source document、chunk index、content 和 token count。chunk size 要平衡上下文完整性和引用精度。

## Vector Retrieval

The query is embedded and compared with chunk embeddings. The retriever returns top_k candidate chunks. The MVP uses baseline vector retrieval and a score threshold.

查询时向量检索会对问题做 embedding，与 chunk embedding 比较，并返回 top_k 候选 chunk。

## Rerank Scope

Rerank is not included in the first MVP. The API keeps a rerank=false parameter so later productionization can compare rerank before and after metrics.

MVP 不包含 rerank，只保留 rerank=false 参数，方便后续生产化阶段对比指标。

## Citations

Every key answer should include citations with document_id and chunk_id. A file name alone is not enough because users need to inspect the exact supporting chunk.

citation 的定位信息必须包含 document_id 和 chunk_id。citation 不能只返回文件名，因为用户需要检查精确支持 chunk。

## Refusal

If the system cannot find reliable context, it should refuse and say the knowledge base does not contain enough information. Refusal is required to reduce hallucination.

当系统找不到可靠上下文时应该拒答，并说明知识库资料不足。拒答的目的是减少幻觉。

## Evaluation

The RAG eval dataset should include answerable questions, unanswerable questions, paraphrased questions, multi-chunk questions, numeric or rule detail questions, and distractor questions.

RAG eval 数据集应该包含可答问题、无答案问题、改写问题、多 chunk 问题、数字或规则细节问题和干扰题。

## Metrics

Important metrics include answer correctness, citation hit rate, refusal quality, context precision, context recall, average latency, estimated cost, and provider error rate.

RAG 质量指标包括 correctness、citation hit rate、refusal quality、context precision、context recall、latency、cost 和 error rate。

## API Demo

The first version is API-only. Demonstration can use FastAPI docs, curl, or an API client. A polished Next.js frontend is deferred to the AI SaaS console project.

第一版 RAG 项目不做 Next.js 前端，API-only demo 可以用 FastAPI docs、curl 或 API client 展示。
