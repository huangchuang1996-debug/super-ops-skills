# 八个独立专家团与跨团调度

## 选择主团

| 专家团 | 可调用技能名 | 工作流 | 模块总数 |
|---|---|---|---:|
|图片与视觉设计专家团|`creative-image-team`|image-design, image-replica|14|
|UI与产品设计专家团|`creative-ui-team`|ui-product|8|
|小红书图文专家团|`creative-xiaohongshu-team`|social-carousel|7|
|社媒情报与增长专家团|`creative-social-team`|social-research, trend-feedback|8|
|文案与内容策略专家团|`creative-copy-team`|copy-directing|7|
|AI影片与短剧专家团|`creative-film-team`|ai-film, narrative-series|10|
|实拍剪辑与后期专家团|`creative-editing-team`|footage-edit, video-replica|16|
|动效与产品演示专家团|`creative-motion-team`|motion-explainer|8|

图片团普通 image-design 使用8个模块，image-replica 使用6个专项模块；后期团 footage-edit 与 video-replica 各使用8个模块。按路线选择成员，不把全部78个模块强制用于每个任务。

按 frontmatter 的技能名从当前宿主目录查找，不假定安装后的文件夹名称。独立团队入口不可见时，本总控仍携带全部78张成员卡和完整编排数据，可沿 [expert_teams.json](../assets/expert_teams.json) 执行，并准确说明入口可见性。

## 交接与协作

总编排负责目标、主团、共享素材、依赖、预算与最终验收。图片/界面/图文各有交付主团；社媒负责证据与表现分析，文案负责精确内容，视频负责镜头，后期负责唯一成片时间线。

交接真实输出和输入版本，明确同一素材的参考角色。使用 [执行合同](team-execution-contract.md)，预算与模式见 [团队注册表](../assets/expert_teams.json)。

## 全部专业模块

### 图片与视觉设计专家团

- [参考图与提示词研究](members/image-reference.md)
- [精确文案与事实锁定](members/image-copy.md)
- [品牌与视觉方向](members/image-art-direction.md)
- [材质、光线与视觉效果](members/image-material-light.md)
- [生成提示词与控制适配](members/image-prompt-adapter.md)
- [原生生成与定向编辑](members/image-generation.md)
- [版式与交付适配](members/image-layout.md)
- [独立视觉审稿](members/image-review.md)
- [参考图分层与可观察结构拆解](members/replica-image-breakdown.md)
- [用户素材理解与替换映射](members/replica-image-map.md)
- [构图、文字与保留区锁定](members/replica-image-lock.md)
- [材质光线与编辑控制适配](members/replica-image-adapt.md)
- [代表图与定向替换执行](members/replica-image-execute.md)
- [替换正确性与未改区审查](members/replica-image-review.md)

### UI与产品设计专家团

- [任务与参考流程研究](members/ui-task-research.md)
- [信息架构与状态建模](members/ui-architecture.md)
- [低保真交互与内容布局](members/ui-wireframe.md)
- [设计系统与品牌规范](members/ui-design-system.md)
- [界面文案与微文案](members/ui-content.md)
- [组件实现与可编辑交付](members/ui-implementation.md)
- [浏览器交互与响应式验收](members/ui-functional-qa.md)
- [独立设计审查与精修](members/ui-design-critique.md)

### 小红书图文专家团

- [平台选题与读者问题](members/xhs-topic.md)
- [分页叙事与信息架构](members/xhs-editorial.md)
- [标题正文与事实编辑](members/xhs-copy.md)
- [组图视觉系统与封面](members/xhs-visual-system.md)
- [图片与素材编排](members/xhs-assets.md)
- [逐页排版与导出](members/xhs-composition.md)
- [跨页审稿与待发包](members/xhs-review-delivery.md)

### 社媒情报与增长专家团

- [研究范围与证据规划](members/social-evidence-scope.md)
- [授权采集与原始快照](members/social-authorized-collect.md)
- [数据清洗与可比性](members/social-dataset-normalize.md)
- [内容结构与受众需求分析](members/social-content-diagnose.md)
- [趋势判断与监测编排](members/social-trend-detect.md)
- [选题机会与制作简报](members/social-opportunity-brief.md)
- [发布回流与实验复盘](members/social-performance-loop.md)
- [独立证据审查](members/social-evidence-audit.md)

### 文案与内容策略专家团

- [事实、受众与表达边界](members/copy-facts-audience.md)
- [角度与内容结构](members/copy-content-architecture.md)
- [主稿与平台改编](members/copy-platform-drafting.md)
- [可拍摄脚本与画面交接](members/copy-script-handoff.md)
- [中文语气与表达精修](members/copy-voice-edit.md)
- [主张与跨版本一致性审查](members/copy-claims-review.md)
- [精确文案锁定与跨团交付](members/copy-lock-delivery.md)

### AI影片与短剧专家团

- [影视参考拆解](members/film-reference.md)
- [剧作与导演意图](members/film-story.md)
- [视觉资产与连续性](members/film-continuity.md)
- [摄影与分镜](members/film-shot-design.md)
- [三维场面预演](members/film-previs.md)
- [提示词与模型适配](members/film-adapter.md)
- [代表镜头试跑](members/film-pilot.md)
- [镜头任务管理](members/film-shot-production.md)
- [剪辑交接](members/film-edit-handoff.md)
- [连续性与实片终检](members/film-final-review.md)

### 实拍剪辑与后期专家团

- [素材摄取与代理](members/post-ingest.md)
- [转写与字词对齐](members/post-transcribe.md)
- [语义选段与纸面剪辑](members/post-select.md)
- [主剪辑与节奏](members/post-assembly.md)
- [画面精修与辅画面](members/post-picture-finish.md)
- [声音与混音](members/post-sound.md)
- [字幕与屏幕文字](members/post-captions.md)
- [导出与视听验收](members/post-delivery-qc.md)
- [原片探测与逐镜拆解](members/replica-video-ingest.md)
- [节拍、字幕与时间线锁定](members/replica-video-timing.md)
- [用户素材语义匹配](members/replica-video-map.md)
- [保留范围与制作路线裁决](members/replica-video-route.md)
- [最难镜头试替换](members/replica-video-pilot.md)
- [分镜替换与工程复用](members/replica-video-execute.md)
- [前中后镜与全片回归](members/replica-video-regression.md)
- [定向修复与可复用交付](members/replica-video-archive.md)

### 动效与产品演示专家团

- [信息结构与演示脚本](members/motion-story.md)
- [真实产品采集](members/motion-capture.md)
- [设计系统与风格帧](members/motion-style.md)
- [镜头语法与时间预演](members/motion-shot-plan.md)
- [可控动画实现](members/motion-build.md)
- [声音节拍与字幕](members/motion-sound-captions.md)
- [定向视觉与动效润色](members/motion-polish.md)
- [渲染交付与审查](members/motion-render-qc.md)

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。
