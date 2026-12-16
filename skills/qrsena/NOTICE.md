# NOTICE — qrsena

- 来源：conantkd/qrsena（MIT © 2026 Luis Miguel Chaves），原版安装（SKILL.md + scripts/qrsena_build.py）。
- 许可：MIT（LICENSE 原文已实读，1075B）。
- 落盘（git blob SHA-1 校验通过）：
  - SKILL.md 4996B
  - scripts/qrsena_build.py 2399B（已逐行读完）
- 脚本审计结论：只用标准库（argparse/json/sys/pathlib）+ 可选 pypdfium2（预览用，缺了也能跑）；本身不含二维码生成引擎——引擎来自 `../lib` 或已安装的 `qrsena` 包，缺失时以 JSON 报错退出，不静默失败。无网络、无凭据、无回传。本地无害。
- 使用前置：需先 `pip install qrsena`（含 Pillow + ReportLab 引擎）；可选 `pip install zxing-cpp pypdfium2`（扫码自检 + 预览渲染）。引擎未装时脚本会明确报错。
- 政策红线（原版自带）：Google 禁止以奖励换评价、禁止只向满意顾客索评（review gating）；文案不得写“给五星送咖啡”之类表述。本技能面向 Google 评价链接（g.page），用于五店时需把链接换成美团／点评的评价入口，方法（品牌配色、二维码扫码自检、A4/A5 打印规格）通用。
