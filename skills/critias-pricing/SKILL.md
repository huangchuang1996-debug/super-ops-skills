---
name: critias-pricing
description: Pricing operations pipeline: intake, triage, scan, analyze, recommend, design, execute, backed by a shared knowledge library (price waterfall, metric verification, margin drivers, discount governance, experiments and promotions). Use when doing pricing analysis, changing prices, or governing discounts as a workflow rather than a one-off calculation.
---

# Critias Pricing — 定价工作流管线

七个阶段共用一套规则与知识卡。不要跳过 intake 确认事实，不要在未核验口径前算数，不要把分析结论当作已批准的改价。

## 阶段路由

| 阶段 | 文件 | 何时用 |
|---|---|---|
| intake | `skills/pricing-intake/SKILL.md` | 建立或更新可复用的公司定价上下文（`.pricing/context.md`）；只有它写上下文文件 |
| triage | `skills/pricing-triage/SKILL.md` | 目标不清或混合时分流；简短定价定义 |
| scan | `skills/pricing-scan/SKILL.md` | 在经营数据里找定价异常与机会线索 |
| analyze | `skills/pricing-analyze/SKILL.md` | 算数或解释定价与毛利表现、复购指标、定价场景 |
| recommend | `skills/pricing-recommend/SKILL.md` | 从证据里选动作、排优先级 |
| design | `skills/pricing-design/SKILL.md` | 新制定价策略或重做定价结构、套餐、折扣政策 |
| execute | `skills/pricing-execute/SKILL.md` | 给已选动作排落地计划（资格、渠道、责任、就绪、度量） |

## 共用规则与知识卡

- 每个阶段开始前先读 `skills/references/shared-rules.md`（阶段步骤与共用规则冲突时，共用规则优先）。
- 知识卡在 `skills/knowledge/`：`price-waterfall.md`（价格瀑布）、`metric-verification.md`（指标核验）、`margin-drivers.md`（毛利动因）、`retail-economics.md`（零售经济）、`recurring-metrics.md`（复购指标），以及 `methods/` 下的折扣治理、证据排序、实验与促销、价格实现、调价经济、混合报价、报价架构、同行比较、续订与迁移、复购场景、细分、价值估算。
- 核心纪律（与大脑证据纪律一致）：缺失值是未知不是零；口径未定先框定再算，同一结论才交付、不同结论并列场景并问用户；输出只是草案，改价、发通知、动系统须用户明确批准具体动作。

## 输出

- 按所选阶段的 SKILL.md 执行；跨阶段时按 `skills/references/handoff.md` 交接。
