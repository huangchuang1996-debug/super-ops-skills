# 重点技能明细（三）：后期、审片质检、设计、营销与内容

2026-12-13 登记快照（Codex 交接）。每条位置均为 `~/workspace/custom-skills/<技能名>/SKILL.md`；证据基础均为 skill-router catalog 登记 + 磁盘目录核对 + SKILL.md 存在，下只记超出此基础的证据。速览见同目录 `focus-90.md`。登记时未逐一运行验证全部条目；未标「实际跑通」者为已安装未必跑过，引用标未验证。许可证字段为「未知」者，即使用途里写了上游 MIT/Apache 也未核实，复用前核许可证。含本地脚本者运行前先审。

## 后期（剪辑/调色/合成）

### ffmpeg-skill（实际跑通）
- 用途：本地 FFmpeg 剪视频音频：裁剪、拼接、变速、加字幕、调音量、转格式、按平台导出。
- 出处：https://github.com/kajisho5/color-grading-skill
- 许可证：MIT
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- 证据（超出基础部分）：2026-12-11盘点记为可独立运行，本地实测可运行
- SKILL.md 章节：ffmpeg-skill / Quick start / Workflow (in this order) / Before you run anything: what to ask, what to assume / What this skill does and does not decide / Report format / Request → script / Things that look right but are wrong / References

### editing-montage（已安装）
- 用途：剪辑与蒙太奇导演法：545 行，结构、选镜、连续性、J/L 切、匹配切、节奏、踩点、平台时长、AI 生成素材的来源与质检（附 Yale/W3C/Netflix/YouTube/TikTok 引用来源）（calesthio/generative-media-skills，MIT；纯方法）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Editing and montage direction / Evidence classes to keep separate / Start by defining the edit promise / The edit decision ladder / Build the story spine before the timeline / Shot selection: assign function, then choose / Continuity editing for generated and mixed media / Montage theory for production use / Rhythm and pacing / J-cuts, L-cuts, and sound bridges

### video-edit（已安装）
- 用途：口播/教程/讲解视频剪辑法：按词精准剪切、去重拍与停顿、字幕锁定动效卡片、响度处理、帧精确渲染（YildizDikme/claude-video-edit，MIT；脚本未随装，抽查transcribe.py为本地faster-whisper/whisperkit离线tokenizer可避免联网，无API密钥；reference与shorts模板未随装）。
- 许可证：未知
- 依赖/费用：脚本未随装，reference 与 shorts 模板未随装；无 API 密钥
- SKILL.md 章节：Video edit / Read first: what you can and cannot do / Two different jobs: decide which one first / Reels and Shorts from a long video / Paths / First run: get to know the creator / Every project: ask / Video types / Creative direction / The workflow

### media-shot-assembly（已安装）
- 用途：FFmpeg 合片、帧率和画幅统一、转场、时长和同步校验。
- 出处：https://github.com/masonmosen/muse-video-prompt-skill
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于 FFmpeg 合片、帧率和画幅统一、转场、时长和同步校验 / 参考来源

### media-repair（已安装）
- 用途：本地诊断修复打不开或损坏的音视频图片：先诊断后修复，永不碰原件，只写新文件，需 ffmpeg 与 ffprobe。
- 出处：https://github.com/romualdoag/romualdoag-public-skills
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Media repair / Golden rules (non-negotiable) / Workflow / 0. Prerequisites / 1. Safe copy / 2. Diagnose (read-only) / 3. Repair / 4. Verify (required before claiming success) / 5. Metadata / 6. Report to the user

### color-grading-finishing（已安装）
- 用途：调色与成片法：色彩分级、风格化调色与交付前精修的导演级方法（calesthio/generative-media-skills 之 production/post-production，MIT；纯方法）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Color grading and finishing direction / Start by separating the job / State evidence quality in your output / Decide the color-management path before grading / Make a grading brief before touching controls / Correction workflow / Shot matching for generated and mixed-source edits / Skin, product, brand, and claim-sensitive color / Look development / LUTs and transforms

