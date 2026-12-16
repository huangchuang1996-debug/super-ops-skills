# 授权采集与原始快照

**所属专家团：** 社媒情报与增长专家团；**模块 ID：** `social-authorized-collect`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- research_plan.json
- source_plan.csv
- capability_snapshot.json

## 执行

1．各平台选一个已验证主读取器并先试读一条
2．独立平台有界并行，同一登录会话串行
3．逐条保存原始返回、观测时间与来源定位
4．失败保留原因，最多一次有依据重试，再用已授权替代读取路线

## 必须交出的产物

- raw/posts.jsonl
- raw/comments.jsonl
- collection_runs.json

## 验收

- 没有未授权写操作
- 不绕过登录或验证码
- 原始返回能定位
- 字段缺失与覆盖限制如实记录

## 依赖与返工

前置成员：social-evidence-scope。失败时按问题归属回到：social-authorized-collect；保留其他已验收产物。

## 相关技能和工具

- **宿主原生网页搜索**（`native-search`）：使用当前宿主提供的检索工具，不接独立搜索API 状态：tool_schema_available_target_runtime_unverified。
- **已授权正常浏览器会话**（`authorized-browser`）：正常网页登录；按已授权范围只读 状态：tool_schema_available_target_runtime_unverified。
- **OpenCLI + opencli-browser**（`opencli-browser`）：本机Browser Bridge复用本人普通登录，选只读命令 状态：docs_verified_not_installed。
- **xiaohongshu-mcp**（`xiaohongshu-mcp`）：本人普通登录后搜索、详情、主页和评论读取 状态：docs_verified_not_installed。
- **last30days 有界免 Key 研究分支**（`last30days-local`）：宿主传入研究计划并负责综合；本地评分；仅实际可用公开源、yt-dlp和已授权正常浏览器/小红书会话 状态：docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。
