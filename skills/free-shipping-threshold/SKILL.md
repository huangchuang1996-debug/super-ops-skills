---
name: free-shipping-threshold
description: Set a free-shipping threshold above average order value and show a live progress bar that nudges shoppers to add one more item. Use when average order value needs lifting, when a flat free-shipping promise is eating margin, or when Douyin Shop / Taobao / Pinduoduo / JD / Xiaohongshu / WeChat Shop need a threshold plus add-on guidance without a shipping app.
license: MIT
metadata:
  author: awesome-ecommerce-skills contributors (https://github.com/finsilabs/awesome-ecommerce-skills)
---

# 满额包邮门槛与凑单引导

包邮是最能拉客单价的杠杆，也是最容易亏的杠杆：门槛定低了，运费吃掉毛利；定高了，没人够得着。关键不是“免邮”四个字，是门槛定在哪、差多少时怎么推一把、以及免邮的口径在结算时别出岔子。

本件只出门槛定法与展示规则，不写代码、不接系统、不改任何运费规则。真实改门槛、改运费、改包邮范围须批准。

## 1. 门槛定在哪

- 先看两个数：当前客单价、单均运费成本。门槛须高于客单价、但让常客踮脚够得着。
- 经济性核查（必做）：凑单带来的增量毛利，须覆盖新增的包邮成本；算不过来就别上，先调门槛或先缩包邮范围。
- 原文“高于客单价 20–30%”是作者经验，不是规范；须以本店客单价分布与运费实测重定，外部数字禁用。
- 门槛不是一成不变：客单价分布变了、运费变了、品类结构变了，都要重算；换门槛只改一处，留对照测。

## 2. 分群与分区：不是所有人都一个门槛

- 会员/高价值客可设更低门槛；新客用标准门槛。
- 偏远地区默认不包邮，或单独设高门槛——偏远运费可能超过整单毛利，上线第一天就要分区。
- 券后小计口径先写死：用券把小计拉到门槛以下，免邮还算不算？写进规则再上架，别等客诉再定。

## 3. 进度条三态文案

进度条放在购物车页和迷你购物车两处，实时更新；只写具体金额，不写百分比。

- 未达门槛：“再加 **X 元**免邮！”——X 是具体金额，不是“再逛逛”。
- 临界（差一小件的钱）：推凑单品——“补这件就免邮”，只推热销小件，别推滞销品。
- 已达门槛：“已解锁免邮！”——确认感要给足，绿色对勾类明确信号，别让顾客到结算时还怀疑。

## 4. 常见翻车与对版

| 翻车 | 对法 |
|---|---|
| 进度条显示免邮，结算仍收运费 | 展示口径与结算口径须同一份规则（同一个小计口径、同样的适用范围）；先对版再上架 |
| 用券后小计跌破门槛，免邮还在 | 规则写明按券后小计还是券前小计，二选一，全渠道一致 |
| 偏远顾客看到免邮条 | 运费规则先按地区分区，进度条只对包邮区访客显示 |
| 进度 100% 但仍差钱 | 进度计算用的小计，须与结算用的小计是同一个数（含不计入商品的剔除口径一致） |

## 5. 与库内件分工

- `discounts`/`ecom-promo-roi` 管折扣与促销 ROI；本件只管包邮门槛，折扣与包邮叠加须先测再上。
- `product-bundles-kits` 管组合装凑单品；本件管“差多少钱”的进度与推荐位，两件配合用。
- `cart-abandonment-recovery` 第 3 步的“免邮激励”以本件门槛为准，别各定各的。
- 运费成本、客单价以本店实测为准；门店数据只作参考，未读字段记未知。