### cinema-colorist（已安装）
- 用途：电影级调色：达芬奇14节点树、Premiere Lumetri，逐场景调色给真实参数。
- 许可证：MIT
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：CinemaColorist — color grading cinematográfico cena a cena / Como rodar os scripts / Workflow (siga na ordem) / 2. Organização do projeto / 3. Análise da referência (e do material) / 4. LUT a partir da referência (quando pedirem um .cube) / 5. Grading cena a cena no programa / 6. Entrega / Sempre / Nunca

### remotion-render（已安装）
- 用途：导出 Remotion 视频、静帧或可编辑时间线。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：General rendering strategy / Passing input props / License key / Transparent videos / OpenTimelineIO export (optional)

### long-video-clipper（实际跑通）
- 用途：长视频切片流水线：场景切分、四维高光打分、竖屏裁切、ASS 字幕、品牌角标。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：2026-12-11盘点记为已内化
- SKILL.md 章节：长视频切片流水线（long-video-clipper） / 触发 / 输入 / 步骤 / 1. 摸底与分场 / 2. 转写稿四维打分（0–99） / 3. 切段与竖屏化（9:16） / 4. 字幕（ASS 动画字幕） / 5. 品牌角标与收尾 / 输出格式

### transcript-rough-cut（实际跑通）
- 用途：文本粗剪清理：时间戳逐字稿标删、ffmpeg 切拼、响度归一、字幕烧录。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：2026-12-11盘点记为已内化
- SKILL.md 章节：文本粗剪清理（transcript-rough-cut） / 触发 / 输入 / 步骤 / 1. 在文本上标删除区间 / 2. ffmpeg 按标记剪切拼接 / 3. 声音处理 / 4. 字幕烧录 / 输出格式 / 硬规则

## 审片与质检

### media-video-qc（已安装）
- 用途：视频成片的完整解码、关键动作复看、镜头接点检查、音轨比对和现场交付。
- 出处：https://github.com/masonmosen/muse-video-prompt-skill
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：用于视频成片的完整解码、关键动作复看、镜头接点检查、音轨比对和现场交付 / 参考来源

### media-critique（已安装）
- 用途：投放复核：只在用户明确要求时，逐条核查审计/计划/报告结论的证据（事实依据、样本可读性、窗口内变化、平台自认功劳、同口径比较、标签诚实、修复对因），只返回会改变决策的弱点（SeePm/paid-skills之media-critique自写中文蒸馏，Apache-2.0）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：投放复核 media-critique / 逐条结论核查 / 再查缺了什么 / 输出 / 分工 / 来源

### video-comparison-review-cn（已安装）
- 用途：多视频好坏对比复盘：按核心指标分好组/差组，同一套标签逐维算占比差异（只认 ≥15 个百分点的差异），沉淀黄金结构骨架与可复拍模板；数据只用用户自备文件/表格/链接与本地抽帧（zhengzhentao86/doubao-video-comparison 方法，MIT；自写中文蒸馏版，蝉妈妈 API 与抖店罗盘采集面已剔；交叉并行 1qk 电商二十二轮补登记）
- 许可证：未知
- 依赖/费用：蝉妈妈 API 与抖店罗盘采集面已剔；数据只用用户自备材料与本地抽帧
- SKILL.md 章节：多视频对比复盘 / 第一原则：先定模式，再动手 / 第 1 步：口径确认与样本盘点（必做，别跳） / 第 2 步：采集与分组（只用用户自备材料） / 第 3 步：拆解打标（三条路径，按材料选） / 路径 1：逐秒抽帧（模式一的地基，永远保留） / 第 4 步：逐维统计对比（核心） / 第 5 步：沉淀内容模板 / 第 6 步：出复盘报告（模板先行） / 模式三：双轨对照（自家 vs 大盘，价值最高的玩法）

### media-publish-check（已安装）
- 用途：自媒体发布审核：抖音/小红书/视频号/快手发布前合规审核、法律基线、风险分类、标注库、平台增量规则与直播带货审查（XshuiAi/media-publish-check，MIT）。
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Media Publish Check｜自媒体发布审核 / 个人账号记忆与复盘（可选、本地） / 直接开始 / 1. 确认证据范围 / 2. 先做通用安全门 / 3. 按场景加载专项规则 / 4. 判断声明与权利 / 5. 做目标平台增量审核 / 6. 处理其他平台名称 / 7. 定级并决定能否直接发

