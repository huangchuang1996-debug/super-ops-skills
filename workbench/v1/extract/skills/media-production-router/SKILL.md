---
name: media-production-router
description: 用于 Muse 的视频、音频、图片生产、修改、参考复刻、素材整理和成片验收。
---


# 用于 Muse 的视频、音频、图片生产、修改、参考复刻、素材整理和成片验收


先写一句交付口径，明确素材、必须保留的内容、画幅、时长、音轨和用户上一轮纠正。用原片或用户确认稿作为事实来源；明确标出参考片里没有但用户要求补入的动作。
- 视频先用 `media-reference-video` 或 现有 `muse-video-skill`，按需要组合 现有 `character-design-continuity`、`media-dance-choreography`、`media-native-video`、`media-shot-assembly` 和 `media-video-qc`。
- 原声、节拍和字幕走 `media-audio-source-track`、`media-audio-beats` 和 `media-transcript-captions`。旁白使用内置 `spoken-audio`，混音用现有 `audio-mixing-mastering`，素材音效用现有 `sound-design-foley`。
- 原图保真沿用 `reference_faithful_still_image`，局部修改和导出分别走 `media-image-editing` 与 `media-image-export`。封面、插画与信息卡沿用已存在的 `thumbnail-design`、`baoyu-xhs-images`、`baoyu-infographic`。只读本轮需要的模块。
- 动效选择 `media-hyperframes-local` 或已有 Remotion 工作流，按需加载组件、演示、风格分析和剪辑。动作迁移先读 `media-motion-reference`。
- 有已验收片段先复用。先用原片或测试文件核实本次工具实际支持的参考输入和参数，再调用可用工具。需要外部费用、登录或传出客户素材时按当前授权，保持技能的文档与运行环境状态清楚。
- 用户要求实做就推进到能播放、能下载、可验收的产物。记录媒体文件和实际指标。具体要求无法满足时指出实际差异和影响。

# 参考来源

- https://github.com/LuoJiangYong/muse-video-skill/blob/e01a6cf04dbcd2b8adf18194c46a2cc55b522086/SKILL.md

- https://github.com/OpenMontageInc/OpenMontage/blob/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/.agents/skills/video-toolkit/SKILL.md
