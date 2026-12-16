# NOTICE — groupbuy-pricing-calculate

- 来源：bangwozuo/groupbuy-designer-zh（skills/groupbuy-pricing-calculate），Apache License 2.0，Copyright 2026 bangwozuo；LICENSE 文件随装。
- 安装：2026-12-11 交叉并行线 1pt（GitHub 本地生活团购二十一轮）。SKILL.md/prompt.txt/schema.json/scripts/groupbuy_pricing_calculate.py/examples/input.json 原文安装；仅补 YAML frontmatter（name/description）以接入 skill-router。
- 脚本审查：groupbuy_pricing_calculate.py（179 行）仅用 argparse/csv/json/os/re/sys 标准库，扣点/佣金/毛利/经营毛利确定性计算 + 敏感性情景，落盘 CSV/JSON/MD；无网络、无凭据、无 API Key、无 subprocess。已审，未发现有害代码。
- 注意：示例 input.json 中的费率（如抖音技术服务费 2%）为原仓演示数字，未经核实，不得当作真实平台费率；实测费率/成本一律以商家后台与用户确认为准，缺数标待补不估算。
