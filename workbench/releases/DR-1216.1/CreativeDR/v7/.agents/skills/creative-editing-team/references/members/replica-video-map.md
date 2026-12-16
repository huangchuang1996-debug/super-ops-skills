# 用户素材语义匹配

模块 ID：replica-video-map

## 输入

- analysis/shotlist.csv
- 用户素材

## 方法

1. 实际看素材，筛身份、动作方向、长度、可裁切范围和内容任务。
2. 为每个候选写采用/拒绝理由与可用入出点。

## 产物

- assets/replacement_map.json
- analysis/material_gaps.md

## 验收

- 缺素材不乱塞
- 替换后仍完成原镜头的语义任务

## 依赖与返工

前置：replica-video-ingest
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V7 执行增量

每个槽记录 keep/replace/rebuild、真实看过的用户素材文件/帧、观察到的对象/动作/光色与采用拒绝理由。inspection_evidence 按 V7 合同填入；文件名和 inspected 布尔值不能证明理解。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
