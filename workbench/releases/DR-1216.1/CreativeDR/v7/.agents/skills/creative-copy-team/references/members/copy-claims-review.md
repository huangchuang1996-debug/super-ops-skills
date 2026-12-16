# 主张与跨版本一致性审查

**所属专家团：** 文案与内容策略专家团；**模块 ID：** `copy-claims-review`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- copy_edit.md
- platform_variants.json
- claims.json
- 证据原文
- 图文对照记录及实际合成页（若尚未制作，明确只审文案，不提前批准成品）

## 执行

1．独立逐条核对主张、引语、数字、对象与CTA条件
2．查可能/必然、部分/全部等确定程度变化
3．核对跨平台版本及可拍脚本一致
4．定位问题，只退回对应原子单元
5．已有合成页时实际看图，检查文字与画面是否共同支持 reader_takeaway、是否暗示不存在的经历/设施/效果，以及用户锁定原句是否保留；按页码/位置和 asset_id/version 记录可见依据。配图不相关时退回选图/美术，不强行改用户原句来迁就素材。

## 必须交出的产物

- claim_review.json

## 验收

- 查的是实际成稿而非大纲
- 无证据的可核查事实、性能或效果承诺被修正；品牌态度和愿景不被机械当作事实断言降级
- 每条阻断问题给具体修复位置
- 文案审查与成品图文审查分别声明范围；没有实际看图不声称相关性通过

## 依赖与返工

前置成员：copy-voice-edit。失败时按问题归属回到：copy-facts-audience、copy-content-architecture、copy-voice-edit；保留其他已验收产物。

## 相关技能和工具

- **Marketing Skills / copy-editing**（`marketing-copy-editing`）：现有宿主分项修订清晰度、声音、证据和表达 状态：docs_verified_not_installed。
- **宿主原生网页搜索**（`native-search`）：使用当前宿主提供的检索工具，不接独立搜索API 状态：tool_schema_available_target_runtime_unverified。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
