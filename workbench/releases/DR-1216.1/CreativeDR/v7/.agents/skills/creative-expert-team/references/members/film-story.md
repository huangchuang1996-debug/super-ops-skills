# 剧作与导演意图

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-story`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- brief
- reference_board

## 执行

1．确定人物/产品目标、冲突或信息变化以及结尾兑现
2．将内容压到实际时长，系列内容维护分集推进

## 必须交出的产物

- bible/treatment.md
- bible/script.md
- bible/beats.csv
- episodes/outline.csv（系列时）

## 验收

- 每段有叙事用途
- 台词与动作时长可行，事实来自输入

## 依赖与返工

前置成员：film-reference。失败时按问题归属回到：film-story；保留其他已验收产物。

## 相关技能和工具

- **Drama Skills：develop/write**（`vid-drama-story`）：仅采用宿主模型写作、剧作拆解及本地文档检查。 状态：author_docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
