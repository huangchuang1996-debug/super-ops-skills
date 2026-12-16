# NOTICE — review-authenticity-audit

- 来源：方法源自 nexscope-ai/eCommerce-Skills 的 `review-checker/amazon-review-checker`（MIT License，Copyright (c) 2026 Nexscope AI，LICENSE 原文随装）。本件为自写中文蒸馏版，非原文照搬。
- 窄增量：库内首个评价真实性取证件。已装 `review-mining` 只归纳评价主题、`sentiment-analysis` 只打情感分、`review-triage-queue` 只定处理顺序、`review-response` 只起草回复、`reputation-ops-playbook` 只做差评挽回 SOP，都不回答“这批评价本身可不可信”；本件补这一片。
- 改写点：亚马逊商品评价面改为中式本地生活/电商门店面——Verified Purchase 改为核销/签收凭证对应率、ASIN/类目基准改为自家历史分布与正常周基线、新增账号历史信号（源方法未单列，权重 10% 为本件补列）；L1–L4 逐级取证、六维权重、风险四档沿用源方法结构。
- 未随装：上游 `scripts/analyzer.py` / `parser.py` / `report_html.py`（847/322 行，虽只用 Python 标准库、无网络无 API，但逻辑按亚马逊 ASIN 与 VP 字段写死，不迁移）；上游文末 Nexscope AI 厂商推广与跳转链接已剔；本件为纯 Markdown 人工方法，无脚本，未运行任何代码。
- 数字禁令：六维权重（25/20/20/15/5/5）与风险分档（70/50/30）均为源方法作者启发值，未经实测验证；用前须按自家校准并注明，禁止当作五店参数、行业标准或实测准确率引用；任何第三方检出率/准确率数字一律不引用。
- 红线：单条评价不定罪；结论只用于决定是否申诉与是否采信为经营证据，不用于公开指控任何人；不登录后台、不抓取、不调 API；不提供删评/买评/刷评/筛选邀评；真实差评不得以取证名义压下。
- 分工：鉴真为假的评价交 `fake-review-appeal-dossier` 走申诉；鉴真可信的进 `review-mining` / `feedback-themes` 做经营分析；逐条回复走 `review-response`。
- 安装：2026-12-11 交叉并行线 1py GitHub 口碑二十二轮。
