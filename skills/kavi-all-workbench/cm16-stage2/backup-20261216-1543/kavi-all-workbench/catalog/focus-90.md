# 重点技能方法速览（90 个，2026-12-13 登记）

2026-12-13 Codex 交接时只读现有目录与记录整理：未重新研究、未安装、未执行代码包、未生成视频，方法要点取自目录登记用途与各 SKILL.md 章节标题、未整段复制第三方原文；已剔除客户/账号/私密数据、凭据、评测材料与可执行文件。这是当时选出的 90 个重点技能的快照，不是当前技能库全量；查当前已装技能用本技能根目录下的 `catalog/installed.tsv` 或 `scripts/search_catalog.py`，最多先看三个候选，读命中的 `SKILL.md` 再执行。

读法：● = 实际跑通（有实测/生产记录，90 个中 15 个）；○ = 已安装（装入技能库未必跑过、未逐一运行验证，引用时标未验证）。每条位置均为 `~/workspace/custom-skills/<技能名>/SKILL.md`，完整方法在那里，本页只给路由速览。登记时未逐一运行验证全部条目，● 只表示有实测/生产记录。登记证据基础均为 skill-router catalog 登记 + 磁盘目录核对 + SKILL.md 存在，超出部分的证据（哪次生产用过等）在明细文件。许可证字段多为「未知」：即使用途里写了上游 MIT/Apache 也未核实，复用前核许可证；含本地脚本的技能运行前先审脚本。登记当时已安装 1,597 个自定义技能、有实测/生产记录的只有约 20 个，其余是方法文档储备——此数为 2026-12-13 口径，不代表当前总数。

## 先说缺口（对创作专家团最重要）

- **动作迁移**：无名为动作迁移的独立技能。最接近 media-motion-reference（判断能否沿用真实舞段运动轨迹）+ media-dance-choreography（脚步/重心/节拍复核）。真正的视频驱动动作迁移依赖生成模型输入能力，静帧不能冒充视频驱动。
- **白模/previz**：无白模专名技能。storyboard-animatic（静帧粗剪先审节奏）+ storyboard-previsualization + threejs-animation/device-3d-stage 是现成替代组合，未验证等效于三维白模预演。
- **角色一致性**：无单一锁定方案。character-refs + dramake-character-bible + identity-elements-ledger 是参考图与身份要素台账组合，生成端仍不保证锁脸（真实生产已多次出现换脸/左右互换）。
- **音画同步/口型**：口型只散见于多个技能的提示词约束，无独立口型同步技能；字幕与节拍有 subtitle-tools（已实测）、media-audio-beats。

## 能力路由（先看这一层，7）

- ● **skill-router**：技能总入口，用户说大白话先查总目录匹配，成套任务按 workflows 工作流链串联；日常路由与 catalog 三数对齐维护中在用。
- ● **media-production-router**：媒体生产总入口（视频/音频/图片生产、修改、参考复刻、素材整理、成片验收），先写交付口径再分流。
- ○ **muse-active-learning**：卡住/结果不符/准备降标准时先查记忆与方法库，无适用方法再脱敏搜索、核许可权限费用后试用；满意方法记入 `~/memory/方法.md`，用满 5 次且改进 2 次才提议升级为独立 skill。本地适配：已授权 no-API 范围直接推进不逐次确认。纯文档。
- ● **awesome-muse-skills**：技能目录索引（本地快照 2026-12-12，901 原创 + 2,560 导入条目可搜）；候选须读原文、核许可证（导入层 1,562 条无许可证字段）/no-API/与本地重复后逐个装，禁止整库批量安装；索引条数不等于已装数。2026-12-12 用它筛 77 个候选装 9 件。
- ○ **remotion-best-practices**：Remotion 全套技能总路由，写 Remotion 视频先走它分流。许可证待补核：上游 remotion-dev/skills 无 LICENSE，技能文本许可未明示，不推定。
- ○ **seedance-video-director**：Seedance 2.5 导演法，TVC/Vlog/短片三模式、15/30 秒与自定义时长、3 条创意路线、首 3 秒钩子、九宫格/直出双方式、配音唯一事实源、交付质检，附 32 个 references；只作提示词与导演方法。
- ○ **short-drama-production**：短剧制作总控，production.json 状态机 + 阶段路由 + 审批 + 质检；调用付费视频/音频 API 的脚本未装，只留方法与引用文档。

