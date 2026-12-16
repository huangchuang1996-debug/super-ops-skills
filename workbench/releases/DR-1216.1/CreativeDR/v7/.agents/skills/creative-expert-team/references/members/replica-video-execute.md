# 分镜替换与工程复用

模块 ID：replica-video-execute

## 输入

- reviews/replica_pilot.json
- assets/replacement_map.json

## 方法

1. 通过的换槽复用工程，其余按已验收路线执行。
2. 保持一个时间线负责人；保存素材版本和原任务，避免重复提交。

## 产物

- edit/replica_project/
- runs/replica_jobs.json
- replica/candidate_state.json

## 验收

- 剪辑点不被素材长度偷偷改变
- 没有未经授权改音乐或加入素材原音

## 依赖与返工

前置：replica-video-pilot
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
