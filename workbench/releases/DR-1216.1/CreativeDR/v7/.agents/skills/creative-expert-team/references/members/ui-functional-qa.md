# 浏览器交互与响应式验收

**所属专家团：** UI与产品设计专家团；**模块 ID：** `ui-functional-qa`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- app/
- design/state_matrix.csv
- brief.json

## 执行

1．启动实际项目并在目标视口运行关键流程。
2．检查键盘焦点、表单恢复、溢出、长文字、空/错/加载状态。
3．记录已跑场景和没跑的设备；修后只复测受影响流程。

## 必须交出的产物

- reviews/interaction_qa.json
- reviews/screenshots/

## 验收

- 有实际运行/观察证据
- 截图审美与功能测试分开
- 关键流程可完成

## 依赖与返工

前置成员：ui-implementation。失败时按问题归属回到：ui-implementation、ui-architecture、ui-content；保留其他已验收产物。

## 相关技能和工具

- **Playwright CLI / 已有浏览器验证能力**（`playwright-cli`）：在目标项目实际运行页面，检查布局和交互；若已有宿主浏览器能力足够，不重复安装。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
