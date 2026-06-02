# 第 5 月：AI SaaS 包装

## 目标

把 RAG 和 Agent 能力整合成一个可展示的 AI SaaS 控制台，强化全栈交付能力。

## 学习重点

- Next.js 控制台：知识库管理、聊天页、Agent 工作台、评测面板。
- 用户空间：基础账号、workspace、权限边界。
- 模型配置：provider、model、key alias、成本统计。
- 产品化：空状态、加载状态、错误提示、演示数据。

## 每周任务

- Week 1：设计控制台信息架构和核心页面。
- Week 2：整合知识库管理和 RAG 查询。
- Week 3：整合 Agent 工作台和运行轨迹。
- Week 4：补模型配置、评测面板、演示数据和部署文档。

## 本月产物包

- Next.js 控制台信息架构和页面骨架。
- 知识库管理、RAG Chat、Agent 工作台、Eval、Provider 配置页面。
- 演示数据 seed 或稳定 demo dataset。
- 空状态、加载状态、错误状态。
- 成本和延迟展示组件。
- 一份完整 demo script，能 5-8 分钟走完主链路。

## 容易踩坑

- 做成营销首页，而不是可操作控制台。
- 页面很多，但没有一条完整演示路径。
- 流式输出和 Agent events 各写各的，交互不一致。
- Provider 配置暴露真实 key，没有 key alias 或脱敏展示。
- Eval 面板只有静态图，没有失败样例和指标来源。

## 验收标准

- 一个控制台能展示 RAG、Agent、Eval、Provider 配置。
- 前后端接口清晰，有基础权限边界。
- 有可运行 demo 或完整截图。
- 能用作品集方式讲清业务价值和工程亮点。

