# NOTICE-LOCAL — apple-hig-review 本地安装说明

- 来源：dickwu/apple-design-skill，commit 244c4464ceac61de5aedbf5e406fe4734bade999。
- 用户放行：2026-12-12 13:33 CST，用户在本会话明确说「放行，继续装 apple-hig-review」（针对工具层执行风险检查拦截的新鲜明确授权）。
- 改名原因：技能库已有 apple-design（WWDC 流体界面技能，单文件），为避免撞名/覆盖，本技能目录与 frontmatter name 改为 apple-hig-review；上游原名 apple-design。已有 apple-design 未改动。
- 许可证：技能本体、脚本与自编文本为 MIT（见 LICENSE，Copyright (c) 2026 Peilin Wu）。references/hig/ 内苹果 Human Interface Guidelines 原文版权属 Apple Inc.，不在 MIT 覆盖内（见 NOTICE.md）；保留每页出处，仅作内部设计复查引用，不对外再分发原文。本项目与 Apple 无隶属/背书关系。
- 未装部分及原因：evals/（评测运行器会调 Anthropic API、用维护者 key，违反 no-API 规则）；plugin/、.claude-plugin/、.agents/（其他平台插件打包，非 Muse 技能本体）；scripts/sync-plugin.mjs 与 *.test.mjs（维护/测试用，非运行时需要）；.cursorrules、GEMINI.md、AGENTS.md、README.md、.github/（其他工具入口/仓库文件，未装）。SKILL.md 正文提及 evals/ 与 plugin 的段落为上游原文说明，本机未装对应目录，以本文件为准。
- 脚本运行边界（2026-12-12 审计）：
  - scripts/contrast.mjs、scripts/check-refs.mjs：仅用 node:fs/promises、node:path、node:url 做本地只读检查，无网络、无凭据读取、无子进程、无写入，可在复查时本地运行。
  - scripts/pull-hig.mjs：仅在维护者手动更新 HIG 参考时运行；会联网抓取 developer.apple.com 公开 HIG JSON（约 170 请求），重写 references/hig/ 与 references/hig-lookup.md，并按其内置护栏删除已下线生成的 HIG 页（删除范围限于输出目录内带 Source 头的生成页，且单次删除超限会拒绝）。平时复查不自动跑，不配任何 API key。
- 无 API、无账号、无付费；不装依赖（脚本零依赖，需 Node 18+）。
