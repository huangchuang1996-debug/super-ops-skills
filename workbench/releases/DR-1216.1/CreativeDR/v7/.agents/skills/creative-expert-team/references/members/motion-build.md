# 可控动画实现

**所属专家团：** 动效与产品演示专家团；**模块 ID：** `motion-build`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- shot_plan
- 关键动态样本
- 真实素材

## 执行

1．只选一个主运行时：Remotion或已支持的CapCut/HyperFrames
2．实现可定位时间的场景，固定随机性，分镜可独立修订

## 必须交出的产物

- app/
- renders/preview.mp4

## 验收

- 真实尺寸/字体/媒体加载已检查
- 不把CSS实时循环当确定性视频
- 各成员不改同一工程文件

## 依赖与返工

前置成员：motion-shot-plan。失败时按问题归属回到：motion-shot-plan、motion-build；保留其他已验收产物。

## 相关技能和工具

- **Remotion Create/Studio**（`vid-remotion-create`）：本地 Node/React 工程与预览，不启用云渲染。 状态：installed_skill_read_runtime_not_retested。
- **Remotion Markup**（`vid-remotion-markup`）：本地实现组成、动画、布局、媒体、声音和时间。 状态：available_skill_catalog_official_docs_verified。
- **CapCut motion-video / HyperFrames**（`vid-capcut-motion`）：在已确认本地 Codex Desktop 使用 HTML/HyperFrames 组织动效与官方交付。 状态：installed_skill_read_runtime_not_retested。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 执行增量

以稳定组件ID和 state_paths 建 render_units 及 depends_on；修改素材路径后用 plan 计算实际影响范围，再让原主引擎局部渲染。字体/全局调色等全局变化必须覆盖所有真实依赖。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
