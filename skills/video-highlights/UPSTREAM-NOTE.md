# 来源与依赖说明（本地备注，非上游文件）

- 上游仓库：`berlinify/motion-lab`（许可证未声明——仓库无 LICENSE 文件，见 REPORT.md）
- Commit：`06daab8f3cd96c3a590786197f862d7a3ec95bcf`
- 安装日期：2026-11-29；暂存副本：`~/workspace/agent-workflow/github-skills-review-2026-11-29/track-a/stage/24-motion-lab/`
- 本技能原本是该仓库 `.claude/skills/video-highlights/`，单独抽出安装。

## 依赖（本地工具链，无需 API）

- 依赖 `video-analyze` 技能（先分析出 `.proxy.mp4` 与 contact sheets 再剪辑）与一个
  Remotion 项目（渲染）；`scripts/plan.ts`、`photos.sh` 用 `npx tsx` / bash 运行，
  依赖仓库根的 node_modules。单独使用时在装好 Remotion 依赖的项目里跑。
- 需本地 `ffmpeg`。不需要 API Key，不上传任何内容。
