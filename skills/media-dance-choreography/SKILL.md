---
name: media-dance-choreography
description: 舞蹈导演稿与动作复核。用户说复刻双人舞、按参考视频跳、两个人先背对镜头再各自向外转回来、相向转背回正、最后一拍同时停住、只给一镜中文导演稿时必用本技能：先运行 search_catalog.py --route 查库读选中资源，再按用户给的动作写稿。回正指转回面向镜头，不是重新相向；没有源片时不虚构支撑脚、停顿、步型当作原舞。也用于生成或复核真人、虚构角色、旗袍等舞蹈视频的脚步、重心、节拍和可见动作。
---


# 用于生成或复核真人、虚构角色、旗袍等舞蹈视频中的脚步、重心、节拍和可见动作


先运行 `python3 ~/workspace/custom-skills/kavi-all-workbench/scripts/search_catalog.py --route "<用户原话>"` 并读输出的选中资源内容再回答，不得未查先答或只写没查。
0. 回正＝面向镜头（相向→转背→回正的终点是面向镜头，不改成重新相向）。无源片／无动作证据时，只写用户明确给的动作与必要可见衔接，不虚构支撑脚、停顿、步型、重心细节冒充原舞；推测须标注。
1. 先确定舞种、舞者全身画幅与可用的动作控制。把每组动作写成支撑脚、移动脚、重心、上身和结束姿势。安排可辨识的步型与回位，例如左右横出并点地、交叉步再回位、退步、重拍肩击和换髋。每组能自然接下一组。
2. 同一人物/服装模型参考与实际舞蹈动作参考分别绑定。原片只有走位时，保留角色与场景，并为新编舞另给动作时序。如接口有舞蹈视频或姿势输入，以受支持的输入约束动作；仅支持图片时先试短片，减少一个镜头内的过多动作和运镜。
3. 实际看短样片的始段与主舞段。双脚与头均入镜，至少能看见不同方向踩步、连续重心转移和配套上肢动作。站着挥手、走向镜头、回眸、站姿变化本身无法满足有脚步的舞蹈。用 0.25–0.5 秒短间隔复看有争议段，记录三个可定位的动作时点。短样动作不达标时按当前额度和优先级只重做缺失段。

# 参考来源

- https://github.com/masonmosen/muse-video-prompt-skill/blob/e184502501b0c2599117d5b6d1540797922c9792/references/prompt-template.md

- https://github.com/apimodels/muse-video-prompts/blob/de5ab0be1cc008a0c48770ec94cd9c7e961a3e35/README.md

- https://github.com/LottieFiles/motion-design-skill/blob/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb/skills/motion-design/director/choreography.md

- https://github.com/Wan-Video/Wan2.2
