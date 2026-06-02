# 第 2 月：RAG v1

## 目标

完成企业知识库 RAG 系统的第一版，重点打通文档入库、向量检索、答案生成和引用来源。

## 学习重点

- 文档解析：PDF、Markdown、TXT、网页。
- chunk 策略：按标题、段落、token 长度和 overlap 切分。
- embedding 与向量检索：Postgres/pgvector、top_k、metadata filter。
- RAG 答案生成：Claude/Codex/OpenAI 生成答案并附引用。

## 每周任务

- Week 1：设计文档模型、chunk 模型、metadata。
- Week 2：实现上传、解析、切分、embedding、入库。
- Week 3：实现 query pipeline 和引用来源。
- Week 4：补 30 条问答集、基础评测和演示文档。

## 本月产物包

- document/chunk/embedding 数据模型。
- 至少两种文档格式的解析和 chunk。
- `POST /documents`、`GET /documents/{id}/status`、`POST /query`。
- 一份 30 条起步 RAG 评测集。
- RAG answer prompt 的第一个可用版本。
- 一次演示：能回答文档内问题，也能拒答文档外问题。

## 容易踩坑

- 只看生成答案，不检查 top_k 是否命中正确 chunk。
- chunk 丢失标题和来源，导致引用不可解释。
- 用太少问题判断效果，无法发现系统性失败。
- 无答案问题没有进入评测集，demo 时容易幻觉。
- 只返回文件名，不返回具体 chunk，引用不够可信。

## 验收标准

- `POST /documents` 能上传文档并异步入库。
- `GET /documents/{id}/status` 能查看处理状态。
- `POST /query` 能返回答案和 citations。
- 检索不到可靠上下文时能拒答。

