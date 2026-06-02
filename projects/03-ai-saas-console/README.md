# 项目 3：AI SaaS 控制台

## 项目目标

把 RAG 和 Agent 能力整合成一个 AI SaaS 控制台，展示全栈交付、权限、模型配置、成本统计、项目管理、部署和可观测性。

## 核心页面

- 登录/用户空间：基础账号和 workspace。
- 知识库管理：文档上传、入库状态、检索测试。
- Chat/RAG：多模型问答、引用展示、拒答展示。
- Agent 工作台：任务创建、事件流、人工确认、运行历史。
- Eval 面板：数据集、评测结果、失败样例。
- Provider 配置：Claude、Codex/OpenAI、OpenAI-compatible、Ollama。
- 成本与观测：token、latency、estimated cost、error rate。

## 产品目标

这个项目的重点不是再造一个复杂 SaaS，而是把前两个项目包装成“面试官 5 分钟能看懂”的产品体验：

- 第一眼能看到当前 workspace、知识库、最近 run、评测结果和成本概览。
- 用户能顺着导航完成上传文档、提问、查看引用、运行 Agent、查看 Eval 的完整链路。
- 每个 AI 输出都能追溯 provider、model、latency、token、cost 和 trace。
- 关键页面有空状态、加载状态、错误状态和演示数据。

## 用户故事

- 作为团队管理员，我希望创建 workspace 并管理知识库。
- 作为业务用户，我希望在 Chat 页面基于知识库提问，并看到引用来源。
- 作为分析用户，我希望在 Agent 工作台上传数据并查看任务进度。
- 作为工程负责人，我希望在 Eval 和 Observability 页面看到质量、延迟、成本和失败样例。
- 作为面试候选人，我希望一条演示路径能串起 RAG、Agent、评测和模型配置。

## 信息架构

```text
Dashboard
Knowledge Bases
  - Documents
  - Ingestion Status
  - Retrieval Test
RAG Chat
Agent Workspace
  - New Run
  - Run Timeline
  - Human Approval
Eval
  - Dataset
  - Results
  - Failures
Providers
  - Model Config
  - Key Alias
  - Cost Rules
Observability
  - Traces
  - Latency
  - Errors
```

## 页面验收标准

| 页面 | 必须展示 | 常见状态 |
| --- | --- | --- |
| Dashboard | 最近文档、最近问答、最近 Agent run、成本摘要 | 空数据、加载中、错误 |
| Knowledge Bases | 上传、状态、chunk 数、失败原因 | queued/indexing/indexed/failed |
| RAG Chat | 流式答案、citations、provider 切换 | 回答中、拒答、provider error |
| Agent Workspace | run timeline、tool events、approval 操作 | waiting、running、failed、completed |
| Eval | 指标表、失败样例、provider 对比 | 无数据、运行中、已完成 |
| Providers | provider/model/base_url/key alias | key missing、disabled、rate limited |
| Observability | trace_id、latency、tokens、cost、error | filter/search/export |

## 推荐前端组件

| 组件 | 作用 |
| --- | --- |
| `ProviderSelector` | 切换 provider/model，显示可用状态 |
| `CitationList` | 展示引用 chunk、分数和来源 |
| `StreamingMessage` | 处理 SSE token/event 更新 |
| `RunTimeline` | 展示 Agent step 和 tool event |
| `ApprovalPanel` | 处理人工确认和拒绝 |
| `MetricStrip` | 展示 latency/token/cost/error |
| `FailureTable` | 展示 eval 失败样例和根因 |

## 后端集成边界

- 前端不直接接触真实 API key，只使用后端的 provider alias。
- 流式输出统一走 SSE，RAG Chat 和 Agent Timeline 复用事件处理。
- 页面只展示 provider/model/latency/cost，不在前端计算真实价格逻辑。
- 失败状态必须来自后端标准错误模型，而不是前端猜测。
- 演示数据可以 seed，但要和真实接口返回结构一致。

## 推荐技术

- Frontend：Next.js App Router、TypeScript、SSE。
- Backend：FastAPI、Postgres、Redis、Celery。
- Auth：先做简单 session/JWT，后续再考虑第三方登录。
- Deploy：Docker Compose 本地一键启动，云部署作为加分项。

## 演示流程

1. 进入控制台首页。
2. 创建 workspace 和知识库。
3. 上传文档并查看入库状态。
4. 在 Chat/RAG 页面提问并查看引用。
5. 运行 Agent 任务并查看事件流。
6. 打开 Eval 面板查看质量指标。
7. 打开 Provider 面板查看模型配置和成本统计。

## 里程碑

| 阶段 | 目标 | 完成证据 |
| --- | --- | --- |
| M1 | 控制台骨架 | 左侧导航、workspace、dashboard |
| M2 | 知识库页面 | 上传文档、状态列表、检索测试 |
| M3 | RAG Chat | 流式答案和 citations |
| M4 | Agent 工作台 | run timeline 和人工确认 |
| M5 | Eval 面板 | 指标表和失败样例 |
| M6 | Provider/Cost | provider 配置、latency、token、cost 展示 |
| M7 | 演示路径 | 一份 demo script 能走完整链路 |

## 常见失败案例

- 页面像普通管理后台，但没有突出 RAG/Agent/Eval 的 AI 工程亮点。
- 只有成功态，没有空状态、加载态和错误态，演示时容易断。
- 前端自己拼 provider 逻辑，导致和后端 adapter 不一致。
- 成本统计只写静态数字，没有 trace 或请求级数据来源。
- Agent 事件流和 Chat 流式输出各写一套，维护成本高。
- Provider 配置页面暴露真实 key，需要改成 key alias 或 masked display。

## 面试亮点

- 如何把 AI demo 做成可维护产品。
- 前后端如何处理流式输出。
- 如何做用户空间和权限边界。
- 如何展示成本、延迟和失败率。
- 如何设计面向求职的作品集演示路径。

