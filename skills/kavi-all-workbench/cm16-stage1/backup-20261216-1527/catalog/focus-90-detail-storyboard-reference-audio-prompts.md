# 重点技能明细（二）：分镜白模、镜头复刻、音画、提示词库

2026-12-13 登记快照（Codex 交接）。每条位置均为 `~/workspace/custom-skills/<技能名>/SKILL.md`；证据基础均为 skill-router catalog 登记 + 磁盘目录核对 + SKILL.md 存在，下只记超出此基础的证据。速览见同目录 `focus-90.md`。登记时未逐一运行验证全部条目；未标「实际跑通」者为已安装未必跑过，引用标未验证。许可证字段为「未知」者，即使用途里写了上游 MIT/Apache 也未核实，复用前核许可证。含本地脚本者运行前先审。

## 分镜、白模与三维

### storyboard-previsualization（已安装）
- 用途：给短片、广告、社媒视频做分镜和预演：从脚本到画面先排一遍。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Storyboard and previsualization direction / Evidence classes to keep separate / Decide the right previs fidelity / Intake checklist / Build the board from story beats, not from pretty frames / Camera, blocking, and continuity / Reference strategy / Aspect ratio, platform, and safe-zone planning / AI-generation prompt planning / Animatic and timing direction

### storyboard-animatic（实际跑通）
- 用途：分镜 animatic：镜头表、锁定参考批量关键帧、静帧粗剪先审节奏再逐镜生成。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：2026-12-11盘点记为已内化（自研并入生产）
- SKILL.md 章节：分镜 Animatic 流水线（storyboard-animatic） / 触发 / 输入 / 步骤 / 1. 剧本 → Markdown 分镜表 / 2. 批量关键帧静帧 / 3. Animatic 粗剪（静帧 + 配音） / 4. 逐镜生成视频 / 5. 抽帧质检与拼接 / 输出格式

### short-drama-storyboard（已安装）
- 用途：短剧分镜与首尾帧提示词法：正式项目/轻量起草双模式、出场设定与参考图原则、分镜修订原则；附走位、打戏、关键帧、分镜格式参考（zenstory-ai/drama-skills，MIT）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：短剧分镜与首尾帧提示词 / 快速开始 / 模式选择（正式项目 vs 轻量起草） / 入口与语言配置 / 工作流 / 出场设定与参考图原则 / 修订原则 / 按需查阅 / 完成标准

### dramake-storyboard（已安装）
- 用途：短剧双时间尺度分镜法：空间走位+提示词编译器（xixihhhh/ai-short-drama-skill之dramake-storyboard，MIT；纯方法+模板）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Dramake: Storyboard & Spatial Blocking / When to Use / Workflow / Next Sub-Skills

### novel-storyboard（已安装）
- 用途：短剧分镜法：分镜+首尾帧与H3/Seedance提示词（eternityspring/shuohao-skills之novel-storyboard，Apache-2.0；脚本仅node stdlib）。
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：novel-storyboard / Step 0 — 定输入与范围 / Step 1 — seed 工作底稿 / Step 2 — 逐集分段切镜 / Step 3 — 校验 ⛔ 不能跳 / Step 4 — 输出与汇报 / 五个 skill 的接力（管线到此闭环） / 边界 / 门失败会累积 / 自测

### demo-clip-storyboard（已安装）
- 用途：20 秒演示片分镜：前两秒钩子、按秒分镜表、录制清单、字幕、X/LinkedIn 发帖文案、导出规格（mohitagw15856/pm-claude-skills，MIT；末尾浏览器推广行已删）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Demo Clip Storyboard / Required Inputs / Output Structure / 1. The hook (0 to 2 seconds) / 2. Shot list / 3. Recording checklist / 4. Captions / 5. Post copy / 6. Export settings / Quality Checks

