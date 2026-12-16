# 重点技能明细（一）：能力路由、AI视频、动作迁移与角色一致性

2026-12-13 登记快照（Codex 交接）。每条位置均为 `~/workspace/custom-skills/<技能名>/SKILL.md`；证据基础均为 skill-router catalog 登记 + 磁盘目录核对 + SKILL.md 存在，下只记超出此基础的证据。速览见同目录 `focus-90.md`。登记时未逐一运行验证全部条目；未标「实际跑通」者为已安装未必跑过，引用标未验证。许可证字段为「未知」者，即使用途里写了上游 MIT/Apache 也未核实，复用前核许可证。含本地脚本者运行前先审。

## 能力路由（先看这一层）

### skill-router（实际跑通）
- 用途：技能总入口：用户说大白话时先查总目录匹配技能，成套任务按 workflows 工作流链自动串联执行。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：日常路由与catalog三数对齐维护中使用
- SKILL.md 章节：skill-router：技能总路由 / 路由流程（每次用户提需求都走一遍） / 媒体生产 v1 入口（2026-12-03 接入） / 工作流链（自动调动） / 必须遵守的已有规矩（路由时不得绕过） / 目录维护 / 常用直达（高频需求，不用每次都翻全表）

### media-production-router（实际跑通）
- 用途：媒体生产总入口：视频、音频、图片生产、修改、参考复刻、素材整理和成片验收，先写交付口径再分流。
- 出处：https://github.com/LuoJiangYong/muse-video-skill
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：真实视频生产中使用（分流与交付口径）
- SKILL.md 章节：用于 Muse 的视频、音频、图片生产、修改、参考复刻、素材整理和成片验收 / 参考来源

### muse-active-learning（已安装）
- 用途：主动学习（shuo4476-ship-it，MIT，纯文档）：任务卡住/结果不符/准备降标准时先查记忆与方法库，没有适用方法再脱敏搜索 GitHub 等来源，核许可权限费用后试用，满意的方法记入 memory/方法.md，用满5次改进2次才提议升级为独立skill。本地适配：已授权no-API范围直接推进不逐次确认。
- 许可证：未知
- 依赖/费用：纯文档；搜索时脱敏，试用前核许可、权限与费用
- SKILL.md 章节：Muse 主动学习 / 日常流程 / 仅在达标时升级

### awesome-muse-skills（实际跑通）
- 用途：技能目录索引（aicodedecode，本地快照2026-12-12）：901原创(MIT)+2560导入条目本地可搜，按任务找候选技能；候选须读原文、核许可证(导入层1562条无许可证字段)/no-API/与本地重复后逐个装，禁止整库批量安装。索引条数不等于已装数。
- 许可证：未知
- 依赖/费用：本地索引与脚本（未逐一运行验证，运行前先审）；候选安装前核许可证、no-API 与本地重复
- 证据（超出基础部分）：2026-12-12用其索引筛查77个候选并装9件，索引搜索实际使用
- SKILL.md 章节：Awesome Muse Skills 目录索引 / 什么时候用 / 怎么查 / 候选到安装的门槛（不可跳过） / 禁止

### remotion-best-practices（已安装）
- 用途：Remotion 全套技能的总路由，写 Remotion 视频时先走它分流。
- 许可证：待补核（上游已定位 remotion-dev/skills 官方技能仓，version 4.0.547 与上游同族；该仓无 LICENSE/LICENSE.md，技能文本许可未明示，不推定）
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Preserve user changes / Creating a video / New project setup / React Markup Best Practices / Elements / Maps / Multimedia / Interactivity / Open the preview / If you are using Cursor

### seedance-video-director（已安装）
- 用途：Seedance 2.5 导演法：TVC/Vlog/短片三模式路由，15/30 秒与自定义时长、3 条创意路线、首 3 秒钩子、产品因果、九宫格/直出双生成方式、配音唯一事实源、交付质检；附 32 个 references（zero2launch/seedance-video-director，MIT；只作提示词与导演方法）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Seedance Video Director / Content Mode Router / TVC Mode / Execution Workflow / Duration Selection / 15-Second Refined Mode / 30-Second Rich Mode / Custom Duration Mode / Work Modes / Creative Proposal

### short-drama-production（已安装）
- 用途：短剧制作总控法：production.json状态机+阶段路由+审批+CompShare/H3+质检（suihe1/short-drama-production，Apache-2.0；调用付费视频/音频API的脚本未装，只留方法与引用文档）。
- 许可证：未知
- 依赖/费用：调用付费视频/音频 API 的脚本未装，只留方法与引用文档
- 局限：描述含未装/未运行/禁用面，见用途。
- SKILL.md 章节：Short Drama Production / 按需读取 / 核心规则 / 生产流程 / 核心命令 / 可选执行适配器 / 边界

## AI视频生成与导演

