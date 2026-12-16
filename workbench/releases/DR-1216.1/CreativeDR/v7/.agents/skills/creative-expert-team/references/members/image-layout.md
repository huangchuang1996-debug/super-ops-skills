# 版式与交付适配

**所属专家团：** 图片与视觉设计专家团；**模块 ID：** `image-layout`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- assets/main_image
- copy/final.txt
- design/layout_intent.md
- 页面/使用位置的图文对照记录及实际 asset_id/version

## 执行

先区分主交付与支持团资产交付：给图文/视频提供素材时，只做素材导出和版本交接；最终页面排版归主团，不重复制作一套页面。

1．根据请求选择最终图片或独立可编辑排版稿，保留真实图像素材。
2．需要明确的可编辑稿/HTML卡片时使用已连接Canva/Figma或合适的排版器；不把代码补丁用于擦改生成图内文字。
3．按目标画幅调整层级与安全区，记录实际尺寸、文件和可编辑来源；检查裁切、遮挡及文字叠加没有删去 expected_visual 所需的关键关系。使用位置变化时重审语义，不以旧资产已验收代替。

## 必须交出的产物

- exports/
- design/editable_source_when_requested
- delivery_manifest.json

## 验收

- 长文字没有溢出或被主体遮挡
- 精确文案逐字核对
- 声明的可编辑稿真实存在
- 最终合成页图文共同表达 reader_takeaway；仅交无字素材时，交接明确最终页面尚待主团审查

## 依赖与返工

前置成员：image-generation。失败时按问题归属回到：image-layout、image-copy；保留其他已验收产物。

## 相关技能和工具

- **宿主原生图像生成与编辑**（`native-imagegen`）：使用当前 image_gen.imagegen 等实际暴露的原生能力及其参考图接口。 状态：available_current_session。
- **Guizang Social Card Skill**（`guizang-social-card`）：用已有文本/图片在独立 HTML 卡片工程排版，经本地 Playwright 导出；主视觉新建/编辑仍交原生图像工具。 状态：needs_installation。
- **Canva 官方 MCP**（`canva-official`）：登录并授权 Canva 账号，通过官方工具创建、编辑及导出真实 Canva 设计。 状态：needs_connection。
- **Figma 官方插件/MCP**（`figma-official`）：官方插件中登录 Figma 并授权已有账号；用于读取设计上下文或真实画布写入。 状态：needs_connection。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-image-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
