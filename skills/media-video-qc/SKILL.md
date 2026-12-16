---
name: media-video-qc
description: 用于视频成片的完整解码、关键动作复看、镜头接点检查、音轨比对和现场交付。
---


# 用于视频成片的完整解码、关键动作复看、镜头接点检查、音轨比对和现场交付


先验文件能打开、完整解码，检查容器和视频/音频流时长、分辨率、帧率、帧数。使用实际播放器或紧密抽帧检查开头、各关键动作、镜头接点、人物、道具、字幕和结尾。两版逐时间点并排，关键处用更细节奏抽帧；仅抽帧时报告样本间隔。
原音直复制时比较音轨 streamhash 和音频起始时间。将硬性需求逐条对上实际文件。例如舞段看得见双向脚步与配套律动；上车看收脚；镜头衔接看发饰、车门和重心。记录实际证据、不确定项与需要重做的具体时间，不先给合格结论再找证据。

# 参考来源

- https://github.com/masonmosen/muse-video-prompt-skill/blob/e184502501b0c2599117d5b6d1540797922c9792/references/stitch-workflow.md

- https://github.com/OpenMontageInc/OpenMontage/blob/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/.agents/skills/video-toolkit/SKILL.md

- https://ffmpeg.org/ffprobe.html
