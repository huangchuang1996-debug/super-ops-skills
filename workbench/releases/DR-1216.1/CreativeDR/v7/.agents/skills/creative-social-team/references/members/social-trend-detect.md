# 趋势判断与监测编排

**所属专家团：** 社媒情报与增长专家团；**模块 ID：** `social-trend-detect`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 跨时间observations
- monitor_request或明确未请求

## 执行

1．只有一次快照时标当前观察热度
2．同定义两次快照计算变化，更多快照检验持续性
3．区分排名变化、互动增量、发现量与新闻事件
4．具体重复任务获授权后选择真实调度并验证回执
5．去重同事件、设冷却；只报告值得行动的新变化

## 必须交出的产物

- trend_signals.json
- monitor_plan.json
- 仅实际创建后scheduler_receipt.json

## 验收

- 相同实体/字段/采样口径再做差
- 没有任务回执不标运行
- 缺历史时不伪造增长
- 用户时区Asia/Shanghai

## 依赖与返工

前置成员：social-dataset-normalize。失败时按问题归属回到：social-authorized-collect、social-dataset-normalize、social-trend-detect；保留其他已验收产物。

## 相关技能和工具

- **TrendRadar 公共榜单与RSS**（`trendradar-public`）：公共热榜、RSS、keyword筛选、历史排名与本地报告；分析由宿主完成 状态：docs_verified_not_installed。
- **RSSHub 按路由筛选**（`rsshub-public`）：仅逐条验证无需额外凭据的公共路由；原生RSS优先 状态：repository_verified_route_dependencies_unverified。
- **changedetection.io UI / 只读 OAuth MCP**（`changedetection-oauth-ui`）：本地网页UI，或普通OAuth 2.1登录连接可达 /mcp/v1；按需只读scope 状态：docs_verified_not_installed。
- **Python / SQLite 数据分析**（`local-analysis`）：本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主 状态：available_in_current_executor_target_unverified。
- **原生 Automations / dot / 已有本地调度**（`native-scheduler`）：使用实际可用宿主任务能力或已部署本地调度；不配置第三方推送Key 状态：tool_schema_available_not_scheduled。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
