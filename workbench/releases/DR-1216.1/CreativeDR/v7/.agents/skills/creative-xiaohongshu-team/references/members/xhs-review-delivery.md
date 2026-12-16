# 跨页审稿与待发包

**所属专家团：** 小红书图文专家团；**模块 ID：** `xhs-review-delivery`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- exports/
- content/pages.json
- copy/caption.md
- brief.json
- assets/asset_registry.json

## 执行

1．打开每张最终图片，先描述实际看见的内容，再对照文案逐页判断相关性、事实、品牌、可读性和视觉质量。
2．在reviews/deck_qc.json记录当前计划/文件哈希、具体观察与阻断项；运行editorial_gate.py check，任何待审或返修都不可交付。
3．按缺陷返回对应成员并复查改动，交付有序图片、正文、来源与适用范围；发布仍需具体授权。

## 必须交出的产物

- delivery_manifest.json
- metrics/template.csv

- reviews/deck_qc.json
- delivery/publishing_pack/
- delivery/measurement_plan.json

## 验收

- 先行页实际审阅后再扩展
- 所有页均有图文语义裁决和当前版本实图观察
- 无未解决阻断；技术成功不冒充审美认证或爆款

## 依赖与返工

前置成员：xhs-composition。失败时按问题归属回到：xhs-editorial、xhs-copy、xhs-visual-system、xhs-assets、xhs-composition；保留其他已验收产物。

## 相关技能和工具

- **宿主网页/图片检索与视觉读取**（`host-research`）：用当前会话原生检索、公开来源和已实际读取的图片；不另接搜索 API。 状态：available_current_session。
- **Guizang Social Card Skill**（`guizang-social-card`）：用已有文本/图片在独立 HTML 卡片工程排版，经本地 Playwright 导出；主视觉新建/编辑仍交原生图像工具。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V6.1 优先合同

执行[图文联合创作与实际验收](../visual-editorial-v61.md)。保持同一页面计划与实际资产版本；不能以通用画质、提示词或技术导出成功代替本页图文审稿。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。按 6.2 cover_review 独立记录全尺寸/缩略图、承诺兑现、外观具体观察与内容类型适配。user_direction 为 unknown 可交付候选；明确 rejected 阻断该版本。表现未测即 unmeasured，内部 accept 不能写成用户认可或高点击。
