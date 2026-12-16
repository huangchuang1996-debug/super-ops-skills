# NOTICE — zach-sif-cvr-threshold-analyzer

- 来源：zach22-1999/amazon-skills（MIT License，LICENSE 随附），2026-12-11 电商二十二轮线 1qo 安装。只取其中 `skills/zach-sif-cvr-threshold-analyzer` 一件。
- 内容：SKILL.md（定向编辑）+ references/（2 篇）+ scripts/analyze_cvr_rank_threshold.py + examples/（2 个脱敏示例文件）。脚本已审过：只用 Python 标准库，只读本地业务报表与本地 SIF JSON，不联网、不调用任何 MCP/API；用示例文件全流程实测通过，四类输出齐全。
- 使用纪律：SIF 缓存与业务报表均须用户自备导出文件；阈值是回测得到的运营观察线/危险线，不是亚马逊官方算法阈值；样本少于 21 天、日期不连续或关键字段缺失时须人工复核；任何预算/价格/投放调整须用户确认后手动执行；外部数字禁用。