## AI 视频生成与导演（9）

- ● **muse-video-prompt-skill**：Muse 内置视频生成的提示词工作流，六段式提示词 → 分段生成 → 拼接 → 抽帧检查。已知缺陷：单段约 10 秒 720p/24fps、脸部不锁定、文字易乱码。
- ○ **muse-video-skill**：虚拟剧组做视频策划（创意、分镜、美术方向、拍摄方案），先策划再动手。含本地脚本。
- ○ **cinematic-shot-direction**：把故事意图翻译成镜头语言：景别、焦距、机位、覆盖方案。
- ○ **video-shotcraft**：给产品视频挑镜头，150 个镜头示例 + 124 张镜头卡，配 Remotion 实拍页面、卡点同步。
- ○ **video-prompt-model-adapter**：同一分镜改写 Veo/Kling/Runway/Seedance 提示公式，默认仍走 Muse 内置。
- ○ **precise-video-description**：用无歧义语言描述画面、动作、镜头与时序，供提示词与分镜复用。纯方法。
- ○ **digital-human-koubo-director**：数字人口播的适用边界、选型、脚本适配、五步制作、AIGC 标识、验收清单。自写方法件，无脚本无 API；形象与声音须本人书面授权，不用公众人物克隆，不冒充真人直播互动。
- ○ **seedance-dance**：即梦跳舞视频法，最小输入 + 缺字段处理 + 方案卡 + 人设匹配 + 写作硬规则 + 批量模式。
- ○ **seedance-fashion-lookbook**：Seedance 时尚 lookbook 提示词法，56 个真实案例锚点，一人一造型多场景；只作提示词方法。

## 动作迁移与角色一致性（10）

- ● **media-motion-reference**：判断能否沿用真实舞段运动轨迹，以及只有文字和静帧时如何测试舞蹈。舞蹈生产复核中用过。
- ● **media-dance-choreography**：生成或复核舞蹈视频的脚步、重心、节拍和可见动作。舞蹈生产复核中用过。
- ○ **motion-from-reference**：逐帧测量参考片，提炼运动语法，不凭感觉模仿。
- ○ **character-design-continuity**：生成图片/视频的角色设计与一致性：创建、保留、修改、质检同一角色。
- ○ **character-refs**：角色参考图方法（intake 问诊 + 模型选型 + 提示词 + 资产 schema）。脚本层未装——它读 OPENAI_API_KEY 调 OpenAI 出图 API，出图用 Muse 自带图像能力。
- ○ **dramake-character-bible**：短剧角色/道具/声音圣经 + 参考依赖图。纯方法 + 模板。
- ○ **identity-elements-ledger**：身份档案与 Elements 台账：角色卡、逐字锁定、漂移清单、首帧锁、抽帧比脸质检。
- ○ **2d-character-rig-animation**：可复用的分层 2D 角色骨架：SVG 层级、关节点、正逆运动学、姿态和表情库。
- ○ **emotion-performance-director**：把抽象情绪、台词与潜台词转成按时间展开的微表演提示词（说前/说中/说后三拍）；该批仅装此 1 个子 skill。
- ○ **performance-direction**：把表演意图转成可执行的动作、节奏、视线与情绪层次，附证据标签。纯方法。

## 分镜、白模与三维（10）

