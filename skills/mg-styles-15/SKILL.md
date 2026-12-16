---
name: mg-styles-15
description: "15 motion-design styles, each with a complete director prompt, the full film source, and a 10-second reference film — all made by Claude Opus 5.5 writing code. Use when the user wants a specific motion style (flat vector, line art, isometric 2.5D, 3D render, cel boil, collage, liquid, morph, Bauhaus, synthwave, aurora glass, hanazi, paperclip/sticker, pixel, HUD) and wants to copy the prompt or study the source. Local wrapper SKILL.md — the upstream repo (Vincentwei1021/mg-styles-15, MIT) ships no SKILL.md of its own."
---

# MG Styles 15 (style gallery + prompts + source)

> 本地包装说明：上游仓库本身没有 SKILL.md，是 15 种动态风格的成片 + 提示词 + 完整源码库。
> 本文件是为它写的用法包装，不改动上游内容。许可证 MIT。

## The 15 styles (prompts/*.md — note the numbering skips)

| # | Style | Prompt file | Demo source |
|---|-------|-------------|-------------|
| 01 | Flat Vector | prompts/01-flat-vector.md | demos/01-flat-vector/ |
| 02 | Line Art | prompts/02-line-art.md | demos/02-line-art/ |
| 03 | Isometric 2.5D | prompts/03-isometric.md | demos/03-isometric/ |
| 04 | 3D Render | prompts/04-3d-render.md | demos/04-3d-render/ |
| 05 | Cel Boil / Frame-by-Frame | prompts/05-cel-boil.md | demos/05-cel-boil/ |
| 06 | Collage | prompts/06-collage.md | demos/06-collage/ |
| 07 | Liquid | prompts/07-liquid.md | demos/07-liquid/ |
| 08 | Shape Morph | prompts/08-morph.md | demos/08-morph/ |
| 09 | Bauhaus | prompts/09-bauhaus.md | demos/09-bauhaus/ |
| 10 | Synthwave | prompts/10-synthwave.md | demos/10-synthwave/ |
| 11 | Aurora Glass | prompts/12-aurora-glass.md | demos/12-aurora-glass/ |
| 12 | Hanazi | prompts/18-hanazi.md | demos/18-hanazi/ |
| 13 | Sticker Explainer (Paperclip) | prompts/19-paperclip.md | demos/19-paperclip/ |
| 14 | Pixel | prompts/20-pixel.md | demos/20-pixel/ |
| 15 | HUD | prompts/22-hud.md | demos/22-hud/ |

Style overviews, film stills and the production flow are in `README.md` /
`README.zh-CN.md`; the online gallery (all 15 films playing) is on the repo's
GitHub Pages site linked from the README.

## How a film is made (upstream pipeline)

One prompt per style → Claude writes the film as a web page that can draw any
moment (`window.renderAt(t)`) → headless Chrome renders every frame → `lib/audio`
synthesis (`audio.py`) makes music/effects on the same cues → ffmpeg muxes an
exact 10-second MP4 → a second AI reviews it against `rubric.md` for two rounds.
The 3D film is the exception: Blender renders the picture, a web page adds type
and grain. Output spec (fixed): 10.000 s, H.264 MP4 + stereo AAC 48 kHz,
mastered to −14 LUFS, true peak ≤ −1 dBTP.

## How to use

1. 挑风格：先看 `README.md` 里的 15 宫格（或在线画廊看 10 秒成片），再读对应
   `prompts/<style>.md` 全文——每份提示词 = 通用部分（角色设定、How to work /
   Rules / Craft checklist / 自评 / Deliver）+ 风格专属四段（Style、Output、
   Suggested technical route、Creative seed、Signature features）。
2. 做自己的片：直接复制一份提示词、只改 Creative seed 里的“一句话片名”、配色、
   字体与声音；或按 `template.md` 写一种全新风格（只填四段专属部分）。
3. 渲染：`harness/render.mjs`（headless Chrome 逐帧 + ffmpeg 合成；3D 风格需
   Blender）；音频走 `lib/audio/audio.py`；自评用 `rubric.md`。
4. 看源码：每种风格的完整实现在 `demos/<style>/`（`index.html` + `audio.py` +
   `cues.json` + 素材 `assets/`）。

## What is NOT bundled here (and where to find it)

- `videos/`（15 支 10 秒 MP4 成片，约 450 MB）：体积太大未随装，在线画廊或
  仓库 `videos/` 目录可看；暂存副本见 `~/workspace/agent-workflow/
  github-skills-review-2026-11-29/track-a/stage/13-mg-styles-15/`（稀疏克隆，
  同样不含 videos/）。
- `lib/audio/samples/`（56 MB 音频采样）：未随装；`lib/audio/` 的合成代码
  （`mgaudio/`、`tools/`）已随装。

## Rules

- 不要把“15 种风格”说成 15 个技能：这是一个风格库 + 提示词库，生成仍需
  Claude + 本地渲染链路（Chrome / ffmpeg / Blender），不是一键出片。
- 引用风格时给出来源（Vincentwei1021/mg-styles-15，MIT）。
- 成片效果以实际渲染为准：上游 AI 评审分 7.57–8.21/10，仅供参考。
