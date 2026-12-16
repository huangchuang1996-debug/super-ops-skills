# 来源与依赖说明（本地备注，非上游文件）

- 上游仓库：`berlinify/motion-lab`（许可证未声明——仓库无 LICENSE 文件，见 REPORT.md）
- Commit：`06daab8f3cd96c3a590786197f862d7a3ec95bcf`
- 安装日期：2026-11-29；暂存副本：`~/workspace/agent-workflow/github-skills-review-2026-11-29/track-a/stage/24-motion-lab/`
- 本技能原本是该仓库 `.claude/skills/video-transcribe/`，单独抽出安装。

## 依赖（本地工具链，无需 API）

- `scripts/transcribe.ts` 用本地 `whisper.cpp`（CPU）转写，明确不需要 API Key、不上传。
- 首次需跑 `scripts/setup.sh`：构建 whisper.cpp v1.9.5 并下载模型到 `~/.cache/whisper.cpp/`，
  需要 `git`、`cmake`、C/C++ 编译器；macOS 上用 Metal 加速，Linux 上 CPU 运行。
- 需本地 `ffmpeg`。默认语言 `fa`（波斯语），中文/英文用 `--lang zh` / `--lang en`（或 `auto`）。
