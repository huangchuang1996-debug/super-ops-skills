# AI影片与短剧专家团｜执行编排

## 成员与交接

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [影视参考拆解](members/film-reference.md) | 简报 | research/reference_board.md；research/sources.json |
| [剧作与导演意图](members/film-story.md) | film-reference | bible/treatment.md；bible/script.md；bible/beats.csv；episodes/outline.csv（系列时） |
| [视觉资产与连续性](members/film-continuity.md) | film-story | bible/characters.json；bible/scenes.json；bible/continuity.json；assets/asset_registry.json |
| [摄影与分镜](members/film-shot-design.md) | film-story、film-continuity | shots/shots.json；shots/shot_list.csv；storyboard/SH###/frame.png |
| [三维场面预演](members/film-previs.md) | film-shot-design | previs/scene.blend；previs/camera_tracks.json；previs/animatic.mp4；previs/controls/ |
| [提示词与模型适配](members/film-adapter.md) | film-continuity、film-shot-design、film-previs | prompts/SH###.md；prompts/reference_matrix.csv；runs/generation_plan.json |
| [代表镜头试跑](members/film-pilot.md) | film-adapter | runs/pilot.json；renders/pilot/；reviews/pilot.md |
| [镜头任务管理](members/film-shot-production.md) | film-pilot | renders/SH###/take_##.mp4；runs/job_ledger.json |
| [剪辑交接](members/film-edit-handoff.md) | film-shot-production | edit/selected_takes.json；edit/handoff.json；主时间线引用 |
| [连续性与实片终检](members/film-final-review.md) | film-edit-handoff | reviews/qc.json；reviews/change_log.md；delivery_manifest.json |

## 轻量模式

- **use_when**：单场景、少身份、短片；用户未明确要求复杂白模
- **retain**：["剧作目的", "参考/身份锚点", "每镜初态终态", "一次代表试跑", "实际审片"]
- **optional**：["无空间或运镜风险时可记录理由跳过3D预演"]


## 完整模式

- **use_when**：多角色、多场景、强空间/运镜、产品形态重要或系列内容
- **add**：["连续性台账", "空间图与真实白模", "系列资产版本", "逐镜参考矩阵", "独立终检"]


## 并行与顺序

- **allowed**：["剧本锁定后的独立身份/场景资产", "独立参考研究", "试跑通过后的无连续性依赖镜头"]
- **sequential**：["初态/末态相依镜头", "白模到控制适配", "试跑到扩产"]
- **default_generation_concurrency**：2
- **single_owner**：总导演合并镜头与叙事版本，主剪辑维护唯一时间线


## 默认预算与停止条件

- **policy**：默认建议，不是工具参数或质量保证；用户预算优先
- **pilot**：先1个代表镜头，使用工具支持的最短有效时长
- **repair**：允许1次有原因定向修复后重新判断路线
- **production**：每镜先1个take，失败只修该镜
- **retry**：超时先查询原任务ID，避免重复计费


## 跨团交接

- {"to": "image-visual", "purpose": "身份锚点/场景/产品关键帧", "contract": "同一brief/style/资产版本和每张参考角色"}
- {"to": "footage-post", "purpose": "唯一成片剪辑与声音字幕", "contract": "已验收真实镜头、入出点、实际时长、叙事和音画接点"}
- {"to": "social-intelligence", "purpose": "内容表现回流", "contract": "仅真实发布后关联content_id、版本和同口径观察窗口"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。
