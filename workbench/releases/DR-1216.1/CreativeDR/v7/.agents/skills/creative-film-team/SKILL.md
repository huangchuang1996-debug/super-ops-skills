---
name: creative-film-team
description: "AI影片与短剧专家团。Coordinate ai-film, narrative-series through 10 specialized member skill modules, verified native/login/local executors, real artifact handoffs and targeted review. Use when the user asks for 商业提示词、专业参考、去AI味、影视参考拆解、剧作与导演意图、视觉资产与连续性、摄影与分镜等完整制作或专家协作；不要求第三方API Key。"
---

# AI影片与短剧专家团

使用本团的专业技能模块完成真实交付。每个模块有不同输入、方法、输出与验收，按需组合已有原生技能和已核实工具。默认中文，保留用户既有需求、授权和免 Key 条件。

## 入口与执行

1. 从对话提取目标、受众、平台、现有素材、精确文案、最终文件、预算与验收；只问真正阻断的问题。
2. 阅读 [本团编排](references/team-playbook.md) 和 [共同执行合同](references/team-execution-contract.md)，选择轻量或完整模式。
3. 按下表逐项读取本次需要的成员技能卡；实际工具由 [组件适配](references/component-adapters.md) 选择。不要仅按角色名表演多人对话。
4. 简单任务保留简报与实际检查即可；较大任务用 `python scripts/team_project.py init <new-project> --title <title> --mode full` 建立原生产项目和成员计划。需要另一条所属工作流时加 `--workflow <id>`。
5. 有真实子代理时有界并行独立分析，没有时按模块顺序执行。制作依赖顺序推进，常规审稿由团队完成，不逐步打断用户。
6. 检查真实产物，再做最小范围修复；结束时明确成果、已运行能力、重要来源和真实阻断。

## 组成

| 专业技能模块 | 输入到产物的责任 |
|---|---|
| [影视参考拆解](references/members/film-reference.md) | research/reference_board.md；research/sources.json |
| [剧作与导演意图](references/members/film-story.md) | bible/treatment.md；bible/script.md；bible/beats.csv；episodes/outline.csv（系列时） |
| [视觉资产与连续性](references/members/film-continuity.md) | bible/characters.json；bible/scenes.json；bible/continuity.json；assets/asset_registry.json |
| [摄影与分镜](references/members/film-shot-design.md) | shots/shots.json；shots/shot_list.csv；storyboard/SH###/frame.png |
| [三维场面预演](references/members/film-previs.md) | previs/scene.blend；previs/camera_tracks.json；previs/animatic.mp4；previs/controls/ |
| [提示词与模型适配](references/members/film-adapter.md) | prompts/SH###.md；prompts/reference_matrix.csv；runs/generation_plan.json |
| [代表镜头试跑](references/members/film-pilot.md) | runs/pilot.json；renders/pilot/；reviews/pilot.md |
| [镜头任务管理](references/members/film-shot-production.md) | renders/SH###/take_##.mp4；runs/job_ledger.json |
| [剪辑交接](references/members/film-edit-handoff.md) | edit/selected_takes.json；edit/handoff.json；主时间线引用 |
| [连续性与实片终检](references/members/film-final-review.md) | reviews/qc.json；reviews/change_log.md；delivery_manifest.json |

## 完整工作流

- [ai-film](references/workflow-ai-film.md)：阶段定义在 [workflows.json](assets/workflows.json)。
- [narrative-series](references/workflow-narrative-series.md)：阶段定义在 [workflows.json](assets/workflows.json)。

## 可执行记录与检查

- `team_project.py list` 查看本团成员；`check <project> --member <team-id/member-id>` 检查某成员的显式前置条件。
- `workflow_project.py check <project> --stage <stage-id>` 检查原工作流阶段；完整检查不会将空脚手架认作成品。
- `team_project.py attach <project> --scope <bounded-task>` 把本团作为支持团接入已有项目，复用同一资产库。
- `team_project.py invalidate <project> --member <team-id/member-id> --reason <observed-defect>` 只标记受影响记录和下游为 stale，不删除原媒体。
- 共同规范：[生产合同](references/production-contracts.md)、[能力路由](references/tool-routing.md)、[dot协作](references/dot-workflow.md)。

成员模块卡是本包提供的专业方法；候选社区技能、连接器和生成引擎的安装/登录状态必须另行核验。不得把初始化、工具定义可见或用户旧截图写成当前目标任务已完成生产。

