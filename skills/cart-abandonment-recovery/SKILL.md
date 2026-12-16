---
name: cart-abandonment-recovery
description: Win back shoppers who left items in the cart or an order unpaid with a timed 4-step sequence — reminder first, incentive only as a last resort, segmented by customer value, and stopped on conversion. Use when carts or unpaid orders pile up, when a flat-discount recovery mail is training customers to abandon on purpose, or when recovery needs to run on Douyin Shop / Taobao / Pinduoduo / JD / Xiaohongshu / WeChat Shop without an automation platform.
license: MIT
metadata:
  author: awesome-ecommerce-skills contributors (https://github.com/finsilabs/awesome-ecommerce-skills)
---

# 购物车/未支付挽回

购物车加了没下单、下单了没付款，是电商里最便宜的增量：人已经选好了货，只差临门一脚。挽回不是发优惠券，是按时序把人请回来：先提醒，再给紧迫感，最后才给小激励；折扣给得越早，越教会顾客“先弃购再等券”。

本件只出挽回序列与分群规则，不写代码、不接系统、不自动发任何消息。真实发消息、改价、发券须批准。

## 1. 适用面

- 电商：抖店/淘宝天猫/拼多多/京东/快手小店/小红书电商/微信小店，购物车未下单、已下单未支付。
- 本地生活：美团/点评/抖音团购下单未支付、到店前未核销提醒——只借序列结构，文案与触达按团单规则另定。
- 触达渠道只用用户自有且已获同意的：站内信、短信、企微、电话。没有同意不发短信；没有联系方式不硬找。

## 2. 四步序列（先提醒，后激励）

| 步 | 时点 | 渠道 | 内容 | 折扣 |
|---|---|---|---|---|
| 1 提醒 | 弃购/未支付后 1 小时 | 站内信或短信 | 商品图+价+“完成购买”入口，只提醒不推销 | 不给 |
| 2 紧迫/社会证明 | 4–6 小时后 | 站内信或短信 | “库存不多”“不少人在看同款”二选一，仍不给折扣 | 不给 |
| 3 小激励 | 24 小时后 | 站内信或短信 | 免邮（大额单）或小额折扣，二选一 | 给，小额 |
| 4 最后机会 | 48 小时后 | 仅已明确同意短信者 | “购物车明天过期”+折扣提醒，到此为止 | 已给的不再加码 |

铁律：

- 最多 4 条，超过 4 条伤品牌大于挽回的收入。
- 每步之前先查“已下单/已支付没有”：已成交的，后续步骤立即停，不再发。
- 折扣码一律单次、48 小时过期，防分享防复用；不在标题里写折扣码。
- 两次挽回序列之间至少隔 7 天；刚被挽回过又弃购的，先放一放。

## 3. 分群：同一封信不发给所有人

- 新客（0 单）：第 3 步可给小额折扣。
- 回头客（1–5 单）：第 3 步只给免邮，不给折扣。
- 高价值客（6 单以上或累计消费高）：全程只提醒，不给折扣——他们本来就会回来，给折扣等于白送。
- 连环弃购者（弃购后凭折扣回来 3 次以上）：移出一切折扣流，只发提醒；折扣是挽回工具，不是固定玩法。

## 4. 先拿到联系方式，才有挽回可做

- 结算第一步先留邮箱/手机号，再填支付信息；留不下联系方式的弃购，挽回无从谈起。
- 购物车页每条消息都带商品图：图比“你忘了点东西”管用。
- 匿名弃购不硬追：没有联系方式就是没有挽回对象，记未知，不编名单。

## 5. 度量与调优（只用自家数据）

每周只看四数：挽回率（挽回单/弃购单）、挽回收入、每封退订率、折扣使用占比（用折扣挽回的单/全部挽回单）。

- 折扣使用占比超过三成，说明折扣给太早了：把折扣往后推一步，或拉长间隔再测。
- 首封时点可测：30 分钟、1 小时、2 小时三档轮换，只改时点不改文案，留对照。
- 原文里的弃购率、挽回率基准均为作者示例，不是行业规范，更不作五店参数；须以本店实测重定，外部数字禁用。

## 6. 与库内件分工

- `ecommerce-returns` 管售后退货逆向；本件管售前弃购挽回，不重叠。
- `reactivation-economics` 管沉睡客回流值不值；本件管刚弃购 48 小时内的热客，不重叠。
- `wecom-touch-sequence-cn` 管企微触达节奏；本件管挽回序列本身，渠道执行走那件。
- 折扣面额、免邮门槛以 `discounts`/`free-shipping-threshold` 为准，本件只定“第几步给、给谁、给多少档”。
