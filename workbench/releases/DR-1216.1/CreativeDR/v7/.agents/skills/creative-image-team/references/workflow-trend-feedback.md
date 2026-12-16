# 热点跟踪、发布回流与复盘

工作流ID：`trend-feedback`

监测主题→多次快照→去重与变化→内容建议→发布版本回流→复盘。

## 选择与真实能力

公共热榜/RSS/无Key页面变化+真实部署调度；本人后台导出或官方OAuth。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

监测配置、持续快照、事件合并表、热点简报、发布版本映射、实验与复盘记录。

## 阶段、交接与返工

### 1. monitor-plan · 研究/运营

定义主题、平台、账号、频率、交付位置和触发条件。

输入：目标、已有授权。

交付：monitor/config.json、monitor/sources.json。

进入下一阶段的检查：具体计划与真实运行状态分开；不凭Skill存在声称已监测。

不通过时：缺时间/目的地时先出可审阅计划，不虚构后台任务。

### 2. schedule · 调度负责人

仅在具体定时任务已被要求时配置可用自动化/dot或本地常驻任务，并验返回状态。

输入：monitor/config.json。

交付：monitor/scheduler_receipt.json。

进入下一阶段的检查：数据源持续可达；本地电脑关闭不能承诺云端照常抓。

不通过时：修部署/来源或报告准确阻塞，不用另买API掩盖缺口。

### 3. snapshot · 采集/整理

按时间附加快照，记录首次/最近出现、榜位、互动分项和抓取质量。

输入：monitor/sources.json。

交付：data/observations.csv、data/events.json。

进入下一阶段的检查：同一事件跨站去重保留源；数值不跨平台直接求和排名。

不通过时：修去重或采样口径。

### 4. signals · 分析+编辑

区分新出现、连续在榜、回流和区间增量；提出时效内容建议。

输入：data/observations.csv。

交付：reports/digest.md、content/topic_briefs/。

进入下一阶段的检查：至少两个同口径快照才算区间变化；声明不确定性。

不通过时：补样本或只报告当前状态。

### 5. feedback · 运营+分析

把实际发布的版本ID与24/48/72小时等用户选定快照关联。

输入：publish/records.json、data/observations.csv。

交付：metrics/performance.csv、metrics/review.md。

进入下一阶段的检查：未发布不造content_id；竞品公开数与本人后台数据分开。

不通过时：修版本对应或重新采样。

### 6. iterate · 总导演

根据证据更新下一轮角度、模板与制作假设。

输入：metrics/review.md。

交付：content/next_experiment.md、bible/version_log.md。

进入下一阶段的检查：一次选择主要变量；不把一篇涨跌当普遍规律。

不通过时：保留原版，明确变更影响范围。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。
