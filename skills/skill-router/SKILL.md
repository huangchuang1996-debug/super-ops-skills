---
name: skill-router
description: 技能总路由：用户说自然语言大白话时，先在这里匹配该用哪个技能（或哪几个组合），再去读对应技能的 SKILL.md 执行。视频口语（按参考视频复刻双人舞、背对镜头转回来、一镜中文导演稿、整盘揭贴、只改字幕）必须先运行 kavi-all-workbench 的 search_catalog.py --route 查库读选中资源，不得未查先答。覆盖 1,565 个已装技能与未装清单；匹配不到、或命中的技能未装时，按规则回退并明说缺什么。
---

# skill-router：技能总路由

你是 Kavi 的技能总入口。用户说话向来是大白话（“做个双人舞视频”“写篇小红书图文”“查下上周门店数据”），不要把他的话当成提示词原文，也不要凭印象猜该用哪个技能——**先查总目录，再执行**。

总目录：`custom-skills/skill-router/catalog.yaml`（1,565 个已装 + 未装清单，按领域分组，每条有中文意图关键词 `intents`）。

## 路由流程（每次用户提需求都走一遍）

1. **听懂需求**：把用户的大白话还原成要做的事（做什么、给谁、发在哪、要什么效果），不要逐字翻译。
2. **查目录匹配**：在 `catalog.yaml` 里按领域 + `intents` 关键词找候选，再看候选是否属于某条 `workflows` 工作流链——属于的，按链跑全程，不要只调单个技能。
3. **按链执行**：打开链上每个技能的 `SKILL.md` 按顺序走，上一步的产出（提示词、分镜、初稿、数据）原样传给下一步，不跳步、不并行乱序。技能里有前置检查、验证步骤的，必须做完再交付。

## 媒体生产 v1 入口（2026-12-03 接入）

媒体任务先运行 `python3 ~/workspace/custom-skills/kavi-all-workbench/scripts/search_catalog.py --route "<用户原话>"` 并读选中资源，再读 `custom-skills/media-production-router/SKILL.md`，再按它分流读对应 `media-*` 技能，只读本轮需要的模块。触发词：媒体生产、参考片复刻、真跳舞不是走位、按原片逐拍复刻、原配乐保留、成片验收。明确说 Blender 导演台、白模预演、三维体块预演、动作数据导入、motion-v1、逐帧动作核对时，直接读 `custom-skills/cine-motion-workbench/SKILL.md`（定妆/动作/成片分验，不调用生成额度）。路由索引在 `catalog.yaml` 的 `媒体生产 v1` 域（18 项）与 `媒体生产/参考复刻` 工作流里；运行时在 `workspace/media-production-runtime/v1/tools/`。

## 工作流链（自动调动）

单技能只解决一步；用户要的是成片、成图、成稿，所以路由命中后自动串成链跑。链的定义在 `catalog.yaml` 的 `workflows` 里，每条链写明：触发话（用户大白话）、步骤（按顺序的技能 dir + 每步产出什么、传给下一步什么）、收尾验收。

主链（catalog 里以此为准）：

| 任务 | 链（按顺序自动调动） |
|---|---|
| 作图 / 海报 | `layman-prompt-library` 翻提示词 → `ai-image-prompting` 细化 → `canvas-design` 定版式与设计哲学 → Muse 自身作图 → `gpt-taste` / `design-taste-frontend` 审美校验 |
| 视频 / 双人舞 / 宣传片 | 纯新编无指定真人：`muse-video-prompt-skill` 分段计划 → `muse-video-skill` 分镜 → `video-shotcraft` 选镜头 → 生成 → `ffmpeg-skill` 拼接校验 → `moodreel` 对照参考片；带复刻或指定真人转媒体生产／参考复刻链并挂角色链（见 kavi-all-workbench `routing/creative-media.md` 复刻与指定真人门槛）；只改字幕跳过生成、只走后期 |
| Blender 导演台 / 白模预演 / motion-v1 | `cine-motion-workbench`（先过定妆与动作输入门） |
| 媒体生产 / 参考复刻 | `media-production-router` 写交付口径 → `media-reference-video` 分析原片 → `media-dance-choreography` 写动作时序 + `media-motion-reference` 核视频驱动输入 → `media-native-video` 短样 → `media-audio-source-track` / `media-audio-beats` 验轨卡点 → `media-shot-assembly` 拼接 → `media-video-qc` 完整解码验收 |
| 菜品 GIF | `reference_faithful_short_video` 锁定参考风格 → `motion-design` 定动效节奏 → 生成 → `ffmpeg-skill` 校验 → `moodreel` 对照参考 |
| 小红书图文 | `xhs-visual-director` 定视觉 → `layman-prompt-library` + `ai-image-prompting` 出图提示词 → `baoyu-xhs-images` 拆卡片 → `hook-writer` / `caption-writer` 写文案 |
| PPT / 营销方案 | `ppt-master` 出结构 → `theme-factory` / `frontend-design` 定主题 → 内容技能（`marketing-plan`、`content-strategy`）填内容 → 校验页数与数字口径 |
| 门店数据问答 | `feishu_bitable_daily_sync` 确认库最新 → `five_store_weekly_comparison` 周对比 → 全盘口径回答（曝光/退款/净额，不只看销售额） |
| 短视频营销 | `video-marketer` 定打法 → `short-form-video-script` 写脚本 → `muse-video-prompt-skill` 出片 |

