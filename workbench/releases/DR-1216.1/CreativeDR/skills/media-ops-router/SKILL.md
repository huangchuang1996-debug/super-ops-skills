---
name: media-ops-router
description: 调度创作专家团、视频复刻、AI 影片、角色动作、分镜白模、三维验收、实拍剪辑、Concat 可编辑时间线和审片，按阶段处理新媒体研究、发布回读、数据复盘、转写配音与演示。普通单图和简单问答不触发全流程。
---

# 多平台内容与媒体工作流入口

视频复刻、生成、多端试片或局部返修时，按 [视频生产与返修](references/video-flow.md) 调用现有 crew 和 route.py video，复用当前项目资产、回执和账本。轻量跟踪、分项审片、失败帧局部替换与成本回读由 Codex 执行，不部署重模型。

指定即梦或 LibTV 生成视频时，优先调用已登录的官方工具。即梦画布用 dreamina-canvas，短剧项目用 jimeng-novel，LibTV 用 libtv MCP。执行前读 [视频账户与生成](references/video-accounts.md)。

视频复刻、导演稿、人物表演、产品保真、白模和 AI 制作在答稿或派单前按 [快速分流](references/crew.md) 跑 crew。自动传当镜简短意图和已确认的项目目录，消费 resources 中的正文与实物。交 Muse 时由 Codex 加入 muse_lookup 或用 relay / cloud-pose 已构好的包。先核返回的条目及实际采用点。无需用户说“查库”。

真人双人舞复刻先按 crew 的 video-replica --acting replace --people 2 核身份、同框和原舞步。仅明确需要骨骼数据、动作重定向、分人遮罩或动作白模时查 [云端动作处理](references/cloud-pose.md)。只在用户指定的 Muse / Grok Bot 云电脑运行这些模型，Mac 负责调度和核验，不把部署任务送往其他算力。

涉及 Muse、Grok Bot、镜头生成或回收时按 [Mac 双端逐镜交接](references/relay.md) 执行。先选动作来源、核实际输入，再用原生电脑操控完成已授权的发送、取回、审片和定点返修。只派单在回执停止。

先按交付物分流。视频复刻、AI 制片、三维、编辑与跨专业任务按 [执行顺序](references/production.md) 选方法。读取 crew 的 sequence，依次调用所需软件，依据真实文件和回执更新进度。复杂视频先做实物核对再扩量，不把调度摘要交作成品。

用户要求真三维验证或独立可回读多轨工程时，按 [镜头与工程验收](references/shot-proof.md) 分别用空间检查或 Concat。指定工具和原有工程优先，只组队不启动。

先从当前用户请求、当前客户资料和已有成果判断业务目标、平台、内容形态、当前阶段。资料足够直接做，优先续做断点；缺平台不妨碍母稿或本地制作。用户要先推导/预览时停在对应出口；明确授权执行则继续到所需的可核查结果。

复杂创作、视频复刻或 AI 制片按[专家团分流](references/crew.md)先取 scripts/route.py crew --brief。明确只做脚本、只看现有片段、轻改时直接走原专项。资料够用不搜目录。

需要专业操作时按[视频工具与交接](references/studio-local.md)只查对应段落。只搭团队不动业务素材。

Codex 负责理解口语和实际操作，脚本仅返回计划。专项组合有疑问再查[分工](../local-capability-router/references/composition.md)。

表格与脚本给出阶段默认入口。根据自然语言目标按[本机智能路由的媒体分支](../local-capability-router/references/media.md)自动选细分技能。精准能力替代同职责的通用入口，镜头、文案、画面或本地制作等不同职责可以组合。例如只起小红书标题、只拆抖音对标、只润色现成稿，各自停在对应交付阶段。

小红书笔记按交付阶段走 [小红书笔记智能路由](../xiaohongshu-note-router/SKILL.md)。按用户请求执行 `scripts/route.py xhs-plan` 并读取返回的技能入口。小红书口播与视频制作沿用媒体分支。

- 独立短视频审稿按实际材料给 `--stage review --review-input script`（脚本）、`text`（发布文案）或 `video`（成片）。旧调用省略参数时仅建议脚本入口，标记 requires_material_check，先核输入。成片须显式指定 video，端到端仍核成片。无适配平台规则时先看音画并说明合规覆盖缺口。一次计划内同一技能只读一次，分阶段验收。
- 只排表或语义不明用 `schedule-draft`。查询现有预约用 `schedule-readback`。明确平台定时才用 `schedule`，同发布核对授权、账号、版本、时间、时区和可见性。三者均只生成计划。
- 入口以会话所列路径为准。索引回退用 `python3 scripts/skill_paths.py 名称`，可指定 `--active-path`。升级后 `--check` 找失效项，冲突不猜。

