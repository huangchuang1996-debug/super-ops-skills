# 独立视觉审稿

**所属专家团：** 图片与视觉设计专家团；**模块 ID：** `image-review`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief.json
- exports/
- 用户原参考
- copy/final.txt
- 页面/使用位置的主题、reader_takeaway、visual_role、expected_visual、relation_reason、must_not_imply 与实际 asset_id/version

## 执行

1．给审稿者原简报与实际图，不预告应找什么问题。
2．分别检查全尺寸和手机缩略图的主次、文字、身份、结构、品牌与技术属性。看实际图片及最终合成页，逐使用位置回答画面表达了什么、与本页意思如何关联、是否造成 must_not_imply 中的误解；依据实际可见内容判断，不照抄制作方的 relation_reason。
3．记录页码/位置、asset_id/version、画质判断、相关性判断、具体可见依据及最小修改。摄影、概念隐喻、图示和纯文字按各自表达任务判断，不强制逐字图解。仅审素材时注明范围并把最终页面交主团审查；只修已定位缺陷，修后复核受影响页面。

## 必须交出的产物

- reviews/visual_qc.json
- reviews/repair_brief.json

## 验收

- 实际看过最终图
- 未用任意分数代替依据
- 返工只影响必要步骤
- 每个实际使用位置都有图文关系结论及可见依据；复用旧图不豁免，行业泛关联和占位填图不能通过
- 未解决的图文脱节、错误暗示或锁定文案变更阻断该用途交付，结构脚本通过不能覆盖此判断

## 依赖与返工

前置成员：image-layout。失败时按问题归属回到：image-reference、image-copy、image-art-direction、image-generation、image-layout；保留其他已验收产物。

## 相关技能和工具

- **宿主网页/图片检索与视觉读取**（`host-research`）：用当前会话原生检索、公开来源和已实际读取的图片；不另接搜索 API。 状态：available_current_session。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。封面任务另执行 cover_review：实际看图加标题、全尺寸及缩略图，指明摆拍/通用/生成感等具体可见问题并按内容任务判断；不作 AI 身份检测。内部画质接受不代表用户认可或点击效果，用户明确拒绝须返修。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-image-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
