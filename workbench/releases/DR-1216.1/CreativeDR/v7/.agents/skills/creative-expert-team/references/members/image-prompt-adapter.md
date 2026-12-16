# 生成提示词与控制适配

**所属专家团：** 图片与视觉设计专家团；**模块 ID：** `image-prompt-adapter`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- design/art_direction.json
- design/material_light_spec.json
- copy/final.txt
- research/references.json
- capability_snapshot.json
- 当前页面/使用位置的图文对照记录与准确文案版本

## 执行

1．按本页主题、reader_takeaway、visual_role 与 expected_visual 编译可见主体、动作、关系或概念，再组织构图、光线材质、精确文字、禁止项和保留项。将 must_not_imply 写成必要限制，不把构图或风格参考误写成该门店/产品的真实事实。
2．把每张真实参考赋予identity/style/composition/palette角色，确认工具可以接收。
3．提示词只写可用控制；保存版本、使用位置、relation_reason 和引用资产的 asset_id/version，提交前检查文字、朝向及输出用途。新资产尚未生成时记录待绑定，不虚构返回资产。

## 必须交出的产物

- prompts/main.md
- runs/input_manifest.json

## 验收

- 没有用多格看板冒充单张输入
- 关键身份/文字约束可追踪
- 不编造seed/遮罩/精确尺寸等参数
- 提示词保留本页实际要表达的意思，没有退化成仅靠行业名词与风格形容词生成装饰图

## 依赖与返工

前置成员：image-material-light、image-copy。失败时按问题归属回到：image-prompt-adapter；保留其他已验收产物。

## 相关技能和工具

- **宿主原生图像生成与编辑**（`native-imagegen`）：使用当前 image_gen.imagegen 等实际暴露的原生能力及其参考图接口。 状态：available_current_session。
- **YouMind AI Image Prompts**（`youmind-prompts`）：检索公开提示词及对应样图，用宿主模型解释可迁移的构图和光线；不承担生成。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-image-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
