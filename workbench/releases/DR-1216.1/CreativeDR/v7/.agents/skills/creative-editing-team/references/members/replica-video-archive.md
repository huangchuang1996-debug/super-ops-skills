# 定向修复与可复用交付

模块 ID：replica-video-archive

## 输入

- reviews/replica_review.json
- reviews/lock_diff.json

## 方法

1. 只修失败槽位或相关前后接点，成功镜头保留。
2. 交付母版、真实可编辑工程、替换矩阵、锁定记录与来源条件。

## 产物

- exports/master.mp4
- delivery_manifest.json
- replica/reuse_guide.md

## 验收

- 未达保真目标如实列出
- 下一次替换能复用实际工程而非只有提示词

## 依赖与返工

前置：replica-video-regression
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
