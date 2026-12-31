# 私域会员：RFM 分层、流失预警与召回

## 会员指标口径（restaurant-member-metrics）
- 新老客以可识别 ID 首次消费日界定，不可识别散客单列未知不摊派。
- 复购率 = 窗口内消费≥2 次识别客 / 窗口内识别客，窗口长度写明；支付、核销、到店三账分开。
- 次卡消耗率、同店比同口径同窗口才可比。

## RFM（rfm-segments）
- R/F/M 边界用本店分布切，不套外部阈值；格子合并成团队能运营的组数，每组写触达动作。
- 三位代码必须带图例与方向说明；定期重算并看组间迁移。

## 流失与召回（churn-risk-winback-planner、lapse-and-winback、wechat-member-ops）
- 流失按品类复购间隔判：超过本店正常间隔倍数才算流失，临界先预警；VIP 流失最高优先级人工召回。
- 召回有限次尝试，成本上限不超过该客历史毛利可承受范围（毛利缺数标待确认），失败体面退出。
- 不引用「召回率/召回更便宜」类无出处数字；单位是尝试次数不是发送量。
- 召回经济性：先算增量（本来就会回来的不算功劳），折扣召回会复利式伤毛利（reactivation-economics）。
- 留存诊断先找漏点再设计活动：激活漏、频次漏、价值漏分开定位（retention-diagnosis、improve-retention 的 B=MAP 只作行为设计参考）。
- 复购时点模型：下一次购买到期日按自家间隔分布算，提醒在到期前发（repeat-purchase）。
- 客户分级跟进：按热度 A/B/C 定节奏与逾期预警，跟进必须带价值（moli-followup-sop）。

## 来源技能索引（分片6融合吸收）
`churn-prevention`、`churn-risk-winback-planner`、`improve-retention`、`lapse-and-winback`、`moli-followup-sop`、`reactivation-economics`、`repeat-purchase`、`restaurant-member-metrics`、`retention-diagnosis`、`rfm-segments`、`wechat-member-ops`
注：只摘机制重写，未整段复制原文；真实账号/门店样本/标识已剔除；脚本未审不运行。