| 当前任务 | 主入口 | 执行与验收 |
|---|---|---|
| 定位、选题、标题、图文正文 | Codex 直接写作 | 当前事实与来源；交可用稿 |
| 短视频脚本、口播、改稿与审稿 | [short-video-storytelling](../short-video-storytelling/SKILL.md) | 默认负责五步叙事，按需补平台、口吻、对标或分镜能力 |
| 热点/RSS、竞对、评论研究 | media-intelligence | 原生平台读取/获准接口；intelligence.py做来源状态、增量与评论去重 |
| 实拍照片、普通封面 | 原生生图 | 原生生图或明确编辑器；保护原品/人物/Logo/确认文字 |
| 知识卡片/教程图组 | baoyu-xhs-images | 拆页方法＋当前原生生图；不默认把实拍笔记卡片化 |
| 公众号/长文排版 | baoyu-markdown-to-html | 本地Bun、默认--no-mermaid；HTML、草稿、发表分开 |
| 实拍剪辑、剪映草稿 | media-video-studio | ffmpeg-skill；独立草稿生成，原生打开和导出另验 |
| 概述、分析已有音视频 | `inspect`，优先当前可用的原生理解 | 核原片与授权。能力受限时按需本地转写或抽帧，不自动下载或外传 |
| 媒体参数检查 | `probe`，ffmpeg-skill | 编码、轨道、时长。精确转写走 `transcribe`，完整帧级验收用 video-delivery-qc |
| 转码/字幕/比例/音量等技术操作 | ffmpeg-skill | 真实脚本、文件probe/解码及画面听校 |
| HTML动效 | hyperframes | hyperframes-cli本地执行；需要组件才读hyperframes-registry |
| 网页/产品截图演示 | media-demo-video | 原生真实捕获→demo_project.py→本地检查/渲染 |
| 本地ASR、多语字幕/配音 | media-localization | transcribe_local.py、localize.py、tts_local.py |
| 国内文稿预审 | yuwen-publish-precheck | 候选＋语境，客户词库显式指定，当前规则另核 |
| 视频音画风险预审 | guoshen | 语音、画面/OCR、字幕证据；Windows按本机语言能力验收 |
| 线上草稿、发布、定时、评论与读取平台回执 | media-platform-ops | 当前原生工具/获准接口；publish_jobs.py管理去重与未知状态 |
| 已有本地草稿、底稿与实际回读的批量字段对照 | platform-draft-reconcile | 比较已取得的问题范围。需要实际平台取数时接上一行；已有本地明细直接做 |
| 指标取数、复盘与下一轮动作 | media-analytics | 真实取数/导出→metrics.py口径检查→同窗比较 |

脚本集中在本技能scripts/；media.py为FFmpeg、guoshen与Markdown提供限定运行时PATH。依赖与覆盖说明见[运行与边界](references/portable.md)，平台阶段见[平台流程](references/platforms.md)。

简单单次任务不强制任务库；跨平台/多阶段使用当前任务卡或assets/task.template.json。客户资料、数据库、词库和回执留当前客户工作区，不写进全局技能或跨客户共享。

安装只使代码/方法可发现；需账号、语言包、编辑器或运行时时先doctor并按任务核实际状态。队列、草稿、审核中、公开可读、回读、定窗取数和经营效果分别报告。未知数据不填零，写入超时先查回执。

电脑/浏览器只用当前Codex原生能力，不复制登录态，不使用上游CDP、扩展或OpenClaw控制器替代；禁止访问的页面停止对应会话。普通图片遵循原生预览及明确编辑器要求；Windows不能使用Mac专有Pixelmator。

当前用户指令与有效授权优先，不因上游说明新增费用、外传、Star/公开案例、反复确认或长期记忆。发布/评论按本次具体账号与内容授权，不把安装授权推广为外发权限。不恢复JEV/TypeSafe、MoneyPrinterTurbo或已停团队/自动化。

用户要求“种草分享文”“顾客式种草”或“好物分享”时，默认读取 [customer-seeding-copy](../customer-seeding-copy/SKILL.md)，采用用户2026-11-10确认的文风；本次明确指定的风格优先。
