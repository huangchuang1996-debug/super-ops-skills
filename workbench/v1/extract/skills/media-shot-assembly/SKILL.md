---
name: media-shot-assembly
description: 用于 FFmpeg 合片、帧率和画幅统一、转场、时长和同步校验。
---


# 用于 FFmpeg 合片、帧率和画幅统一、转场、时长和同步校验


先用 ffprobe 查各段视频编码、分辨率、帧率、长度和音轨。仅同规格且边界合适时走无损 concat；不合时在独立输出统一样本率、画幅、帧率、色彩和起始时间。两段重叠的成片长度为各段之和减重叠。保留参考片与已确认段的原文件。
原音接入时明示处理范围与入点。检查主视频和音轨起始时间、结尾偏差和是否有静音、黑帧、错接、重复或变脸；FFmpeg 完整解码一遍。

# 参考来源

- https://github.com/masonmosen/muse-video-prompt-skill/blob/e184502501b0c2599117d5b6d1540797922c9792/references/stitch-workflow.md

- https://github.com/OpenMontageInc/OpenMontage/blob/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/.agents/skills/ffmpeg/SKILL.md

- https://ffmpeg.org/ffmpeg-filters.html
