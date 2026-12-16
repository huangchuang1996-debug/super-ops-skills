---
name: media-shot-measurement
description: 用于对同源片与改版逐镜头比较，核查切点偏移、取景和转场。
---

# 用于对同源片与改版逐镜头比较，核查切点偏移、取景和转场

用本地 ffprobe 和可用的场景检测器取切点。转身、淡入淡出、嘴型和音画变化用切点前后连续帧复看。根据原始帧率写时间码，组内用同一相对时间，记录额外切点、漏切、出现或离开方向以及画面重影。对 1–3 帧问题避免用低帧率联系表下结论。

## 参考来源

- https://github.com/heygen-com/hyperframes/blob/db3cac2a780bf89943a8f3ccd98925231b014c36/skills/reverse-any-video/SKILL.md
