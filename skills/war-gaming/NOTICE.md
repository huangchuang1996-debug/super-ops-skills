# NOTICE — war-gaming

- 来源：Natan-Mohart/24-strategy-skills-for-claude 之 skills/war-gaming，MIT License（见 LICENSE），2026-12-11 竞品二十二轮安装。
- 内容：竞对/市场反应情景决策树 + 期望值计算器（scripts/decision_tree_ev.py，标准库 only，本地计算，已审读）+ maximin 分歧旗标 + 概率压力测试 + 监测计划。
- 与已装 competitive-response-modeler 的区分：本件是决策树+EV/maximin 计算与结构化专家 elicitation、概率压力测试；response-modeler 是反应函数+多轮收益矩阵+承诺动作。两者互补不重复。
- 文中数字（如示例 EV 470,000 / 最坏 -200,000）均为作者示例，禁止作为外部事实引用；概率与收益须按自家情景自行估计并标注置信度。
- 不作对外承诺、不代登任何平台、不读凭证；脚本只读用户提供的本地 JSON 配置，不联网。
