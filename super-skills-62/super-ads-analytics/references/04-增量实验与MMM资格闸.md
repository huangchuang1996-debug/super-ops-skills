# 增量实验与 MMM 资格闸

> 所属超技能：super-ads-analytics。本库由分片8融合 260 个源技能亲读蒸馏（账本 fusion-parts/08-ads.tsv），只写方法、参数与检查表，不复制源文。
> 报批闸：新增费用、预算/出价/停开/改价/上线等一切投放与活动变动经01报机主确认，本库只出诊断、方案与决策单。意向与实付分开，增量不可归因明说，缺数不填零。脚本一律未审不推荐运行，凭据与推广内容已剔除。

## 核心方法（合并后）
1. 证据分级：平台归因数只作先验，holdout/分时分店实验作校准，冲突以实验为准。
2. 先判值不值得测：决策价值（砍/翻倍/二选一）对留出损失与量级可答性；量不够用便宜替代并降级结论。
3. 留出设计：选不可泄漏单位（人>地域>时间），事前分配与读数规则，冻结其他变量，查组间可比。
4. A/B 纪律：样本比、功效/MDE 事前定、新奇效应分周与新老客拆；前后对比剔季节活动混杂，剔不掉降级。
5. 增量五账：渠道迁移/同类替代/时间转移/真增量/盲区，增长同表报总量与五账，防需求搬家冒充增长。
6. 平台 lift 防自评：抄定义窗口留出占比区间不利端，与后端核销对账，决策按不利端，单次只校准当期。
7. MMM 只过资格闸不真跑：周粒度历史（经验约 2 年 geo/3 年全国）、渠道花费变异、混杂清单；六店单店现阶段不过闸，结论只能是不可归因/证据不足。
## 参数与检查表
- MMM 体检四样：数据窗口粒度、花费变异、校准实验、每渠道区间；无区间=未完成交付。
- 地域留出：对照花费偏离预周期 ±15% 判溢出；安慰剂窗估误报。
- [ ] 不产出精确-looking 渠道贡献，不报单点贡献只报边际+区间
- [ ] 暂停体检须机主决定，计划好损失上限
## 重复合并说明
evidence-check 为骨架，holdout 两件补决策门与设计，mmm-lite-sanity 管资格闸，mmm-modeling 只登记不真跑、脚本未审不推荐运行。

## 能力原子库（来源登记）
- [evidence-check·核心融合] A/B样本比与功效/MDE事前定
- [evidence-check·核心融合] 前后对比剔季节活动混杂
- [evidence-check·核心融合] 分组构成差异校正
- [evidence-check·核心融合] 增量与归因裁决+反方复核
- [holdout-design-small-budget·合并融合] 小预算留出设计:选不可泄漏单位(人>地域>时间)
- [holdout-design-small-budget·合并融合] 事前分配与读数规则
- [holdout-design-small-budget·合并融合] 冻结其他变量
- [holdout-design-small-budget·合并融合] 组间可比性检查
- [holdout-or-not·合并融合] 留出值不值得跑决策门:决策价值vs留出损失
- [holdout-or-not·合并融合] 量不够时的便宜替代
- [holdout-or-not·合并融合] 平台数太好时才测
- [incrementality-ledger·合并融合] 需求转移五账:渠道迁移/同类替代/时间转移/真增量/盲区登记
- [incrementality-ledger·合并融合] 增长报告同表报总量与五账
- [incrementality-ledger·合并融合] 北极星核销结算净贡献
- [mmm-lite-sanity·合并融合] MMM体检不建模:先问数据能否支撑
- [mmm-lite-sanity·合并融合] 要窗口粒度/花费变异/校准实验/区间四样
- [mmm-lite-sanity·合并融合] 共线性降级为方向假设
- [mmm-lite-sanity·合并融合] 无区间=未完成交付
- [platform-lift-readout·合并融合] 平台lift解读防自评:抄转化定义/窗口/留出占比/区间/不利端五项
- [platform-lift-readout·合并融合] 与后端核销同窗对账
- [platform-lift-readout·合并融合] 决策按区间不利端
- [platform-lift-readout·合并融合] 单次只校准当期计划
- [mmm-modeling·参考入库] MMM建模全流程仅登记:六店数据不过资格闸不真跑
- [mmm-modeling·参考入库] 脚本未审不推荐运行
- [ad-experiment-lift·参考入库] 投放实验日志:假设事前登记
- [ad-experiment-lift·参考入库] 等窗前后对比
- [ad-experiment-lift·参考入库] 数据地板(CTR1000曝光/CPC100点击/转化10个经验)
- [ad-experiment-lift·参考入库] 安慰剂检查
- [ad-experiment-lift·参考入库] 读数日=改动日+N+滞后
- [ads-incrementality-check·参考入库] 停投体检:计划暂停+自有电话/订单日志为分母
- [ads-incrementality-check·参考入库] 平台转化是宣称不是证据
- [ads-incrementality-check·参考入库] 季节星期控制
- [ads-incrementality-check·参考入库] 暂停须机主决定
- [google-ads-measure-incrementality·参考入库] 地域留出:匹配处理对照
- [google-ads-measure-incrementality·参考入库] 模拟功效
- [google-ads-measure-incrementality·参考入库] 安慰剂窗阈值
- [google-ads-measure-incrementality·参考入库] 对照花费偏离预周期±15%判溢出
- [paid-organic-overlap·参考入库] 付费自然重叠:自然位≤3且付费花费过地板的词
- [paid-organic-overlap·参考入库] 保留/防御/暂停测试三判
- [paid-organic-overlap·参考入库] 转化滞后扣除

## 输出与验收
- 输出模板：政策单：口径可比性结论｜护栏六件｜停损阶梯与回测数｜LTV 窗口与出价上限｜证据等级｜不可归因明说处。
- 验收：不可比不加总；停损有回测；MMM 先报资格闸不过闸只说不可归因；边际与平均不混。
- 结论前置按门店/平台分开写，审批项单独列事项、金额、选项。
