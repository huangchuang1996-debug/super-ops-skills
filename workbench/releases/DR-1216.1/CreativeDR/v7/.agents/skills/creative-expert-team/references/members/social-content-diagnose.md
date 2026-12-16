# 内容结构与受众需求分析

**所属专家团：** 社媒情报与增长专家团；**模块 ID：** `social-content-diagnose`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- observations.csv
- cohorts.json
- 可读正文、视频和评论

## 执行

1．拆开头、证据、信息组织、视觉形式与受众问题
2．把频次、情绪和意图分别编码
3．为模式写样本数、样本ID及反例
4．识别可制作的内容缺口而非只模仿爆款

## 必须交出的产物

- content_patterns.md
- audience_needs.json

## 验收

- 每条洞察有证据ID
- 不以热门评论代表全部用户
- 不将互动关联写成购买因果

## 依赖与返工

前置成员：social-dataset-normalize。失败时按问题归属回到：social-dataset-normalize、social-content-diagnose；保留其他已验收产物。

## 相关技能和工具

- **Marketing Skills / customer-research**（`marketing-customer-research`）：分析用户已给资料和已授权公开内容；由宿主归纳需求 状态：docs_verified_not_installed。
- **Marketing Skills / social**（`marketing-social`）：当前宿主做平台内容改编；中文平台读对应参考 状态：docs_verified_not_installed。
- **Python / SQLite 数据分析**（`local-analysis`）：本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主 状态：available_in_current_executor_target_unverified。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
