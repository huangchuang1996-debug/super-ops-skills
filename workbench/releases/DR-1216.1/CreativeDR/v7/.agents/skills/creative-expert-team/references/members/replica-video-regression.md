# 前中后镜与全片回归

模块 ID：replica-video-regression

## 输入

- edit/replica_project/
- replica/lock_contract.json

## 方法

1. 比较工程字段；审前镜—当前镜—后镜及完整成片。
2. 记录身份、边缘泄漏、连续性、字幕、音轨与导出差异。

## 产物

- exports/replica_review.mp4
- reviews/lock_diff.json
- reviews/replica_review.json

## 验收

- 工程检查不冒充像素不变证明
- 实际播放和技术探测分别记录

## 依赖与返工

前置：replica-video-execute
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
