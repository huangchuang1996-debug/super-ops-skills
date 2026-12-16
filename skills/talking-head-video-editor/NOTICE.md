# NOTICE — talking-head-video-editor

- 来源：wideplum/talking-head-video-editor（MIT），2026-12-11 内容创作重点加强线 C2 第四批安装。
- LICENSE 原文见本目录 LICENSE。
- 只装无 API、无账号、无付费的方法与本地脚本；脚本均已审读，不运行联网/读凭证代码。
- 安装范围：SKILL.md、components/asr/（本地转写）、components/editor/（按句波形编辑界面与 CLI）、scripts/start.py（本地启动器）。
- 脚本说明：components/asr/transcribe.py 为离线转写，用本地 whisper-cli 与本地模型（WHISPER_CLI / WHISPER_MODEL 环境变量或 config.local.json）；components/editor/app/server.py 为标准库 HTTP 服务，只绑 127.0.0.1、token 鉴权、无云端调用；start.py 同样只绑 127.0.0.1。内含 16.5MB NotoSansCJKsc-Medium.otf（OFL，见 components/editor/assets/LICENSE-Noto-CJK.txt）。
- 未装：根 README.md、docs/（截图与二维码）、.gitignore。
- 用途：中文口播视频精修——本地 ASR + 按句波形编辑、导出本地 MP4。
