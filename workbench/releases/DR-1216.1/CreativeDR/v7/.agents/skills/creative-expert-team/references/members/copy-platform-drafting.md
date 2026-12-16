# 主稿与平台改编

**所属专家团：** 文案与内容策略专家团；**模块 ID：** `copy-platform-drafting`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- content_outline.json
- claims.json
- 平台规格

## 执行

1．先完成一份事实主稿
2．页面文案按copywriting；社媒改编按social及中文平台参考
3．共享claim_id，为必要平台做组织和表达变化
4．标题最多3候选，行动入口默认1个
5．图文任务对照每页 reader_takeaway 与 expected_visual 起草；保留用户锁定原句，与美术核对素材可行性和图像/文字分工后再冻结生产稿。图片缺口如实交接，不通过无关配图或大量备注掩盖。

## 必须交出的产物

- copy_master.md
- platform_variants.json

## 验收

- 不机械套用海外落地页模板
- 不凭空新增产品事实
- 各版本品牌与数据一致
- 每页正文补充或解释画面所承担的意思，允许概念表达和纯文字页，不强制把品牌主张改成说明书

## 依赖与返工

前置成员：copy-content-architecture。失败时按问题归属回到：copy-content-architecture、copy-platform-drafting；保留其他已验收产物。

## 相关技能和工具

- **Marketing Skills / copywriting**（`marketing-copywriting`）：现有宿主起草页面型主文案、标题、CTA 状态：docs_verified_not_installed。
- **Marketing Skills / social**（`marketing-social`）：当前宿主做平台内容改编；中文平台读对应参考 状态：docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。封面和实际笔记标题作为一个阅读入口审稿，正文必须兑现承诺。检索参考的访问范围与指标不得扩大；去 AI 味不等于强制口语化、拟人化或空泛大标题，用户锁定原文持续有效。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-copy-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
