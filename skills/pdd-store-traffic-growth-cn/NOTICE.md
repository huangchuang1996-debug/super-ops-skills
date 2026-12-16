# NOTICE — pdd-store-traffic-growth-cn

- 来源：zww051028/pdd-correction-tape-ops（拼多多修正带店铺流量增长助手），MIT License，Copyright (c) 2026 pdd-correction-tape-ops contributors，LICENSE 原文随附（GitHub API 实读）。
- 安装内容：自写中文蒸馏版（未逐字复制原文）：SKILL.md + references 5 件（activity-guide、daily-playbook、keywords-library、kpi-benchmarks、marketing-calendar）+ scripts 2 件（traffic_gap_analysis.py、ads_budget_planner.py，算法与源仓相同、单店常量已通用化）。
- 蒸馏说明：原仓为一家成长期文具（修正带）店铺的实操记录；本件把通用方法抽出重写，写死的单店参数（修正带品类、100 元/天预算、20000 日浏览目标、开学季/考试季、文具类目基准数）一律改为“以本店后台实测数据为准”的占位或通用公式；--target 改为必填参数。
- 脚本审查：两脚本仅用 argparse/sys 标准库，本地计算，不读凭据、不联网；已 py_compile 通过并离线冒烟测试（见台账）。
- 安装方式：GitHub API + raw 拉取，未做克隆；2026-12-11 交叉并行线 1qk（GitHub 技能二十二轮——电商）。
- 使用注意：本件是库内首个拼多多专向运营件；示例数字只作格式参考，不得直接引用；活动门槛与平台规则以商家后台实际显示为准。
- 外部数字禁用；门店数据只作参考。