- ○ **storyboard-previsualization**：短片/广告/社媒视频分镜和预演，从脚本到画面先排一遍。
- ● **storyboard-animatic**：镜头表、锁定参考批量关键帧、静帧粗剪先审节奏再逐镜生成。2026-12-11 盘点记为已内化（自研并入生产）。
- ○ **short-drama-storyboard**：短剧分镜与首尾帧提示词，正式项目/轻量起草双模式，附走位、打戏、关键帧参考。
- ○ **dramake-storyboard**：短剧双时间尺度分镜，空间走位 + 提示词编译器。纯方法 + 模板。
- ○ **novel-storyboard**：短剧分镜 + 首尾帧与 H3/Seedance 提示词；脚本仅 node stdlib，运行前先审。
- ○ **demo-clip-storyboard**：20 秒演示片分镜，前两秒钩子、按秒分镜表、录制清单、字幕、发帖文案、导出规格；末尾浏览器推广行已删。
- ○ **device-3d-stage**：把真实 3D 设备（手机、电脑、手表）放进 Remotion 画面，屏幕播真实产品录像。许可证待补核。
- ○ **threejs-animation**：Three.js 3D 主视觉、WebGL 背景、GLTF 动画播放和交叉淡化。
- ○ **zach-3d-films**：别名入口 → zach-d-films，路由勿双命中；three.js 全代码做 3D 卡通「假如」解说短片（竖屏）。
- ○ **breakdown**：3D 拆解动画，产品在暗色影棚背景里逐层拆开。许可证待补核，含本地脚本。

## 镜头复刻与参考反推（8）

- ○ **media-reference-video**：分析原片、反推镜头、比对复刻、确认舞步及音乐和剪辑时点。
- ● **reference_faithful_short_video**：先锁定参考片时长、尺寸、帧数、风格再生成；先做一条样片等用户点头，验帧数和定格字幕。菜品 GIF 等参考复刻生产中用过。
- ● **reference_faithful_still_image**：锁定原图环境人物产品不变，只改允许清单，先出样张再批量。产品替换图生产中用过。
- ○ **moodreel**：拿参考片逐镜比对节奏和配色，按参考风格渲染新片并回测复刻相似度。顶层 MIT，但 kit/3dcv 子目录含 CC BY-NC 素材，非商用限制仅限该子目录；含本地脚本。
- ○ **video-ad-reverse-engineer**：竞品视频广告反推成可复用模板（12 种格式 + 10 类钩子 + 七步框架）。Creatify API 复刻整节与厂商链接已剔除；extract_frames.py 已审为本地 only，需自备 opencv + Pillow。
- ○ **qisi-video-remix**：参考视频创意改编，叙事迁移 → 剧本、造型、分镜表、分段提示词；不提供下载器、转写模型或生成服务；分段上限须用户选 15 秒或 30 秒，无法确认的台词/转折记未知不填造。纯方法无脚本。
- ○ **media-shot-measurement**：同源片与改版逐镜头比较，核查切点偏移、取景和转场。
- ○ **video-style-learn-cn**：从 2–3 条参考片量出剪法（切分频率、平均镜头时长、音量、字幕、景别、转场）写成风格档案再剪，喜欢/不喜欢笔记做反馈循环。纯 Markdown 无脚本。

## 音画：配音/字幕/节拍（8）

- ○ **media-audio-beats**：从指定音轨获取节拍、标动作和画面切点，制作卡点视频。
- ○ **media-audio-source-track**：保留原配乐或从原片抽取指定音轨，做精确复制和比对。
- ○ **media-transcript-captions**：音频转写、校对、字幕分句、多人和时间对齐、SRT/VTT 导出。
- ● **subtitle-tools**：本地字幕工具，SRT 与 WebVTT 转换、检查、移轴、合并拆分，零依赖脚本；运行记录记为已实测。
- ○ **voiceover-direction**：配音导演，真人/AI 取舍、语气语速停顿指导、口播表演、直播声音。
- ○ **audio-mixing-mastering**：给视频、广告、播客做混音和母带，不挑工具，只管成品音质。
- ○ **music-video-production**：MV、歌词视频、视觉化视频、舞蹈视频的完整流程，编导到交付。
- ○ **video-audio-stack**：Remotion 营销视频三层音（音乐底、转场冲击、界面触感音），按帧调音量。

