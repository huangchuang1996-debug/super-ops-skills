# NOTICE — reputation-audit

- 来源：nirholas/XActions，`skills/reputation-audit`（SKILL.md 123 行）。
- 许可：Apache License 2.0；LICENSE 原文随装。
- 随装文件：SKILL.md 单件（自建改写版，非原文照搬）；无脚本，未运行任何代码。
- 剔除面：上游的浏览器脚本（`scripts/reputationAudit.js`，DevTools 粘贴执行）、CLI（`src/cli/commands/reputation.js`，需 GROQ_API_KEY）、SDK/API（`src/ai/reputationScorer.js` 导出）、一键清理（自动删帖，dry run 亦不装）全部未随装；本件只保留评分量表（四维、MAX 规则、阈值、账户分公式）与人工审阅工作流。
- 数字禁令：70/40 阈值与 90/80/70/60 档位、60%/40% 账户分权重均为原仓作者示例，须按用户容忍度校准后才作口径，禁用为现行标准。
- 红线：只审计用户自己的公开帖文；不审计、不清理他人账号；不登录、不抓取、不走 API；删改逐项由用户本人操作，不批量自动清理。
- 分工：与已装 review-response / reputation-ops-playbook / reputation-recovery（商家评价口碑）分工，本件只管老板个人账号发文风险；与 personal-brand（品牌建设）分工，本件是风险审计不是建设；与 developer-community-health（社群健康）分工，本件不评粉丝/网络质量。
- 安装：2026-12-11 交叉并行线 1nw GitHub 口碑二十轮。
