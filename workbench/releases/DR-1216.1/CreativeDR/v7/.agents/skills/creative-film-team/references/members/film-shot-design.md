# 摄影与分镜

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-shot-design`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- script
- continuity规则

## 执行

1．给每镜写目的、景别、机位、动作初态终态、时长、声音接点
2．先做粗分镜，检查轴线、视线与剪切关系

## 必须交出的产物

- shots/shots.json
- shots/shot_list.csv
- storyboard/SH###/frame.png

## 验收

- 单镜动作预算可实现
- 故事板整页不作单镜首帧

## 依赖与返工

前置成员：film-story、film-continuity。失败时按问题归属回到：film-story、film-shot-design；保留其他已验收产物。

## 相关技能和工具

- **Drama Skills：storyboard/video-prompts**（`vid-drama-shots`）：仅使用分镜与内容提示词方法；由本方案适配真实生成接口。 状态：author_docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 执行增量

在 shots.json 的 source_observation、timing 与 change_scope 中关联真实参考证据、原始有理时间和 keep/replace/rebuild。Shot ID 承接连续性、参考角色与实际生成控制；意图不冒充原参数。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
