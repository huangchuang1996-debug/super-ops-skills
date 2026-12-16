# NOTICE — zach-search-term-report-analyzer

- 来源：zach22-1999/amazon-skills（MIT License，LICENSE 随附），2026-12-11 电商二十二轮线 1qo 安装。只取其中 `skills/zach-search-term-report-analyzer` 一件。
- 内容：SKILL.md（定向编辑）+ references/（5 篇，architecture.md 与 term_classification.md 已定向编辑）+ scripts/（clean/prepare/finalize 三个离线脚本 + requirements.txt）+ assets/（2 个 HTML 模板）。4 个脚本已审过：只读用户提供的广告搜索词报告做本地计算，无网络、无凭证、无 API；`--help` 实测通过。依赖 pandas（XLSX 输入另需 openpyxl），本机已验证齐全。
- 已剔除（不随装）：`scripts/browser_utils.py` 与 `scripts/fetch_listing_context.py`（curl + BeautifulSoup 亚马逊前台抓取，含 UA 轮换与验证码检测）；已弃用的 `scripts/analyze_search_term_decisions.py`（依赖上述抓取脚本）。Listing 上下文只接受用户提供的本地 Markdown/文本快照。
- 使用纪律：只输出建议，不自动修改广告预算、出价、匹配类型或否词；真实广告修改须用户确认后在广告平台手动执行；阈值为作者默认值，须按类目校准；外部数字禁用。
