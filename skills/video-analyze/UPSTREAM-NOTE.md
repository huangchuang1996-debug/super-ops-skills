# 来源与依赖说明（本地备注，非上游文件）

- 上游仓库：`berlinify/motion-lab`（许可证未声明——仓库无 LICENSE 文件，见 REPORT.md）
- Commit：`06daab8f3cd96c3a590786197f862d7a3ec95bcf`
- 安装日期：2026-11-29；暂存副本：`~/workspace/agent-workflow/github-skills-review-2026-11-29/track-a/stage/24-motion-lab/`
- 本技能原本是该仓库 `.claude/skills/video-analyze/`，单独抽出安装。

## 依赖（本地工具链，无需 API）

- `scripts/analyze.ts` 用 `npx tsx` 运行，依赖仓库根的 node_modules（含 `@remotion/captions` 等）；
  单独使用时按 SKILL.md 的命令在装好 Remotion 依赖的项目里跑。
- 需本地 `ffmpeg` / `ffprobe`。`--transcribe` 转写走 `video-transcribe` 技能（本地 whisper.cpp），
  不上传、不需要 API Key。
