# 构图、文字与保留区锁定

模块 ID：replica-image-lock

## 输入

- assets/replacement_map.json
- analysis/image_breakdown.json

## 方法

1. 列出允许修改对象与要锁定的构图/文字/背景。
2. 保存基线hash，按工具能力选可编辑版式或原生编辑路线。

## 产物

- replica/lock_contract.json
- replica/baseline_state.json

## 验收

- 锁定与替换没有冲突
- 严格像素保留不误用生成式保证

## 依赖与返工

前置：replica-image-map
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
