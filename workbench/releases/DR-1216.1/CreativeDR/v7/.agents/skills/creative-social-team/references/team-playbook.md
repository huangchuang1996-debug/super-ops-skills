# 社媒情报与增长专家团｜执行编排

## 成员与交接

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [研究范围与证据规划](members/social-evidence-scope.md) | 简报 | research_plan.json；source_plan.csv |
| [授权采集与原始快照](members/social-authorized-collect.md) | social-evidence-scope | raw/posts.jsonl；raw/comments.jsonl；collection_runs.json |
| [数据清洗与可比性](members/social-dataset-normalize.md) | social-authorized-collect | observations.csv；cohorts.json；data_quality.json |
| [内容结构与受众需求分析](members/social-content-diagnose.md) | social-dataset-normalize | content_patterns.md；audience_needs.json |
| [趋势判断与监测编排](members/social-trend-detect.md) | social-dataset-normalize | trend_signals.json；monitor_plan.json；仅实际创建后scheduler_receipt.json |
| [选题机会与制作简报](members/social-opportunity-brief.md) | social-content-diagnose | opportunity_briefs.json |
| [发布回流与实验复盘](members/social-performance-loop.md) | social-opportunity-brief | performance.csv；experiment_log.json；learnings.md |
| [独立证据审查](members/social-evidence-audit.md) | social-opportunity-brief | review.json |

## 轻量模式

- **purpose**：一次选题/竞品问题
- **platforms**：1–2
- **sample_policy**：先12–20条独立有效样本，不为凑数补造
- **queries_per_platform**：3
- **deep_reads_per_platform**：5–8个代表与反例
- **outputs**：["证据表", "3个选题选1", "缺口说明"]
- **active_members**：["social-evidence-scope", "social-authorized-collect", "social-dataset-normalize", "social-content-diagnose", "social-opportunity-brief", "social-evidence-audit"]
- **conditional_members**：["social-trend-detect仅有多快照或明确监测请求", "social-performance-loop仅有真实发布数据"]


## 完整模式

- **purpose**：持续主题/竞品与创作回流
- **platforms**：2–3
- **sample_policy**：按平台/形式/时间分层50–100条；只深读影响决策的子集
- **queries_per_platform**：5–8，按缺口追加
- **outputs**：["原始快照", "可比数据", "需求和内容模式", "趋势/监测计划", "5–8选题", "发布后版本复盘"]
- **recurring_start**：仅具体授权后使用真实scheduler


## 并行与顺序

- **max_independent_collection_lanes**：2
- **same_login_session**：serial
- **analysis**：清洗完成一个平台即可分析；最后同一数据负责人整合
- **review**：交给未参与起草的实际子代理；不可用时注明顺序独立检查


## 默认预算与停止条件

- **policy_kind**：task_design_default_not_empirical_guarantee
- **retry_per_failed_source**：1
- **topic_proposals_light**：3
- **topic_proposals_full**：5–8
- **cache**：同一来源同一时点只读一次，增量更新
- **stop**：已覆盖决策或最后一批无实质新主题；稀缺证据明确降级


## 跨团交接

- {"to": "copy-strategy", "artifact": "opportunity_briefs.json", "contract": "evidence_ids, one_angle, audience, claims, expires_at, desired_action"}
- {"to": "xiaohongshu-content", "artifact": "opportunity_briefs.json", "contract": "平台特征、样本与需求、格式建议，不能把热门模板当唯一方案"}
- {"to": "image-visual", "artifact": "reference_evidence.json", "contract": "实际看过的参考和用途；图片团自己判断视觉方向"}
- {"to": "ai-film", "artifact": "opportunity_briefs.json", "contract": "已证实观点、可用素材和时效，不越权决定摄影参数"}
- {"from": "all-production-teams", "artifact": "publish_map.json", "contract": "实际content_id、asset_version与发布时间后才启动表现回流"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。