## V4 商业参考、提示词与复刻

## 使用顺序

文字任务先读 [文案调性与用户偏好](references/copy-voice-policy.md)：保留用户认可的品牌主张，不默认改成生活化、拟人或俏皮口号。

先读 [商业质量合同](references/commercial-quality.md)。按当前任务从 [来源索引](assets/commercial_sources.json) 和 [原创提示词卡](assets/commercial_prompts.json) 选少量相关项，实际看参考后编译提示词；用户已有风格和身份素材优先。不得把空色块、占位画面或模板文案当成最终商业成果。

可使用 scripts/commercial_runtime.py sources --query 关键词 --limit 6；prompts --id 卡片ID；brief --output 新简报路径；check 简报路径；lint-copy 文案路径 --brief 当前简报.json（可选）。查询仅本地读库，不安装、登录、生成或后台监测。check只验证明确的准备记录，lint-copy只提示上下文审校，不证明审美或作者身份。

- [commercial-image-guide.md](references/commercial-image-guide.md)
- [commercial-copy-design-guide.md](references/commercial-copy-design-guide.md)
- [commercial-video-guide.md](references/commercial-video-guide.md)

## 复刻任务

要求图片拆解/换主体时使用 [image-replica](references/workflow-image-replica.md)，图片团负责；要求短视频拆镜/用用户素材替换时使用 [video-replica](references/workflow-video-replica.md)，后期团负责主时间线，电影团/动效团按缺口支持。先读 [锁定与保真合同](references/replication-contract.md)。只有实际工程/合成控制与实片检查支持时才能宣称严格保留；生成式重绘不承诺未改像素相同。

team_project.py init 的 --workflow 会选择对应成员分工，普通任务不强制跑复刻模块。支持团 attach 也可指定其拥有的 --workflow。已有V3项目记录保持原状；升级不自动重写用户已经制作的项目。

## V6 平台深研与共享记忆

任务开始按 [共享记忆](references/memory-v6.md) 读取当前项目、品牌和本团的适用偏好；明确反馈直接按原范围记录，推断不覆盖用户原话。各团使用同一个 `creative_workspace.json` 指向的持久目录。用户的品牌主张偏好保留，单个项目标题不泛化。

小红书、抖音、短视频、热点或社媒任务按 [平台工作流](references/platform-playbooks-v6.md) 选择相关分支；数据进入分析前读 [证据与指标合同](references/social-evidence-v6.md)，需要时运行 `scripts/social_intelligence.py` 校验。制作时按需选用 [V6提示词卡](assets/platform_prompts_v6.json)，先编译输入再执行，不把提示词本身算成成品。

组件选型先查 [当前路线状态](references/tool-selection-v6.md) 与 [本轮源码/官方证据](assets/social_sources_v6.json)。它们覆盖旧版组件可用性结论；旧项目条目保留作历史，不代表当前可安装。工具仅有文档/源码证据时标记待实测；普通登录/OAuth与Key分支逐条筛选。已授权的常规研究、制作和局部修复继续推进；发布、评论、回复、定时对外投递须有对应的具体授权。

## V7 源证据、受控替换与局部重渲染

涉及参考视频、素材替换、对白剪辑、动效重建或成片验收时，先读 [视频证据与局部修复](references/video-evidence-v7.md)。后期团持有唯一主时间线，电影团交 Shot ID 与连续性，动效团交组件与真实区间。先实际查看原片与用户素材，再决定 keep/replace/rebuild；文件名不算语义理解。

复用 `local_video_probe.py` 保留真实源帧率、帧数、PTS 与来源。`video_evidence.py timeline` 从真实 probe、EDL 和可选词级转写生成 packed transcript、输出时间映射及字幕；跨词切口会报问题。`plan` 复用 replica_guard 并计算改动组件和下游重渲染范围；`compare` 对实际输入帧的锁定区计算差异。命令和输入合同见上文引用。所有输出保留能力边界，JSON 检查通过不算复刻完成。

严格保留走原工程槽或原片底＋局部合成；生成重拍／扁平参考重建走近似路线，不能承诺未改像素相同。当前 Key 子路线与模型／文档／素材许可分开；本轮来源方法不等于外部项目已安装或已测试。修复只触及受影响镜头和真实依赖，保留用户已认可的文案与项目。
