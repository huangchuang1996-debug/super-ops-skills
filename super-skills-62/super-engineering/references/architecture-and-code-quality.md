# 架构与代码质量库

## 架构选型原子
- 依赖规则（Clean Architecture）：源码依赖只向内指（框架→接口适配→用例→实体）；边界处用端口/适配器（六边形/洋葱同理）；组件原则看内聚与耦合方向。诊断：内层 import 外层即违规。
- 企业应用模式（Fowler）：分层、服务层、事务脚本（简单 CRUD）、领域模型（复杂规则）、仓储/映射器/DTO 按复杂度选，不全家桶。
- DDD 轻量版：限界上下文、子域划分（核心/支撑/通用）、上下文映射、战术建模适可而止；术语表 GLOSSARY 与 ADR（架构决策记录）随讨论即时更新，ADR 只记难逆转且有取舍的决定。
- 数据密集系统（Kleppmann）：可靠性/可扩展/可维护三角；复制与一致性、事务隔离、流处理、模式演进先问数据量与一致性需求再选型。
- 云架构（Azure 视角登记）：10 原则、6 架构风格、44 模式映射 WAF 支柱——只借选型清单，不绑厂商。
- 领域建模会话法：拿术语表挑战含糊词、用具体场景逼出边界、与代码交叉核对、术语当场落文件。

## 代码质量原子
- 整洁代码：命名达意、函数短小单责、参数少、副作用显式；代码大全：例程/变量/类/控制流/防御式编程的构造纪律。
- AI 代码守卫（clean-code-guard）：查重复膨胀、幻觉包名（引用不存在的包）、信任边界未校验、过度抽象；SOLID/DRY/KISS/YAGNI 逐项过；底线（校验、安全、错误处理）不为简洁牺牲。
- 简化五原则：行为不变、随项目惯例、清晰胜聪明、不过度内联抹掉概念名、只改本次触及范围；Chesterton 栅栏：不懂为什么存在不删。
- 重构：小步原子、与加功能分开、保公共 API；坏味道→手法对照（提炼方法、简化条件、去重、引入常量）；圈复杂度先测后降，手法优先序：提早返回、查表、拆函数、多态替代分支。
- 命名分析：查含糊名/误导名/缩写/布尔命名（is/has/can）/魔法数；按语言惯例给候选并说明语境。
- 注释卫生（antislop-code）：删复述代码、装饰分隔、流程叙述、空标签；留为什么、约束、坑；只动注释不动代码。
- 遗留代码（Feathers）：特征测试先锁行为、找接缝（seam）注入测试点、芽生/包裹方法小步改。
- 减熵：以最终代码量计成败，偏向删除；三问：最小解是什么、改动后总量变少吗、能删什么。仅显式要求时启用。
- 实用主义：反馈环、DRY 是知识不重复、正交性、自动化重复劳动、可逆决策先行。

## 增量交付与仓库工作法
- 薄切片：垂直切片优先（端到端一小条）、契约优先、风险优先三种切法；一次一事、保持可编译、未完成功能藏特性开关后；每片跑测试与构建。
- 仓库地基（repo-foundation）：加功能/新模块/迁契约/接半成品不破公共 API；先定范围与基线、最小实现、按风险验证、留连续性状态；不强加项目没有的布局与框架。
- 变更集审查（repo-native-refactor）：diff 优先、证据分级、风险分级 R0 机械/R1 低结构起，硬停条件（契约破坏、无测试覆盖的高风险改动）。
- 隔离工作区：见 SKILL.md 核心步骤；多 worktree 并行用确定性命名+每树端口段+健康检查+合并后安全清理（git-worktree-manager）。

## 登记不融合（转出/淘汰，原子仅登记）
- Agent 架构模式（ReAct/Plan-Execute/Reflexion 成本取舍）、上下文工程、指令文件重构、插件制作、输出强制、chisle 极简、质量契约阈值（LCP≤2500ms/CLS≤0.1 等）、官方文档驱动、严格 API 核实、对抗审查、魔鬼代言人：属 skill-engineering/orchestration/review，见账本转出理由。
- 品牌/冷触/危机/客群/长文/价格/网文/导演/展陈：属品牌与内容域，淘汰本体。

## 来源技能索引（20，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `antislop-code`（参考融合）
- `clean-architecture`（参考融合）
- `clean-code`（参考融合）
- `clean-code-guard`（参考融合）
- `cloud-solution-architect`（参考融合（v2淘汰候选救回））
- `code-complete`（参考融合）
- `code-simplification`（参考融合）
- `designing-data-intensive-applications`（参考融合）
- `domain-driven-design-distilled`（参考融合）
- `domain-modeling`（参考融合）
- `incremental-implementation`（参考融合）
- `naming-analyzer`（参考融合）
- `patterns-of-enterprise-application-architecture`（参考融合）
- `reducing-entropy`（参考融合）
- `refactoring`（参考融合）
- `refactoring-guru`（参考融合）
- `repo-foundation`（参考融合）
- `repo-native-refactor`（参考融合）
- `the-pragmatic-programmer`（参考融合）
- `working-effectively-with-legacy-code`（参考融合）
