# NOTICE — eeat-signal-evaluator

- 来源：`seoskills-sh/catalog` 的 eeat-signal-evaluator，MIT 实读（Copyright (c) 2026 Synup），LICENSE 已随装。本件为自写中文无 API 蒸馏版：只取其方法——E-E-A-T 四项信号逐项打分、默认权重各 25%、YMYL 权重（经验 15%/专业度 35%/权威性 25%/可信度 25%）、只按页面实际证据打分、列缺失证据清单；上游的爬取/NLP/知识图谱核查面与 `references/eeat_rubric.json` 的脚本化检测一律未随装，不逐字复制上游 SKILL.md 文案。
- 窄增量：库内首个 E-E-A-T 逐项打分件。已装 `seo-audit` 的 E-E-A-T 只有一节核查清单（无评分、无 YMYL 权重、无缺失清单），`seo-content-audit` 是内容库删改决策；本件补“逐项打分+缺失证据清单”这一片。
- 输入纪律：只按用户给到的页面内容与作者事实打分；没看到的证据不算分、不编造作者资历与引用；不爬取、不调知识图谱、不接 API、不读凭证。
- 口径纪律：只有健康、医疗、金融、法律、安全类话题用 YMYL 权重；餐饮探店类用默认权重。分数是方法打分，不是 Google 内部评分，不得写成“Google 会给多少分”；外部数字禁用，不作五店参数。
