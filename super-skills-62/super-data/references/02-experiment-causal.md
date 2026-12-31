# A/B实验、因果与统计审查（super-data references）

> 深度融合分片10（2026-12-30）：逐个亲读源技能全部SKILL.md后提炼原子，去重合并而成；不整段复制原文。推广/付费订阅/外部API/凭据段已剔除只登记；脚本未审未运行，使用前须单独审查。缺数不填零、口径先于结论。

## 统一方法（融合后）
1. 事前：假设、主指标一个、护栏、MDE、功效≥80%与样本量、周期、停止规则预注册；小流量先算可达n，达不到直说不可测并给替代。
2. 事中：随机与分流比例锁定，防偷看（无序贯设计不早停）、防机器人流量、一次只动一个变量；同店串扰优先按门店/时段分流并记录。
3. 事后：显著性+置信区间+效应量、SRM样本比失衡、多重比较校正、CUPED降方差（需实验前协变量）、实际显著性与成本对照；结论给ship/extend/stop决策规则不只p值。
4. 异质效应防钓鱼：CATE用诚实样本分割与元学习器，子组发现须预注册或复现；因果声称过反驳检验（安慰剂/随机原因/子集），相关不说因果。
5. 类型选择：优越性/非劣效（预写可接受跌幅）/等效/A-B-n/holdback按决策问题选；价格实验另设安全停止（如退款率阈值）。

## 能力原子索引（源技能→原子）

| 源技能 | 独有能力原子 | 合并说明 |
|---|---|---|
| `ab-test-analysis-cn` | 零依赖脚本算显著性/区间/SRM/功效/CUPED/样本量，决策规则与有效性检查 | 核心，脚本未审未运行登记 |
| `ab-design` | 事前功效设计：样本量/MDE/周期、CUPED、整群设计效应ICC、比率指标delta法 | 与power-analysis合并 |
| `power-analysis` | 功效模拟循环与台账、约束下迭代样本量 | 与ab-design合并，脚本未审 |
| `ab-test-analysis` | 显著性/样本量校验/95%CI与ship-extend-stop建议的简版读数 | 与cn版重复，合并只留简版清单 |
| `ab-testing` | 假设框架、一次一变量、指标选择、实验积压与时长估算 | 与experiment重复合并 |
| `experiment` | 实验契约：Always/Ask/Never、switchback、偷看假阳性膨胀、多变体校正量化 | 与ab-testing合并，本件留纪律数值 |
| `experiment-type-selection` | 优越/非劣效/等效/A-B-n/holdback选型与门店小流量平移 | 独有选型表保留 |
| `experimentation-analytics` | 读数防自欺14条：CI优先、p值误读、序贯、多重、比率delta、网络效应、看板对账 | 与stats-reviewer合并审查清单 |
| `ab-test-review` | 决策前压力测试：想法/设计文档/上线前/读数前四模式评审与裁决 | 与experiment-type合并评审模式 |
| `ab-cate` | CATE异质效应：Lin回归调整ATE、S/T/X-learner、诚实分割防子组钓鱼 | 独有，样本不足不报子组结论 |
| `data-warehouse-experimentation` | 数仓内实验：SQL分流、曝光日志纪律、dbt指标、CUPED与序贯、异常大效应先查日志 | 工具未接入只留方法 |
| `causal-inference-advisor` | 因果五步Identify→Estimate→Refute、DAG、方法选型树、强制反驳检验 | 与causal-detective合并，脚本未审 |
| `causal-detective` | 因果声称威胁评估与反事实证伪清单 | CausalPy本机未装，只留清单不称已跑 |
| `causal-roi` | 因果效应转财务：增量ROI、盈亏平衡、投影瀑布、ship/kill/size裁决与归一化门 | 与forecast合并财务翻译 |
| `stats-reviewer` | 统计审查两阶段：方法对不对（问题-方法匹配/假设/因果措辞）+执行对不对（多重/效应量/功效/可视化） | 与experimentation-analytics合并 |
| `pricing-experiment` | 价格测试设计：假设/变体/指标/最小样本/周期/安全停止规则 | 改价须机主确认，本库只给设计法 |
| `experiment-probe` | 研究探针：立项、跟随问题、记录观察、比较决策、关闭研究 | 与lab-notebook合并 |
| `ab-copy-writer` | A/B文案变体：Schwartz意识阶段+Caples标题纪律、角度表与可证伪假设 | 跨域参考，文案成品归copy，本库留假设声明法 |

## 使用纪律

- 先按本库方法做，再按需回源技能目录查细节；源目录不删不移。
- 未装依赖/未接入工具/未核模型名一律明说，不自装、不登录、不付费、不外发数据。
- 脚本仅登记未审：运行前审代码、确认输入输出与副作用，自动装依赖/联网/外发脚本禁止默认触发。
