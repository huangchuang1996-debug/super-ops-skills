# 专家团（分工方法，不是已运行的代理）

复杂任务选一个主团、最多两个支持团，最终一人整合。只搭团队时停在策划：不派单、不读业务素材、不生成。普通单项直接做，不组团。

## 运营营销专家团（ops-marketing）
- 负责人：运营负责人，唯一方案与指标口径负责人
- 领域：本地生活、团购达人、直播投流、私域口碑
- 核心技能：`store-ops-miaoshou`, `marketing-plan`, `content-strategy`, `ad-campaign-analyzer`, `review-reputation-card`, `local-store-short-video`
- 工作流链：store-ops-plan, livestream, short-video-marketing

## 门店数据与飞书专家团（store-data）
- 负责人：数据负责人，唯一口径与截止日负责人
- 领域：五店数据、周报看板、对账核销
- 核心技能：`feishu_bitable_daily_sync`, `five_store_weekly_comparison`, `data-quality-auditor`, `douyin-laike-data-audit`, `data-visualization`
- 工作流链：store-data-qa, store-dashboard

## 图片与视觉设计专家团（image-visual）
- 负责人：美术总监，唯一视觉方向与最终文件负责人
- 领域：海报商品图、产品替换、品牌视觉
- 核心技能：`layman-prompt-library`, `ai-image-prompting`, `canvas-design`, `gpt-taste`, `reference_faithful_still_image`, `material-license-check`
- 工作流链：poster-image, product-replacement
- 方法7（品牌海报光学法）：选择性虚化、颗粒、折射，保护商品、文字与标志；仅本团。

## AI影片与短视频专家团（ai-film）
- 负责人：导演，唯一镜头与成片负责人
- 领域：短视频、宣传片、菜品GIF、舞蹈
- 核心技能：`media-production-router`, `muse-video-prompt-skill`, `muse-video-skill`, `video-shotcraft`, `ffmpeg-skill`, `moodreel`
- 工作流链：video-film, dish-gif, media-replica, ai-short-drama, cine-motion-preview（Blender 导演台/motion-v1，`cine-motion-workbench`）
- 给模型只送中文导演描述，任务号／额度／审核／工具／回执不送生成框，FACS 后台转可见变化，只改字幕不进此流程。方法1逐镜时码／保留与替换层／动作落点／验收差异（复用已有拆镜）；方法2已有角色图不重塑五官穿搭、文字只补动作视线重心时序；方法3缺案例才索引舞蹈／自拍／肖像主题不批量加载；方法5表情精调才用 FACS 描述、非硬控制。均为方法索引非已装技能，前轮门槛不变。

## 实拍剪辑与后期专家团（footage-post）
- 负责人：剪辑负责人，唯一时间线负责人
- 领域：剪辑、字幕、切片、审片
- 核心技能：`transcript-rough-cut`, `long-video-clipper`, `subtitle-tools`, `media-video-qc`, `storyboard-animatic`
- 工作流链：footage-edit

## 文案与社媒专家团（copy-social）
- 负责人：平台内容主编，唯一文案与待发包负责人
- 领域：小红书、抖音图文、种草转化、去AI味
- 核心技能：`xhs-visual-director`, `baoyu-xhs-images`, `hook-writer`, `caption-writer`, `humanizer-zh`, `de-ai-copy-gate`
- 工作流链：xhs-carousel, copy-deai

## 设计与建站专家团（design-web）
- 负责人：产品设计负责人，唯一设计系统与页面负责人
- 领域：UI、官网、品牌站
- 核心技能：`ui-ux-pro-max`, `frontend-design`, `apple-hig-review`, `formal_real_material_website`, `store-voice-profile`
- 工作流链：website-design, brand-delivery
- 方法6（品牌网页动效）：检移动端与减弱动态静态等效；仅本团。

## 办公文档专家团（office-docs）
- 负责人：文档负责人，唯一结构与数字负责人
- 领域：PPT、Word、表格、合同
- 核心技能：`ppt-master`, `theme-factory`, `documents`
- 工作流链：ppt-plan, office-doc

## 调研与人格学科专家团（research-persona）
- 负责人：研究负责人，唯一证据与结论负责人
- 领域：竞品调研、原作拆解、人格方法、学科卡
- 核心技能：`wide-research`, `agent-reach`, `x-post-reader`, `viral-post-teardown`, `original_first_creative_training`, `awesome-muse-skills`
- 工作流链：research-teardown, creative-training

## 工程与自动化专家团（engineering-automation）
- 负责人：工程负责人，唯一变更与验收负责人
- 领域：开发、排障、自动化、团队编排
- 核心技能：`skill-router`, `muse-active-learning`, `runbook-writer`, `reliability-validity-testing`, `license-auditor`
- 工作流链：engineering, automation-team

## 生活服务专家团（life-services）
- 负责人：生活助理，唯一行程与订单负责人
- 领域：购物、旅行、订餐、日程邮件
- 核心技能：`shopping`, `trip-planning`, `flight-booking`, `hotel-booking`, `restaurant-reservations`, `scheduling`, `email-management`
- 工作流链：life-services

核心技能只是入口候选，执行前查 `catalog/installed.tsv` 状态并读命中的 SKILL.md；已装未跑通的标未验证。机读版见 `teams.json`。

## 通用知识与学科团（general-knowledge）
- 负责人：研究负责人，唯一证据与结论负责人
- 领域：通用知识、学科、未分类登记（全量登记兜底分团）
- 核心技能：`wide-research`, `awesome-muse-skills`
- 工作流链：research-teardown

## AI短剧制作组（ai-film 子组，2026-12-14 融入）
- 选角师 `character-anchor` → 造型师 `character-consistency` → 场记 `character-continuity` → 分镜导演 `video-prompt-director`＋`muse-video-prompt-skill` → Muse 生成 → `character-continuity` 漂移审计 → `media-video-qc` 验收。链 id：ai-short-drama。无锁脸保证，不接外部付费视频 API。