### muse-video-prompt-skill（实际跑通）
- 用途：专给 Muse 内置视频生成的提示词工作流：六段式提示词 → 分段生成 → 拼接 → 抽帧检查。
- 许可证：MIT
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- 证据（超出基础部分）：多支真实视频分段生成中使用；已知缺陷：单段约10秒720p/24fps、脸部不锁定、文字易乱码
- SKILL.md 章节：Muse Video Studio — 内置视频实战工作流 / Purpose / Workflow / 相关 Skills / Output Contract / Operating Rules

### muse-video-skill（已安装）
- 用途：虚拟剧组做视频策划：创意、分镜、美术方向、拍摄方案，先策划再动手。
- 许可证：MIT
- 依赖/费用：含本地脚本（未逐一运行验证，运行前先审）
- SKILL.md 章节：Muse Video — AI 视频前期策划引擎 / 路由决策树 / 管线激活 / Default Pipeline（8 阶段 + 1 预留，完整创作） / Fast-Track Pipeline（简化版） / 案例引用 / 导出格式 / 下游对接 / INDEX.md 自动化 / 产出验证

### cinematic-shot-direction（已安装）
- 用途：把故事意图翻译成镜头语言：景别、焦距、机位和覆盖方案。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Direct cinematic shots as editorial decisions / Begin with the dramatic job / Build the frame from relationships / Choose shot size by information, not prestige / Separate distance, height, and angle / Use lens and perspective correctly / Choreograph movement and blocking together / Preserve screen direction and editorial continuity / Design coverage around beats, not insurance / Write a generative production shot specification

### video-shotcraft（已安装）
- 用途：给产品视频挑镜头：150 个镜头示例和 124 张镜头卡，配 Remotion 实拍页面、卡点同步。
- 出处：https://github.com/remotion-dev/remotion
- 许可证：Apache-2.0
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：video-shotcraft：电影感产品视频制作 / 调用时先判断任务范围 / 四种用法 / 自主自由创作与共同创作的边界 / 核心理念 / 工作流 / 交付收尾（所有模式共用） / 何时读哪个文件 / 资产使用方式

### video-prompt-model-adapter（已安装）
- 用途：多模型视频提示适配表：同一分镜改写 Veo/Kling/Runway/Seedance 公式，默认仍走 Muse 内置。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：多模型视频提示适配表 / 触发条件 / 输入 / 核心原则 / 各模型公式 / Muse 内置（默认基线） / Veo（五段式 + 音频单列） / Kling（主体 + 运动 + 场景） / Runway（图生视频：只写运动） / Seedance（编号分镜 + 输入角色分工）

### precise-video-description（已安装）
- 用途：精确视频描述法：用无歧义的语言描述画面、动作、镜头与时序，供提示词与分镜复用（calesthio/generative-media-skills，MIT；纯方法）。
- 出处：https://github.com/chancharikmitra/CHAI
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Precise video description / Evidence stance / Define the description contract / Describe five distinct aspects / Subject / Scene / Motion / Spatial / Camera / Observe before composing prose

### digital-human-koubo-director（已安装）
- 用途：数字人口播导演法：适用边界、选型、脚本适配、五步制作、AIGC 标识与身份说明、验收清单（自写方法件，无上游来源；纯方法无脚本无 API；形象与声音须本人书面授权，不用公众人物克隆，不冒充真人直播互动）。
- 许可证：未知
- 依赖/费用：纯方法，无脚本无 API
- SKILL.md 章节：数字人口播导演法 / 什么时候用数字人，什么时候必须真人 / 1. 选型：先定用途，再定形象 / 2. 脚本适配：把真人口播稿改成数字人能念的稿 / 3. 制作流程：五步走 / 4. 画面与声音规范 / 5. 披露与合规：必须做的三件事 / 6. 验收清单（不过不发） / 7. 复用与迭代 / 与已装技能的配合

### seedance-dance（已安装）
- 用途：即梦跳舞视频法：最小输入 + 缺字段处理 + 方案卡 + 人设匹配原则 + 写作硬规则 + 批量模式（11Yuxuanyang/seedance-viral-forge 之跳舞，MIT；与热梗/通用场景同套基线）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：跳舞 / 目标 / 最小输入 / 缺字段处理 / 默认流程 / 方案卡格式 / 人设匹配原则 / 最终输出格式 / 写作硬规则 / 批量模式

### seedance-fashion-lookbook（已安装）
- 用途：Seedance时尚lookbook提示词法：56个真实案例锚点，一人一造型多场景（LearnPrompt/awesome-seedance，MIT；只作提示词方法）。
- 出处：https://github.com/LearnPrompt/awesome-seedance
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Fashion lookbook and portrait film · 时尚 lookbook 与人像写真片 / Use when / Workflow / Guidance (from the cases) / Pitfalls / Language / 中文：时尚 lookbook 与人像写真片 / Copy-ready lead-in / 可复制引导语 / Notes

## 动作迁移与角色一致性