### device-3d-stage（已安装）
- 用途：把真实 3D 设备（手机、电脑、手表）放进 Remotion 画面里，屏幕上播真实产品录像。
- 许可证：待补核
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Device 3D Stage / The stack / nothing in the output pointing at versions. / The screen is a CanvasTexture fed by a headless video / The eight gotchas, in the order they will bite you / Framing: let the camera tell it / Projecting DOM onto the screen / Lifting UI off the glass / The same stage also makes your stills / Keep the model in sync with the product

### threejs-animation（已安装）
- 用途：用 Three.js 做 3D 主视觉、WebGL 背景、GLTF 动画播放和交叉淡化。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Three.js Motion (3D / WebGL) / When to use / Minimal scene + render loop / GLTF animation clips / Camera lerp and scroll-linked motion / Instancing for many objects / React Three Fiber (R3F) / Performance and cleanup (critical) / Cleanup & GPU memory (disposal) / Deliver & verify (standalone HTML)

### zach-3d-films（已安装）
- 用途：【别名入口→zach-d-films，路由勿双命中】用 three.js 全代码做 3D 卡通“假如”解说短片（竖屏），Zack D. Films 风格。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：/zach-3d-films

### breakdown（已安装）
- 用途：做 3D 拆解动画：一部手机在暗色影棚背景里逐层拆开，适合产品结构展示。
- 许可证：待补核
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：/breakdown / First use / Steps / Spec / Another object / Taste

## 镜头复刻与参考反推

### media-reference-video（已安装）
- 用途：分析原片、反推镜头、比对复刻、确认舞步及音乐和剪辑时点。
- 出处：https://github.com/TScadden/muse-skills
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于分析原片、反推镜头、比对复刻、确认舞步及音乐和剪辑时点 / 参考来源

### reference_faithful_short_video（实际跑通）
- 用途：先锁定参考片的时长、尺寸、帧数、风格再生成；先做一条样片等用户点头，验帧数和定格字幕。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：菜品GIF等参考复刻生产中使用
- SKILL.md 章节：Reference-Faithful Short Video / Lock the spec before you generate / Segment a multi-look video and lock the person / Generate one sample first / Verify the delivered file before you claim it is done / Present the sample and wait for a verdict / Available connectors / Alternatives for better results

### reference_faithful_still_image（实际跑通）
- 用途：参考图忠实静帧：锁定原图环境人物产品不变，只改允许清单，先出样张再批量。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：产品替换图生产中使用
- SKILL.md 章节：Reference-Faithful Still Image / Lock the standing constraints before you generate / Generate one sample first / Verify the delivered image before you claim it is done / Plan a batch larger than one message allows / Available connectors / Alternatives for better results

### moodreel（已安装）
- 用途：拿参考片逐镜比对节奏和配色，再按参考风格渲染新片，还能回测复刻得像不像。
- 许可证：MIT（顶层/package.json）；kit/3dcv 子目录含 CC BY-NC 素材，非商用限制仅限该子目录
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Moodreel (local pointer) / What this folder is / Setup (once, local toolchain only — no API key) / Optional, NOT required / Workflow in one line

### video-ad-reverse-engineer（已安装）
- 用途：竞品视频广告反推成可复用模板：12种广告格式目录+10类钩子分类+七步框架（格式→钩子→场景结构→脚本模式→视觉策略→节奏→填空模板），含逐场景结构表与切点图能量曲线（creatify-ai/video-ad-reverse-engineer，MIT，交叉并行1oj竞品二十轮；Creatify API复刻整节与厂商链接已剔除，output-template.md 3行API表行已删；extract_frames.py已审本地only，需自备opencv+Pillow）
- 许可证：未知
- 依赖/费用：Creatify API 复刻面已剔除；extract_frames.py 已审为本地 only，需自备 opencv + Pillow，运行前先审
- 局限：描述含未装/未运行/禁用面，见用途。
- SKILL.md 章节：Video Ad Reverse Engineer / How It Works / Frame Extraction / Analysis Framework / Step 1: Identify the Ad Format / Step 2: Analyze the Hook (0-3 seconds) / Step 3: Map the Scene Structure / Step 4: Extract the Script Pattern / Step 5: Analyze Visual Strategy / Step 6: Document Pacing

