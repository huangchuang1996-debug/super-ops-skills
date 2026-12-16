# NOTICE — jtbd-opportunity-calculator

- 来源：lishix520/jtbd-skills（MIT License，Copyright (c) 2026 JTBD Skills Suite Contributors），LICENSE 随装。
- 随装：SKILL.md + references/机会算法规则 + examples 正误算例 + templates 问卷模板 + scripts/calculate_opportunity.py（已审：Python 标准库纯算术，读 JSON 算分，不联网、不读凭证、不写文件）。
窄增量：库内首个 ODI 机会分数计算法（Opportunity=Importance+max(Importance−Satisfaction,0)，1–10 分，≥15 极度/12–15 高度/10–12 中度/8–10 恰当/<8 过度服务）。
纪律：定性文本绝不转伪数字；N<100 只作探索假设；阈值分层为 Ulwick 方法约定，非证据。
