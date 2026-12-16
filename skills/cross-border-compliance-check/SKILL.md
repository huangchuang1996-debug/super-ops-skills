---
name: cross-border-compliance-check
description: Cross-border ecommerce compliance checks for Amazon US/EU/JP/UK and other overseas markets: IP and trademark risk assessment, certification requirement checklists (FCC/CE/UKCA/UN38.3/MSDS/REACH/CPSIA/Prop 65), multi-market compliance analysis, compliance cost and timeline estimation, policy-violation appeal drafting, VAT/tax checks, recall risk, EU regulation impact (including EU AI Act and BSA tool requirements), and ad compliance review. Use when the user asks about selling a product overseas, which certifications a product needs, whether a listing infringes IP, how to appeal an Amazon policy violation, VAT/tax compliance, recall risk, or EU regulation impact. All cost and timeline figures are estimates subject to certifier quotes and current official regulation text; never present them as binding.
---

# 跨境电商合规检查

跨境合规不是“查一次就完事”：认证、商标、标签、税务、召回责任随市场和法规版本变化。本技能提供 18 个场景提示词（见 `references/playbook.md`）与两份可直接套用的模板，做合规清单、风险评估、申诉与成本估算。**本技能不提供现行法规原文、不做法律意见；所有结论以认证机构报价与官方法规当期文本为准。**

## 使用前必读

- 先读 `references/constraints.md`（本技能的约束与纪律）与 `references/boundaries.md`（适用边界：哪些任务本技能能做、哪些必须转交专业机构）。
- 本技能面向跨境出口（Amazon US/EU/JP/UK 等海外市场）；国内平台（淘宝/天猫/拼多多/京东/抖音/快手/小红书/视频号小店）的合规要求不在本技能范围内，转交对应平台合规流程。
- 费用、周期、费率一律为估算区间，必须标注“以认证机构报价与官方文本为准”；至少询价 2–3 家机构再做决策。

## 四步工作流

### 1. 确定场景
按用户任务从 `references/playbook.md` 的 18 个提示词中取对应场景：

| # | 场景 | 关键产出 |
|---|------|---------|
| 1 | 知识产权风险评估 | 侵权风险点清单 + 规避建议 |
| 2 | 商标保护 | 注册/检索/监测方案 |
| 3 | 两 Listing 抄袭对比 | 相似点证据 + 申诉/下架路径 |
| 4 | 多平台 IP 保护 | 各平台投诉渠道与证据包 |
| 5 | 多市场合规分析 | 各市场强制/建议认证清单 |
| 6 | 已有认证复核 | 缺口清单 + 补证顺序 |
| 7 | 认证需求清单 | 7 列认证表（见模板 1） |
| 8 | 全面合规成本估算 | 首次 + 年度维护成本区间 |
| 9 | 产品知识产权风险 | 专利/商标/版权/外观四维评估 |
| 10 | 合规文档框架 | 证书/测试报告/标签文档清单 |
| 11 | 政策违规申诉 | 违规原因分析 + 申诉信（POA 框架） |
| 12 | VAT/税务合规检查 | 注册/申报/代扣义务清单 |
| 13 | 召回风险评估 | 召回触发条件 + 应急预案 |
| 14 | 欧盟 AI 法案影响 | AI 功能分级 + 合规义务 |
| 15 | 工具 BSA 合规检查 | 工具是否符合 Amazon BSA 要求 |
| 16 | 欧盟新法规影响评估 | 法规变化对业务的影响与应对 |
| 17 | 合规成本优化 | 降本路径（合并测试/分批认证等） |
| 18 | 跨平台广告合规 | 各平台广告宣称红线 |

### 2. 收集产品事实
逐项确认：产品名称与描述、材质与电气参数、是否含电池（类型与容量）、目标用户年龄、是否接触食品/皮肤、目标市场（US/EU/JP/UK，可多选）、目标品类、价格区间。缺失项写“缺失”，**不要估算、不要引用记忆中的行业均值或平台费率**。

### 3. 执行检查
- 认证清单：用 `references/template-1-certification-checklist.md`（7 列：认证 | 市场 | 强制/自愿 | 成本区间 | 时间线 | 有效期 | 优先级），含电池产品必须包含 UN38.3 / MSDS。
- 多市场分析：用 `references/template-2-multi-market-compliance-analysis.md`（7 小节：各市场认证清单、锂电池专项、材料化学品限制、包装标签、Amazon 额外要求、成本估算、时间线）。
- 申诉（Prompt 11）：先定位违规通知的具体条款，再按“根因分析 → 纠正措施 → 预防措施”（POA）结构起草；申诉信由用户亲自提交，本技能不代提交。

### 4. 自检后交付
交付前逐条核对：
- ① 每个认证都标注了“强制”或“自愿/建议”；
- ② 每行都有成本区间、时间线、有效期；
- ③ 含锂电池时涵盖 UN38.3 与 MSDS；
- ④ 成本与时间线标注为估算，以认证机构报价为准；
- ⑤ 回答注明信息核实时间，并指出需到官方来源核对的要点；
- ⑥ 每个结论标注来源：[用户提供的信息] 或 [模型推测]，推测部分说明依据。

## 数据纪律
- 涉及金额、销量、排名、费率的数字，只能来自用户提供的信息；用户没给的一律写“缺失”，**不要估算，不要引用记忆中的行业均值或平台费率**——那些数字会过期，而用户可能拿它去做真金白银的决策。
- 需要某个数字才能继续时，告诉用户该去哪里查、查哪个字段，然后停下来等用户补充。
- 法规可能已更新，以上信息仅供参考；最终以认证机构和官方法规为准。

## 分工
- 与 `cn-ecommerce-ops`（国内八平台运营计算器）、`ecommerce-detail-page-planner`（详情页策划）、`run-independent-store-ops`（独立站例行异常检查）互补；本件是库内唯一覆盖跨境出口认证/商标/税务/召回/欧盟法规的合规件。
- 国内平台合规、广告法宣称红线（国内）不在本件范围。
