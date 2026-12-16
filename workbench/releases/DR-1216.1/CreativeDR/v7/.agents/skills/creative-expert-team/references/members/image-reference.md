# 参考图与提示词研究

**所属专家团：** 图片与视觉设计专家团；**模块 ID：** `image-reference`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief.json
- 用户参考与品牌资料
- 页面/使用位置的主题、reader_takeaway、visual_role、expected_visual 与 must_not_imply

## 执行

1．先按本页主题和 reader_takeaway 检索能够承担 expected_visual 的画面，再拆成主体、构图、材质/光线、版式参考；行业词相同不等于内容适配。
2．先看实际样图，再保留3–6个互补参考；最多3个有对应样图的提示词模板。
3．每条记录出处、作者/时间（可得时）、实际查看状态、可借鉴项和不采纳项；标清公开原提示词与自己的反推。区分风格参考和拟用于成品的内容素材，后者补 relation_reason 与实际 asset_id/version；复用旧图也重新检查当前用途。

## 必须交出的产物

- research/references.json
- research/visual_findings.md

## 验收

- 主参考真的看过且与目标交付匹配
- 不把收藏/点赞高等同于适配
- 明确参考只指导哪一属性，避免互相冲突
- 内容素材有可见的主题关联；概念隐喻能解释联系，风格参考不被当作本页事实证据

## 依赖与返工

前置成员：可从确认后的简报开始。失败时按问题归属回到：image-reference；保留其他已验收产物。

## 相关技能和工具

- **宿主网页/图片检索与视觉读取**（`host-research`）：用当前会话原生检索、公开来源和已实际读取的图片；不另接搜索 API。 状态：available_current_session。
- **YouMind AI Image Prompts**（`youmind-prompts`）：检索公开提示词及对应样图，用宿主模型解释可迁移的构图和光线；不承担生成。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。支持小红书封面时同时读取 cover_context；将平台封面证据与单纯美术参考分开。记录 image_seen/body_read、访问日期、原始/转载范围与指标缺失，不能把网站宣传摄影升级为已研究平台点击。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-image-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
