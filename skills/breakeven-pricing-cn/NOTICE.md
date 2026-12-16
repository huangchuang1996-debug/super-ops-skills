# NOTICE — breakeven-pricing-cn

- 来源：`g305595965/cn-ecommerce-ops`，MIT 实读（Copyright (c) 2026 g305595965），仅取其中定价测算切片：scripts/pricing.py + scripts/platform_fees.py（已审：Python 3 标准库 only，无联网、无读凭证、无写文件、无第三方依赖；内置自检 8/8 通过）；同仓其余 6 件工具（ad_calc/diagnose/product_score/compliance/title_gen/inventory）与 live.py 实时数据桥接未随装（分属投流/数据/电商线，live.py 为拉取实时数据面）。
- 窄增量：库内首个退货感知保本定价计算器——100 单基准法，退货率/损坏率/退货运费/去程运费包材不可回收、推广费按含退款成交额计、达人佣金按有效成交额计，反解保本售价与保本 ROI；已装 ecom-price 只做无退货的 margin/ROAS/ bundle 算术，contribution-margin 只做 CM1–CM3 分层，本件补退货漏损口径。
- 费率纪律：platform_fees.py 内嵌的平台佣金/支付费率（淘宝/天猫/京东/拼多多/抖音/快手/小红书/微信小店/Temu）与 BENCHMARK 转化/退款区间均为作者参考值，脚本自身亦注明“以平台后台最新计费规则为准”；一律不作现行费率、不作五店参数，计算前必须用商家后台最新费率与自家真实成本/退货率覆盖（--commission/--payment-fee/--return-rate 等参数可覆盖全部默认值）；BENCHMARK 区间本件计算不用、不得引用。
- 输入纪律：成本/售价/退货率/运费/推广占比/达人佣金全部只用用户提供的真实数，缺失写未知、不编造；输出的保本售价只是测算参考，真实改价须批准。
- 使用：`python3 scripts/pricing.py --cost 30 --price 99 --platform douyin --return-rate 25 --ad-ratio 15`；`--self-test` 跑内置自检；`--list-platforms` 列参考费率表；`--json` 输出 JSON。
- 无 API、无账号、无付费；不运行 live.py，不拉取任何实时数据。
