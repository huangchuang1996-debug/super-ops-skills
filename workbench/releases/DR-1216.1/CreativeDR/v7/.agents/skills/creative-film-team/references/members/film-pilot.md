# 代表镜头试跑

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-pilot`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- generation_plan
- 资源预算

## 执行

1．选最能暴露身份/运动/空间风险的短镜头，用真实执行器提交
2．查看实际结果，定位控制/提示/模型/资产原因，最多一次有原因的修正后再判定

## 必须交出的产物

- runs/pilot.json
- renders/pilot/
- reviews/pilot.md

## 验收

- 必须有真实媒体与检查证据
- 输入版本及能力与拟生产批次相同

## 依赖与返工

前置成员：film-adapter。失败时按问题归属回到：film-continuity、film-previs、film-adapter；保留其他已验收产物。

## 相关技能和工具

- **CapCut generate-media 与原生生成工具**（`vid-capcut-generate`）：使用普通已连接账号及工具卡片支持的图像/视频生成。 状态：tool_exposed_user_reports_account_connected。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
