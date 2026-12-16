# 组图视觉系统与封面

**所属专家团：** 小红书图文专家团；**模块 ID：** `xhs-visual-system`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- content/pages.json
- 品牌资料与已锁文案
- 现有素材与实际看过的参考

## 执行

1．先检查每页图文关系及素材可行性，再选择字体、色彩、构图和跨页节奏；不默认固定卡片风。
2．指定封面和最能暴露表达风险的一页为先行页；风险不限于文字密度。
3．将共同确认的视觉关系和排版约束交文案冻结生产稿，用户锁定原句始终保留。

## 必须交出的产物

- design/card_system.json
- design/pilot_pages.md

## 验收

- 视觉能支持当前页含义，并在全组保持有依据的一致性
- 封面缩略图可读，图片承担清楚作用
- 先行页审查实际画面，不能只检查提示词

## 依赖与返工

前置成员：xhs-editorial。失败时按问题归属回到：xhs-visual-system；保留其他已验收产物。

## 相关技能和工具

- **baoyu-cover-image**（`baoyu-cover-image`）：使用封面构图/色彩/文字/氛围规划，执行固定到已可用原生图像工具。 状态：needs_installation。
- **Guizang Social Card Skill**（`guizang-social-card`）：用已有文本/图片在独立 HTML 卡片工程排版，经本地 Playwright 导出；主视觉新建/编辑仍交原生图像工具。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V6.1 优先合同

执行[图文联合创作与实际验收](../visual-editorial-v61.md)。保持同一页面计划与实际资产版本；不能以通用画质、提示词或技术导出成功代替本页图文审稿。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。先读 cover_context，再选少量有不同内容理由的方向。实际看目标平台的同类封面，不把酒店官网摄影当平台证据；全尺寸与缩略图连同笔记标题检查。暖光、宋体、人物、低画质都不是默认答案，用户品牌调性继续保留。