## 提示词库（8）

- ○ **ai-video-prompts**：545 条真实爆款 AI 视频提示词库，按模型和类别查。
- ○ **awesome-claude-video-prompts**：带可播放成片的视频提示词案例库，每条有出处和原作者；CC BY 4.0，使用案例保留作者与来源链接。含本地脚本。
- ○ **seedance-prompt-library**：Seedance 风格模板库（138KB，真实高热案例提炼）+ 选型规则；只作提示词方法。
- ● **layman-prompt-library**：把用户大白话翻译成结构化作图提示词，先锁定主体、场景、风格、版式、文字三级、颜色、留白。真实作图生产中在用。
- ○ **ai-image-prompting**：结构化 AI 作图提示词（主体、风格、构图、技术参数）再迭代优化。
- ○ **prompt-master**：给指定 AI 工具写、修、改提示词，用户明确说要才启动。
- ○ **short-drama-video-prompts**：短剧视频与配乐提示词，分模型指南（Kling/Magi/MiniMax H3/Seedance/Wan 等）+ 镜头音频连续性；只作提示词方法。
- ○ **ecommerce-video-prompt-templates**：电商带货短视频提示词模板，45 品类 × 7 种爆款结构约 285 个中文提示词，附二创三档与五级质检；生成走宿主自带视频工具，FrameFlow API 适配器面已剔。

## 后期：剪辑/调色/合成（10）

- ● **ffmpeg-skill**：本地 FFmpeg 裁剪、拼接、变速、加字幕、调音量、转格式、按平台导出。2026-12-11 盘点记为可独立运行、本地实测可运行。
- ○ **editing-montage**：剪辑与蒙太奇导演法（545 行）：结构、选镜、连续性、J/L 切、匹配切、节奏、踩点、平台时长、AI 素材来源与质检。纯方法。
- ○ **video-edit**：口播/教程/讲解视频剪辑，按词精准剪切、去重拍与停顿、字幕锁定动效卡片、响度、帧精确渲染；脚本未随装，reference 与 shorts 模板未随装。
- ○ **media-shot-assembly**：FFmpeg 合片、帧率和画幅统一、转场、时长和同步校验。
- ○ **media-repair**：本地诊断修复打不开或损坏的音视频图片，先诊断后修复、永不碰原件、只写新文件，需 ffmpeg 与 ffprobe。含本地脚本。
- ○ **color-grading-finishing**：调色与成片的导演级方法，色彩分级、风格化调色、交付前精修。纯方法。
- ○ **cinema-colorist**：电影级调色，达芬奇 14 节点树、Premiere Lumetri，逐场景给真实参数。含本地脚本。
- ○ **remotion-render**：导出 Remotion 视频、静帧或可编辑时间线。
- ● **long-video-clipper**：长视频切片，场景切分、四维高光打分、竖屏裁切、ASS 字幕、品牌角标。2026-12-11 盘点记为已内化。
- ● **transcript-rough-cut**：文本粗剪清理，时间戳逐字稿标删、ffmpeg 切拼、响度归一、字幕烧录。2026-12-11 盘点记为已内化。

## 审片与质检（6）

- ○ **media-video-qc**：成片完整解码、关键动作复看、镜头接点检查、音轨比对和现场交付。
- ○ **media-critique**：投放复核，只在用户明确要求时逐条核查审计/计划/报告结论的证据，只返回会改变决策的弱点。
- ○ **video-comparison-review-cn**：多视频好坏对比复盘，按核心指标分好组/差组、同标签逐维算占比差异（只认 ≥15 个百分点），沉淀黄金结构与可复拍模板；数据只用用户自备材料与本地抽帧，蝉妈妈 API 与抖店罗盘采集面已剔。
- ○ **media-publish-check**：抖音/小红书/视频号/快手发布前合规审核、法律基线、风险分类、平台增量规则与直播带货审查。含本地脚本。
- ○ **video-de-ai-realism**：视频去 AI 感，UGC 三档、生成端真实摄影块、ffmpeg 后期三件套、抽帧查痕迹。
- ○ **analyze-qianchuan-videos**：千川视频成交模型拆解（钩子/说服链/成交模型/跑量条件/复刻策略/合规风险）；无投放数据不宣称因果，关键帧只证画面不证口播事实；脚本/ffmpeg 未装。

