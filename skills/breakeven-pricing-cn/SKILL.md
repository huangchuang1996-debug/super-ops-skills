---
name: breakeven-pricing-cn
description: "算一单到底赚不赚钱：100 单基准法，把退货率、损坏率、退货运费、平台佣金、支付费、推广费、达人佣金全算进去，反解保本售价与保本 ROI。覆盖淘宝/天猫/京东/拼多多/抖音/快手/小红书/微信小店/Temu费率参考。使用时用户必须提供真实成本、售价、退货率等数字，费率以平台后台最新公示为准。Use when the user asks '这个价保本吗'、'退货这么高还赚不赚钱'、'保本售价是多少'、'保本 ROI 要做到多少'，或要按国内平台费率测算电商定价利润。"
---

# Breakeven Pricing CN — 退货感知保本定价测算

算一单到底赚不赚钱。粗算“售价 − 成本 = 利润”会漏掉退货漏损：退货单不产生收入，但去程运费、包材已经花掉，退货运费还要再付，推广费也不退。本件用 **100 单基准法** 模拟发出 100 单、其中一部分退货，分别核算收入侧与成本侧，再折回单均利润，并反解保本售价与保本 ROI。

## 什么时候用

- 问“这个价保本吗”“退货这么高还赚不赚钱”
- 要保本售价、保本 ROI
- 按国内平台（淘宝/天猫/京东/拼多多/抖音/快手/小红书/微信小店/Temu）费率测算电商定价利润
- 达人带货、分销佣金、推广费占比拉高之后还要不要做

## 什么时候不用

- 不含退货的简单 margin/ROAS 算术 → `ecom-price`
- 按 SKU/订单分层看贡献利润（CM1–CM3）→ `contribution-margin`
- 菜品盘成本、目标毛利反推菜价 → `menu-cost-engineer`
- 定价策略、档位、心理定价 → `pricing` / `pricing-strategy` / `dynamic-pricing-ecommerce`

## 用法

脚本在 `scripts/pricing.py`（Python 3 标准库 only，无联网、无写文件），费率表在 `scripts/platform_fees.py`。

```bash
python3 scripts/pricing.py --cost 30 --price 99 --platform douyin --return-rate 25 --ad-ratio 15
python3 scripts/pricing.py --cost 30 --price 99 --platform tmall --json
python3 scripts/pricing.py --self-test        # 内置自检，8 个用例
python3 scripts/pricing.py --list-platforms   # 列出平台费率参考表
```

关键参数（全部只用用户提供的真实数，缺失写未知、不编造）：

| 参数 | 含义 |
|---|---|
| `--cost` | 单件商品成本（含税进货价），必填 |
| `--price` | 对客售价（实付价，扣掉优惠后），必填 |
| `--platform` | 平台代号：taobao/tmall/jd/pdd/douyin/kuaishou/xiaohongshu/wxstore/temu；不填则用 `--commission`/`--payment-fee` 手填 |
| `--commission` / `--payment-fee` | 佣金率%/支付费率%，覆盖平台默认 |
| `--shipping` / `--return-shipping` | 单件快递成本 / 退货回程运费（默认同快递费） |
| `--packaging` | 包材成本 |
| `--return-rate` / `--damage-rate` | 退货率% / 退回件不可二次销售比例% |
| `--ad-ratio` | 推广费占成交额%（按含退款的成交额计，广告花费不因退货返还） |
| `--daren-ratio` | 达人/分销佣金率%（按有效成交额计） |
| `--other` | 其他单均成本（客服/仓储分摊） |

## 退货口径（本件的核心）

- 退货订单不产生销售收入，平台佣金随之退回
- 去程运费、包材不可回收（已发出）
- 退货运费按 `--return-shipping` 计（商家承担部分）
- 退回商品中损坏部分按 `--damage-rate` 计入商品成本
- 推广费按含退款的成交额计；达人佣金按有效成交额计

## 输出

单均净利、净利率、毛利率、保本售价（低于此价必亏）、保本 ROI（投产比低于此值即亏损）、成本结构（占销售额比重）、批次汇总（100 单基准）。

## 硬规则

- 平台费率表是作者参考值，平台政策会调整：计算前必须以商家后台最新费率公示为准，`--commission` 等参数可覆盖全部默认值；费率表里的数字不作现行费率、不作五店参数。
- `platform_fees.py` 里的 BENCHMARK 转化/退款区间本件计算不用，不得引用。
- 成本、售价、退货率、运费、推广占比、达人佣金全部只用用户真实数；没有的写未知。
- 输出的保本售价只是测算参考，真实改价须批准。
- 不运行同仓的 `live.py`，不拉取任何实时数据。

## 来源

方法与脚本来自 `g305595965/cn-ecommerce-ops`（MIT），仅取其中定价测算切片；同仓其余工具与实时数据桥接未随装。详见 NOTICE.md。
