# NOTICE — talking-head-reel

- 来源：mariagorskikh/talking-head-reel（MIT），2026-12-11 内容创作重点加强线 C2 第四批安装。
- LICENSE 原文见本目录 LICENSE。
- 只装无 API、无账号、无付费的方法与本地脚本；脚本均已审读，不运行联网/读凭证代码。
- 安装范围：SKILL.md、README.md、assets/（示例时间线与竖屏组件）、references/（layout、take-selection）、remotion/（Remotion 工程：组件、字幕、音效、字体）、scripts/（cut.py、prep.sh、render.sh、render-chunked.sh、sheet.sh、stills.sh、transcribe.py）。
- 脚本说明：transcribe.py 用本地 openai-whisper CLI 做词级时间戳；cut.py 为纯本地 JSON 处理；.sh 脚本无联网调用。注意：transcribe.py 第 29 行把 whisper 路径写死为作者 Mac 的 `/opt/anaconda3/bin/whisper`，本机使用前须改成本机 whisper 路径或 PATH 中的 whisper。
- 渲染走 Remotion（npx 一次性拉取，无账号无付费，与第三批 HyperFrames 备注同类）。
- 用途：真人出镜口播精剪与包装——选最佳 take、按词切、逐词字幕、快缩放、动画叠加、表情包、结尾卡。
