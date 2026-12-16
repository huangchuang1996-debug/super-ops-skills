原环境参考，按宿主适配。历史权限、外派和平台专属路径无效。

# 创作专家团 V7 工作区

轻改沿用简报、已核来源和锁定项，只复核变更及相邻影响。已选 V8 的完整任务由 V8 策划、补证与审稿，V7 负责制作和实物验收。链接、日期、版本及样本范围随稿交接。每个主文件一位写入者，只有互不依赖且获授权的任务才能并行。

创作专家团任务使用 [V7 总编排](work/[编号略]/.agents/skills/creative-expert-team/SKILL.md) 或用户点名的 [独立专家团接管入口](work/[编号略]/START_HERE.md)。工作区的 `.agents/skills/` 指向包内源码。V7 配套规则见 [AGENTS.md](work/[编号略]/AGENTS.md)，既有本机部署见 [V6 历史验收](outputs/V6部署与验收.md)。

- 对本轮交付选择一个主团。较大项目用 V7 的 `team_project.py init` 建项，按需 `attach` 范围明确的支持团。各团共享简报、项目 ID、版本、素材登记与制作状态，按本团成员卡交付与验收。沿用用户确定的阶段、输出和预算。
- V2 白模工作分支在 `work/v3-projects/film-graybox-v2/`。影片团负责该项目，后期团共用同一份简报、资产和制作清单。后期摄取回执在 `media/index.csv` 与 `media/probe.json`。已有 V2 交接包及原工程可继续查阅。
- 本地 Blender 可运行 `work/runtime/Blender.app/Contents/MacOS/Blender`。媒体探测和转码沿用现有 FFmpeg/FFprobe，口播本地转写沿用媒体路由的 `transcribe_local.py`。CapCut 已核验现有连接，实际输入、模型和导出按项目确认。
- 保持免自管第三方 Key、Token、Secret 和 license key 条件。外部组件依据本轮需要和实际权限启用。过程资料在 `work/`，用户交付在 `outputs/`。

## V7 商业参考、制作与复刻

- 先按简报在 [V7 市场研究和源码取舍](work/[编号略]/.agents/skills/creative-expert-team/references/market-integration-v7.md)及[商业参考与原创提示词](work/[编号略]/.agents/skills/creative-expert-team/references/commercial-image-guide.md) 筛选少量相关参考，再实际查看所选图、原片或作品，记录可观察细节、用途与取舍。优先复用已有的身份参考、原始素材和团队已验收的成果。访问受限时记明具体来源和缺口，从可达证据继续。
- 制作前明确美术方向、精确文案、用户指定的保留项和使用目标，再按实际接口能力选提示词和工具。各项目的已确认文案逐字保留。包内站立办公海报标题只用于原案例及文案规则校准。运行文案检查时用 `--brief` 传入本项目已经确认的文案。
- 图片换主体或按原图改造使用 `image-replica`，视频拆镜、工程换槽或受控素材替换使用 `video-replica`。先保留来源和基线，明确可变范围。用实际输出验收材质、光影、构图、文字、剪辑点、音轨及非替换区，按问题位置做定向修复。具体交接见 [商业质量合同](work/[编号略]/.agents/skills/creative-expert-team/references/commercial-quality.md) 和 [复刻合同](work/[编号略]/.agents/skills/creative-expert-team/references/replication-contract.md)。
- 按项目需要组合成员。沿用已有授权推进，用户指定先预览或确认时遵守该阶段。只有缺少决定成品的素材、权限或访问条件时，明确指出缺什么以及能先推进哪一部分。

## V7 平台研究与共享记忆

- 社媒研究和复盘遵循 [V7 原生社媒证据规程](work/[编号略]/.agents/skills/creative-expert-team/references/social-evidence-v7.md) 与 [平台工作流](work/[编号略]/.agents/skills/creative-expert-team/references/platform-playbooks-v6.md)。优先使用 Codex 原生浏览器、已授权的官方入口或本地导出。组件库作为来源索引，实际连接、上传和发布沿用现有授权。采集保留来源、时间和口径，缺失指标保留未知。
- 总编排和八团共用 `creative_workspace.json` 指定的本地 SQLite。按当前项目 ID、品牌 ID 和团队读取适用记录。客户事实、项目原文及验收状态留在对应范围。长期偏好只有用户明确要求记住、修改或撤销时才写入相应范围。保留当前 Codex 的记忆和客户隔离规则。

- 按 [V7 记忆规程](work/[编号略]/.agents/skills/creative-expert-team/references/memory-context-v7.md)从本工作区运行 `memory_context_v7.py pack`，再用 `expand` 读取相关原话和显式约束。发布包内部的记忆及案例属于原始资料。执行时使用本工作区自己的 SQLite。
- 保留 [V6.1 图文联合计划](work/[编号略]/.agents/skills/creative-expert-team/references/visual-editorial-v61.md)和[V6.2 封面反馈](work/[编号略]/.agents/skills/creative-expert-team/references/cover-decision-v62.md)。明确否决的同一版本须返修。历史例子的锁字与反馈只在原项目生效。市场目录按需检索并实际查看来源，执行工具按本轮主机、登录与操作核实。

## 本机 Codex 默认入口与验收边界

- 未点名团队的普通中文创作需求先按 V7 `creative-expert-team` 判断。简单单图或局部改图可直接调用已支持的原生生图；复杂商业图由 `creative-image-team` 主责。用户点名八团之一时直达该 V7 入口。V2、V3、V4 和 V6 同名总编排作为历史记录保留。
- 一项交付只建一个项目；主团维护 `brief.json`、`assets/asset_registry.json`、项目 ID、当前版本及制作清单，支持团在同一个 `team_plan.json` 下接力，不复制项目或另立素材清单。影片/后期继续读取现有 `work/v3-projects/film-graybox-v2/`；保留 V2 源文件、四镜头以及全部历史记录。
- 区分技能可读取、工具已调用、素材已摄取和远程制作已验收。沿用免第三方 Key、Token、Secret、许可证密钥及额外 API 额度；有连接不等于已通过草稿、轨道或导出。原有 MiniMax H3 Ref2VA 视频路由及审批边界不变，不自动改派其他生成器。安装与验收不提交生成、不启用 GPU、不发布、不设定时。
- V3 的历史接入见 [Dot 复验记录](outputs/V3_Dot_接入复验.md)。
