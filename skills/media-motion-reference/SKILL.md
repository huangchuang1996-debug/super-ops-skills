---
name: media-motion-reference
description: 原片动作证据核查。用户说按参考视频复刻、照着原片跳一遍、按原舞复刻、背对镜头转回来时必用：先运行 search_catalog.py --route 查库，核原片动作能否沿用、双输入是否成立，上传到聊天不等于生成器消费。也用于判断能否沿用真实舞段运动轨迹，以及只有文字和静帧时如何测试舞蹈。
---

# 用于判断能否沿用真实舞段的运动轨迹，以及只有文字和静帧时如何测试舞蹈

先运行 `python3 ~/workspace/custom-skills/kavi-all-workbench/scripts/search_catalog.py --route "<用户原话>"` 并读输出的选中资源内容再回答，不得未查先答或只写没查。先分别确认角色图与动作参考视频。当前 Muse 内置 `media.generate_video` 可用文字和静帧，已实测的接口不接受真实视频驱动。附件原片可用于分析和抽关键帧；上传到对话不等于输入生成模型。用 `media-dance-choreography` 做短样，检查双脚、手臂和重心变化。若要逐拍复刻，使用已有授权且实测支持视频运动或骨架关键点的后端。Wan2.2 Animate 是条件路线，先确认已有后端、GPU 和实际参考权限，再把测试结论写进工作卡。

## motion-v1 / Blender 预演（2026-12-15 CINE-M8）

已有逐帧关节与独立 yaw 时，先转统一 motion-v1（fps 正数、frames 总帧数、start_frame 零基、data 每项 frame＋角色 ID、joints 为 xyz 米且 z 向上），再用 `cine-motion-workbench` 在云电脑 Blender 导演台核动作、转身朝向、腕位与机位。未知保持缺失，估算单独报告；预演只验动作，不验人物定妆与成片。

## 参考来源

- https://github.com/heygen-com/hyperframes/blob/db3cac2a780bf89943a8f3ccd98925231b014c36/skills/reverse-any-video/references/people.md
- https://github.com/Wan-Video/Wan2.2
