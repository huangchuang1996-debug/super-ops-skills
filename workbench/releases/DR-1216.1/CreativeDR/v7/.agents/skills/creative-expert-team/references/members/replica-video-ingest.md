# 原片探测与逐镜拆解

模块 ID：replica-video-ingest

## 输入

- brief.json
- 原片

## 方法

1. 读取真实timebase、时长、PTS与音轨，抽样观看及复核镜头边界。
2. 记录画面动作、文字、字幕、转场、声音与镜头目的。

## 产物

- analysis/media_probe.json
- analysis/shotlist.csv
- analysis/reference_evidence.md

## 验收

- 候选切点经过复核
- 推断与观察分开

## 依赖与返工

前置：从已授权简报开始
返工只回本模块或真实受影响的上游，不删已接受媒体。

读取 [复刻合同](../replication-contract.md) 和 [质量合同](../commercial-quality.md)；
用 scripts/commercial_runtime.py 选择适用来源与prompt卡。真实执行器依当前环境核验。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V7 执行增量

保存 local_video_probe 的 summary.json / frames.csv，镜头表每行关联源 SHA256、入出帧、PTS、边界证据与实际检查区间。切点候选必须看连续帧；未知区间明确保留。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
