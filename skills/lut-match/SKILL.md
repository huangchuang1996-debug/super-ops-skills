---
name: lut-match
description: 跨段色彩匹配：从参考静帧拟合 .cube 3D LUT（带肤色保护），用 ffmpeg lut3d 套到后续视频段，解决分段生成跨段色调跳变。本地 CPU、无神经网络权重、无 API。接缝质检发现色差超标时使用。
---

# LUT Match 跨段色彩匹配

上游 Lumonopolis/lut-match（MIT），本地只装 Python 核心 `lut_match/`，未装 web/bench/qa 部分。

## 用法

1. 以第一段或黄金参考帧为 ref，给目标段抽一帧为 src。
2. 用 `lut_match` 包拟合 .cube LUT（接口见 README.md）。
3. `ffmpeg -i 目标段.mp4 -vf lut3d=match.cube -c:a copy 匹配后.mp4`。
4. 再跑 ai-long-video-continuity 的 seam_qc 复测色差，过线才拼。

## 边界

- 单帧参考有场景色与调色混淆的固有限制，换场景段不要强行匹配。
- 效果宣称是作者自测，装后未在真实分段验证，首次使用先拿两段实测并回读。
- 不做人脸识别，肤色保护是色彩空间处理。
