# 导出与视听验收

**所属专家团：** 实拍剪辑与后期专家团；**模块 ID：** `post-delivery-qc`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 已合并画面声音字幕工程

## 执行

1．从唯一工程导出，实际解码探测并记录观看/听检覆盖
2．根据问题回对应轨或只重导出，交付工程与真实文件

## 必须交出的产物

- exports/master.mp4
- 按需平台/无字幕版本
- reviews/qc.json
- delivery_manifest.json

## 验收

- 保存草稿不等于视频导出
- 画幅时长音轨字幕符合brief
- 未检视部分明确标注

## 依赖与返工

前置成员：post-picture-finish、post-sound、post-captions。失败时按问题归属回到：post-picture-finish、post-sound、post-captions、post-delivery-qc；保留其他已验收产物。

## 相关技能和工具

- **CapCut video-editing + stdraft-builder + web-collaborative-editing**（`vid-capcut-edit`）：普通已连接账户下进行粗剪、字幕、原子后期和草稿保存；导出单独取回结果。 状态：installed_skill_read_runtime_not_retested。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
