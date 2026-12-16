# 素材摄取与代理

**所属专家团：** 实拍剪辑与后期专家团；**模块 ID：** `post-ingest`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 用户视频/音频或film镜头

## 执行

1．探测媒体、音轨、时长、方向、帧率与VFR
2．保留原件，只在必要时生成可回源代理

## 必须交出的产物

- media/index.csv
- media/probe.json
- 必要代理和时码映射

## 验收

- 媒体真实可读
- 代理与原件时码映射准确

## 依赖与返工

前置成员：可从确认后的简报开始。失败时按问题归属回到：post-ingest；保留其他已验收产物。

## 相关技能和工具

- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
