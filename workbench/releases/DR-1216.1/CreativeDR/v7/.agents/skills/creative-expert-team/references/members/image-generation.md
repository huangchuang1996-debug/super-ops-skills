# 原生生成与定向编辑

**所属专家团：** 图片与视觉设计专家团；**模块 ID：** `image-generation`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- prompts/main.md
- runs/input_manifest.json

## 执行

1．调用真实可用原生生成工具并保存返回结果和尝试ID。
2．先观察完整结果，判断主体、文字、结构、光线及本页 expected_visual 是否成立；语义偏题回到页面意图/美术/提示词，不只润色材质。将实际 asset_id/version 绑定到页面或使用位置，复用资产也检查本次 relation_reason。
3．只对已定位缺陷进行一次必要的定向编辑，明确保留成功区域；到预算边界如实交付限制。

## 必须交出的产物

- assets/main_image
- runs/generation_log.json

## 验收

- 有真实可打开图像
- 编辑前已看目标图
- 未超出生成次数与费用授权
- 实际可见内容满足本次用途；画质合格与页面适用性分别记录，尚未排版时不提前批准最终合成页

## 依赖与返工

前置成员：image-prompt-adapter。失败时按问题归属回到：image-reference、image-art-direction、image-prompt-adapter、image-generation；保留其他已验收产物。

## 相关技能和工具

- **宿主原生图像生成与编辑**（`native-imagegen`）：使用当前 image_gen.imagegen 等实际暴露的原生能力及其参考图接口。 状态：available_current_session。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-image-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
