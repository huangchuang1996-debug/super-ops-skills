# 字幕与屏幕文字

**所属专家团：** 实拍剪辑与后期专家团；**模块 ID：** `post-captions`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 对齐稿
- 实际时间线
- 版式规格

## 执行

1．对原始话语校字，按镜头和可读性断句
2．检查安全区、换行、入出时间与实际画面

## 必须交出的产物

- edit/captions.srt
- 可编辑字幕轨或Caption JSON

## 验收

- 不把摘要写成逐字字幕
- 字幕请求只走字幕/后期，不启动新粗剪

## 依赖与返工

前置成员：post-assembly、post-transcribe。失败时按问题归属回到：post-transcribe、post-captions；保留其他已验收产物。

## 相关技能和工具

- **CapCut video-editing + stdraft-builder + web-collaborative-editing**（`vid-capcut-edit`）：普通已连接账户下进行粗剪、字幕、原子后期和草稿保存；导出单独取回结果。 状态：installed_skill_read_runtime_not_retested。
- **Remotion Captions**（`vid-remotion-captions`）：使用已有/本地转写字幕，按 Caption JSON 处理与显示。 状态：installed_skill_read_runtime_not_retested。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
