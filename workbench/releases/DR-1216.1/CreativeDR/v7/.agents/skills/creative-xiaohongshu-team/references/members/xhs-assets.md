# 图片与素材编排

**所属专家团：** 小红书图文专家团；**模块 ID：** `xhs-assets`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- design/card_system.json
- content/pages.json
- 用户素材

## 执行

1．优先复用真实素材，但按当前页purpose与visual_role重新审核适用性；旧图画质通过不等于用途通过。
2．逐页将actual asset_id/version绑定expected_visual与relation_reason；缺图时按内容任务调用原生imagegen，保持共同风格。
3．保存真实来源、事实范围、提示词与输出；实际看图核对主体/动作/关系，偏题先修选图而非继续装饰。

## 必须交出的产物

- assets/asset_registry.json
- renders/pages/
- prompts/

## 验收

- 真实文件存在，资产与当前页绑定明确
- 实际画面支撑本页含义，不能仅与行业泛泛相关
- 不把生成示意图当真实门店、产品功能或路线证据

## 依赖与返工

前置成员：xhs-copy、xhs-visual-system。失败时按问题归属回到：xhs-assets；保留其他已验收产物。

## 相关技能和工具

- **宿主原生图像生成与编辑**（`native-imagegen`）：使用当前 image_gen.imagegen 等实际暴露的原生能力及其参考图接口。 状态：available_current_session。
- **YouMind AI Image Prompts**（`youmind-prompts`）：检索公开提示词及对应样图，用宿主模型解释可迁移的构图和光线；不承担生成。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V6.1 优先合同

执行[图文联合创作与实际验收](../visual-editorial-v61.md)。保持同一页面计划与实际资产版本；不能以通用画质、提示词或技术导出成功代替本页图文审稿。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。以 asset_basis 和真实素材来源决定封面。无真实店面/产品/体验素材时，可用诚实文字、图解、概念示意或提出拍摄方案，不能生成假顾客/店照充当亲测证据。素材参考作用与使用授权分开。
