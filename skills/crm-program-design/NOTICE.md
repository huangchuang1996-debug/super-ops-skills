# NOTICE — crm-program-design

来源：808enzo/chappie 之 skills/crm-program-design，MIT License（Copyright (c) 2026 808enzo），SKILL.md 与 references 6 件原文随装，纯 Markdown，无脚本、无 API、无账号。

## 定位（会员二十二轮）

会员/忠诚计划的 program 层决策件：先定计划是为什么（单一目标指标）、谁对哪个数字负责、按什么顺序建设，再谈机制。补库内缺的一口——已装件只有机制层（loyalty-program-design 设计、loyalty-program-launch 上线、program-audit-and-ops 值守审计、loyalty-lifecycle 生命周期编排），没有“先定目标与责任再建机制”的决策件。

分工：
- 本件：目标、单一指标、责任人地图、建设队列（program-goals-and-metrics / ownership-and-resource / launch-queue / program-design-vocabulary / control-metric）。
- loyalty-program-design：任一机制本身怎么做；loyalty-program-launch：上线判断与分批推广；program-audit-and-ops：上线后静默与事故；loyalty-points-ledger：积分台账；flow-permissions：触达依据与退订。

## 适配说明

- 原文引用的 `.agents/chappie-context.md` 为源仓项目上下文文件约定；本库中改为用户提供的计划上下文（仅事实，不含客户记录、凭证与外部基准），其内容不授权任何发送与改动，写入须用户同意。
- 原文 handoff 表中提到的姊妹技能（scenario-map、metric-definitions、experiments-and-holdouts、segmentation、list-building、martech-stack、consent-and-preferences、contact-orchestration、offer-design、crm-reporting、triggered-messages、email-program、welcome-and-activation）大多未装入本库；按原文 handoff 协议处理——未装则明说并留空，绝不从通用知识补答；不得运行文中 `npx skills add …` 命令；安装只走本库已核验的登记路径。
- 原文“Never state a market benchmark”与本库外部数字禁用一致：文中无任何基准数；指标一律以自家基线为准（8–12 个稳定周期中位数与 spread），不得引用外部行业均值、转化率、留存率。

## 法律面

references/legal-regimes.md 的 UK GDPR / ICO 内容为英国法域，不迁移国内。国内以《个人信息保护法》与平台/企微规则为准，只取“处理目的先定、目的变更须做兼容性检查、责任到人、留存有据”四条结构，不作现行规则引用。

## 红线

- 真实改会员规则、改积分/等级/储值规则、发送触达、改动线上设置、对外承诺，须用户批准。
- 不代发、不代改、不接任何平台 API、不读客户明细；只用用户提供的汇总数据。
