# 短视频拆镜、素材理解替换与锁定复刻

保留参考的指定结构、时序与声音，用用户素材替换目标槽位或镜头内元素。

## 执行路线

已有可编辑工程换槽优先；压平成片按追踪合成或重建条件处理，生成式路线如实限定保真。

阅读 [复刻与保留合同](replication-contract.md) 及 [商业创作质量合同](commercial-quality.md)。

## 阶段

### brief｜制片/后期

定义替换与保留项，读取原始文件。

- 输入：需求；原片；用户素材
- 产物：brief.json；analysis/source_manifest.json
- 验收：不覆盖原始资产。
- 返工：补必要参考。

### probe｜技术/拆镜

读取真实元数据PTS、候选切点与帧证据。

- 输入：analysis/source_manifest.json
- 产物：analysis/media_probe.json；analysis/shotlist.csv
- 验收：保留timebase并复核边界。
- 返工：修VFR/变速处理。

### timing｜剪辑/字幕/声音

拆字幕、转场、节拍与原音。

- 输入：analysis/shotlist.csv
- 产物：analysis/audio_text_timing.json；replica/baseline_state.json
- 验收：转写来自真实音轨。
- 返工：重查对应片段。

### mapping｜素材编辑

按镜头目的筛用户素材和可用入出点。

- 输入：analysis/shotlist.csv
- 产物：assets/replacement_map.json；analysis/material_gaps.md
- 验收：硬约束和语义适配有依据。
- 返工：补匹配素材而非改变锁定时长。

### lock-route｜技术/导演

确定可行路线和逐项允许修改路径。

- 输入：replica/baseline_state.json；assets/replacement_map.json
- 产物：replica/lock_contract.json；runs/replica_plan.json
- 验收：生成式编辑不冒充严格像素保留。
- 返工：调整实现或如实列控制缺口。

### pilot｜执行/审片

试跑一个风险代表镜头。

- 输入：runs/replica_plan.json
- 产物：renders/pilot/；reviews/replica_pilot.json
- 验收：看实际镜头而不是提示词。
- 返工：先修控制与素材。

### swap｜镜头/剪辑执行

复用基线时间线，替换已允许对象。

- 输入：reviews/replica_pilot.json
- 产物：edit/replica_project/；replica/candidate_state.json；runs/replica_jobs.json
- 验收：剪辑点/轨道/原音策略保持。
- 返工：只改失败槽位。

### conform｜剪辑/声音

在原时间基准还原字幕和混音并出审片。

- 输入：edit/replica_project/
- 产物：exports/replica_review.mp4
- 验收：真实时长与字幕/音乐落点核对。
- 返工：修实际偏移。

### state-compare｜工程审查

用replica_guard比对允许改动与锁定字段。

- 输入：replica/candidate_state.json；replica/lock_contract.json
- 产物：reviews/lock_diff.json
- 验收：只有允许字段改变，基线hash匹配。
- 返工：撤回范围外改动。

### media-review｜独立实片审查

检查前中后镜并播放全片，核技术参数。

- 输入：exports/replica_review.mp4
- 产物：reviews/replica_review.json
- 验收：视觉、声音、时序有真实证据。
- 返工：按时间码定位。

### repair｜对应制作模块

最小修复后重查受影响边界，无缺陷可说明跳过。

- 输入：reviews/replica_review.json
- 产物：reviews/repair_log.json
- 验收：无关镜头保留。
- 返工：回到对应模块。
- 无需修复时允许有依据地跳过；不能跳过用户明确要求。

### deliver｜制片/归档

交付真实母版、工程、映射和保留限制。

- 输入：reviews/replica_review.json
- 产物：exports/master.mp4；delivery_manifest.json；replica/reuse_guide.md
- 验收：工程与素材引用可追溯。
- 返工：修交付缺失。
