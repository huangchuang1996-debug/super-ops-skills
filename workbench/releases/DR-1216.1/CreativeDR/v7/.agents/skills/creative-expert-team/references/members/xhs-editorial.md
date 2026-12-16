# 分页叙事与信息架构

**所属专家团：** 小红书图文专家团；**模块 ID：** `xhs-editorial`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- content/topic_brief.md
- 原始内容

## 执行

1．先判定品牌表达、通用指南或真实门店介绍；按自然信息单元决定页数。
2．与文案/视觉共同写content/pages.json：purpose、reader_takeaway、准确文案草案、visual_role、expected_visual、relation_reason、must_not_imply及资产需求。
3．检查可用素材和制作可行性，保持用户已锁定文字；避免以行业通用图替代当前页任务。

## 必须交出的产物

- content/pages.json

## 验收

- 每页一个具体读者所得，封面承诺在内页兑现
- 图像作用与必须可见内容明确，概念隐喻可解释
- 不为凑页数重复信息；事实资料不足时明确内容范围

## 依赖与返工

前置成员：xhs-topic。失败时按问题归属回到：xhs-editorial；保留其他已验收产物。

## 相关技能和工具

- **baoyu-xhs-images**（`baoyu-xhs-images`）：用于受众角度、分页大纲与每页画面规划，图像执行固定为原生生图；交接文字卡片时只取已冻结大纲。 状态：needs_installation。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。


## V6 平台化交接

按本次任务读取 [平台细化流程](../platform-playbooks-v6.md) 的对应段落；数据任务执行 [指标与证据合同](../social-evidence-v6.md)。开始读取 [共享记忆](../memory-v6.md) 的适用偏好，结束记录真实产物/明确反馈与局限，不用模拟结果训练用户偏好。

## V6.1 优先合同

执行[图文联合创作与实际验收](../visual-editorial-v61.md)。保持同一页面计划与实际资产版本；不能以通用画质、提示词或技术导出成功代替本页图文审稿。

## V6.2 封面决策

按[封面决策合同](../cover-decision-v62.md)执行。将封面承诺、实际笔记标题与正文所得一起写入 pages.json.cover_context，检查该内容类型是否需要品牌主张、具体场景、对照或工具。没有独得信息时先补内容或减页，不用通用精致场景掩盖。
