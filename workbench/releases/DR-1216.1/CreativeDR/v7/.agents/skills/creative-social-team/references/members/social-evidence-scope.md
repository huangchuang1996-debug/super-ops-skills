# 研究范围与证据规划

**所属专家团：** 社媒情报与增长专家团；**模块 ID：** `social-evidence-scope`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief.json
- 已有品牌与受众资料
- 目标平台与时间窗

## 执行

1．复用已确认目标与资料，提炼一个可决策问题
2．设关键词、同义词、排除词与竞品范围
3．分别规划最新样本、表现样本和反例样本
4．明确主读取器、字段与停止条件

## 必须交出的产物

- research_plan.json
- source_plan.csv

## 验收

- 不只取高赞样本
- 平台/时间窗/内容类型/采样方式齐全
- 未知信息明确标注

## 依赖与返工

前置成员：可从确认后的简报开始。失败时按问题归属回到：social-evidence-scope；保留其他已验收产物。

## 相关技能和工具

- **Marketing Skills / product-marketing**（`marketing-product-context`）：使用当前宿主维护受众、产品事实、定位与品牌语气 状态：docs_verified_not_installed。
- **Marketing Skills / customer-research**（`marketing-customer-research`）：分析用户已给资料和已授权公开内容；由宿主归纳需求 状态：docs_verified_not_installed。
- **last30days 有界免 Key 研究分支**（`last30days-local`）：宿主传入研究计划并负责综合；本地评分；仅实际可用公开源、yt-dlp和已授权正常浏览器/小红书会话 状态：docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
