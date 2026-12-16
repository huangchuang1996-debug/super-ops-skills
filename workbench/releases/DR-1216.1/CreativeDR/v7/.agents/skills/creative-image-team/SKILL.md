---
name: creative-image-team
description: "图片与视觉设计专家团。Coordinate image-design through 14 specialized member skill modules, verified native/login/local executors, real artifact handoffs and targeted review. Use when the user asks for 商业提示词、专业参考、去AI味、参考图与提示词研究、精确文案与事实锁定、品牌与视觉方向、材质、光线与视觉效果等完整制作或专家协作；不要求第三方API Key。"
---

# 图片与视觉设计专家团

使用本团的专业技能模块完成真实交付。每个模块有不同输入、方法、输出与验收，按需组合已有原生技能和已核实工具。默认中文，保留用户既有需求、授权和免 Key 条件。

## V7 参考、图层与品牌声音执行

按[本团V7执行](references/team-execution-v7.md)补强现有成员。需要图像/图文/可编辑排版时读[共同视觉生产](references/visual-production-v7.md)，检索时读[精选来源与prompt检索](references/prompt-research-v7.md)，需要审美参照时读[实际样例观察](references/visual-samples-v7.md)。保留既有V6.1/V6.2、用户拒绝、品牌文案锁和真实发布证据边界；V7不自动重写旧项目。

先判真实身份/虚构概念/通用情境，明确画面和文字各自职责，再选参考角色、风格变量和素材拓扑。虚构商业视觉允许充分设计，不因没有实拍退成空白卡片；宋体、精致设计和有高度的品牌表达不被普遍禁止。精确中文可交独立文字层，主视觉仍由原生图像能力执行。

本地scripts/visual_pipeline_v7.py提供sources / example / check / compile。它只筛索引、检查锁定文字和绑定、编译单资产prompt；不安装外部项目、不生成、不验审美、不证明高点击。外部候选状态与许可证见assets/creative_sources_v7.json；15,865为YouMind manifest总量口径，不累计重叠分类或宣称已逐条核验。

## V6.2 小红书封面决策

涉及小红书封面或其文案/素材交接时，先读[封面决策与证据合同](references/cover-decision-v62.md)。在同一 `content/pages.json` 记录账号与内容类型、读者具体所得、封面承诺、配套笔记标题、真实素材依据和实际参考访问范围；先决定这些，再定美术。检查真实封面加标题及缩略图，分开记录内部审稿、用户反馈和真实表现。用户未表态可交付候选，明确拒绝的当前版本须返修；不从画质、内部 accept 或点赞推导高点击。新 `social-carousel` 初始化使用 6.2，旧 6.1 历史记录不自动改写。


## V6.1 图文语义优先

先读 [图文联合创作与验收](references/visual-editorial-v61.md)，轻量任务和复用旧图也执行。接收整篇主题与每个页面/使用位置的 `reader_takeaway`、`visual_role`、`expected_visual`、`relation_reason`、`must_not_imply`、准确文案及实际 `asset_id/version`；计划阶段缺素材可标待制作，交付前补齐真实绑定。文案与图像共同构思后冻结生产稿，用户已锁定原句始终保留。

图片画质合格不自动批准新用途。依据实际图片及最终合成页分别审查画面质量和图文相关性，记录页码/位置、可见依据、结论与返工范围。摄影、概念隐喻、信息图和纯文字均可成立，按其表达任务判断；只与行业泛泛相关或用占位图填空不得通过。仅交素材时说明验收范围，最终页面由主团继续审查。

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
| [参考图与提示词研究](references/members/image-reference.md) | research/references.json；research/visual_findings.md |
| [精确文案与事实锁定](references/members/image-copy.md) | copy/final.txt；copy/claims.json |
| [品牌与视觉方向](references/members/image-art-direction.md) | design/art_direction.json；design/layout_intent.md |
| [材质、光线与视觉效果](references/members/image-material-light.md) | design/material_light_spec.json |
| [生成提示词与控制适配](references/members/image-prompt-adapter.md) | prompts/main.md；runs/input_manifest.json |
| [原生生成与定向编辑](references/members/image-generation.md) | assets/main_image；runs/generation_log.json |
| [版式与交付适配](references/members/image-layout.md) | exports/；design/editable_source_when_requested；delivery_manifest.json |
| [独立视觉审稿](references/members/image-review.md) | reviews/visual_qc.json；reviews/repair_brief.json |

## 完整工作流

- [image-design](references/workflow-image-design.md)：阶段定义在 [workflows.json](assets/workflows.json)。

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

## 复刻任务

要求图片拆解/换主体时使用 [image-replica](references/workflow-image-replica.md)，图片团负责；要求短视频拆镜/用用户素材替换时使用 [video-replica](references/workflow-video-replica.md)，后期团负责主时间线，电影团/动效团按缺口支持。先读 [锁定与保真合同](references/replication-contract.md)。只有实际工程/合成控制与实片检查支持时才能宣称严格保留；生成式重绘不承诺未改像素相同。

team_project.py init 的 --workflow 会选择对应成员分工，普通任务不强制跑复刻模块。支持团 attach 也可指定其拥有的 --workflow。已有V3项目记录保持原状；升级不自动重写用户已经制作的项目。

### 图片与视觉设计专家团新增专项模块

- [参考图分层与可观察结构拆解](references/members/replica-image-breakdown.md)
- [用户素材理解与替换映射](references/members/replica-image-map.md)
- [构图、文字与保留区锁定](references/members/replica-image-lock.md)
- [材质光线与编辑控制适配](references/members/replica-image-adapt.md)
- [代表图与定向替换执行](references/members/replica-image-execute.md)
- [替换正确性与未改区审查](references/members/replica-image-review.md)

## V6 平台深研与共享记忆

任务开始按 [共享记忆](references/memory-v6.md) 读取当前项目、品牌和本团的适用偏好；明确反馈直接按原范围记录，推断不覆盖用户原话。各团使用同一个 `creative_workspace.json` 指向的持久目录。用户的品牌主张偏好保留，单个项目标题不泛化。

小红书、抖音、短视频、热点或社媒任务按 [平台工作流](references/platform-playbooks-v6.md) 选择相关分支；数据进入分析前读 [证据与指标合同](references/social-evidence-v6.md)，需要时运行 `scripts/social_intelligence.py` 校验。制作时按需选用 [V6提示词卡](assets/platform_prompts_v6.json)，先编译输入再执行，不把提示词本身算成成品。

组件选型先查 [当前路线状态](references/tool-selection-v6.md) 与 [本轮源码/官方证据](assets/social_sources_v6.json)。它们覆盖旧版组件可用性结论；旧项目条目保留作历史，不代表当前可安装。工具仅有文档/源码证据时标记待实测；普通登录/OAuth与Key分支逐条筛选。已授权的常规研究、制作和局部修复继续推进；发布、评论、回复、定时对外投递须有对应的具体授权。
