# 视觉资产与连续性

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-continuity`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- script
- 用户身份/产品资料
- style方向

## 执行

1．给角色妆造、产品、场景和道具稳定ID与状态
2．委派图片团或原生工具生产身份锚点，实际查看后冻结资产版本

## 必须交出的产物

- bible/characters.json
- bible/scenes.json
- bible/continuity.json
- assets/asset_registry.json

## 验收

- 相同ID的身份与比例一致
- 变化有状态/版本，依赖镜头可定位

## 依赖与返工

前置成员：film-story。失败时按问题归属回到：film-continuity；保留其他已验收产物。

## 相关技能和工具

- **Drama Skills：assets/image-prompts**（`vid-drama-assets`）：设定、参考图提示词和连续性文档由宿主执行；实际生图交原生能力。 状态：author_docs_verified_not_installed。
- **原生图像生成与编辑**（`vid-native-image`）：以宿主原生图像工具完成身份、场景和关键帧。 状态：tool_exposed_not_run_in_this_subtask。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
