---
name: amazon-promo-price-check
description: 亚马逊秒杀（Lightning Deal）、Z 划算（Best Deal）、Prime 专享折扣（PED）提报前的价格预检。当用户说“促销价过高”“最高促销价格”“PED 报不上”“秒杀提报被拒”“需要注意”，或要算黑五网一、Prime 会员日能报的最高价时使用。Use when an Amazon seller asks why a deal or Prime Exclusive Discount price is rejected, or what the maximum deal price is.
---

# 亚马逊促销价格预检（秒杀 / Z 划算 / PED）

## 这个 skill 做什么

按亚马逊公开的促销资格规则，用卖家**自己从后台抄下来的数字**算出“最高可报价”，并指出是哪一条把上限压低了。计算在本地完成，脚本零依赖。

它**不会**登录卖家后台，不读取、不保存任何账号、密码、Cookie、API token 或客户数据。需要的数字都由用户手动提供。

## 什么时候用

- 用户提报秒杀、Z 划算、PED 时看到「促销价高于最高促销价格」「促销状态：需要注意」。
- 用户想在大促（黑五网一、Prime 会员日）前算一下“最多能报多少钱”。
- 用户问“为什么 PED 打 15% 被拒”。

优惠券（Coupon）报错用同目录下的 `amazon-coupon-error-fix` skill。

## 步骤

1. **先向用户要这些数字**（缺的写 `null` 或不写，脚本会标为“缺数据”）：
   - 站点 `marketplace`：US / CA / UK / DE / FR / IT / ES / other
   - 促销类型 `promoType`：`lightning_deal` / `best_deal` / `ped`
   - 是否大促 `peakEvent`：true / false
   - 当前售价 `currentPrice`（非会员、非促销价）、计划促销价 `promoPrice`
   - 后台显示的参考价 `referencePrice`（后台明确显示“无参考价”时填 `null`）
   - 最近 30 天最低价 `lowest30`、最近 60 天最低价 `lowest60`（含优惠券、价格折扣和过往促销的成交价）
   - 商品评分 `rating`、评论数 `reviewCount`、卖家反馈评分 `sellerFeedback`
   - 秒杀 / Z 划算：Deals 页有没有这个商品的推荐 `hasDealRecommendation`
   - 后台提示的“比参考价最低折扣”与默认值不同时，填 `minRefDiscountPct`
2. 把数字写进一个 JSON 文件（格式见 `examples/`），运行：

   ```bash
   node scripts/promo-check.mjs examples/ped-15pct-rejected.json
   # 需要结构化结果时加 --json
   ```

3. 把结果按这个顺序告诉用户：
   - 一句话结论（能报 / 会报错 / 还缺数据）。
   - **最高可报价**和**卡在哪一条**（例如“60 天最低价 26.99”）。
   - 每条“会报错”的改法。
   - 每条规则的出处链接（脚本输出里已带）。
4. 最后提醒：这是按公开规则做的预检，**后台提报页显示的「最高促销价格」和报错提示优先**。规则以官方最新公告为准，脚本里的核对日期是 2026-11-04。

## 规则摘要（详见 `scripts/promo-rules.mjs` 里的 `PROMO_SOURCES`）

| 规则 | 适用 | 出处 |
|---|---|---|
| 促销价 ≤ 最近 60 天最低价，且 ≤ 最近 30 天最低价 × 95% | 美国 / 加拿大站大促 | 亚马逊全球开店 2026 购物季促销公告 |
| 促销价 ≤ 最近 30 天最低价 × 95% | 欧洲五国大促 | 同上 |
| 比参考价至少低 20%（秒杀）/ 15%（Z 划算、PED） | 2026 美国站黑五网一 | Seller Forums 社区经理置顶帖 |
| PED 比非会员价低 20%–80%，低于 30 天最低价，商品 ≥ 3.5 星或无评分 | PED | 亚马逊 PED 要求页 |
| 秒杀 / Z 划算只能给系统推荐的商品创建，卖家评分 ≥ 4 | 秒杀 / Z 划算 | Sell on Amazon 促销指南 |
| 90 天里超过一半时间低于平时价，Was Price 会把促销成交算进去 | 美国 / 英国站 | 亚马逊全球开店 2026-05 参考价公告 |

最高可报价取所有已算出的上限里**最低**的那一个。价格上限向下取到分，避免“差一分钱”被误判为通过。

## 不要做的事

- 不要让用户提供卖家后台的账号、密码、验证码或 SP-API 凭证。
- 不要承诺“按这个价格一定能通过审核”。
- 不要建议先临时涨价再打折：这会被 60 天 / 30 天最低价规则卡住，也可能违反价格政策。
