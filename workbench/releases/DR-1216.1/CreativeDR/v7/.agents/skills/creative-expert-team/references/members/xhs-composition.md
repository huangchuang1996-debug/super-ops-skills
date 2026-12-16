# 逐页排版与导出

**所属专家团：** 小红书图文专家团；**模块 ID：** `xhs-composition`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- content/pages.json
- design/card_system.json
- copy/cards.json
- assets/asset_registry.json

## 执行

1．按任务选择原生完整图像页或独立可编辑排版，不用色块占位代替主视觉。
2．先完成封面和表达风险最高内页，实际检查后扩展其余页。
3．核对准确文字、裁切与遮挡是否破坏图文关系；生成图内部错字用原生图像编辑，长文可独立排版。

## 必须交出的产物

- design/editable/
- exports/
- exports/contact_sheet

## 验收

- 逐页顺序、尺寸、文字真实核对
- 布局未遮挡或裁掉表达所需主体和关系
- 有足够内容与视觉依据，非空模板冒充成品

## 依赖与返工

前置成员：xhs-assets。失败时按问题归属回到：xhs-composition、xhs-copy；保留其他已验收产物。

## 相关技能和工具

- **Guizang Social Card Skill**（`guizang-social-card`）：用已有文本/图片在独立 HTML 卡片工程排版，经本地 Playwright 导出；主视觉新建/编辑仍交原生图像工具。 状态：needs_installation。
- **Canva 官方 MCP**（`canva-official`）：登录并授权 Canva 账号，通过官方工具创建、编辑及导出真实 Canva 设计。 状态：needs_connection。
- **宿主原生图像生成与编辑**（`native-imagegen`）：使用当前 image_gen.imagegen 等实际暴露的原生能力及其参考图接口。 状态：available_current_session。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V6.1 优先合同

执行[图文联合创作与实际验收](../visual-editorial-v61.md)。保持同一页面计划与实际资产版本；不能以通用画质、提示词或技术导出成功代替本页图文审稿。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。导出后真实显示封面与配套 note_title，检查全尺寸和一个实际缩略图宽度，记录显示条件；不把原图可读等同客户端表现，不用未做的真机测试作为结论。
