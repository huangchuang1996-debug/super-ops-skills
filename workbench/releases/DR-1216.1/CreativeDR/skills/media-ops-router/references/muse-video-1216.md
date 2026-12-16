# MU1216 脱敏技能清单(主用/回退)
状态:已登记=catalog有条目;可读=SKILL.md实读;能运行=实际跑通或有本地脚本且已验证;已安装≠跑通。


## 导演
- media-production-router | 主用:交付口径/分流 | catalog:实际跑通 | 可读:True 2579B | 出处:custom-skills/media-production-router/SKILL.md
- video-prompt-director | 回退:分镜参考映射,已装未跑通 | catalog:已安装 | 可读:True 15765B | 出处:custom-skills/video-prompt-director/SKILL.md

## 定妆
- character-consistency | 主用:三联设定/身份参考 | catalog:已安装 | 可读:True 7397B | 出处:custom-skills/character-consistency/SKILL.md
- character-anchor | 回退:锚点库,真人先授权 | catalog:已安装 | 可读:True 11412B | 出处:custom-skills/character-anchor/SKILL.md

## 表演
- media-dance-choreography | 主用:支撑脚/移动脚/重心/结束姿势 | catalog:实际跑通 | 可读:True 1738B | 出处:custom-skills/media-dance-choreography/SKILL.md
- emotion-performance-director | 回退:微表情可见变化 | catalog:已安装 | 可读:True 9539B | 出处:custom-skills/emotion-performance-director/SKILL.md

## 连续性
- character-continuity | 主用:漂移审计 | catalog:已安装 | 可读:True 14347B | 出处:custom-skills/character-continuity/SKILL.md
- ai-long-video-continuity | 回退:台账/接缝,长片 | catalog:已安装 | 可读:True 3061B | 出处:custom-skills/ai-long-video-continuity/SKILL.md

## 提示词
- muse-video-prompt-skill | 主用:Muse分段/抽帧,实际跑通 | catalog:实际跑通 | 可读:True 3310B | 出处:custom-skills/muse-video-prompt-skill/SKILL.md
- video-prompt-model-adapter | 回退:多模型适配,仅用户选第三方 | catalog:已安装 | 可读:True 10586B | 出处:custom-skills/video-prompt-model-adapter/SKILL.md

## 姿势白模
- cine-motion-workbench | 主用:motion-v1白模预演,实际跑通,只验动作不替代本人 | catalog:实际跑通 | 可读:True 4966B | 出处:custom-skills/cine-motion-workbench/SKILL.md
- media-motion-reference | 回退/前置:双输入核查 | catalog:实际跑通 | 可读:True 1447B | 出处:custom-skills/media-motion-reference/SKILL.md

## 素材
- media-reference-video | 主用:原片分析 | catalog:已安装 | 可读:True 1151B | 出处:custom-skills/media-reference-video/SKILL.md
- material-license-check | 回退:商用许可核 | catalog:已安装 | 可读:True 6677B | 出处:custom-skills/material-license-check/SKILL.md

## 模型能力
- muse-video-prompt-skill | 主用:已核边界单段约10s/720p/24fps,文字+静帧,无视频驱动 | catalog:实际跑通 | 可读:True 3310B | 出处:custom-skills/muse-video-prompt-skill/SKILL.md
- seedance-characters | 仅方法:多人物分离,不接付费API | catalog:已安装 | 可读:True 4861B | 出处:custom-skills/seedance-characters/SKILL.md

## 产品保真
- reference_faithful_short_video | 主用:规格锁定/尾帧续接 | catalog:实际跑通 | 可读:True 10505B | 出处:custom-skills/reference_faithful_short_video/SKILL.md
- reference_faithful_still_image | 回退:静帧双锁 | catalog:实际跑通 | 可读:True 6092B | 出处:custom-skills/reference_faithful_still_image/SKILL.md

## 剪辑
- subtitle-tools | 主用:字幕校验修正,实际跑通 | catalog:实际跑通 | 可读:True 6085B | 出处:custom-skills/subtitle-tools/SKILL.md
- ffmpeg-skill | 主用:拼接字幕封装,实际跑通 | catalog:实际跑通 | 可读:True 19616B | 出处:custom-skills/ffmpeg-skill/SKILL.md

## 验收
- media-video-qc | 主用:完整解码验收,已装未跑通标未验证 | catalog:已安装 | 可读:True 1225B | 出处:custom-skills/media-video-qc/SKILL.md
- character-continuity | 回退:contact-sheet审计 | catalog:已安装 | 可读:True 14347B | 出处:custom-skills/character-continuity/SKILL.md

模型/资产(只记存在,不含权重): cine-motion-workbench脚本可运行; cine-cpu9权重样本曾跑但质量失败不作素材; DWPose缓存CPU可跑(据既有记录); Muse内置只认已核能力,不推理未核模型。
