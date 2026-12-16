# 节拍、字幕与时间线锁定

模块 ID：replica-video-timing

## 输入

- analysis/shotlist.csv
- 真实音轨/字幕

## 方法

1. 保留原有理数timebase、半开镜头区间和速度关系。
2. 锁定字幕出现时间、音乐落点、转场与原音策略。

## 产物

- replica/baseline_state.json
- analysis/audio_text_timing.json

## 验收

- 没有根据画面猜真实台词
- 记录VFR/变速处理

## 依赖与返工

前置：replica-video-ingest
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
