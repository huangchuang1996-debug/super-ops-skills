---
name: media-hyperframes-local
description: 用于已安装 HyperFrames 的本地 HTML/CSS/JS 动效导出、校验和预览。
---

# 用于已安装 HyperFrames 的本地 HTML/CSS/JS 动效导出、校验和预览

使用工作区运行时中已验证的固定版本和绝对 CLI 路径。环境按次设置 `HYPERFRAMES_NO_TELEMETRY=1`。在当前媒体项目中构建寻址到本地素材的 composition，锁宽、高、帧率和时长，以统一时间轴声明每条动画，避免运行时请求。先实测 `--version`、`doctor` 与项目 `lint`，随后在可用的本地 Chrome 环境渲染 2 秒测试，确认 MP4 可解码。切换到相应主分辨率后按同样方法交付。动效工具适用于编排、包装和编辑。真人动作仍由素材或已接通的动作模型决定。

## 参考来源

- https://github.com/heygen-com/hyperframes/blob/db3cac2a780bf89943a8f3ccd98925231b014c36/skills/hyperframes/SKILL.md
