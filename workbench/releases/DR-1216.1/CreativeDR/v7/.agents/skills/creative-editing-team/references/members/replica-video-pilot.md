# 最难镜头试替换

模块 ID：replica-video-pilot

## 输入

- runs/replica_plan.json
- replica/lock_contract.json

## 方法

1. 只做一个最能暴露遮挡、身份或运动问题的镜头。
2. 观看实际结果，检验保留条件后才扩展。

## 产物

- renders/pilot/
- reviews/replica_pilot.json

## 验收

- 试跑是实际媒体
- 预算及可恢复任务ID有记录

## 依赖与返工

前置：replica-video-route
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
