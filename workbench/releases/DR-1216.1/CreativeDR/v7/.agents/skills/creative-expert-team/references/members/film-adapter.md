# 提示词与模型适配

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-adapter`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 已定镜头
- 已验收参考资产
- previs或跳过原因
- 当前执行器schema

## 执行

1．把身份、初态、动作、摄影和声音意图编成逐镜请求
2．逐项映射实际支持的参考角色/控制输入，记录任何降级

## 必须交出的产物

- prompts/SH###.md
- prompts/reference_matrix.csv
- runs/generation_plan.json

## 验收

- 首帧与初态一致
- 不虚构尾帧、多参考、seed、depth或轨迹接口
- 硬控制无支持时不能默默丢掉

## 依赖与返工

前置成员：film-continuity、film-shot-design、film-previs。失败时按问题归属回到：film-continuity、film-shot-design、film-previs、film-adapter；保留其他已验收产物。

## 相关技能和工具

- **Drama Skills：storyboard/video-prompts**（`vid-drama-shots`）：仅使用分镜与内容提示词方法；由本方案适配真实生成接口。 状态：author_docs_verified_not_installed。
- **CapCut generate-media 与原生生成工具**（`vid-capcut-generate`）：使用普通已连接账号及工具卡片支持的图像/视频生成。 状态：tool_exposed_user_reports_account_connected。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
