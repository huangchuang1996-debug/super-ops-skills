# NOTICE — local-hotspot-track

- 来源：bangwozuo/local-content-zh（skills/local-hotspot-track），Apache License 2.0，Copyright 2026 bangwozuo；LICENSE 文件随装。
- 安装：2026-12-11 交叉并行线 1pt（GitHub 本地生活团购二十一轮）。SKILL.md/prompt.txt/schema.json 原文安装；scripts/hotspot_track.py 原文安装，lib/assettools.py 为原仓共享工具库随装（Apache-2.0 同许可）。
- 移植改动（仅一处）：hotspot_track.py 原按 `<repo>/lib/assettools.py` 寻址，改为本技能内 `lib/assettools.py`（sys.path 指向 SKILL_DIR/lib），其余逻辑未改。
- 脚本审查：hotspot_track.py（198 行）+ assettools.py（459 行）均为本地确定性计算（加权评分/时效衰减/Excel 出表/matplotlib 出图），依赖 openpyxl/matplotlib（缺失时仅报错退出，不自动安装）；无网络、无凭据、无 API Key。assettools.py 含一处 `eval(f"float(val) {op} num")`，条件串只来自本仓脚本内硬编码的 highlights 条件（">N"/"contains:xxx"），不接收用户输入，已审可接受；subprocess 仅 import 未调用。
- 注意：候选热点须由用户手动粘贴热榜条目组成，不编造数据；匹配度人工标定，假阳性排除由模型复核。
- 冒烟备注：本机 --demo 全链路通过（Excel/JSON/PNG 均产出）；matplotlib 柱状图因本机缺中文字体报 Glyph missing 警告，中文标签可能显示为空框，Excel 与 JSON 不受影响。
