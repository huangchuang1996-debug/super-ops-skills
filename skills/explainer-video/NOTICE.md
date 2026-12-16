# NOTICE — explainer-video

- 来源：threerocks/article2media（MIT），2026-12-11 内容创作重点加强线 C2 第四批安装；本件只装其中 explainer-video 子技能及其共享引擎的口播视频子集。
- LICENSE 原文见本目录 LICENSE。
- 只装无 API、无账号、无付费的方法与本地脚本；脚本均已审读，不运行联网/读凭证代码。
- 安装范围：SKILL.md、references/video-guide.md、references/styles.md、scripts/video.mjs（包装器）、engine/scripts/video.mjs、engine/scripts/lib/video/（media、pitch、render、scenes、sfx、text、voice、voicelib、wav 及 py/ 下 asr_words、transcribe、voxcpm_batch）、engine/scripts/lib/（chrome、fonts、illustrations、imagegen、markup）、engine/layouts/（components.css、video.css）、engine/themes/（全部主题 css 与 caption-styles.json、illustration-styles.json、catalog.json）、engine/assets/voices/（6 个公开音色 wav + catalog.json）。
- 路径补丁（两处，已注明）：包装器 scripts/video.mjs 的引擎 fallback 由 `../../article2media/engine/scripts/` 改为 `../engine/scripts/`；SKILL.md 中 styles.md 引用由 `../article2media/references/styles.md` 改为 `references/styles.md`，取原文链路一句改为“先自行取原文粘贴为 article.md（取原文链路未随装）”。
- 配音后端均为本地/免费：本地 VoxCPM2（MLX，Apple Silicon，用户自下载约 3GB 模型）/ edge-tts（免费、无密钥）/ macOS say；对齐用本地 mlx-whisper。渲染为本地 headless Chrome 截图 + ffmpeg，不联网下载（fonts.mjs 的下载函数只在显式 fonts 命令下触发；chrome.mjs 只找系统 Chrome 或 Playwright 缓存，不自行下载）。
- 可选 API 面（均可跳过）：插画步 lib/imagegen.mjs 支持 Codex CLI 登录 / OPENAI_API_KEY / GEMINI_API_KEY，用 `make --no-images` 跳过；fonts.mjs 联网取字体只在显式 fonts 命令下触发。
- 声音克隆规则：克隆音色只进本地个人音色库，发布前提醒确认授权。
- 未装：article-fetch（抓取）、video-transcript（平台视频下载）、fetch.mjs、comic/export/batch/stats/translate 脚本、workdir/validate/qa、doctor.mjs（内含 Google Fonts 探针）、其余子技能与布局。
- 用途：文章→口播视频（1080×1920）：导演写 video.json、5 秒钩子、逐镜口播、配音、字幕/动画、封面、自动复核。
