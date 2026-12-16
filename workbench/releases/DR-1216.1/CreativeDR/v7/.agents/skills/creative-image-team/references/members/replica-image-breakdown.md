# 参考图分层与可观察结构拆解

模块 ID：replica-image-breakdown

## 输入

- brief.json
- 原参考图

## 方法

1. 实际看原图，记录画幅、对象、层级、网格、字形和光影。
2. 标出已观察与推断内容；提取构图/材质/排版参考。

## 产物

- analysis/image_breakdown.json
- analysis/reference_evidence.md

## 验收

- 有真实参考与查看记录
- 没有编造原相机或模型参数

## 依赖与返工

前置：从已授权简报开始
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
