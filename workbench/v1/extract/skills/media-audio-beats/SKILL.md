---
name: media-audio-beats
description: 用于从指定音轨获取节拍、标动作和画面切点，制作卡点视频。
---


# 用于从指定音轨获取节拍、标动作和画面切点，制作卡点视频


先提取或打开实际音轨，以原文件时间 0 为起点。有 librosa 时使用 onset/beat 分析输出秒级时间列表，再听核强拍和弱拍；速度变化、自由节奏或混合配乐时以实听标注为准。缺少库可看波形和段落变化，标明人工定位精度。把舞步落点、切点和音轨标记放在同一时间轴，合成后重新试听。

# 参考来源

- https://github.com/OpenMontageInc/OpenMontage/blob/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/.agents/skills/music-to-video/SKILL.md

- https://librosa.org/doc/latest/generated/librosa.beat.beat_track.html
