# 连续性与实片终检

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-final-review`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 实际review.mp4
- brief
- bible
- 主剪辑返回记录

## 执行

1．独立对照实际成片的身份、空间、动作、因果、字幕和声音
2．给缺陷时间码与最小返工目标，保留已通过镜头

## 必须交出的产物

- reviews/qc.json
- reviews/change_log.md
- delivery_manifest.json

## 验收

- 视听观察与技术检查分别记录
- 未实际查看/听到的部分不能标通过
- 正式输出文件可打开且对应工程

## 依赖与返工

前置成员：film-edit-handoff。失败时按问题归属回到：film-story、film-continuity、film-shot-design、film-adapter、film-edit-handoff；保留其他已验收产物。

## 相关技能和工具

- **Drama Skills：review/edit 的本地子集**（`vid-drama-review`）：检查剧本提示词与本地已有镜头；本地剪辑仅按真实文件执行。 状态：author_docs_verified_not_installed。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
