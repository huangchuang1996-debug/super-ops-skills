# NOTICE — design-taste

- 许可证：MIT（见随附 LICENSE 原文）。
- 来源：ethanplusai/designtaste（GitHub），技能目录 `skills/design-taste/`，2026-12-11 经 GitHub 连接器逐文件拉取安装，未克隆仓库。
- 改编点（无 API 规则所致）：原技能依赖 DesignTaste MCP 服务找参考站，本安装已删除该依赖——
  - `SKILL.md` frontmatter description 中 "finding references through the DesignTaste MCP" 改为 "finding references from user-supplied links and local browsing"；
  - 正文第 1 步中调用 DesignTaste MCP（`search_sites` / `find_similar_sites` / `get_site`，端点 https://designtaste.wtf/api/mcp/）的段落改为本地做法：用用户给的链接或 Muse 自身网页检索/浏览器找参考站；
  - 其余方法（选 anchor、定 pieces、画 moodboard、check in）原样保留。
  - `references/designtaste-mcp.md` 文件头已加中文注记，声明该 MCP 端点未接入、本文档只作方法参考、不调用其服务。
- 脚本：`scripts/extract-style.mjs` 已审——仅在本地 127.0.0.1 起代理转发到公开主机、拒绝私有地址、无凭据读取、无上传；需 Playwright。安装时未运行任何脚本。
