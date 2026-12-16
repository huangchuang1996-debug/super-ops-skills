# 实拍、口播与Vlog剪辑

工作流ID：`footage-edit`

素材清点→转写→纸面剪辑→粗剪→精剪→声音字幕→成片。

## 选择与真实能力

现有CapCut/ChatCut/Resolve或本地FFmpeg；本地ASR；不用外部转写Key。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

素材索引、逐字稿、选择单、粗剪/精剪、字幕音轨、工程与成片。

## 阶段、交接与返工

### 1. ingest · 素材管理员

探测时长、帧率、方向、音轨并做内容索引。

输入：用户视频/音频。

交付：media/index.csv、media/probe.json。

进入下一阶段的检查：只记录实际可访问素材；竖横屏和可变帧率明确。

不通过时：修链接、转为可编辑中间格式或说明缺素材。

### 2. transcribe · 转写/助理剪辑

从真实音轨转写、对齐并核专名。

输入：media/index.csv。

交付：transcript/segments.json、transcript/subtitles.srt。

进入下一阶段的检查：没有音轨/字幕不能虚构说话内容；说话人分离需可用无Key路线。

不通过时：人工核关键片段或用本地ASR重跑问题区间。

### 3. paper-edit · 编导

按主题、hook、论证/过程和收尾选择原始时间码。

输入：transcript/segments.json、brief.json。

交付：edit/selects.csv、edit/paper_edit.md。

进入下一阶段的检查：保留说话原意与因果；素材不足时调整叙事。

不通过时：修选择单而非随机快剪。

### 4. rough-cut · 剪辑师

按选择单组接，去无意义停顿，布置B-roll。

输入：edit/selects.csv。

交付：edit/rough.mp4、edit/project/。

进入下一阶段的检查：先审内容和节奏；保留原素材与可回溯时间码。

不通过时：按段落修改选择和顺序。

### 5. finish · 精剪/声音/字幕

处理动作接点、字幕、音效、音乐、响度与必要图形。

输入：edit/rough.mp4、transcript/subtitles.srt。

交付：exports/review.mp4、edit/captions.srt、edit/audio/。

进入下一阶段的检查：真实音画同步，字幕逐字；不编造未授权声音身份。

不通过时：按时间码/轨道修。

### 6. delivery · 审片/制片

实际播放与技术检查后导出所需版本。

输入：exports/review.mp4。

交付：exports/master.mp4、edit/project/、reviews/qc.json。

进入下一阶段的检查：片长、比例、画面、声音和字幕符合brief。

不通过时：只返工对应层，成功素材和时间线保留。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。
