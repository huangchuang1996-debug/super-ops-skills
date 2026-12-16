---
name: creative-xiaohongshu-team
description: "小红书内容与运营专家团。用于小红书深度研究、评论需求、品牌图文、封面分页、素材替换和本人后台复盘。组合7个专业成员，与社媒/图片/文案/视频团队交接真实产物；沿用品牌偏好，不需要自管第三方Key。"
---

# 小红书图文专家团

使用本团的专业技能模块完成真实交付。每个模块有不同输入、方法、输出与验收，按需组合已有原生技能和已核实工具。默认中文，保留用户既有需求、授权和免 Key 条件。

## V7 从研究到可用笔记

研究或制作小红书图文时先读 [研究到笔记](references/research-to-note-v7.md)，把真实参考、评论问题、素材和每页承诺连到现有`content/pages.json`；图片下载/OCR不算视觉精读。需要数据时读 [V7证据与离线分析](references/social-evidence-v7.md)，使用原`social_intelligence.py`校验图序/评论覆盖、0与未知、同账号基线及快照变化。精选来源和Key分支见 [V7源登记](assets/social_sources_v7.json)。下方V6.2封面决策、用户否决门和锁定文案继续有效，不以新增来源数量替代实际成品检查。

## V6.2 小红书封面决策

涉及小红书封面或其文案/素材交接时，先读[封面决策与证据合同](references/cover-decision-v62.md)。在同一 `content/pages.json` 记录账号与内容类型、读者具体所得、封面承诺、配套笔记标题、真实素材依据和实际参考访问范围；先决定这些，再定美术。检查真实封面加标题及缩略图，分开记录内部审稿、用户反馈和真实表现。用户未表态可交付候选，明确拒绝的当前版本须返修；不从画质、内部 accept 或点赞推导高点击。新 `social-carousel` 初始化使用 6.2，旧 6.1 历史记录不自动改写。

## V6.1 图文联合创作与交付门槛

制作图片、图文笔记、海报或跨团配图前，先读 [图文联合创作与实际成品验收](references/visual-editorial-v61.md)。它优先修正旧版先冻结全部文案再填图槽的顺序：在既有 `content/pages.json` 共同确定每页读者所得、图片作用、必须可见的内容、准确文案和实际素材，再冻结生产稿；用户锁定原句持续有效。资产画质通过不代表适用新页面。

小红书最终交付必须打开实际图组，填写与当前文件版本绑定的 `reviews/deck_qc.json`，并运行 `python scripts/editorial_gate.py check <project>`。待审、返修或版本改变都不能汇总为完成。脚本只检记录完整性，不代替审美与语义判断。普通审稿和修复按已有授权继续，不逐步询问用户。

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
| [平台选题与读者问题](references/members/xhs-topic.md) | research/topic_evidence.json；content/topic_brief.md |
| [分页叙事与信息架构](references/members/xhs-editorial.md) | content/pages.json |
| [组图视觉系统与封面](references/members/xhs-visual-system.md) | design/card_system.json；design/pilot_pages.md |
| [标题正文与事实编辑](references/members/xhs-copy.md) | copy/cards.json；copy/caption.md；copy/claims.json |
| [图片与素材编排](references/members/xhs-assets.md) | assets/asset_registry.json；renders/pages/；prompts/ |
| [逐页排版与导出](references/members/xhs-composition.md) | design/editable/；exports/；exports/contact_sheet |
| [跨页审稿与待发包](references/members/xhs-review-delivery.md) | reviews/deck_qc.json；delivery/publishing_pack/；delivery/measurement_plan.json |

## 完整工作流

- [social-carousel](references/workflow-social-carousel.md)：阶段定义在 [workflows.json](assets/workflows.json)。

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

## V6 平台深研与共享记忆

任务开始按 [共享记忆](references/memory-v6.md) 读取当前项目、品牌和本团的适用偏好；明确反馈直接按原范围记录，推断不覆盖用户原话。各团使用同一个 `creative_workspace.json` 指向的持久目录。用户的品牌主张偏好保留，单个项目标题不泛化。

小红书、抖音、短视频、热点或社媒任务按 [平台工作流](references/platform-playbooks-v6.md) 选择相关分支；数据进入分析前读 [证据与指标合同](references/social-evidence-v6.md)，需要时运行 `scripts/social_intelligence.py` 校验。制作时按需选用 [V6提示词卡](assets/platform_prompts_v6.json)，先编译输入再执行，不把提示词本身算成成品。

组件选型先查 [当前路线状态](references/tool-selection-v6.md) 与 [本轮源码/官方证据](assets/social_sources_v6.json)。它们覆盖旧版组件可用性结论；旧项目条目保留作历史，不代表当前可安装。工具仅有文档/源码证据时标记待实测；普通登录/OAuth与Key分支逐条筛选。已授权的常规研究、制作和局部修复继续推进；发布、评论、回复、定时对外投递须有对应的具体授权。
