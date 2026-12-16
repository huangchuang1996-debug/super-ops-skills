# NOTICE — ecommerce-content-compliance-review

- 来源：WaytoAIC/ecommerce-content-compliance-review（Apache License 2.0，LICENSE 随附），2026-12-11 电商二十二轮线 1qo 安装。
- 内容：SKILL.md（定向编辑）+ references/（5 篇）+ assets/（报告模板与 HTML 数据模板）+ scripts/render_html_report.py。渲染脚本已审过：只用 Python 标准库（argparse/base64/html/json/sys/mimetypes/pathlib），本地渲染，`--help` 实测通过。
- 已剔除（不随装）：`scripts/detect_capabilities.py`（探测 TROHUB/LINKFOX API Key 环境变量）、`references/escalation.md`（TroHub/LinkFox/睿观/智慧芽付费数据源升级路由，含按次计价）、Step 0 与 Step 2.5 整节、install.sh（curl|bash 安装）与 agents/openai.yaml。本件只走零接入路径：内置规则库文案审查，不调用任何外部数据源，不使用任何 API 凭据。
- 使用纪律：法条/罚额/时限/认证要求以官方现行原文为准，参考文件更新日期为 2025 年，审查结论以平台最新官方政策为准；报告提供风险提示，不构成侵权认定或法律意见，高风险情况建议咨询专业跨境电商律师；每份报告必须带检测覆盖声明，查不到不等于安全；外部数字禁用。
