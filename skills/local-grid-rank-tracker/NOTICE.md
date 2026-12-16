# NOTICE — local-grid-rank-tracker

- 来源：`seoskills-sh/catalog` 的 local-grid-rank-tracker，MIT 实读（Copyright (c) 2026 Synup），LICENSE 已随装。本件为自写中文无 API 蒸馏版：只取其方法——N×N 网格（默认 7×7、点间距 1.5 公里）、经纬度步进换算（纬度÷111、经度÷(111×cos 纬度)）、逐点本地包排名矩阵、平均网格排名、进前三占比、可见度随距离衰减；上游的 `scripts/grid_rank.py` 与 SerpApi（`SERP_API_KEY`）取数面一律未随装，不逐字复制上游 SKILL.md 文案。
- 窄增量：库内首个本地网格排名件。已装 `rank-tracker` 是单点排名追踪、`restaurant-local-seo` 是本地整体审计、`local-citation-nap-audit` 是 NAP 与引用核查，都不做“服务区内逐点覆盖热力图”；本件补这一片，对五店这类到店生意直接相关。
- 输入纪律：排名只用用户逐点查到的结果或导出的网格数据；查不到记“未上榜”，没查成记“未查”，两者分开，绝不编造排名；一次一词一网格，换词、换中心点、换时间重测，旧结果不平移。
- 使用纪律：不接 SERP API，不读凭证，不联网取数；9×9 以上网格先提醒逐点查询工作量；外部数字禁用，不作五店参数。
