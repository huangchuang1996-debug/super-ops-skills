# 信息架构与状态建模

**所属专家团：** UI与产品设计专家团；**模块 ID：** `ui-architecture`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- research/user_tasks.json

## 执行

1．拆页面、导航、对象关系与主要操作。
2．逐关键流程补成功、加载、空、错误、权限不足和边界状态。
3．规定一个主行动及其完成反馈，选择最小可验证路径。

## 必须交出的产物

- design/flows.json
- design/state_matrix.csv

## 验收

- 核心任务可走通
- 没有死路或只有外观的按钮
- 状态与数据可实现

## 依赖与返工

前置成员：ui-task-research。失败时按问题归属回到：ui-architecture；保留其他已验收产物。

## 相关技能和工具


详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
