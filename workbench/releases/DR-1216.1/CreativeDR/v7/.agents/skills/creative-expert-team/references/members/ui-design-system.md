# 设计系统与品牌规范

**所属专家团：** UI与产品设计专家团；**模块 ID：** `ui-design-system`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- design/wireframes/
- 现有tokens
- research/patterns.md

## 执行

1．用UI UX Pro Max基础资料匹配目标产品和技术栈。
2．保留或扩展现有语义tokens，锁定字阶、间距、颜色、圆角和交互反馈。
3．设定组件规则及动效用途，避免多套审美指令同时争夺主导。

## 必须交出的产物

- design/DESIGN.md
- design/tokens.json

## 验收

- 规范能映射到真实组件
- 品牌与可读性兼容
- 仅一次定方向并记录理由

## 依赖与返工

前置成员：ui-wireframe。失败时按问题归属回到：ui-design-system；保留其他已验收产物。

## 相关技能和工具

- **UI UX Pro Max 基础开源版**（`ui-ux-pro-max`）：本地 Python 标准库搜索与设计规范生成，已有 Codex 执行实现。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-ui-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
