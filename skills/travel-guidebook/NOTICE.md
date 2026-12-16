# NOTICE — travel-guidebook

- 来源仓：https://github.com/geekjourneyx/travel-guidebook（SKILL.md 位置：`SKILL.md`，抓取日期 2026-12-11，方式：GitHub API 检索 + raw 读取，未做 git 克隆）
- 许可证：MIT（原文见本目录 LICENSE）
- 安装内容：SKILL.md 原文 + LICENSE 原文 + 本 NOTICE.md；未复制原仓其他任何文件。

## 本件要点
- 行程→设计感旅行指南 PDF（路书）：深度调研→路线架构→内容写作→HTML 交付检查→Playwright 导出；零 AI 插图、Tabler Icons + 内联 SVG 装饰；高德 MCP 仅为可选增强层，不可用时降级为估算。
- 脚本审查：html2pdf.mjs 等未随包；导出须本地 Node.js + Playwright + Chromium 自备。

## 通用限制（本批候选统一）
- 参数/价格/评分/时长/用量等一切数字须由用户提供真实数或当场实查后写入，禁止编造、禁止凭记忆补数；外部数字禁用。
- 不代登、不代解验证码、不自动发布、不代订/代付/代下单；涉及登录的步骤一律由用户本人操作。
- 本包只含方法文档（SKILL.md 原文）+ LICENSE 原文；原仓的 references / scripts / assets / templates / examples 等配套文件均未复制，SKILL.md 内引用的相对路径需对照原仓使用。
- 本件为原文照搬，非蒸馏版，未改写原文任何内容。
