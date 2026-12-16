---
name: landed-cost-pricing
description: Cross-border landed cost and pricing calculator for US Amazon/TikTok: factory price in RMB to landed cost, referral/FBA/ads/returns to net profit, break-even price, target price and MOQ cash lock-up. Single-SKU calc and multi-SKU matrix from CSV. Pure local stdlib Python, offline.
---

# Landed Cost Pricing — 跨境到岸成本与定价测算

只做一件事：把一个 SKU 从出厂价算到能赚钱的售价。输入全部由用户提供，不登录平台、不读后台、不调 API。

## 什么时候用

- 跨境选品：算到岸成本、净利、盈亏价、目标价、MOQ 占款
- 美站（Amazon US / TikTok US）定价：当前价能不能赚钱、降到多少会亏
- 多 SKU 比价：用 matrix 一次算一表，按目标净利判达标/低于目标/亏损

## 用法

脚本在 `Agents/02_Cost_Pricing_Agent/scripts/landed_cost.py`，依赖同目录的 `us_fees.json`（平台佣金与 FBA 档位）、`hts_tariff.json`（HTS 关税）、根目录 `shared/` 与 `config/category_map.json`。全部纯 Python 标准库，离线运行。

```bash
# 单 SKU：出厂价 38 元、汇率 0.14、头程单件 1.60 美元、HTS 8509.40、620 克、售价 29.99 美元
python Agents/02_Cost_Pricing_Agent/scripts/landed_cost.py calc \
  --factory-rmb 38 --fx 0.14 --freight-per-unit 1.60 --hts 8509.40 \
  --category-key small_appliances --weight-g 620 --price 29.99 \
  --ship-date 2026-10-30 --ads-pct 10 --returns-pct 3 --target-margin 25 --moq 500 --json

# 多 SKU 矩阵（CSV，格式见 examples/sample-skus.csv）
python Agents/02_Cost_Pricing_Agent/scripts/landed_cost.py matrix --file skus.csv --fx 0.14 --json

# 速查：平台佣金分段 / 2026 FBA 档位
python Agents/02_Cost_Pricing_Agent/scripts/landed_cost.py --list-platforms
python Agents/02_Cost_Pricing_Agent/scripts/landed_cost.py --list-fba-tiers
```

## 必填与默认值

- `calc` 必填：`--factory-rmb`、`--fx`、`--freight-per-unit`、`--price`；关税 `--duty-pct` 与 `--hts` 至少一个；FBA 费 `--fba-fee` 与重量 `--weight-g`/`--weight-oz` 至少一个；类目在无 `--referral`、无 `--assume-default-referral` 时必填（推荐 `--category-key`，见 `config/category_map.json`）。
- 默认值：平台 `amazon_us`；广告占售价 10%；退货占售价 3%；目标净利率 25%；MOQ 500 件；报关杂费 0.18 美元/件；体积重除数 139 in³/lb。
- `--duty-pct` 显式给时覆盖 `--hts`；`--referral` 显式给时覆盖平台/类目佣金；`--fba-fee` 显式给时跳过重量选档；`--tier` 显式给时忽略尺寸判档。

## 输出怎么读

- 到岸成本 = FOB + 头程 + 关税 + 报关杂费
- 净利/件 = 售价 − 到岸成本 − FBA − 佣金 − 广告 − 退货；净利率 = 净利 ÷ 售价
- 盈亏价 P₀ = (到岸成本 + FBA) ÷ (1 − referral − 广告 − 退货)：低于此价每单亏钱
- 目标价：同一公式分母再减目标净利率
- MOQ 占款 = MOQ 件数 × 到岸成本（不含广告/运营现金）
- 判断：售价 ≥ 目标价 = 达标；≥ 盈亏价但 < 目标价 = 低于目标净利；< 盈亏价 = 亏损

## 边界

- 费率与关税数据为 2026 年时点口径：旺季窗口 2026-10-15 至 2027-01-14，燃油附加费 3.5%（2026-04-17 起）。上架/调价前须以亚马逊/TikTok 后台与官方最新公告复核费率、HTS 税率与 FBA 档位；脚本算的是测算值，不是后台审核结果。
- 类目无法识别时不做模糊猜测，会直接报错退出。
- 详细参数表与判定规则见 `docs/spec/02_cost_pricing.md`（上游规格冻结文档，随装）。
