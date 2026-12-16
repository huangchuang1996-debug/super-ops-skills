---
name: media-video-studio
description: 根据真实原片、实际语音和镜头证据编排剪辑，用已安装FFmpeg处理，并可生成独立剪映草稿；不擅自改写讲话或把草稿文件当原生导出成功。
---

# 实拍剪辑与可编辑草稿

先读真实原片、完整相关语音和已有稿件，建立镜头的源时间、用途和证据。转写只是线索，逐字剪口播需要核对实际发音与保护区间；不能按静音机械删掉情绪或动作。

明确技术处理选ffmpeg-skill，使用其真实scripts；通过media-ops-router/scripts/media.py ffmpeg <script.py> <参数>提供运行时PATH。复杂动效走HyperFrames，不强制转换用户既有React工程。

可编辑剪映：用media-ops-router/scripts/jianying_draft.py <计划.json> --out <新的任务目录>。通过独立Python运行时执行；只写任务目录的新草稿，不能直接改用户旧草稿、复制账号/缓存/会员效果库。计划格式见本技能assets/edit-plan.json。Windows原生打开、保存和导出只用当前Codex原生操控；不调用SDK的UI自动导出控制器。当前草稿SDK固定0.3.1，用户剪映版本实际兼容性需当机验收。

验收分别记录：源文件/时间线/字幕/声音、可编辑草稿生成、原生打开保存、原生导出、完整解码与画面听校。只生成JSON不能称原生工程已打开，更不能称艺术质量或用户已接受。
