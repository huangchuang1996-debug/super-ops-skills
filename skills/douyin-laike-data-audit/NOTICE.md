# NOTICE — douyin-laike-data-audit

来源：womeng2018-dotcom/douyin-laike-data-audit-skill，MIT License（Copyright (c) 2026 womeng2018-dotcom），LICENSE 随装。
安装：2026-12-11，本地生活团购二十二轮（交叉并行线 1qn），GitHub API/raw 直取，0 克隆。

## 随装内容
- SKILL.md（原文，未改）
- scripts/：8 个 Python 脚本（build_cohort_table.py、cohort.py、contract.py、make_facts.py、metrics.py、reconcile.py、report.py、selftest.py），纯标准库；读 .xlsx/.xlsm 时才延迟 import openpyxl（未随装，缺失时脚本会中文提示，CSV 路径不受影响）。
- references/：13 篇方法参考（含 13-抖音来客字段口径与陷阱）。
- tests/run_tests.py：62 项测试中的 54 项实跑通过（2 项跳过）；该测试文件用 subprocess 在临时目录运行本技能自己的脚本（仅测试用途，无网络、无凭证）。

## 未随装
- examples/（end_to_end_demo.sh、make_demo.py 与模拟数据）：演示用模拟数据，非方法本体，不装。

## 实测
- scripts/selftest.py：8/8 通过，50/50 断言，退出码 0。
- tests/run_tests.py：54 tests OK（skipped=2），退出码 0。

## 使用注意
- 安装路径与 SKILL.md §1/§10 所写的 `~/.dsh/skills/douyin-laike-data-audit` 不同；本库实际路径为 `~/workspace/custom-skills/douyin-laike-data-audit`，按 SKILL.md 指引用 glob 定位 scripts/。
- 只处理用户提供的后台导出文件（csv/xlsx），不登录、不调 API、不联网、不改原始文件；输出派生文件写在用户指定位置。
- SKILL.md 与 references 中的示例数字（如 ROI 案例 100 元/10000 元、退款案例 98/100/99 元）均为教学示例，禁用为真实数据；references/13 的来客字段口径为作者 2026 年整理，使用前以当前后台导出为准。
- 与已装 douyin-laike-ops 分工：douyin-laike-ops 是商家运营（货架/核销/挂车/分销）；本件是经营数据统计审计（数据契约、清洗关联防金额放大、成熟批次核销率、Wilson 区间、12 项核对）。
