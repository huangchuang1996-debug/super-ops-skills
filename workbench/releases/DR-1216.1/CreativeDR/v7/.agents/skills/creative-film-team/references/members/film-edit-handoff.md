# 剪辑交接

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-edit-handoff`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 已验收镜头
- script
- 声音与接点要求

## 执行

1．挑选take并写入出点与叙事理由
2．交给footage-post唯一主剪辑，附真实时长和素材来源

## 必须交出的产物

- edit/selected_takes.json
- edit/handoff.json
- 主时间线引用

## 验收

- 所有使用资产真实可读
- 不把提示词或任务ID当成媒体

## 依赖与返工

前置成员：film-shot-production。失败时按问题归属回到：film-story、film-shot-production、film-edit-handoff；保留其他已验收产物。

## 相关技能和工具

- **CapCut video-editing + stdraft-builder + web-collaborative-editing**（`vid-capcut-edit`）：普通已连接账户下进行粗剪、字幕、原子后期和草稿保存；导出单独取回结果。 状态：installed_skill_read_runtime_not_retested。
- **Drama Skills：review/edit 的本地子集**（`vid-drama-review`）：检查剧本提示词与本地已有镜头；本地剪辑仅按真实文件执行。 状态：author_docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
