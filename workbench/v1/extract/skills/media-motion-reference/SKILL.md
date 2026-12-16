---
name: media-motion-reference
description: 用于判断能否沿用真实舞段的运动轨迹，以及只有文字和静帧时如何测试舞蹈。
---

# 用于判断能否沿用真实舞段的运动轨迹，以及只有文字和静帧时如何测试舞蹈

先分别确认角色图与动作参考视频。当前 Muse 内置 `media.generate_video` 可用文字和静帧，已实测的接口不接受真实视频驱动。附件原片可用于分析和抽关键帧；上传到对话不等于输入生成模型。用 `media-dance-choreography` 做短样，检查双脚、手臂和重心变化。若要逐拍复刻，使用已有授权且实测支持视频运动或骨架关键点的后端。Wan2.2 Animate 是条件路线，先确认已有后端、GPU 和实际参考权限，再把测试结论写进工作卡。

## 参考来源

- https://github.com/heygen-com/hyperframes/blob/db3cac2a780bf89943a8f3ccd98925231b014c36/skills/reverse-any-video/references/people.md
- https://github.com/Wan-Video/Wan2.2
