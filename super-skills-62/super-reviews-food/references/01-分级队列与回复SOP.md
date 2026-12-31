# 餐饮评价：分级队列与回复 SOP

适用：苏杭汇、江南公社、海屿季、芝小官四店，美团/点评/抖音等平台评价。
口径：分店分平台分业务日；美团点评不合并；缺数不填零；敏感争议先报批。

## 队列原子
- 先分级后写作：普通好评、普通负面、敏感争议（食品安全、赔付、监管投诉、法律医疗）三类；敏感类进报批闸，未批准不回、不承诺（来源：review-triage-queue、crisis-and-moderation 机制重写）。
- 排序按伤害：新鲜 1–2 星 > 旧负面 > 3 星 > 未回好评；行动清单上限约 10 条，避免全量轰炸式处理。
- 进线完整性对账：每条进线必有处理单，漏单补立、重复单合并、退信单独登记（inbox-reconciliation）。
- 收件箱 SLA 与升级路径：首响/解决时限先用历史量模拟再承诺，未解决单不算达标（engagement-inbox-manager、sla-threshold-simulation）。
- 周卡汇总：按店按周出评价量、平均分、回复状态、TOP 问题与回复优先级，竞对对比严格限定同口径（review-reputation-card，真实样本已剔除）。

## 回复原子
- 普通好评自动回：仅已授权普通好评，原店唯一发送方发送后复读确认；状态未知登记未知、不重发；回复带具体菜品/场景，不批量模板。
- 差评三段式：承认具体问题 → 已做的具体动作 → 私下补救通道；补救不以改评删评为条件（reputation-ops-playbook、review-response）。
- 差评先分类：事实型、期望差型、情绪型、恶意型；同类事实型复发三次升经营问题转 super-diagnosis-food。
- 购买疑虑四类（价格/信任/使用/交付）先答疑虑再谈转化，缺货或支付阻断先处理供货与技术问题（purchase-doubt-classify-cn）。
- 中文短回复结构：确认理解 → 给选择或下一步 → 收口问句；不编价格、库存、效果承诺，缺信息先反问（plain-reply）。
- 客人私信回复须对齐预订/订单证据，渠道（私信/邮件/未接来电）分开登记（guest-messaging）。

## 恢复终点
- 服务恢复四终点独立判定：退款到账、服务完成、恢复使用、误解消退；禁止以一终点宣告全恢复（recovery-endpoints-tracker）。
- 低分跟进只问原因、只在补救权限内承诺，权限外先报批（csat-recovery、guest-recovery、service-recovery 三件合并为一条）。

## 验收
- 队列分店分平台、排序有据；每条回复指回原文与门店事实。
- 自动回有发送方与复读记录；敏感争议有报批记录且批准前未回复。
- 记录交 super-feishu-write 入当月表。

## 来源技能索引（分片6融合吸收）
`csat-recovery`、`engagement-inbox-manager`、`guest-messaging`、`guest-recovery`、`inbox-reconciliation`、`plain-reply`、`purchase-doubt-classify-cn`、`recovery-endpoints-tracker`、`reputation-ops-playbook`、`restaurant-respond`、`review-reputation-card`、`review-response`、`review-triage-queue`、`service-recovery`、`sla-threshold-simulation`
注：只摘机制重写，未整段复制原文；真实账号/门店样本/标识已剔除；脚本未审不运行。