### video-de-ai-realism（已安装）
- 用途：视频去AI感：UGC三档、生成端真实摄影块、ffmpeg后期三件套、抽帧查痕迹。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：视频去 AI 感 / 触发条件 / 真实感三档（先选档，再写提示词） / 生成端：真实摄影块（写进提示词） / 后期三件套（ffmpeg 本地执行） / 抽帧查 AI 痕迹（验收程序） / 步骤 / 输出格式 / 硬规则 / 验收清单

### analyze-qianchuan-videos（已安装）
- 用途：千川视频成交模型拆解：钩子/说服链/成交模型/跑量条件/复刻策略/合规风险，无投放数据不宣称因果，关键帧只证画面不证口播事实（MIT纯MD；脚本/ffmpeg未装）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 局限：描述含未装/未运行/禁用面，见用途。
- SKILL.md 章节：千川视频成交模型拆解 / 开始前 / 工作流 / 强制规则 / WorkBuddy 兼容约定 / 完成标准

## 设计

### ui-ux-pro-max（已安装）
- 用途：UI/UX 设计智能（nextlevelbuilder，MIT）：194 行业推理规则、80 风格、194 配色、74 字体组合，本地脚本生成设计系统，无 API。
- 许可证：未知
- 依赖/费用：无 API；含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：UI/UX Pro Max - Design Intelligence / When to Apply / Rule Categories by Priority / Running the search tool / Workflow / Query Contract / Step 1: Analyze User Requirements / Step 2b: Persist Design System (Master + Overrides Pattern) / Step 2b-tokens: Export Design Tokens / Step 2c: Design Dials (optional)

### canvas-design（已安装）
- 用途：先写设计哲学再出图：海报、视觉作品，出 .png 和 .pdf。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：DESIGN PHILOSOPHY CREATION / THE CRITICAL UNDERSTANDING / HOW TO GENERATE A VISUAL PHILOSOPHY / PHILOSOPHY EXAMPLES / ESSENTIAL PRINCIPLES / DEDUCING THE SUBTLE REFERENCE / CANVAS CREATION / FINAL STEP / MULTI-PAGE OPTION

### design-taste（已安装）
- 用途：从真实参考站出发做设计：定 anchor、抽真实字体字阶色彩、克隆对照、写 BRAND.md；MCP 面已删，参考站走用户链接与本地浏览，抽样式脚本需 Playwright，未运行。
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- 局限：描述含未装/未运行/禁用面，见用途。
- SKILL.md 章节：Design taste / 1. Find the inspiration, and check in / 2. Extract the design system / 3. Clone it / 4. Make it theirs / 5. Write the brand standard / 6. Show it, then go further / Pieces / Words the person can use

### design（已安装）
- 用途：综合设计技能（ui-ux-pro-max 同仓，MIT）；logo 生成脚本含网络请求，未审查不运行。
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- 局限：描述含未装/未运行/禁用面，见用途。
- SKILL.md 章节：Design / When to Use / Sub-skill Routing / Script Paths / Logo Design (Built-in) / Logo: Generate Design Brief / Logo: Search Styles/Colors/Industries / Logo: Generate with AI / CIP Design (Built-in) / CIP: Generate Brief

### brand（已安装）
- 用途：品牌技能（ui-ux-pro-max 同仓，MIT）。
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Brand / When to Use / Script Paths / Quick Start / Brand Sync Workflow / 1. Edit docs/brand-guidelines.md (or use /brand update) / 2. Sync to design tokens / 3. Verify / Subcommands / References

### banner-design（已安装）
- 用途：横幅设计技能（ui-ux-pro-max 同仓，MIT）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Banner Design - Multi-Format Creative Banner System / When to Activate / Available Resources / Workflow / Step 1: Gather Requirements (AskUserQuestion) / Step 2: Research & Art Direction / Step 3: Design & Generate Options / Step 4: Export Banners to Images / Step 5: Present Options & Iterate / Banner Size Quick Reference