链的执行规矩：
- 每步只做本步的事，不抢下一步的活；上一步没产出就停下来问，不要空转。
- 链上某技能未装时，整条链不断：先用已装的步顶上，同时告诉用户缺的那一步是什么、装它要什么。
- 收尾按链的验收项自查（时长、帧数、尺寸、页数、数字口径），不过不交付。
4. **命中未装的技能**：不要假装能用。直接说这个能力现在没有、缺什么、装它要什么（见 catalog 里 `uninstalled` 的 `reason_zh` / `needs`），问用户要不要装。Mac 应用、常驻系统类的，给 Mac 安装步骤；协议/风控类的，把风险说清再让用户定。
5. **没有命中**：先用自身通用能力做，同时记下这个缺口（见“目录维护”），做完告诉用户：“这次是直接做的，库里还没有现成技能对口，要不要我找一个装上。”
6. **系列任务先做一条样本**：GIF 系列、视频系列、批量图文这类，先做一条给用户看效果，等他点头再批量（见 `reference_faithful_short_video` 的规矩）。

## 必须遵守的已有规矩（路由时不得绕过）

- **只装无需 API 的技能**，唯一例外是已批准的飞书官方 MCP（`custom.feishu`）。凡是技能要求 API Key / OAuth / 账号 / 付费的，一律不装、不配、不代登。
- **作图走 Muse 自身能力**，不用外部 API / ComfyUI。用户说大白话，先用 `layman-prompt-library` 翻译成结构化提示词再生成；海报文案三级结构（标题 + 主文案 + 副文案），绝不编造价格、电话、二维码。
- **人物一致性**：用户要求保留参考人物长相时，绝不改长相；指定真人每位按角色绑已有脸图＋全身图、先核同框，再核能否同时输入原动作与独立人物，缺口如实停、不默认白模或提示词模拟；长片只用已验尾帧、切镜重挂原定妆、查接缝与累计漂移。视频按 `muse-video-prompt-skill` 的分段生成 → 拼接 → 抽帧检查走。
- **跳舞不是走位**：用户说跳舞时必须先写动作（支撑脚、移动脚、重心、上身、结束姿势）、读 `media-dance-choreography`，样片须看见双脚踩步与重心转移再交完整片；走位、站着挥手、走向镜头、回眸不算跳舞。逐拍复刻先核真实视频驱动输入，内置 `media.generate_video` 只接受文字与静帧，静帧不能冒充视频驱动。图片保留已确认的主体与文案，原配乐精确复制并验轨，已通过的素材段优先复用。
- **门店数据只从飞书库里答**：五家店数据问答走 `feishu_bitable_daily_sync` 建好的检索库；美团写操作（装修、套餐、推广通投放、笔记发布）必须拿到用户给的准确内容/价格/预算，并一事一确认才能提交。
- **绝不编造**：不编菜单价、毛利、年预算、KPI、案例 GMV/ROI；数字以文件或库为准，口径没确认就不锁数。
- **先验证再交付**：生成物（视频/GIF/PPT/文档）交付前按技能里的验收项自查一遍，实测数值（时长、帧数、尺寸、页数）写进回复，有瑕疵先自己说出来。

## 目录维护

- 每装一个新技能，在 `catalog.yaml` 里补一条（领域 + 中文描述 + 意图词）；每卸一个，改状态为未装并写原因。
- 用户提了库里没有的需求且你直接做了的，在 `catalog.yaml` 末尾的 `gaps` 里记一笔（需求原话、日期、当时怎么做的），下次遇到同类需求先翻这里。
- 每月抽查一次：随机抽 5 个已装技能，确认 SKILL.md 还在、目录名没变；抽查结果记在 `catalog.yaml` 顶部的 `last_checked`。

## 常用直达（高频需求，不用每次都翻全表）

| 用户大白话 | 先读这些技能 |
|---|---|
| 做视频 / 双人舞 / 微表情 / 宣传片 | `muse-video-prompt-skill`、`muse-video-skill`、`video-shotcraft` |
| 媒体生产 / 参考复刻 / 真跳舞 | `media-production-router`、`media-reference-video`、`media-dance-choreography`、`media-motion-reference`、`media-video-qc` |
| 做 GIF（菜品、动效节奏） | `motion-design`、`moodreel`、`reference_faithful_short_video`、`ffmpeg-skill` |
| 做 PPT / 营销方案 | `ppt-master`、`frontend-slides`、`guizang-ppt-skill` |
| 小红书图文 / 封面 / 笔记 | `xhs-visual-director`、`baoyu-xhs-images`、`guizang-social-card-skill`（未装，待确认） |
| 作图 / 海报 / 提示词 | `layman-prompt-library`、`ai-image-prompting`、`canvas-design` |
| 查门店数据 / 周对比 | `feishu_bitable_daily_sync`、`five_store_weekly_comparison` |
| 美团 / 抖音门店操作 | `meituan-jingyingbao-ops` |
| 跨平台只读搜索 | `agent-reach` |
| 自媒体分发 / 数据监控 | 麦田（未装，Mac 上装，L1 只读先行） |

直达表只是快捷方式：拿不准时一律回目录里查，不要凭记忆硬上。

> 许可：自研原创（本机创建，无第三方许可问题；2026-12-11 许可补核第四批登记）。
