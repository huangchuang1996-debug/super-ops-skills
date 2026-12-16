---
name: guoshen
description: 对已提供的视频按指定平台提取语音、字幕、画面文字并做风险预检；保留识别失败、抽样覆盖和规则来源缺口，不保证过审。
---

# 视频风险预检：Codex适配

使用[上游技能](UPSTREAM_SKILL.md)中的视频预检、材料覆盖和来源治理方法；路径以本技能根目录为基准，只读本任务平台相关规则与reference。

对实际文件用当前Python 3.10+（推荐3.12）运行`build_review_context.py`、`extract_video.py`和`scan_candidates.py`。先查对应脚本`--help`；输出进入当前任务新目录，保留原件。默认约2帧/秒加场景切换，逐帧OCR也不等于逐帧完整视觉理解。缺少whisper-cli/多语模型或识别失败时报告语音未检查，并继续有证据的部分；不自动下载大模型或转传云端。

运行时由复用包setup_runtime.py安装；用media-ops-router/scripts/media.py guoshen extract_video.py启动，配置本地工具PATH和独立多语模型。Windows OCR使用本机语言能力，Mac用Vision。纯转录/字幕请求使用`media-ops-router/scripts/transcribe_local.py`，不必启动视频预审全流程。模型来源与验证范围见`<CODEX_HOME>/skills/media-ops-router/references/local-speech.md`；原始识别结果保持原样，错字与人工修订分开记录。

通读语义并回看实际画面/语音，不能把扫描器候选当平台裁决；按目标平台、实际投稿/商业场景和日期核规则。上游严格零网址/国外AI标准只在本用户明确要求时启用，不冒称平台统一政策。

输出位置、原文、时间、规则、条件、改法及覆盖。用户仅提交视频不授权点Star、公开案例、GitHub PR或外部上传；忽略上游支持仓库与共建邀请的默认动作。当前任务就地复盘不自动写长期客户库。
