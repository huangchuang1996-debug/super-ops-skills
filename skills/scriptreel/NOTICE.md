# NOTICE — scriptreel

- 来源：muhammad-hassan-ahmad/scriptreel，LICENSE 为 MIT（Copyright (c) 2026 ScriptReel contributors），已实读，随装。
- 本件仅安装 SKILL.md 文档；`bin/reel` CLI、`setup.sh`/`setup.ps1`、语音模型均未安装、未运行。
- 方法：脚本行型系统（hook/slow/line/list）+ 语音即时钟（动画按 spoken word 对齐）+ 本地 TTS 逐词 STT 校验配音 + 渲染前 contact-sheet 目视检查。与已装 launch-video（造势弧线/卡点）、promo-video（优惠揭示）、product-demo-video（截图驱动 UI 演示）分工不同：本件是本地脚本直出 1080p 成片的管线方法。
- 无 API、无账号、无付费、无云端视频/语音服务。本地链路为 MLX（Apple Silicon）或 Chatterbox on PyTorch + faster-whisper + ffmpeg + Chrome + Node 22 + uv，均须用户在自有机器上自行安装；首次使用下载约 10GB 语音模型到 `~/.cache/huggingface`，须用户逐项批准，助手不代装、不代运行。
- 文中时长/语速/行数字均为作者示例，禁用为承诺；成片须用用户已授权的本地工具渲染，真实发布须批准。
