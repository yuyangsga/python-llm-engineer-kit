# RAG 数据流

```mermaid
flowchart TD
    A["Upload Document"] --> B["Parse"]
    B --> C["Clean"]
    C --> D["Chunk"]
    D --> E["Embedding"]
    E --> F["Postgres + pgvector"]

    Q["User Question"] --> G["Query Rewrite optional"]
    G --> H["Vector Search"]
    H --> I["Metadata Filter"]
    I --> J["Rerank"]
    J --> K["Build Context"]
    K --> L["Claude / Codex/OpenAI Answer"]
    L --> M["Answer + Citations"]
    M --> N["Eval and Logs"]
```

## 关键检查点

- 文档是否解析成功。
- chunk 是否保留标题和来源。
- embedding 模型是否稳定。
- 检索结果是否命中正确 chunk。
- rerank 是否提升相关性。
- prompt 是否要求引用来源。
- 无答案问题是否拒答。
- eval 是否记录失败类型。

