# 精确文案锁定与跨团交付

**所属专家团：** 文案与内容策略专家团；**模块 ID：** `copy-lock-delivery`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 审查完成文本
- claim_review.json
- 必要的script_board.csv
- 图文任务的页面/使用位置对照记录及共同构思结论

## 执行

1．每段给稳定text_id、版本、用途、精确原文和hash
2．按图片/UI/视频/图文需求给各自文字和资产要求；图文按使用位置交接主题、reader_takeaway、visual_role、expected_visual、relation_reason、must_not_imply、准确文案及真实 asset_id/version，未产生的素材标待制作并指定接收方补齐。
3．设置可缩短范围；需要变更时返回文案团保真改写
4．保留版本依赖，交付待制作/待发布状态
5．生产冻结发生在文案与图像联合构思后；用户已锁定原句从起草开始持续保留。旧图换用途重新审核语义；素材画质或文案审核通过不能自动升级为最终合成页通过。

## 必须交出的产物

- copy.lock.json
- production_handoff.json

## 验收

- 精确文字不会被下游自由改写
- 每个收件团知道输入输出和验收
- 冻结稿不是已发布内容
- 没有擅自写入外部账号
- 图文交接包含各自表达职责和素材缺口，最终页面审核责任明确；未看实际合成页不声称已完成图文验收

## 依赖与返工

前置成员：copy-claims-review。失败时按问题归属回到：copy-voice-edit、copy-lock-delivery；保留其他已验收产物。

## 相关技能和工具

- **Python / SQLite 数据分析**（`local-analysis`）：本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主 状态：available_in_current_executor_target_unverified。
- **Marketing Skills / social**（`marketing-social`）：当前宿主做平台内容改编；中文平台读对应参考 状态：docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。小红书交接包含当前 cover_context、精确 note_title 及素材限制；标题或承诺更改后要求复查实际封面。分别交付内部审稿、用户方向状态和表现证据，不能把锁稿或内部 accept 写成用户接受/高点击。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-copy-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