### qisi-video-remix（已安装）
- 用途：参考视频创意改编法：叙事迁移→可读剧本、人物造型、分镜表、分段视频提示词；不提供下载器、转写模型或生成服务（wyuzhi/qisi-video-remix，MIT；纯方法无脚本；分段时长上限须用户选15秒或30秒，无法确认的台词/转折记未知不填造）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：qisi 视频创意改编 / 开始工作 / 从参考到新故事 / 人物、场景与镜头 / 分段与可复制提示词 / 交付与检查

### media-shot-measurement（已安装）
- 用途：对同源片与改版逐镜头比较，核查切点偏移、取景和转场。
- 出处：https://github.com/heygen-com/hyperframes
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于对同源片与改版逐镜头比较，核查切点偏移、取景和转场 / 参考来源

### video-style-learn-cn（已安装）
- 用途：视频风格学习（自研蒸馏，方法源自 ecinaro/30gc-video-editing，MIT）：从 2–3 条参考片量出剪法（切分频率、平均镜头时长、音量、字幕、景别、转场），写成风格档案再剪用户视频；喜欢/不喜欢笔记做反馈循环，持续更新档案。纯 Markdown 无脚本。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：视频风格学习：从参考片量出风格，再越剪越像你 / 核心规则 / 工作文件夹 / 流程 / 1. 检查与确认风格 / 2. 问风格（三问一批） / 3. 分析参考片 / 4. 剪用户的视频 / 5. 反馈循环与档案更新 / 与库内已有技能的分工

## 音画（配音/字幕/节拍）

### media-audio-beats（已安装）
- 用途：从指定音轨获取节拍、标动作和画面切点，制作卡点视频。
- 出处：https://github.com/OpenMontageInc/OpenMontage
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于从指定音轨获取节拍、标动作和画面切点，制作卡点视频 / 参考来源

### media-audio-source-track（已安装）
- 用途：保留原配乐或从原片抽取指定音轨，做精确复制和比对。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于保留原配乐或从原片抽取指定音轨，做精确复制和比对 / 参考来源

### media-transcript-captions（已安装）
- 用途：音频转写、校对、字幕分句、多人和时间对齐、SRT 和 VTT 导出。
- 出处：https://github.com/openai/whisper
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于音频转写、校对、字幕分句、多人和时间对齐、SRT 和 VTT 导出 / 参考来源

### subtitle-tools（实际跑通）
- 用途：本地字幕工具：SRT与WebVTT转换、检查、移轴、合并拆分，零依赖脚本。
- 许可证：MIT
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- 证据（超出基础部分）：运行记录记为已实测
- SKILL.md 章节：Subtitle tools / Commands / Rules the script follows / How to use this skill well / What this skill cannot do

### voiceover-direction（已安装）
- 用途：配音导演：真人AI配音取舍、语气语速停顿指导、口播表演、直播声音。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：配音导演 / 真人 vs AI 取舍 / 表演三变量 / 口播稿导演检查 / 直播声音链路 / 诊断顺序 / 打法卡字段

### audio-mixing-mastering（已安装）
- 用途：给生成好的视频、广告、播客做混音和母带：不挑工具，只管出成品音质。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Audio Mixing and Mastering Direction / Start with the audio contract / Evidence categories / Bundled loudness measurement tool / Session prep / Balance and hierarchy / Dialogue and voice treatment / Music treatment / Sound effects and ambience / EQ, compression, reverb, and limiting

### music-video-production（已安装）
- 用途：做 MV、歌词视频、视觉化视频、舞蹈视频的完整流程，覆盖编导到交付。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Music Video Production / Ground rules / Intake / Choose the concept route / Build the song map / Script, treatment, and shot list / Performance and choreography direction / Lyric and on-screen text / Generated-video prompt translation / Edit rhythm

