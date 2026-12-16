# NOTICE — landed-cost-pricing

来源：report-rain/supply-to-shelf-skills（MIT，LICENSE 实读随装）。
蒸馏版：只取 02 Cost & Pricing 模块（到岸成本/定价测算）；其余 7 个 Agent（选品、合规、Listing、素材、广告、评论/退货、补货）未装。顶层 SKILL.md 为自写蒸馏（按上游 docs/spec/02_cost_pricing.md 与脚本 argparse 如实编写），脚本、共享模块、配置与规格文档原文随装。
脚本 landed_cost.py 与 shared/ 已审读：仅 Python 标准库（argparse/csv/datetime/math/re/sys/pathlib），离线读本地 JSON/CSV 配置算数，无联网、无凭证。
费率与关税为 2026 年时点口径（旺季 2026-10-15–2027-01-14，燃油附加 3.5%），使用前须以后台/官方现行费率为准。
