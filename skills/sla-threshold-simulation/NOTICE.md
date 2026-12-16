# NOTICE — sla-threshold-simulation

- 来源：rulebase-co/rulebase-skills（cx-sla-threshold-simulation，MIT License，Copyright (c) 2026 Rulebase）。本件为自写中文蒸馏版，只取其阈值模拟方法（时钟四决定、未解决工单删失处理与上下界、阈值扫描表、百分位选阈值、行为警告），未逐字复制原文。
- 已剔除的原仓面：`scripts/simulate-sla.mjs` 模拟脚本未随装（本件纯 Markdown，计算步骤以表格与公式给出）；references/clock-and-censoring.md 未随装，方法已并入正文。
- 分工：本技能只做承诺前的阈值模拟；SLA 制度设计走 sla-management，日常达标统计走 cs-analytics。
- 证据纪律：阈值建议一律从用户自己的工单分布里算，外部 SLA 数字只作转述；上下界差距大时明说估计不可用，不报精确假数。
- 许可：MIT，见 LICENSE。
