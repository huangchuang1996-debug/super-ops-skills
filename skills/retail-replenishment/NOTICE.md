# NOTICE — retail-replenishment

- 来源：kishorkukreja/awesome-supply-chain，`skills/retail-replenishment/SKILL.md`，MIT License（Copyright (c) 2026 Kishor Kukreja），LICENSE 随装。
- 安装：2026-12-11，超级营销大脑 GitHub 技能检索线 1nw（外卖即时零售）。SKILL.md 全文实读 1052 行，单文件纯 Markdown + 内嵌 Python 示例逻辑，无独立脚本、无 API / MCP / 登录 / 凭证 / 付费面。
- 增量：已装 inventory-manager 只做单店粘贴表重订点/死库存；本件补多店补货引擎（按 SKU×门店算 min-max、安全库存含需求与提前期双波动、自动生成门店订单并核 DC 可供量、箱规/最小起订约束、缺货紧迫度排序）与 POS 驱动补货（EWMA 消耗测算、需求突变告警），属门店库存运营层。
- 使用范围：只取门店层补货逻辑服务五店。DC-to-store allocation、VMI、cross-dock、DC 缺货应对等章节属供应链外围，只归档、不深化（2026-12-11 聚焦纠偏）；五店无 DC 体系，DC 数字与优先级矩阵不得直接套用。
- 内嵌 Python 代码仅为示例逻辑（numpy / pandas / scipy，对用户自供 POS 与库存导出表做本地计算），不是可运行的自动下单系统，不接 POS / 供货商 / 平台后台；补货建议须经人工确认才执行。
- Tools & Libraries 与 Commercial Software 章节所列厂商名（Blue Yonder / o9 / SAP IBP / Oracle / RELEX / Manhattan 等）仅为参考名录，未安装、未接入、无账号。
- 外部数字一律禁用：文中全部示例数不得作为证据引用，包括 185 店 / 12,500 SKU 规模假设、有货率 92.3%→96.2%、库存天数 28→22 天、缺货 340→115 次/周、呆滞 $4.2M→$2.8M、净收益 +$3.48M、DC 分配优先级矩阵百分比、EOQ 默认值（订货成本 $50、持有费率 25%）及全部报告样例表。
- 门店数据只作参考，不盲从；决策前须交叉核验（后台实采/门店确认）。
- 备注：兄弟线 1jm 曾将本件只登记为结构（供应链外围 + 与 inventory-manager 重叠）；本线因任务书明确将门店库存即时同步列为检索方向、且多店补货引擎与 POS 驱动逻辑超出 inventory-manager 的单店粘贴表算术而安装，由协调员 reconciling 时定夺。
