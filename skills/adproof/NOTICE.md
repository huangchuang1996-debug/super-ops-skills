# NOTICE — adproof

- 来源：aijacob/adproof（MIT，Copyright (c) 2026 Athul Iyju Jacob）；LICENSE 原文随装；SKILL.md 与脚本为上游原文安装（未改写）。
- 脚本审计：bin/adproof.js + src/*.js 全文已审读，零依赖（Node ≥18），无遥测、无凭证、无 API Key；唯一网络调用在 src/landing.js 的 fetch，仅在用户显式使用 --landing 时抓取用户提供的 URL（默认拒绝私网地址，须 --allow-private 才放行）；execFileSync 仅用于 --changed 模式的本地 git diff 读数。
- 未装：src/mcp.js（MCP 服务端）、GitHub Action（action.yml / .github/workflows）。测试套件 22 项中 21 项通过，唯一失败项为 MCP 服务端测试（因 mcp.js 未装，属预期）。
- 脚本只做本地 lint 与改写建议；--write 改写只改用户给的文件内容；一切改账户、改预算、上线动作一律由用户在平台后台亲自执行。

## 使用红线
- 只用用户提供的后台导出数据与粘贴内容做判断；不登录、不接 API、不接 MCP、不代操作后台。
- 一切改账户、改预算、改出价、上下线动作，一律由用户在平台后台亲自执行；本技能只出方案、草稿与核对清单。
- 文中一切数字、阈值、比例均为上游作者的方法示例或默认值，须以自家账户实际数据校准，禁用为现成结论；外部数字不作证据。
- 门店数据只作参考。
