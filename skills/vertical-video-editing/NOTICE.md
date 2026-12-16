# NOTICE — vertical-video-editing

- 来源：adriiita/vertical-video-editing-skill（MIT），2026-12-11 内容创作重点加强线 C2 第四批安装。
- LICENSE 原文见本目录 LICENSE。
- 只装无 API、无账号、无付费的方法与本地脚本；脚本均已审读，不运行联网/读凭证代码。
- 安装范围：SKILL.md、scripts/verify-render.mjs、styles/（README、_template/FRAME.md、vibe-life 风格包）。
- 改名说明：上游 frontmatter 名为 video-editing，与已装 video-edit 易混淆；本件目录与 frontmatter 名、标题均改为 vertical-video-editing，内容未动。
- 脚本说明：scripts/verify-render.mjs 为纯 ffprobe 验收门，无联网调用。成片渲染走 HyperFrames（npx 一次性拉取，无账号无付费，与第三批备注同类）。
- 未装：bin/install.mjs、package.json、根 README.md。
- 用途：脚本 + 口播素材 → 精修竖屏 9:16 短片（A-roll/B-roll 主线、0.2 秒切、动态字幕、风格包、验收门）。
