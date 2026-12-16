---
name: loyalty-points-ledger
description: Keep loyalty points honest with an append-only ledger: award only after fulfillment or redemption, reverse on refund, expire per entry, cap redemption per order, and downgrade tiers only on fixed calendar dates. Use when points balances drift from reality, refunds leave points behind, expired points are still shown as usable, or tier downgrades surprise members.
license: MIT
metadata:
  author: awesome-ecommerce-skills contributors (https://github.com/finsilabs/awesome-ecommerce-skills)
---

# loyalty-points-ledger

积分不是营销口号，是负债。发出去的每一分都有人迟早要来兑；兑不掉的也不是收入，是待履约。本件只管积分的账：怎么记、什么时候发、退款怎么办、到期怎么办、等级怎么降。不管积分值多少钱、等级线划在哪——那是 `loyalty-program-design` 与 `loyalty-vip-program-designer` 的事。

只出规则与对账方法，不写代码、不接系统、不改任何规则。真实改积分规则、清零、降级须批准。

## 1. 只增不改的台账（append-only ledger）

余额不直接改，只记流水。每笔流水五要素缺一不可：

- 会员是谁、多少分（正数=发放、负数=兑换/到期/冲正）；
- 类型：消费发放 / 奖励发放 / 推荐发放 / 兑换 / 到期 / 调整；
- 关联单号：订单号、退款单号、评价或推荐记录号；
- 每笔发放的到期日（无到期写明“无到期”，不留空）；
- 记账时间。

余额 = 全部未到期流水之和，下限为零。余额算错先查流水，不手工改余额；手工改余额的唯一入口是“调整”类型流水，须写原因、写批准人、留痕。

## 2. 发放时点：核销/签收之后，不是下单之时

- 积分在订单核销、到店消费或签收确认之后发放，不在下单付款时发放。先发后退的积分就是白送的钱。
- 退款、退货、过期未核销：按原发放笔逐笔冲正，负数调整挂同一订单号；不靠人工逐单核对。
- 推荐积分：被推荐人核销/签收之后再发；推荐人与被推荐人须不同身份（不同手机号/不同支付账户其一），自推自荐先隔离核查。
- 评价、晒图、注册等奖励积分：动作完成且内容真实存在才发；删评、撤回的，冲正。

## 3. 到期：按笔到期，不按户清零

- 每笔积分自带到期日，到期一批、清一批；不到期不提前清，不以“账户长期不用”为由整户清零。
- 到期前提醒一次（提醒文案与渠道由用户定，提醒本身不夹带促销）；提醒后仍未兑的，到期日自动记“到期”负流水。
- 未兑积分在账上记待履约负债；预计有多少兑不掉，永远不冲减负债——预期不是事实。
- 规则变更（改到期时长、改兑换率）：只动未来发放，不追溯贬值已有余额；已有余额按旧规则兑完或按公告的转换办法逐人对账，转换后每人剩余努力不增加。

## 4. 兑换：单笔有上限，余额按价值显示

- 单笔订单可用积分抵扣的上限须写清（例如不超过订单金额的一定比例，比例由用户按毛利定）；无上限的积分就是无上限的折扣。
- 会员端显示积分数的同时显示对应价值（“可用余额值多少”），不只显示一个大数字。
- 兑换先扣快到期的、再扣后到期的；兑换失败（余额不足、已过期）先报原因，不静默扣零。
- 储值本金与赠金、积分与现金券分账：积分兑换不与储值扣款混在同一笔里；退款时按原支付与原抵扣逐项返还，不退现价。

## 5. 等级升降：升可即时，降只在固定日

- 升级可即时（达标即升），降级只在预先公布的固定日期评估（例如每年固定一日），不在每一单之后降。
- 降级前通知、设保护期；降级只动下一周期的权益，不追回已享权益。
- 等级只看核销/签收净额对应的消费，不看下单额、不看未核销额、不看充值额。

## 6. 对账四张表（每月一次）

1. 发放表：本期发放笔数与分、按类型分；
2. 兑换/到期/冲正表：本期三类负流水；
3. 余额负债表：未兑余额总分、对应价值、按到期月份分；
4. 异常表：余额为负的户、同一订单重复发放、推荐自推嫌疑、调整流水无原因。

四表对不上先停新发规则变更，查清再动；总额对上不证明逐笔对上。

## 7. 与已装技能的分工

- 积分值多少、等级线划在哪、值不值：`loyalty-program-design`、`loyalty-vip-program-designer`。
- 会员生命周期与召回：`loyalty-lifecycle`、`lapse-and-winback`、`churn-early-warning`。
- 换系统/改规则时的存量迁移：`enterprise-plan-migration-review`（被拦队列，待 10 点确认）与本件第 3 节配合；规则简化走既有被拦 `simplify-member-rules`（待 10 点确认）。
- 本件只补台账一层：发放时点、退款冲正、按笔到期、兑换上限、固定日降级、对账四表。
