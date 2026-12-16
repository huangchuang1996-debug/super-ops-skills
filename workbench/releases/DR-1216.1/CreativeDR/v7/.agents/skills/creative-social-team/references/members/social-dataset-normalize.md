# 数据清洗与可比性

**所属专家团：** 社媒情报与增长专家团；**模块 ID：** `social-dataset-normalize`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- raw/posts.jsonl
- raw/comments.jsonl
- collection_runs.json

## 执行

1．按平台ID与规范URL去重，保留时间快照
2．识别跨帖转述/转载但保留来源链
3．规范时间、近似计数、空值和指标定义
4．按平台/类型/帖子年龄/观察窗口建立可比组

## 必须交出的产物

- observations.csv
- cohorts.json
- data_quality.json

## 验收

- null不补0
- 近似显示值保留raw_display
- 榜单rank不当互动数
- 所有派生字段可回查原始记录

## 依赖与返工

前置成员：social-authorized-collect。失败时按问题归属回到：social-authorized-collect、social-dataset-normalize；保留其他已验收产物。

## 相关技能和工具

- **Python / SQLite 数据分析**（`local-analysis`）：本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主 状态：available_in_current_executor_target_unverified。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