### media-motion-reference（实际跑通）
- 用途：判断能否沿用真实舞段的运动轨迹，以及只有文字和静帧时如何测试舞蹈。
- 出处：https://github.com/heygen-com/hyperframes
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：舞蹈视频生产复核中使用
- SKILL.md 章节：用于判断能否沿用真实舞段的运动轨迹，以及只有文字和静帧时如何测试舞蹈 / 参考来源

### media-dance-choreography（实际跑通）
- 用途：生成或复核真人、虚构角色、旗袍等舞蹈视频中的脚步、重心、节拍和可见动作。
- 出处：https://github.com/masonmosen/muse-video-prompt-skill
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- 证据（超出基础部分）：舞蹈视频生产复核中使用
- SKILL.md 章节：用于生成或复核真人、虚构角色、旗袍等舞蹈视频中的脚步、重心、节拍和可见动作 / 参考来源

### motion-from-reference（已安装）
- 用途：逐帧测量参考片，提炼出它的运动语法，而不是凭感觉模仿。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Motion From Reference / What you copy and what you do not / Step 1: extract and measure / every frame, named by index / Step 2: the continuous-geometry rule / Step 3: cast your story into the grammar / Step 4: build it as data / Step 5: verify against the reference, not against taste / Honest limits

### character-design-continuity（已安装）
- 用途：给生成图片和视频做角色设计与一致性：创建、保留、修改、质检同一个角色。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Character Design Continuity / Ground rules / Start with the continuity intent / Build the character bible / Identity lock / Continuity tolerances / Model-sheet substitutes for AI / Reference strategy / Prompt planning for continuity / Provider-independent prompt skeleton

### character-refs（已安装）
- 用途：角色参考图方法：intake问诊+模型选型+提示词写法+资产schema（eternityspring/shuohao-skills之character-refs，Apache-2.0；脚本层未装——它读OPENAI_API_KEY并调OpenAI出图API，出图用Muse自带图像能力）。
- 许可证：未知
- 依赖/费用：脚本层未装（原脚本读 OPENAI_API_KEY 调 OpenAI 出图 API），出图用 Muse 自带图像能力
- 局限：描述含未装/未运行/禁用面，见用途。
- SKILL.md 章节：character-refs / 核心规则（先读懂再动手） / Step 0 — 初次设置（每台机器一次） / 分开设置：--anchor-model codex --derive-model qwen / Step 1 — 一次性输入 / Step 2 — 建资产 / Step 3 — 出默认的第二档 / Step 4 — 按需升档 / Step 5 — 检查与重出 / Step 6 — 报告

### dramake-character-bible（已安装）
- 用途：短剧角色/道具/声音圣经法：角色圣经+参考依赖图（xixihhhh/ai-short-drama-skill之dramake-character-bible，MIT；纯方法+模板）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Dramake: Character, Prop & Voice Bible / When to Use / Workflow / Outputs & Validation / Next Sub-Skills

### identity-elements-ledger（已安装）
- 用途：身份档案与 Elements 台账：角色卡、逐字锁定、漂移清单、首帧锁、抽帧比脸质检。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：身份档案 + Elements 台账 / 触发条件 / 输入 / 身份档案卡（每人一张） / Elements 台账（道具/场景/ recurring 元素） / 首帧锁定程序 / 分镜静帧集 / 抽帧比脸质检 / 失败登记 / 步骤（标准流程）

### 2d-character-rig-animation（已安装）
- 用途：做可复用的分层 2D 角色骨架：SVG 层级、关节点、正逆运动学、姿态和表情库，用于浏览器和视频。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：2D character rig animation / Boundaries / Evidence stance / Lock the rig contract / Decompose the artwork by motion responsibility / Coordinate systems and SVG structure / Choose rigid, replacement, or deforming parts / Rigid cutout parts / Replacement parts / Deforming meshes or paths

### emotion-performance-director（已安装）
- 用途：微表演导演：把抽象情绪、台词与潜台词转成按时间展开的可观察微表演提示词（潜台词→眼神/呼吸/表情/身体/声音信号→说前/说中/说后三拍），服务创作人格的表演层（kangarooking/director-skills，MIT；本批仅装此 1 个子 skill）。
- 出处：https://github.com/kangarooking/director-skills
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Emotion Performance Director / Purpose / Core Principles / Input Handling / Workflow / 1. Infer the subtext / 2. Select the dominant performance signals / 3. Arrange the signals in time / 4. Prune / Consistency Rules

### performance-direction（已安装）
- 用途：表演导演法：把表演意图转成可执行的动作、节奏、视线与情绪层次，附证据标签（calesthio/generative-media-skills 之 production/creative-direction，MIT；纯方法）。
- 许可证：未知
- 依赖/费用：按no-API口径安装，默认无新增费用；未逐一验证
- SKILL.md 章节：Performance direction for generated media / Evidence stance / Build the performance brief / Direct playable beats / Calibrate emotion and expression / Blocking, gesture, and eye-line / Align voice, lip-sync, and face / Avatar and animation constraints / Casting, likeness, and consent / Rehearse through prompts
