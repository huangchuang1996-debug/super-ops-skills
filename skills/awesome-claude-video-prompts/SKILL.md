---
name: awesome-claude-video-prompts
description: "Source-verified Muse Video prompt + result-clip case library (prompts with playable result videos, creator attribution and source links). Use when looking for a proven Muse Video prompt pattern, a camera/motion recipe, or a before/after prompt-vs-result example — especially physical motion & temporal consistency, animals & subject continuity, native audio & dialogue, camera language & POV, commercial product beats, and stylized/educational animation. This skill is a reference library only: it does not generate video itself; feed the chosen prompt to Muse Video (see muse-video-prompt-skill for the generation/stitching workflow). Local wrapper SKILL.md — the upstream repo (imagineVid/Awesome-muse-video-prompts-and-skills, CC BY 4.0) ships no SKILL.md of its own."
---

# Awesome Muse Video Prompts (case library)

> 本地包装说明：上游仓库本身没有 SKILL.md，只是一个提示词 + 成片对照案例库。
> 本文件是为它写的用法包装，不改动上游内容。许可证 CC BY 4.0，使用案例时保留作者与来源链接。

## What it is

- `data/prompts.json`：创作者案例的提示词全文 + 可播放成片视频链接 + 来源链接（`sourceLink`）、作者（`author`）、分类（`videoCategories`）。
- `data/official-cases.json`：Meta 官方预览案例（提示词 + 可播放视频证据）。
- `data/categories.json`：六类视频工作流分类（中文译名在内）。
- `data/prompt-localizations-core.json` / `prompt-localizations-extended.json`：提示词的多语言译文（含中文）。
- `README.md`（另有 `README.zh.md`）：按六类工作流浏览的案例目录。

## Six workflow groups

1. Physical Motion & Temporal Consistency — 重量、接触、加速度、平衡、时间连续性
2. Animals, Counting & Subject Continuity — 动物身份、数量、空间关系稳定
3. Native Audio, Dialogue & Foley — 对白、表演、环境音、音乐、同步拟音
4. Camera Language & Immersive POV — 运镜、画幅、揭示、第一人称沉浸
5. Commercial Story Beats & Product Motion — 商业片节拍、产品、受众、收尾帧
6. Stylized Animation & Educational Motion — 风格化动画与讲解类动态

## How to use

1. 先定需求属于上面六类中的哪一类，再去 `README.md` 对应章节或 `data/prompts.json` 里按 `videoCategories` / 关键词找案例。
2. 每个案例只复用“导演逻辑”（镜头设计、运动规律、节拍），不要照抄表面风格；核对 `sourceLink` 与 `author`，保留署名。
3. 拿到的提示词交给 Muse Video 生成：生成、拼长片、抽帧验证走 `muse-video-prompt-skill`；需要策划/分镜先走 `muse-video-skill`。
4. 成片对照：每个案例都有可播放的结果视频，先看结果再决定是否复用该提示词结构。
5. 只做参考，不承诺：案例效果取决于模型当时版本，同一提示词复现结果会有偏差；重要成片先跑一条小样验证。

## Rules

- 不要编造成片效果：没看过结果视频的案例不说“能出这种效果”。
- 引用案例时给出作者与来源链接（CC BY 4.0 要求署名）。
- 不要把本库当生成器：它只提供提示词与对照，不管生成、渲染与剪辑。
