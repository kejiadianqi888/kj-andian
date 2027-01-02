# 岸电拓展文章流水线（10000 篇）

本目录下的生成器用于批量扩充 andian.kjpwr.com 的技术文章。

## 组成

- `keywords_expand.csv`：10000 条拓展关键词（seq 17335–27334），由 `scripts/expand_keywords.py` 以容量/电压/频率/船型/场景/地域/痛点/文档/市场等轴组合生成，内置工程合理性过滤与既有词库去重。
- `expand_topics.py`：10 个新主题（改造、高压、移动式、计量监控、认证、出口、400Hz 中频、内河亸船、招标、备件）× 3 段位 × 3 变体。
- `expand_dims.py`：12 个参数维度段（电压/容量/船型/场景/防腐/电缆/保护/电网/接口/人员/工期/造价），每维度 4 变体。
- `expand_common.py`：4 节通用段落 × 2 段位 × 4 变体，加核对清单与问答答案池。

## 构建流程

`scripts/bulk_expand.py` 读取 `keywords_expand.csv`，复用 `scripts/bulk_publish.py` 的词性解析、标题与 FAQ 常量，按维度抽段生成正文（中文 ≥1500 字），输出 `data/bulk2/news_bulk2_01..10.json`（每片 1000 篇，冪等：每次重建前清空）。`scripts/build.py` 的 `news_data()` 会同时读取 `data/bulk/` 与 `data/bulk2/`。

生成器使用固定基准日期与序号推导，同输入下输出稳定，可重复构建；CI 在 `build.yml` 的 build 与 deploy 两个 job 中均先跑一次生成，保证产物与本地一致。
