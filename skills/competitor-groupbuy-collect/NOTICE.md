# NOTICE — competitor-groupbuy-collect

- 来源：bangwozuo/groupbuy-designer-zh（skills/competitor-groupbuy-collect），Apache License 2.0，Copyright 2026 bangwozuo；LICENSE 文件随装。
- 安装：2026-12-11 交叉并行线 1pt（GitHub 本地生活团购二十一轮）。SKILL.md/prompt.txt/schema.json/scripts/competitor_groupbuy_collect.py/examples/input.json 原文安装；仅补 YAML frontmatter（name/description）以接入 skill-router。
- 脚本审查：competitor_groupbuy_collect.py（181 行）仅用 argparse/csv/json/os/re/sys 标准库，解析用户手摘记录并做折扣率/价格带确定性计算，落盘 CSV/JSON/MD；无网络、无凭据、无 API Key、无 subprocess。已审，未发现有害代码。
- 注意：输入必须是用户手动摘录的真实记录，脚本不抓取、不登录；示例 input.json 为原仓武汉商圈演示数据，不得当作自家门店数据引用。
