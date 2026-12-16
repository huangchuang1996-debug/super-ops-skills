# 独立设计审查与精修

**所属专家团：** UI与产品设计专家团；**模块 ID：** `ui-design-critique`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 实际页面/截图
- design/DESIGN.md
- brief.json

## 执行

1．用Impeccable或等价原创检查执行一次目标明确的critique/audit。
2．逐组件检查层级、节奏、对比、字体和与既定方向的偏差。
3．仅将有证据问题送回对应组件精修；保留品牌合理例外，不为检测器过关任意改风格。

## 必须交出的产物

- reviews/design_critique.json
- reviews/polish_patch.md

## 验收

- 不只扫描源码就声称页面通过
- 每项改动有位置和用途
- 真实限制留在交付说明

## 依赖与返工

前置成员：ui-implementation。失败时按问题归属回到：ui-design-system、ui-implementation、ui-content；保留其他已验收产物。

## 相关技能和工具

- **Impeccable 开源技能与检测器**（`impeccable`）：本地 skills 与 detector 对实际源码/页面进行审查，选择 critique/audit/polish/harden 等明确动作。 状态：needs_installation。
- **Playwright CLI / 已有浏览器验证能力**（`playwright-cli`）：在目标项目实际运行页面，检查布局和交互；若已有宿主浏览器能力足够，不重复安装。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 具体作业接口

本次操作按[本团V7执行](../team-execution-ui-v7.md)接收与交出明确字段；图文任务共用page_id、asset_id/version和copy锁，禁止另造冲突简报。参考检索用[精选来源](../prompt-research-v7.md)，实际画面与锁定文字优先于外部模板。相关素材、排字或prompt任务按[共同视觉生产](../visual-production-v7.md)选择拓扑与最小修改范围。
