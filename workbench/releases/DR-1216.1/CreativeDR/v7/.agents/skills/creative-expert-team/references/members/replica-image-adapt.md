# 材质光线与编辑控制适配

模块 ID：replica-image-adapt

## 输入

- replica/lock_contract.json
- capability_snapshot.json

## 方法

1. 用商用参考库编译材质、光线、空间与文字要求。
2. 只传真实支持的参考/编辑控制，保存预算与目标缺陷。

## 产物

- prompts/replica_image.md
- runs/replica_plan.json

## 验收

- 没有虚构mask/seed/negative支持
- 不在未审参考上全图重生成

## 依赖与返工

前置：replica-image-lock
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
