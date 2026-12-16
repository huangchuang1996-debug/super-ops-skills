# 图片彻底拆解、素材替换与复刻

拆解参考的可观察结构，用用户素材替换指定对象，明确并检查保留范围。

## 执行路线

原生图像编辑优先；独立可编辑版式按实际请求使用。严格保真要求逐项核验，生成式编辑不保证未改像素。

阅读 [复刻与保留合同](replication-contract.md) 及 [商业创作质量合同](commercial-quality.md)。

## 阶段

### brief｜美术/制片

整理参考与目标，保留原始文件，定义替换范围。

- 输入：需求；用户素材
- 产物：brief.json；analysis/source_manifest.json
- 验收：参考真实可读、素材身份清楚。
- 返工：补缺素材，不虚构身份。

### breakdown｜视觉拆解

看原图并分解对象、构图、光线、材质和文字。

- 输入：analysis/source_manifest.json
- 产物：analysis/image_breakdown.json；analysis/reference_evidence.md
- 验收：观察与推断分开。
- 返工：回看对应区域。

### mapping｜素材编辑

查看并映射用户素材。

- 输入：analysis/image_breakdown.json
- 产物：assets/replacement_map.json
- 验收：每槽有语义与适配依据。
- 返工：只补不匹配素材。

### lock｜美术/技术

确定保留区与允许改动，保存基线。

- 输入：assets/replacement_map.json
- 产物：replica/lock_contract.json；replica/baseline_state.json
- 验收：无范围冲突且hash已记录。
- 返工：修范围或路线。

### adapt｜提示词/美术

选择相关商用参考和实际控制。

- 输入：replica/lock_contract.json
- 产物：prompts/replica_image.md；runs/replica_plan.json
- 验收：具体光线材质，真实工具控制。
- 返工：调整适配而不堆关键词。

### pilot｜图像执行

做一张代表性替换并审看。

- 输入：runs/replica_plan.json
- 产物：renders/pilot/；reviews/replica_pilot.json
- 验收：实际看过替换和保留区域。
- 返工：一次定向修复或报告控制缺口。

### produce｜图像执行

按验收方向生产需要的版本。

- 输入：reviews/replica_pilot.json
- 产物：renders/replica/；replica/candidate_state.json；runs/replica_jobs.json
- 验收：真实成果与版本可追溯。
- 返工：保留成功版本。

### compare｜独立视觉审查

对齐比较主体、文字和未改区。

- 输入：renders/replica/；replica/lock_contract.json
- 产物：reviews/replica_review.json
- 验收：工程字段和视觉检查分别记录。
- 返工：给位置、缺陷与最小修复。

### repair｜对应制作模块

仅修已定位缺陷，无缺陷时记录跳过原因。

- 输入：reviews/replica_review.json
- 产物：reviews/repair_log.json
- 验收：没有扩大修改范围。
- 返工：重新审查受影响区域。
- 无需修复时允许有依据地跳过；不能跳过用户明确要求。

### deliver｜制片

交付图像、按需编辑源和实际未满足项。

- 输入：reviews/replica_review.json
- 产物：exports/；delivery_manifest.json
- 验收：文件真实可打开。
- 返工：只重导出错误版本。
