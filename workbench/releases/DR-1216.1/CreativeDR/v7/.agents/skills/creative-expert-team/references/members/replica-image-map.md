# 用户素材理解与替换映射

模块 ID：replica-image-map

## 输入

- analysis/image_breakdown.json
- 用户素材

## 方法

1. 实际看用户素材，识别身份、比例、方向和清晰度。
2. 逐槽匹配语义任务与硬约束，记录无法完成的缺口。

## 产物

- assets/replacement_map.json

## 验收

- 每个替换有slot和证据
- 不按文件名猜素材内容

## 依赖与返工

前置：replica-image-breakdown
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
