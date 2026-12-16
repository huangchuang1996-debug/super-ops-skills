---
name: media-localization
description: 处理本地转写、句段/实验性token时间戳、多语字幕、系统本地TTS与已提供音轨的时长对齐和合成；云端处理须依据当前授权。
---

# 多语字幕与本地配音

普通转写用media-ops-router/scripts/transcribe_local.py <本地音视频> --out <新目录> --language zh|en|auto；多音轨显式选流。--word-timestamps输出实验性token DTW，不等于任意给定稿件强制对齐或说话人识别。

模型翻译已有字幕时保留术语、语气、事实和ID，先输出完整JSON映射：{"1":"译文","2":"译文"}。用localize.py subtitles <源SRT/VTT> --translations <映射.json> --out <新目录>导出SRT/VTT/ASS并核中文断行与时间；少句、空译文、重叠会拒绝。

本地TTS：tts_local.py <已确认文字.txt> --out <新目录> [--voice <已装声音>]。Windows用系统System.Speech、Mac用say，不克隆真人声音，不默认外传。Windows语言/声音可用性须当机核对；需要其他质量/方言时按任务选明确获准的后端。

对齐与换音轨：localize.py dub <duration/segments/audio本地清单.json> --out <新目录>。段落start/end和已生成本地audio必须明确；超出允许加速拒绝，优先改译文/配音，不能偷删意思。可选video时输出换音轨MP4；原声/BGM处理按请求。听校、语义、口音、字幕与唇形分别验收；当前工具不承诺说话人分离、声音克隆或口型同步。