## 设计（8）

- ○ **ui-ux-pro-max**：UI/UX 设计智能，194 行业推理规则、80 风格、194 配色、74 字体组合，本地脚本生成设计系统，无 API；脚本运行前先审。
- ○ **canvas-design**：先写设计哲学再出图，海报、视觉作品，出 .png 和 .pdf。
- ○ **design-taste**：从真实参考站出发做设计，定 anchor、抽真实字体字阶色彩、克隆对照、写 BRAND.md；MCP 面已删，抽样式脚本需 Playwright、未运行。
- ○ **design**：综合设计（ui-ux-pro-max 同仓）；logo 生成脚本含网络请求，未审查不运行。
- ○ **brand**：品牌技能（ui-ux-pro-max 同仓）。含本地脚本。
- ○ **banner-design**：横幅设计（ui-ux-pro-max 同仓）。
- ○ **slides**：幻灯片设计（ui-ux-pro-max 同仓）。
- ● **apple-hig-review**：按苹果 HIG 123 页规范复查 UI（无障碍、字体、配色、间距、导航、组件、深色模式、Liquid Glass），逐条引用出处，可翻译成 Flutter/React Native/Electron 改法。2026-12-12 本地只读脚本冒烟通过（contrast/check-refs）；HIG 原文版权属苹果，只作内部复查引用不对外再分发。

## 营销与内容（6）

- ○ **douyin-operator**：抖音操盘手，七维画像 + 决策路由 + 全域/乘方投放、星选素材、直播操盘、货架流量 SOP；纯 MD，规则待官方核。
- ○ **local-store-short-video**：同城门店短视频，门店档案到选题诊断、15–90 秒三段分镜、POI 团购自查。
- ○ **ad-creative-video**：广告视频模板批量变体。含本地脚本。
- ○ **viral-post-teardown**：爆文拆解与选题分析，用户供截图导出，拆解卡、赞粉比、竞品台账、选题评分，不抓取。
- ○ **material-license-check**：素材授权核查与凭证台账，白名单、逐条标签、剪映商用红线、字体黑名单、发布前清单。
- ○ **image-rights-checker**：单图权利清查，来源分类、编辑与商用边界、肖像与财产授权旗标。

## Detail Files

明细含每条的完整用途、出处链接、许可证字段、依赖/费用、超出基础部分的证据、未装/禁用面标记与 SKILL.md 章节骨架；选定技能后先读其本身的 `SKILL.md`，需要核对登记口径时再打开对应明细。

- `~/workspace/custom-skills/kavi-all-workbench/catalog/focus-90-detail-routing-video-motion.md` — 能力路由、AI 视频生成与导演、动作迁移与角色一致性共 26 条明细。路由入口、视频导演法、动作/角色一致性细节时用 `muse.read` 打开。
- `~/workspace/custom-skills/kavi-all-workbench/catalog/focus-90-detail-storyboard-reference-audio-prompts.md` — 分镜白模与三维、镜头复刻与参考反推、音画、提示词库共 34 条明细。分镜/previz、复刻反推、字幕配音、提示词库细节时用 `muse.read` 打开。
- `~/workspace/custom-skills/kavi-all-workbench/catalog/focus-90-detail-post-qc-design-marketing.md` — 后期、审片与质检、设计、营销与内容共 30 条明细。剪辑调色、质检合规、设计、抖音/门店营销细节时用 `muse.read` 打开。
