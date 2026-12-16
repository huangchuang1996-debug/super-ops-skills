# 组件实现与可编辑交付

**所属专家团：** UI与产品设计专家团；**模块 ID：** `ui-implementation`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- design/tokens.json
- design/flows.json
- copy/ui_strings.json
- 现有项目

## 执行

1．选一个实现主台：现有前端栈或真实Figma画布，按最终交付决定。
2．兼容React项目优先公开shadcn真实组件；其他栈用其原生组件。
3．先完成一条关键流程的响应式和状态，再推广其组件；按项目约定实现。

## 必须交出的产物

- app/
- design/editable_source_when_requested

## 验收

- 代码/画布真实存在且能打开
- 调用的是实际组件接口
- 未把截图当成可运行界面

## 依赖与返工

前置成员：ui-design-system、ui-content。失败时按问题归属回到：ui-implementation；保留其他已验收产物。

## 相关技能和工具

- **shadcn/ui 公开组件与官方 MCP**（`shadcn-ui`）：使用公开 registry 的真实组件源码/CLI或 MCP；标准 registry 不要求第三方 Key。 状态：needs_installation。
- **Figma 官方插件/MCP**（`figma-official`）：官方插件中登录 Figma 并授权已有账号；用于读取设计上下文或真实画布写入。 状态：needs_connection。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-ui-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
