# Demo Script 模板

## 演示目标

这次 demo 要证明什么？

## 准备

- 环境：
- 账号/数据：
- 需要提前启动的服务：
- 需要提前清理或 seed 的数据：
- 可能受外部 API 影响的步骤：

## 演示步骤

1. 
2. 
3. 
4. 
5. 

## 必须展示的指标

- latency：
- token：
- estimated cost：
- error rate：
- eval result：

## 讲解词

- 开场 30 秒：这个项目解决什么问题？
- 核心流程 1 分钟：用户操作如何触发后端 pipeline？
- 工程亮点 1 分钟：哪里体现 provider adapter、评测、观测或安全边界？
- 结尾 30 秒：当前限制和下一步优化。

## 风险点

| 风险 | 现象 | 现场处理 |
| --- | --- | --- |
| API key 不可用 | provider error | 切换 mock/demo provider |
| 文档入库失败 | status failed | 使用已入库演示文档 |
| 流式输出中断 | SSE 断开 | 展示 trace 和非流式结果 |
| Eval 运行太慢 | 面板无结果 | 展示最近一次报告 |

## 兜底方案

- 如果 API 不可用：
- 如果本地服务不可用：
- 如果前端出错：