### slides（已安装）
- 用途：幻灯片设计技能（ui-ux-pro-max 同仓，MIT）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Slides / When to Use / Subcommands / Script Paths / References (Knowledge Base) / Routing

### apple-hig-review（实际跑通）
- 用途：按苹果 HIG 123 页规范复查 UI：无障碍、字体、配色、间距、导航、组件、深色模式与 Liquid Glass，逐条引用规范出处，可翻译成 Flutter/React Native/Electron 改法。
- 许可证：未知
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- 证据（超出基础部分）：2026-12-12本地只读脚本冒烟通过（contrast/check-refs）
- 局限：HIG 原文版权属苹果，只作内部复查引用，不对外再分发
- SKILL.md 章节：Apple Design Skill / Modes at a glance / The references / Always load / Load by what is on screen / Every page, by Apple's section / Apple's design principles / Review process / Step 1: Establish context / Step 2: Load references

## 营销与内容

### douyin-operator（已安装）
- 用途：抖音操盘手：七维画像+决策路由+全域/乘方投放、星选素材、直播操盘、货架流量SOP（Huangxxuan，MIT纯MD，规则待官方核）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：抖音操盘手 · douyin-operator / 1. 身份定义 / 2. 触发与决策路由 / 3. 核心工作流 / 3.1 切换操盘手视角（每次触发执行） / Phase 1: 战略层 / 3.2 战略规划（v2.8.0 新增·战略层 SOP） / Phase 2: 定位层 / 3.3 0-1 起号定位（v2.6.0 新增·前置操盘层 SOP·定位部分） / 3.4 产品分析与卖点提炼（v2.6.0 新增·前置操盘层 SOP）

### local-store-short-video（已安装）
- 用途：同城门店短视频：门店档案到选题诊断、15-90 秒三段分镜、POI 团购自查。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：同城门店短视频（local-store-short-video） / 触发条件 / 输入（缺项先标注，不猜） / 第一步：建门店档案（一店一档，先档案后选题） / 第二步：选题诊断 / 第三步：15–90 秒分镜 / 第四步：竞品拆解（仅限用户提供的材料） / 第五步：发布前自查（同城门店版） / 输出格式 / 硬规则

### ad-creative-video（已安装）
- 用途：广告视频模板批量变体（iart，MIT）。
- 许可证：MIT
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Ad Creative Video / When to use / The two rules that make variants worth running / Ad anatomy (15–30s) / Hook taxonomy (the field you vary most) / Data-driven template (everything is a prop) / 1 template × CSV = N variants / Multi-aspect export / Output checklist / Deliver & verify (rendered stills → MP4)

### viral-post-teardown（已安装）
- 用途：爆文拆解与选题分析层：用户供截图导出，拆解卡、赞粉比、竞品台账、选题评分，不抓取。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：爆文拆解 / 选题分析层（viral-post-teardown） / 触发条件 / 边界（先说清，再干活） / 输入 / 一、拆解卡（一帖一卡） / 二、赞粉比读法（点赞与粉丝量关系） / 三、竞品台账 / 四、选题 / 标题评分量表 / 五、工作例：循环家 1,082 条笔记库 / 输出格式

### material-license-check（已安装）
- 用途：素材授权核查站与凭证台账：白名单、逐条标签、剪映商用红线、字体黑名单、发布前清单。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：素材授权核查站 + 凭证台账（material-license-check） / 触发 / 输入 / 白名单来源（优先从这里找） / 逐项标签核查（下载前必看素材页原文） / 红线（碰到直接停，换方案） / 步骤 / 凭证台账格式（每个项目一份，随项目文件夹存） / 输出格式 / 硬规则

### image-rights-checker（已安装）
- 用途：单图权利清查：来源分类、编辑与商用边界、肖像与财产授权旗标、清查步骤。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Image Rights Checker / What This Skill Does / When To Use This Skill / What You Need To Provide / How the Assistant Approaches This / Output Format / Quality Criteria / Example / Input / Output
