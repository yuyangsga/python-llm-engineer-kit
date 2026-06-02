# 失败复盘：本地 demo 检索误召回

## 背景

项目 1 的 API-only MVP 使用 deterministic demo embedding，目的是在没有真实 provider key 的情况下也能跑通入库、检索、引用、拒答和 eval。

## 现象

第一次 smoke eval 时，answerable 问题的召回不稳定；增强关键词覆盖后，无答案问题 `项目里是否说明了 Kubernetes 生产部署` 又因为“生产”这类泛词命中 RAG 文档里的“生产化”，导致系统错误回答。

## 影响

- citation hit rate 和 refusal quality 不稳定。
- 无答案拒答能力会被误召回破坏。
- 面试演示时容易暴露“看起来能回答，但其实被泛词误导”的问题。

## 排查过程

1. 先发现纯 hash embedding 对中英文混合问题召回偏弱。
2. 加入 lexical coverage 后，answerable 问题改善，但 unanswerable 问题被泛词误召回。
3. 查看失败样例，发现“项目、说明、系统、生产、部署”等词不应该作为强匹配依据。
4. 加入 query stopwords，并使用关键词覆盖为主、向量相似度为辅的组合分数。

## 根因

本地 demo embedding 不是语义模型，不能稳定区分“生产部署”和“生产化阶段”这类相似但语义不同的表达。纯关键词也会被中文常见泛词误导。

## 修复方案

- 样例文档改成中英双语，减少语言不匹配。
- 检索分数改成 lexical coverage + vector score 的组合。
- 为中文问题添加 stopwords，过滤项目、说明、系统、生产、部署等泛词。
- 保持 `RAG_RETRIEVAL_SCORE_THRESHOLD` 可配置。

## 如何验证

```bash
python -m pytest
```

Smoke eval 结果：

```text
items=30
accuracy=1.0
citation_hit_rate=1.0
refusal_quality=1.0
```

## 后续预防

- 真正接入 OpenAI-compatible embedding 后，要重新跑同一套 eval。
- 不要只看 answer correctness，要同时看 citation hit rate 和 refusal quality。
- 每次调整 chunk、embedding、threshold 或 rerank，都要保留 before/after 指标。
