# 中文语气与表达精修

**所属专家团：** 文案与内容策略专家团；**模块 ID：** `copy-voice-edit`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 实际主稿与改编稿
- claims.json
- voice_rules.json

## 执行

1．先修阅读顺序与冗余，再修句子节奏
2．移除套话，不统一强制短句或口语
3．逐个保留数字、主体、范围、时态和确定程度
4．有理由才改，保留原来有效的句子

## 必须交出的产物

- copy_edit.md
- edit_log.json

## 验收

- 不编造亲历或人物身份
- 不承诺AI检测结果
- 风格修订不偷换事实
- 每项实质改动有理由

## 依赖与返工

前置成员：copy-platform-drafting。失败时按问题归属回到：copy-platform-drafting、copy-voice-edit；保留其他已验收产物。

## 相关技能和工具

- **Marketing Skills / copy-editing**（`marketing-copy-editing`）：现有宿主分项修订清晰度、声音、证据和表达 状态：docs_verified_not_installed。
- **Humanizer-zh**（`humanizer-zh`）：现有宿主执行中文保真编辑，移除冗余和生硬套话 状态：docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-copy-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
