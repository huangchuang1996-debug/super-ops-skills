# 发布回流与实验复盘

**所属专家团：** 社媒情报与增长专家团；**模块 ID：** `social-performance-loop`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 真实publish_id与content_version映射
- 本人后台导出/授权数据
- 已定义指标与观察窗口

## 执行

1．先按真实发布ID合并内容版本与结果
2．用固定发布后窗口、同口径样本计算
3．列变化假设及混杂因素
4．下轮优先只改变一个有证据支持的变量

## 必须交出的产物

- performance.csv
- experiment_log.json
- learnings.md

## 验收

- 无发布则标待回流
- 比率必须有真实分母
- 自然前后对比不是随机因果实验
- 未获授权不发布或启动任务

## 依赖与返工

前置成员：social-opportunity-brief。失败时按问题归属回到：social-dataset-normalize、social-performance-loop；保留其他已验收产物。

## 相关技能和工具

- **Python / SQLite 数据分析**（`local-analysis`）：本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主 状态：available_in_current_executor_target_unverified。
- **Marketing Skills / social**（`marketing-social`）：当前宿主做平台内容改编；中文平台读对应参考 状态：docs_verified_not_installed。
- **Marketing Skills / content-strategy**（`marketing-content-strategy`）：以已验证用户需求和品牌资料决定内容结构与优先级 状态：docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
