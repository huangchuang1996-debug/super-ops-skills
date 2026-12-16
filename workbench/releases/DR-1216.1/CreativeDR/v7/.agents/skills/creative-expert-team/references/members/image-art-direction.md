# 品牌与视觉方向

**所属专家团：** 图片与视觉设计专家团；**模块 ID：** `image-art-direction`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief.json
- research/visual_findings.md
- copy/final.txt
- 页面/使用位置的主题、reader_takeaway、visual_role、expected_visual、relation_reason、must_not_imply；候选素材及版本

## 执行

1．从参考归纳可迁移的主次、留白、光线与色彩原则，不拼贴全部风格。
2．先确定画面用场景、演示、证据、概念隐喻、图示或文字视觉中的哪种方式表达本页意思，再确定主体位置、视线入口、视觉重心、文字安静区、关键颜色和材质。纯文字页可成立，不为满足有图而加入无关照片。
3．给每个采用的元素写服务于本页 reader_takeaway 的理由，检查 expected_visual 可制作且不违反 must_not_imply；素材确定后绑定 asset_id/version。普通海报不额外调用整套交互UI流程。

## 必须交出的产物

- design/art_direction.json
- design/layout_intent.md

## 验收

- 焦点明确且文字有空间
- 参考之间的矛盾已裁决
- 方向与品牌/受众一致
- relation_reason 能落到计划中的具体主体、动作、关系或可识别概念，不只写“高级感/行业相关”

## 依赖与返工

前置成员：image-reference、image-copy。失败时按问题归属回到：image-art-direction；保留其他已验收产物。

## 相关技能和工具

- **baoyu-cover-image**（`baoyu-cover-image`）：使用封面构图/色彩/文字/氛围规划，执行固定到已可用原生图像工具。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。支持小红书封面时，先依据具体读者所得、真实素材和配套笔记标题选表达，不先套用精致商业摄影。生成图不能替代真实店铺、产品或体验证据；无素材允许有依据的文字/图解，不强造人物。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-image-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
