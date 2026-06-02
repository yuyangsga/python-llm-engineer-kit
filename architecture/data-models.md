# 核心数据模型

这些模型是三个主项目共享的概念边界。实际编码时可以用 SQLModel、SQLAlchemy、Prisma 或其他 ORM，但字段含义尽量保持稳定。

## Workspace

用于表达用户空间或演示空间。

| 字段 | 含义 |
| --- | --- |
| `id` | workspace id |
| `name` | 空间名称 |
| `owner_id` | 所属用户 |
| `created_at` | 创建时间 |

## Provider Config

保存 provider alias 和可用模型，不保存明文 key。

| 字段 | 含义 |
| --- | --- |
| `id` | 配置 id |
| `workspace_id` | 所属 workspace |
| `provider` | `anthropic/openai/openai-compatible/ollama` |
| `model` | 模型名 |
| `base_url` | 兼容接口地址，可选 |
| `key_alias` | 密钥别名或环境变量名 |
| `enabled` | 是否启用 |

## Document

RAG 入库的文档元数据。

| 字段 | 含义 |
| --- | --- |
| `id` | document id |
| `workspace_id` | 所属 workspace |
| `title` | 文档标题 |
| `source_type` | `pdf/markdown/txt/web` |
| `source_uri` | 文件路径或 URL |
| `status` | `queued/parsing/indexing/indexed/failed` |
| `error_message` | 失败原因 |

## Chunk

可检索的最小上下文单元。

| 字段 | 含义 |
| --- | --- |
| `id` | chunk id |
| `document_id` | 所属文档 |
| `chunk_index` | 文档内顺序 |
| `title_path` | 标题层级 |
| `content` | chunk 文本 |
| `token_count` | token 数 |
| `embedding_model` | embedding 模型 |
| `embedding` | vector |

## Query Trace

记录一次 RAG 或 Chat 请求。

| 字段 | 含义 |
| --- | --- |
| `id` | trace id |
| `workspace_id` | 所属 workspace |
| `request_type` | `chat/rag/agent/eval` |
| `provider` | provider |
| `model` | 模型 |
| `input_tokens` | 输入 token |
| `output_tokens` | 输出 token |
| `latency_ms` | 总延迟 |
| `estimated_cost` | 估算成本 |
| `error_type` | 标准错误类型，可空 |

## Agent Run

Agent 任务级记录。

| 字段 | 含义 |
| --- | --- |
| `id` | run id |
| `workspace_id` | 所属 workspace |
| `goal` | 用户目标 |
| `status` | `queued/planning/running/waiting_for_approval/completed/failed` |
| `planner_provider` | 规划 provider |
| `code_provider` | 代码/工具 provider |
| `created_at` | 创建时间 |
| `updated_at` | 更新时间 |

## Agent Event

Agent 事件流和回放的基础。

| 字段 | 含义 |
| --- | --- |
| `id` | event id |
| `run_id` | 所属 run |
| `step_id` | 所属 step，可空 |
| `event_type` | `step_started/tool_call/tool_result/human_approval_required/error` |
| `payload_json` | 事件内容 |
| `created_at` | 创建时间 |

## Eval Result

评测结果用于面板展示和项目答辩。

| 字段 | 含义 |
| --- | --- |
| `id` | eval id |
| `dataset` | 数据集名称 |
| `provider` | provider |
| `model` | 模型 |
| `items` | 样本数 |
| `accuracy` | 正确率 |
| `citation_hit_rate` | 引用命中率 |
| `avg_latency_ms` | 平均延迟 |
| `estimated_cost` | 总成本 |
| `failure_summary` | 失败类型统计 |

