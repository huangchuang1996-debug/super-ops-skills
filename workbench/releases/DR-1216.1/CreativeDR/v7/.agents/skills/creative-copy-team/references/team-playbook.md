# 文案与内容策略专家团｜执行编排

涉及小红书封面时先执行[封面决策 V6.2](cover-decision-v62.md)，保持具体读者所得、真实参考范围、封面加标题与实际缩略图审查；内部接受、用户反馈和表现证据分别记录。


## 成员与交接

图文任务执行 [V6.1 图文联合创作与验收](visual-editorial-v61.md)。在原 pages/script_board/production_handoff 中按页面或使用位置记录主题、reader_takeaway、visual_role、expected_visual、relation_reason、must_not_imply、准确文案和 asset_id/version，不另建互相冲突的内容计划。资料不足标待制作，不能以无关图或条件备注补齐。

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [事实、受众与表达边界](members/copy-facts-audience.md) | 简报 | message_brief.json；claims.json；voice_rules.json |
| [角度与内容结构](members/copy-content-architecture.md) | copy-facts-audience | content_outline.json |
| [主稿与平台改编](members/copy-platform-drafting.md) | copy-content-architecture | copy_master.md；platform_variants.json |
| [可拍摄脚本与画面交接](members/copy-script-handoff.md) | copy-platform-drafting | script_board.csv；asset_requests.json |
| [中文语气与表达精修](members/copy-voice-edit.md) | copy-platform-drafting | copy_edit.md；edit_log.json |
| [主张与跨版本一致性审查](members/copy-claims-review.md) | copy-voice-edit | claim_review.json |
| [精确文案锁定与跨团交付](members/copy-lock-delivery.md) | copy-claims-review | copy.lock.json；production_handoff.json |

## 轻量模式

- **purpose**：单篇正文/标题/局部修改
- **drafts**：1
- **headline_candidates_max**：3
- **style_passes_max**：1
- **independent_reviews**：1
- **active_members**：["copy-facts-audience", "copy-content-architecture", "copy-platform-drafting", "copy-voice-edit", "copy-claims-review", "copy-lock-delivery"]
- **conditional_members**：["copy-script-handoff用于视频、配图或多页交接；简单任务可合并执行，保留逐位置图文关系"]


## 完整模式

- **purpose**：多渠道活动/图文视频共用主稿
- **master_drafts**：1
- **variants**：仅用户要求和实际制作所需平台
- **targeted_revision_max**：2
- **shared_records**：["claims.json", "voice_rules.json", "copy.lock.json"]
- **script_handoff**：需要时生成，不默认每篇都影视化


## 并行与顺序

- **draft_after**：先核对事实和结构、保留用户锁定原句；图文与美术共同确定表达职责和素材可行性后冻结新生产稿
- **parallel_tasks**：["标题候选与独立事实补查", "不同平台改编；一个主稿所有者"]
- **not_parallel**：["同一最终稿多人覆盖", "未定事实前大量润色"]
- **review**：独立审查实际文本；已有合成页时实际看图并记录页码/位置、相关性与具体依据，尚未制作时只声明文案验收


## 默认预算与停止条件

- **policy_kind**：task_design_default_not_empirical_guarantee
- **angles_max**：3
- **selected_angles**：1
- **headline_candidates_max**：3
- **primary_cta_default**：1
- **repair**：只改不合格文本单元，不整稿无目的重写


## 跨团交接

- {"from": "social-intelligence", "artifact": "opportunity_briefs.json", "contract": "证据和选题输入，不复制未经证实结论"}
- {"to": "image-visual", "artifact": "copy.lock.json + 页面/使用位置对照记录", "contract": "准确文案、主题/reader_takeaway/visual_role/expected_visual/relation_reason/must_not_imply、asset_id/version与缺口；旧图也重审语义"}
- {"to": "ui-design", "artifact": "copy.lock.json", "contract": "字段、按钮、错误/空态文本和语义"}
- {"to": "xiaohongshu-content", "artifact": "copy.lock.json + script_board.csv", "contract": "页面顺序、逐位置图文分工、准确文案和实际资产版本；最终合成页交主团审核，画质合格不替代图文相关"}
- {"to": "ai-film", "artifact": "script_board.csv + copy.lock.json", "contract": "旁白/字幕/屏幕字分别交付；摄影镜头由视频团负责"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。

## V7 作业补强

执行[本团V7](team-execution-v7.md)，沿用原成员与资产ID，不再增设无产物的角色。研究→方向→素材拓扑→准确文字→实际输出→具体返修连接在同一简报。需要精确文字或可编辑层时，轻量任务也保留必要排版；简单点改不强制完整生产链。来源按[prompt检索](prompt-research-v7.md)少量读取。
