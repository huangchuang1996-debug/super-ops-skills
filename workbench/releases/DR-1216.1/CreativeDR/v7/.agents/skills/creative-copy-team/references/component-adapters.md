> V6状态更新：实际选型先读 [当前路线状态](tool-selection-v6.md)；本页旧组件记录不代替2026-12-07后的核验。

# 技能与工具适配

这些是模块可调用的配套能力，类别与实际状态分别记录。社区源码不在本技能中；缺少时由本包模块规范和真实可用宿主能力完成可行部分，不冒充已调用该社区技能。

## 宿主原生网页搜索

**组件 ID：** `native-search`；**类别：** native_tool；**记录状态：** tool_schema_available_target_runtime_unverified。

**免 Key 路线：** 使用当前宿主提供的检索工具，不接独立搜索API

**前提：**

- 当前任务可调用搜索；结果页能实际打开

**排除分支：**

- Brave/Exa/Serper/Parallel自管Key分支

## Python / SQLite 数据分析

**组件 ID：** `local-analysis`；**类别：** local_runtime；**记录状态：** available_in_current_executor_target_unverified。

**免 Key 路线：** 本地读取JSONL/CSV、计算和存储；模型解释使用当前宿主

**前提：**

- 目标任务可执行Python
- 合法可读的数据文件

**排除分支：**

- 远程模型/数据库Key

## Marketing Skills / product-marketing

**组件 ID：** `marketing-product-context`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 使用当前宿主维护受众、产品事实、定位与品牌语气

**来源：** [Marketing Skills / product-marketing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/product-marketing/SKILL.md)

**前提：**

- 读取实际安装版本
- 用户已有资料或可验证公开材料

**排除分支：**

- 付费外部集成
- 重复询问已有上下文
- 自动推广/广告写操作

## Marketing Skills / customer-research

**组件 ID：** `marketing-customer-research`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 分析用户已给资料和已授权公开内容；由宿主归纳需求

**来源：** [Marketing Skills / customer-research](https://github.com/coreyhaines31/marketingskills/blob/main/skills/customer-research/SKILL.md)

**前提：**

- 真实评论/访谈/问卷等证据
- 逐条来源定位

**排除分支：**

- 未经授权联系受访者
- 付费数据平台Key分支
- 把模型推测当访谈结果

## Marketing Skills / content-strategy

**组件 ID：** `marketing-content-strategy`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 以已验证用户需求和品牌资料决定内容结构与优先级

**来源：** [Marketing Skills / content-strategy](https://github.com/coreyhaines31/marketingskills/blob/main/skills/content-strategy/SKILL.md)

**前提：**

- 事实简报
- 证据和可制作资源

**排除分支：**

- 凭空填写搜索量/转化率
- 外部SEO或模型Key

## Marketing Skills / copywriting

**组件 ID：** `marketing-copywriting`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 现有宿主起草页面型主文案、标题、CTA

**来源：** [Marketing Skills / copywriting](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md)

**前提：**

- 明确页面目的
- 可支持的产品事实

**排除分支：**

- 未经支持的结果承诺
- 把页面文案模板机械套在所有社媒格式

## Marketing Skills / social

**组件 ID：** `marketing-social`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 当前宿主做平台内容改编；中文平台读对应参考

**来源：** [Marketing Skills / social](https://github.com/coreyhaines31/marketingskills/blob/main/skills/social/SKILL.md)

**前提：**

- 事实主稿
- 平台和格式
- 实际当前规则需要核验

**排除分支：**

- 整库发布/广告集成自动启用
- API发布
- 未经用户授权发帖

## Marketing Skills / copy-editing

**组件 ID：** `marketing-copy-editing`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 现有宿主分项修订清晰度、声音、证据和表达

**来源：** [Marketing Skills / copy-editing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copy-editing/SKILL.md)

**前提：**

- 完整实际稿件
- 事实台账
- 语气约束

**排除分支：**

- 为润色改动数字/主体/确定程度
- 机械为每句重写

## Humanizer-zh

**组件 ID：** `humanizer-zh`；**类别：** agent_skill；**记录状态：** docs_verified_not_installed。

**免 Key 路线：** 现有宿主执行中文保真编辑，移除冗余和生硬套话

**来源：** [Humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/main/SKILL.md)

**前提：**

- 可读文本
- 明确要保留的事实和作者声音

**排除分支：**

- AI检测绕过保证
- 编造亲历或身份
- 将编辑指导当生成引擎
