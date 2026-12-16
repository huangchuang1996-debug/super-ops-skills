# 镜头任务管理

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-shot-production`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 已验试镜
- 已锁输入与逐镜计划

## 执行

1．按shot_id/run_id提交，独立镜头有限并发
2．保留成功媒体；超时先查询原任务再判断是否重投

## 必须交出的产物

- renders/SH###/take_##.mp4
- runs/job_ledger.json

## 验收

- 实际用量/时长/状态可追溯
- 相依镜头先交接末态
- 不将任务提交状态当产物

## 依赖与返工

前置成员：film-pilot。失败时按问题归属回到：film-adapter、film-shot-production；保留其他已验收产物。

## 相关技能和工具

- **CapCut generate-media 与原生生成工具**（`vid-capcut-generate`）：使用普通已连接账号及工具卡片支持的图像/视频生成。 状态：tool_exposed_user_reports_account_connected。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
