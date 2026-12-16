# 来源与依赖说明（本地备注，非上游文件）

- 上游仓库：`berlinify/motion-lab`（MIT 未声明——仓库无 LICENSE 文件，见 REPORT.md）
- Commit：`06daab8f3cd96c3a590786197f862d7a3ec95bcf`
- 安装日期：2026-11-29；暂存副本：`~/workspace/agent-workflow/github-skills-review-2026-11-29/track-a/stage/24-motion-lab/`
- 本技能原本是该仓库 `.claude/skills/raster-to-svg/`，单独抽出安装。

## 依赖（本地工具链，无需 API）

- `scripts/trace.ts` / `zoom.ts` 依赖 `potrace`、`jimp`、`@resvg/resvg-js`，用 `npx tsx` 运行；
  上游是在仓库根目录跑（依赖在仓库根 `node_modules` 里）。单独使用时，先在项目里
  `npm i -D tsx potrace jimp @resvg/resvg-js`，再按 SKILL.md 里的命令跑。
- 不需要 API Key，不上传任何内容。
