# 事实、受众与表达边界

**所属专家团：** 文案与内容策略专家团；**模块 ID：** `copy-facts-audience`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief.json
- 产品原材料
- opportunity_briefs.json（如有）
- 已有品牌声音

## 执行

1．提取主受众、单一行动目标与真实事实
2．标事实/假设/创作想象
3．锁定不可改词、禁用承诺和需要的证据
4．仅真正阻断的信息集中提问一次

## 必须交出的产物

- message_brief.json
- claims.json
- voice_rules.json

## 验收

- 不重复询问已有资料
- 每个可核实主张可追源
- 无证据不冒充亲测/销量/功效

## 依赖与返工

前置成员：可从确认后的简报开始。失败时按问题归属回到：copy-facts-audience；保留其他已验收产物。

## 相关技能和工具

- **Marketing Skills / product-marketing**（`marketing-product-context`）：使用当前宿主维护受众、产品事实、定位与品牌语气 状态：docs_verified_not_installed。
- **Marketing Skills / customer-research**（`marketing-customer-research`）：分析用户已给资料和已授权公开内容；由宿主归纳需求 状态：docs_verified_not_installed。
- **宿主原生网页搜索**（`native-search`）：使用当前宿主提供的检索工具，不接独立搜索API 状态：tool_schema_available_target_runtime_unverified。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-copy-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