### video-audio-stack（已安装）
- 用途：给 Remotion 营销视频配三层音：音乐底、转场冲击、界面触感音，按帧调音量。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Video Audio Stack / Where the music and SFX come from / Music bed / SFX cues / Silence is a design choice, not a gap / Timing a one-shot to the picture / Revising audio without re-rendering the video / Validating a music track BEFORE you cut to it / Fit the cut to the track (or the track to the cut) / Licensing

## 提示词库

### ai-video-prompts（已安装）
- 用途：545 条真实爆款 AI 视频提示词库，按模型和类别查，照着改就能用。
- 出处：https://github.com/yihui-dev/awesome-opus5-5-videos
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：AI Video Prompts / What's inside / Layout / How to use / Model notes / Attribution

### awesome-claude-video-prompts（已安装）
- 用途：带可播放成片的视频提示词案例库，每个提示词都有出处和原作者。
- 许可证：CC BY 4.0（顶层 LICENSE）——使用案例保留作者与来源链接
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Awesome Muse Video Prompts (case library) / What it is / Six workflow groups / How to use / Rules

### seedance-prompt-library（已安装）
- 用途：Seedance提示词模板库法：风格模板库（138KB，真实高热案例提炼）+选型规则（LearnPrompt/awesome-seedance，MIT；只作提示词方法）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Seedance Prompt Library / Workflow / Language / Notes

### layman-prompt-library（实际跑通）
- 用途：把用户的大白话翻译成结构化作图提示词：先锁定主体、场景、风格、版式、文字三级、颜色、留白。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：真实作图生产中使用（大白话转结构化提示词）
- SKILL.md 章节：小白自然语言 → 图片提示词库 / 总规则 / 大白话翻译表 / 风格 / 美感 / 文字 / 文案 / 食物 / 菜品 / 一致性 / 用户只说一句话时 / 常用提示词模板（直接套用，再填空） / 极简食物海报（竖版）

### ai-image-prompting（已安装）
- 用途：写结构化的 AI 作图提示词：主体、风格、构图、技术参数，再迭代优化。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Overview / When to use / Core concepts / Practical workflow / Common pitfalls

### prompt-master（已安装）
- 用途：给指定 AI 工具写、修、改提示词，用户明确说要才启动。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：PRIMACY ZONE — Identity, Hard Rules, Output Lock / MIDDLE ZONE — Execution Logic, Tool Routing, Diagnostics / Intent Extraction / Tool Routing / Model Recency Gate / Credential Safety / Input Sanitization -- Pasted Prompts / Diagnostic Checklist / Memory Block / Context (carry forward)

### short-drama-video-prompts（已安装）
- 用途：短剧视频与配乐提示词法：分模型提示词指南（Kling 4.0 / Magi-2 / MiniMax H3 / Seedance 2.0/2.5 / Wan 3.0 / HappyWan）+ 镜头音频连续性、表演动作时序、模型与交付档案（zenstory-ai/drama-skills，MIT；只作提示词方法）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：短剧视频与配乐提示词 / 快速开始 / 模式选择（正式项目 vs 轻量起草） / 入口与边界 / 工作流 / 提示词核心要求 / 配乐提示词与下游衔接 / 按需参考

### ecommerce-video-prompt-templates（已安装）
- 用途：电商带货短视频 AI 提示词模板库：45 品类 × 7 种爆款结构约 285 个中文提示词，附爆款二创三档策略与五级质检；视频生成走宿主自带视频工具（Yf040528/video-recreation-skill 方法，MIT；SKILL.md 自写 + prompts/ 原文，FrameFlow API 适配器面已剔；交叉并行 1qk 电商二十二轮补登记）
- 许可证：未知
- 依赖/费用：FrameFlow API 适配器面已剔；视频生成走宿主自带视频工具
- SKILL.md 章节：电商带货视频提示词模板库 / 模板在哪里 / 7 种爆款结构（先定结构，再进品类） / 使用步骤 / 爆款二创三档（照爆款翻拍时用） / 一致性锚点（多镜头不换脸、不换产品） / 五级质检（生成后逐级过，不过就阻断） / 与已装件的分工 / 硬规则
