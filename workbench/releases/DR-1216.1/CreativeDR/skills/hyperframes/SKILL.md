---
name: hyperframes
description: 用HTML/CSS和可寻址时间线制作动效、解释片或产品演示并本地渲染；不接管实拍叙事剪辑，不默认连接云服务。
---

# HTML动效视频：Codex本地适配

先读[上游时间线、合成与交付契约](UPSTREAM_SKILL.md)，需要某个视频类型再读其references；路径以本技能根目录为基准。任务已有React工程或明确指定Remotion时遵循用户，不强行迁移。

实际执行用`media-ops-router/scripts/hyperframes_local.py`调用固定本地CLI，具体命令读`hyperframes-cli`。需要动效组件时另读`hyperframes-registry`，不同时加载全部references。

本机覆盖上游默认：不运行usage/auth，不发送feedback/events，不自动升级技能，不做cloud/lambda/cloudrun/publish，不调用HeyGen媒体生成；不自动打开HyperFrames桌面端或抢前台。媒体优先已有真实素材、原生imagegen及当次获准的音频能力。需要看预览时由Codex原生浏览器打开本地页面。

选择横竖画幅、时长、字幕、声音和风格依据任务；不强制1920x1080、配乐或三套故事线。用户要先方案/预览时遵守；要完整文件时在检查通过并看实际画面后继续本地渲染，不额外设置未要求的确认关卡。

保留可寻址、确定性动画、素材路径、可编辑工程与原件约束。`check`通过不等于设计/音频或客户接受，交付MP4须ffprobe、解码与实际画面检查，未听到的声音不能声称听审完成。
