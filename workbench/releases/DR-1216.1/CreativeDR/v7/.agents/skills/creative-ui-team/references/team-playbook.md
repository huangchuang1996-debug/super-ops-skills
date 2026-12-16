# UI与产品设计专家团｜执行编排

## 成员与交接

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [任务与参考流程研究](members/ui-task-research.md) | 简报 | research/user_tasks.json；research/patterns.md |
| [信息架构与状态建模](members/ui-architecture.md) | ui-task-research | design/flows.json；design/state_matrix.csv |
| [低保真交互与内容布局](members/ui-wireframe.md) | ui-architecture | design/wireframes/；reviews/wireframe_walkthrough.md |
| [设计系统与品牌规范](members/ui-design-system.md) | ui-wireframe | design/DESIGN.md；design/tokens.json |
| [界面文案与微文案](members/ui-content.md) | ui-architecture | copy/ui_strings.json |
| [组件实现与可编辑交付](members/ui-implementation.md) | ui-design-system、ui-content | app/；design/editable_source_when_requested |
| [浏览器交互与响应式验收](members/ui-functional-qa.md) | ui-implementation | reviews/interaction_qa.json；reviews/screenshots/ |
| [独立设计审查与精修](members/ui-design-critique.md) | ui-implementation | reviews/design_critique.json；reviews/polish_patch.md |

## 轻量模式

- **use_when**：单页面或一个关键流程，已有项目和技术栈。
- **active_members**：["ui-task-research", "ui-architecture", "ui-wireframe", "ui-design-system", "ui-content", "ui-implementation", "ui-functional-qa", "ui-design-critique"]
- **behavior**：线框以简洁结构说明完成，不另建大型Figma项目；轻量审查可由独立审稿者一次覆盖功能与设计，但记录两类证据。直接复用现有组件。
- **role_merges**：{"ui-architecture": ["ui-wireframe"], "ui-functional-qa": ["ui-design-critique"]}
- **invariant**：合并执行不等于漏掉必要产物和审查；可省略不适用的工具/文件，不能假造上游已经产出。


## 完整模式

- **use_when**：新产品、多页面、多状态、团队交付或设计系统迁移。
- **active_members**：["ui-task-research", "ui-architecture", "ui-wireframe", "ui-design-system", "ui-content", "ui-implementation", "ui-functional-qa", "ui-design-critique"]
- **behavior**：先打通一条代表性复杂流程再扩展页面，始终用一个token系统。


## 并行与顺序

- **max_simultaneous_workers**：3
- **parallel_groups**：[["ui-design-system", "ui-content"], ["ui-functional-qa", "ui-design-critique"]]
- **serial_constraints**：["IA确定后才能线框/内容", "同一个组件目录只由一个实现者写", "审查者输出问题清单，修改回到实现负责人"]


## 默认预算与停止条件

- **wireframe_alternatives_max**：2
- **selected_design_systems**：1
- **pilot_flows**：1
- **default_review_viewports_css_px**：[360, 768, 1440]
- **viewport_note**：规划的初始测试点，可按项目改变；未经实际运行不能写已测。
- **routine_repair_rounds_max**：2
- **image_generation**：仅实际需要新主视觉才调用图片团，不默认生图。


## 跨团交接

- {"to": "image-visual", "when": "需品牌主视觉/图标场景素材", "artifact": "资产尺寸用途、tokens、保留区域", "return": "已审图素材+来源+编辑限制"}
- {"to": "copy-strategy", "when": "需要产品定位/营销页叙事", "artifact": "用户任务与事实表", "return": "准确价值主张与页面文案"}
- {"to": "motion-design", "when": "真实产品演示视频", "artifact": "已验收可运行界面、演示状态与流程", "return": "产品演示成片"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。

## V7 作业补强

执行[本团V7](team-execution-v7.md)，沿用原成员与资产ID，不再增设无产物的角色。研究→方向→素材拓扑→准确文字→实际输出→具体返修连接在同一简报。需要精确文字或可编辑层时，轻量任务也保留必要排版；简单点改不强制完整生产链。来源按[prompt检索](prompt-research-v7.md)少量读取。
