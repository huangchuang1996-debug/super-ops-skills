---
name: gift-cards
description: Sell stored-value gift cards as a product — fixed denominations, gifting to someone else, split payment, partial redemption, and refund-to-card — with the same append-only ledger discipline as loyalty points. Use when a store needs a giftable prepaid card, when refunds should land as store credit instead of cash, or when corporate bulk cards are issued.
license: MIT
metadata:
  author: awesome-ecommerce-skills contributors (https://github.com/finsilabs/awesome-ecommerce-skills)
---

# 礼品卡/储值卡

礼品卡是“能送人的储值”：顾客买一张卡送人，收卡人分次花，花不完的余额留卡上。它和积分的区别只有一个——积分是记在人头上的，礼品卡是记在卡号上的，能转赠、能拆分支付、能当退款载体。正因为能转手，账必须比积分更严：余额永远从流水算出来，不直接改。

本件只出礼品卡的发行、核销与对账规则，不写代码、不接系统、不改任何储值规则。账务纪律直接引用 `loyalty-points-ledger`，本件不重复写。真实发卡面额、过期规则、退款转卡、对外承诺须批准。

## 1. 发行：三种来源

- 售出：顾客按面额档购买（固定档 + 自定义金额，面额由本店定），付款后码发到收件人邮箱/短信。
- 手动发：客服/店长手工发卡（补偿、活动奖品），须写原因、写批准人、留痕。
- 企业批量：批量发卡走内部审批，码表只走内部文件，不进群、不进公开文档。

码生成规则：去歧义字符（不用 0/O/1/I）；展示只露首尾、中间掩码；码不进 URL、不进日志、不进截图。

## 2. 核销：拆分支付与部分核销

- 拆分支付：一单可卡 + 现金/其它支付方式拼付；卡抵多少以“余额与应付取小者”为准，余额永远不为负。
- 部分核销：一次没花完，剩余留卡上，下次接着花；余额查询入口须让顾客找得到。
- 并发超兑：同一张卡两单同时结算，平台原生能力处理的归平台；自建的须先锁卡再读余额，没有锁就别自建。

## 3. 退款转卡

- 退款不退现金、改退卡上时：原卡若已耗尽先恢复可用，再记入账；新卡号发到顾客手里并确认可查到，再算办完。
- 退款转卡不是“不退钱”的借口：转卡须顾客同意，规则买前写明；不同意就按原路退。

## 4. 过期与负债

- 过期规则按现行法规核对后再定：不少地区限制或禁止礼品卡过期，没核对就别写过期。
- 未兑余额记待履约负债：卡卖出去的钱不是收入，是欠顾客的货/服务；预计有多少兑不掉，永远不冲减负债——预期不是事实。
- 到期按笔到期，不按户清零；到期前提醒一次，提醒不夹带促销。

## 5. 与库内件分工

- `loyalty-points-ledger` 管积分的账：只增不改流水、发放时点、按笔到期、退款冲正——礼品卡的账照同一套纪律走，本件不另立账规。
- `restaurant-loyalty` 管到店会员忠诚玩法（到访阶梯、生日会）；本件管可售储值凭证本身，不重叠。
- `ecommerce-returns` 管退货逆向；退款“退到哪”走本件第 3 节，退货本身走那件。
- 面额、过期、退款转卡规则以本店现行承诺与法规为准；外部数字禁用；门店数据只作参考。
