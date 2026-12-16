# NOTICE — restaurant-health-report

- 来源：YangzhenRuan/restaurant-health-report，MIT License（Copyright (c) 2026 Truvana Tech），LICENSE 全文已实读随附。Inter / JetBrains Mono 字体为 SIL OFL 1.1（见 assets/fonts 内 OFL 文本）。
- 安装内容：SKILL.md + references（7）+ templates（2）+ scripts（2）+ examples/sample-falafel + assets（logo/字体）；install.sh / install.ps1 / .mcp.json / .claude-plugin / docs 未复制、未运行。
- 脚本已逐行审查：build_report.py 与 render_pdf.py 均为 Python 标准库，无网络请求、无凭证读取、无 API Key、无外发；render_pdf.py 仅以 subprocess 调用本机 Chrome/Edge/WeasyPrint 渲染本地 HTML。两脚本随装未运行（仅做 AST 语法解析验证）。
- 限制（使用时必守）：
  - 美国向：卡费附加费规则按美国各州、Visa/Mastercard 规则，2.6% + 15¢ 等均为示例数字；不迁移中国费率与法规。五店卡费、配送佣金、费率一律以业主账单与后台实采为准，外部数字禁用。
  - Truvana Tech 品牌、页脚、CTA 与免费工具链接为模板固定文案（原作者要求不改写）；logo 为其商标，不得用于暗示改版出自 Truvana Tech。
  - Truvana MCP 服务器（truvanatech.com/mcp）与 ask_expert（对外发送姓名邮箱）不启用；chat-mode.md 内 raw.githubusercontent.com 远程读取路径不使用。
  - 方法层可用：公开来源体检、证据分级（verified/public/verify/not_confirmed/not_public/client）、snippet 不作来源、数字校验（正文每个 $/% 须可追溯到 data.json 输入或脚本计算值）、评价信号至少 2 条独立评价才成信号。
  - 报告只作体检方法参考；事实须逐条见证据页，价格与主张不得杜撰；示例店为虚构。
- 门店数据只作参考，不盲从；不做任何对外发布、投放、改价动作。
