# 代表图与定向替换执行

模块 ID：replica-image-execute

## 输入

- runs/replica_plan.json
- prompts/replica_image.md

## 方法

1. 使用实际原生图像工具或适用独立排版工程做一次代表替换。
2. 看真实结果后只修对应对象；保留已接受部分。

## 产物

- renders/replica/
- runs/replica_jobs.json
- replica/candidate_state.json

## 验收

- 实际产物可打开
- 不把预演或计划标成成图

## 依赖与返工

前置：replica-image-adapt
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
