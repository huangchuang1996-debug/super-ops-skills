---
name: musical-mv-storyboard
description: 音乐卡点、MV 分镜需要校验素材时长、歌词口型映射或切点节奏时使用。
---

# 音乐时间轴校验
只读原有音频和分镜数据，用已有分析结果或实测时间。先看 templates 中对应 JSON 结构，示例只用于验证，不能作为客户数据。脚本以 python3 运行，参数先查 --help。新建输出，不覆盖输入。
- build_music_timeline.py 将已有 audio_analysis.json 转时间轴。没有测量时不填猜测的节拍。
- validate_visual_duration_plan.py 校验可用时长和剪辑窗口。validate_lip_sync_phrase_map.py 检查口型映射。rhythm_audit.py 校验节奏。
- 按需查 references 下的时长、声音和剪辑规则。实际回看首尾、辅音起点、动作和切点，过表不等于画面同步。
