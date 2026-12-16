# 任务与参考流程研究

**所属专家团：** UI与产品设计专家团；**模块 ID：** `ui-task-research`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief.json
- 现有产品/项目

## 执行

1．明确主要用户、核心任务、内容与数据限制。
2．查看相近产品实际流程，保留3–5个有用途的模式。
3．把真实证据、用户要求、待验证假设分开；记录当前技术栈与设计系统。

## 必须交出的产物

- research/user_tasks.json
- research/patterns.md

## 验收

- 没有把猜测写成用户访谈
- 参考解决同类任务
- 保留现有项目行为和约束

## 依赖与返工

前置成员：可从确认后的简报开始。失败时按问题归属回到：ui-task-research；保留其他已验收产物。

## 相关技能和工具

- **宿主网页/图片检索与视觉读取**（`host-research`）：用当前会话原生检索、公开来源和已实际读取的图片；不另接搜索 API。 状态：available_current_session。
- **Figma 官方插件/MCP**（`figma-official`）：官方插件中登录 Figma 并授权已有账号；用于读取设计上下文或真实画布写入。 状态：needs_connection。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-ui-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
