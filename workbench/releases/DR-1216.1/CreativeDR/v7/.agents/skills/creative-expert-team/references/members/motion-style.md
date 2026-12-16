# 设计系统与风格帧

**所属专家团：** 动效与产品演示专家团；**模块 ID：** `motion-style`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 产品tokens/品牌
- message_map
- 素材

## 执行

1．复用UI/图片团已定的字体、色彩、栅格和层级
2．先定静态关键帧，再定克制的运动语法

## 必须交出的产物

- design/tokens.json
- design/styleframes/
- design/motion_rules.json

## 验收

- 静态画面先可读
- 模板不能强行覆盖产品自身视觉

## 依赖与返工

前置成员：motion-capture。失败时按问题归属回到：motion-style；保留其他已验收产物。

## 相关技能和工具

- **Remotion Markup**（`vid-remotion-markup`）：本地实现组成、动画、布局、媒体、声音和时间。 状态：available_skill_catalog_official_docs_verified。
- **Video Shotcraft：镜头、声音、剪映交接子集**（`vid-shotcraft`）：本地 Remotion，真实页面采集与镜头配方；按需使用无需 Key 的素材搜索。 状态：author_skill_read_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
