# 替换正确性与未改区审查

模块 ID：replica-image-review

## 输入

- renders/replica/
- replica/lock_contract.json

## 方法

1. 对比参考与结果的主体、排版、文字、光影与未改区。
2. 工程字段检查与真实图像审查分别记录，定向返工后交付。

## 产物

- reviews/replica_review.json
- exports/
- delivery_manifest.json

## 验收

- 差异与位置可定位
- 未满足的保真条件明示

## 依赖与返工

前置：replica-image-execute
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
