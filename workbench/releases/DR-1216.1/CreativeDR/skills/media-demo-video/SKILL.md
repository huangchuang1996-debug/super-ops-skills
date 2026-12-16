---
name: media-demo-video
description: 使用Codex原生操作捕获的真实截图或真实录屏制作产品演示、光标提示、跟随缩放与说明片，保留实际操作和截图合成的区别。
---

# 网页与产品演示视频

页面操作和捕获只用当前Codex原生工具。按用户目标记录真实页面、步骤、截图/录屏与捕获依据；缺功能或未发生的操作不能做成假产品实录。

截图演示：media-ops-router/scripts/demo_project.py <清单.json> --out <新工程>。清单含width/height和shots，每项image/start/duration/capture_evidence，可选zoom、cursor:{x,y}；生成带素材、确定性光标/缩放和来源说明的HyperFrames工程。需要原片录屏时用实际原片，不能把截图合成称为连续录屏。

工程按hyperframes-cli检查和本地渲染，旁白/设备边框/背景音乐仅在符合任务且实际素材就绪时添加。所有真实界面和品牌保持准确；先看关键帧与完整输出，文件格式通过不等于观感接受。
