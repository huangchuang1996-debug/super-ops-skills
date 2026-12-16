---
name: product-bundles-kits
description: Sell grouped products as bundles or kits — fixed set, mix-and-match, or build-a-box — with per-component inventory deduction and bundle pricing that is recalculated at checkout. Use when average order value needs lifting, when gift sets or combo packs are the product, or when Douyin Shop / Taobao / Pinduoduo / JD / Xiaohongshu / WeChat Shop need a bundle that does not oversell a missing component.
license: MIT
metadata:
  author: awesome-ecommerce-skills contributors (https://github.com/finsilabs/awesome-ecommerce-skills)
---

# 商品组合装/套装

组合装是最直接的客单价工具：把两三件相关的货绑成一套卖，比单件好卖，也比硬推单品体面。但组合装最容易翻车的地方不在定价，在库存——套装里一件缺货，整套就不能卖；卖了才发现缺货，就是客诉和退款。

本件只出组合形态、定价法与库存联动规则，不写代码、不接系统、不改任何商品与价格。真实上架套装、改价、改库存须批准。

## 1. 三种组合形态

- 固定套装：写死的一套（例：礼盒 = 主品 + 配件 + 包装），顾客不能换件。
- 任选组合：顾客从指定范围里任选 X 件成套（例：任选 3 件）。
- 自组盒：顾客自由装盒，按盒计价（例：自选礼盒装）。

选型先看货：组件之间须是“一起买才合理”的关系（互补、成套、送礼），硬凑的组合只会拉低转化。

## 2. 三种定价法

- 百分比折扣：组件合计价打折（例：合计价 9 折）。
- 一口价：套装固定价，不随组件价浮动。
- 原价合计：不打折，只图方便成套——折扣为零也要写明，别让顾客误以为便宜了。

展示时三数同屏：原价合计 / 套装价 / 省多少。省多少看不见，组合就没有意义。

## 3. 库存联动（本件的硬核）

- 套装只有在全部组件都有货时才可售：下单前原子核查全组件库存，缺一件整套下架，并明示缺哪件、给替代件。
- 购物车内成组展示：套装的各行归在一组名下，别散成毫不相干的几行。
- 结算时按当前组件价重算套装价：不信任加购时的价格，组件改价了套装价跟着变。
- 折扣按组件占比分摊：退款、退货、部分退时，每件按分摊后的价算，别整套按原价退。
- 组合上限 2–5 件：超过 5 件顾客算不过来，转化反而掉；组件越多，缺货概率越高。

## 4. 常见翻车

| 翻车 | 对法 |
|---|---|
| 套装折扣与优惠券叠加后价格算错 | 不叠加；非要叠加先下一单实测再上 |
| 组件中途缺货，顾客加购后结算失败 | 结算时重核全组件库存，缺货明示缺哪件 |
| 组件改价，套装价还是旧价 | 每次加购刷新、结算重算，不缓存套装价 |
| 履约方看不懂套装行 | 每行保留标准商品编号与数量，套装只作展示分组，不改行结构 |
| 套装卖出后组件库存只扣了部分 | 上线前下一单实测，逐个组件核对扣减数 |

## 5. 与库内件分工

- `douyin-groupbuy-package` 管到店核销团单套餐；本件管电商实物商品组合装，核销与发货是两回事，不混用。
- `pricing-packaging-planner` 管发布定价梯度与档位命名；本件管商品组合本身，不抢定价档位的活。
- `free-shipping-threshold` 的凑单品可从本件的组合里出；`inventory-manager` 的补货点按组件分别算，套装不单独设库存。
- 组合价、折扣、面额以本店毛利与成本重算；外部数字禁用；门店数据只作参考。
