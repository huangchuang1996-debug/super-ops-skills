# 图片与视觉设计专家团｜执行编排

涉及小红书封面时先执行[封面决策 V6.2](cover-decision-v62.md)，保持具体读者所得、真实参考范围、封面加标题与实际缩略图审查；内部接受、用户反馈和表现证据分别记录。


## 成员与交接

执行 [V6.1 图文联合创作与验收](visual-editorial-v61.md)。每个页面/使用位置接收主题、reader_takeaway、visual_role、expected_visual、relation_reason、must_not_imply、准确文案及 asset_id/version；计划缺图时保留待制作状态，交付时使用真实绑定。文案与图像先共同明确职责和素材可行性，再冻结新生产稿；用户已锁定文字全程保留。复用资产必须重新审核本次语义，不能继承其他用途的通过结论。

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [参考图与提示词研究](members/image-reference.md) | 简报 | research/references.json；research/visual_findings.md |
| [精确文案与事实锁定](members/image-copy.md) | 简报 | copy/final.txt；copy/claims.json |
| [品牌与视觉方向](members/image-art-direction.md) | image-reference、image-copy | design/art_direction.json；design/layout_intent.md |
| [材质、光线与视觉效果](members/image-material-light.md) | image-art-direction | design/material_light_spec.json |
| [生成提示词与控制适配](members/image-prompt-adapter.md) | image-material-light、image-copy | prompts/main.md；runs/input_manifest.json |
| [原生生成与定向编辑](members/image-generation.md) | image-prompt-adapter | assets/main_image；runs/generation_log.json |
| [版式与交付适配](members/image-layout.md) | image-generation | exports/；design/editable_source_when_requested；delivery_manifest.json |
| [独立视觉审稿](members/image-review.md) | image-layout | reviews/visual_qc.json；reviews/repair_brief.json |

## 轻量模式

- **use_when**：单张主视觉/封面，事实简单且已有素材。
- **active_members**：["image-reference", "image-copy", "image-art-direction", "image-material-light", "image-prompt-adapter", "image-generation", "image-layout", "image-review"]
- **behavior**：所有必需交接仍保留，但材质规则并入美术方向，简单导出并入图像执行；不默认调用复杂特效，精确中文或后续修改需要时保留独立排版。通常2名真实执行者或单代理顺序完成，避免轻任务多轮委派。
- **role_merges**：{"image-art-direction": ["image-material-light"], "image-generation": ["image-layout"]}
- **invariant**：合并执行不等于漏掉必要产物和审查；可省略不适用的工具/文件，不能假造上游已经产出。


## 完整模式

- **use_when**：品牌商业图、人物或产品一致性、密集文字、系列图/多尺寸交付。
- **active_members**：["image-reference", "image-copy", "image-art-direction", "image-material-light", "image-prompt-adapter", "image-generation", "image-layout", "image-review"]
- **behavior**：使用完整资产/方向/提示词/生成/版式/审稿链；复杂UI画面请求转UI团提供真实界面。


## 并行与顺序

- **max_simultaneous_workers**：3
- **parallel_groups**：[["image-reference", "image-copy"]]
- **serial_constraints**：["先冻结一个视觉方向，再编译生成提示词", "先有真实结果，再进行视觉审稿", "一个主图的生成/编辑串行，避免不同专家互相覆盖"]


## 默认预算与停止条件

- **kind**：默认资源政策，可按用户预算调整，非质量保证
- **references_light**：3
- **references_full_max**：6
- **prompt_examples_max**：3
- **visual_directions_final**：1
- **single_image_primary_generations**：1
- **single_image_targeted_edits_max**：1
- **series_policy**：每个新增主体资产单独列预算，复用已有合格图；不默认多模型抽卡。
- **review_passes**：首次审稿1轮；修复后复核改动及受影响使用位置，仍有阻断缺陷不交付为已通过


## 跨团交接

- {"to": "copy-strategy", "when": "品牌定位或重要商业主张缺失", "artifact": "brief + claims.json", "return": "冻结文案与事实依据"}
- {"to": "ui-design", "when": "图片中需要真实产品界面", "artifact": "界面任务/尺寸/品牌tokens", "return": "真实UI截图或可编辑稿与状态说明"}
- {"to": "xiaohongshu-content", "when": "提供/复用页面素材或将主视觉扩成多页图文", "artifact": "图片、准确文案、主题/reader_takeaway/visual_role/expected_visual/relation_reason/must_not_imply、asset_id/version及验收范围", "return": "逐页审核后的图文待发包；素材通过不替代最终页面通过"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。

## V7 作业补强

执行[本团V7](team-execution-v7.md)，沿用原成员与资产ID，不再增设无产物的角色。研究→方向→素材拓扑→准确文字→实际输出→具体返修连接在同一简报。需要精确文字或可编辑层时，轻量任务也保留必要排版；简单点改不强制完整生产链。来源按[prompt检索](prompt-research-v7.md)少量读取。
