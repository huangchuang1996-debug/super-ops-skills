# NOTICE — omnichannel-fulfillment

- 来源：kishorkukreja/awesome-supply-chain，`skills/omnichannel-fulfillment/SKILL.md`，MIT License（Copyright (c) 2026 Kishor Kukreja），LICENSE 随装。
- 安装：2026-12-11，超级营销大脑 GitHub 技能检索线 1nw（外卖即时零售）。SKILL.md 全文实读 1184 行，单文件纯 Markdown + 内嵌 Python 示例逻辑，无独立脚本、无 API / MCP / 登录 / 凭证 / 付费面。
- 增量：库内此前无 BOPIS / ship-from-store / 统一库存可见性 + ATP（Available-to-Promise）件。核心为到店自提（在线与到店库存分配、取货排班、ROI 测算框架）与门店库存即时同步（订单路由评分、跨渠道分配、ATP 预留），与已装 inventory-manager（单店粘贴表重订点/死库存）、instant-retail-ops（闪购骨架）、takeout-merchant-ops（外卖漏斗）分工，不重叠。
- 使用范围：只取门店层逻辑服务五店（到店自提、门店库存同步、接单路由判读）。DC / marketplace / dropship / endless aisle 章节属供应链外围，只归档、不深化（2026-12-11 聚焦纠偏）。
- 内嵌 Python 代码仅为示例逻辑（numpy / pandas / scipy，对用户自供导出表做本地计算），不是可运行的生产路由，不接 OMS / POS / 平台后台；任何数字须用自家导出重算。
- Tools & Libraries 与 Commercial Software 章节所列厂商名（Manhattan / Fluent Commerce / IBM Sterling / Blue Yonder / Shopify POS 等）仅为参考名录，未安装、未接入、无账号。
- 外部数字一律禁用：文中全部 $ / % 均为作者示例数，不得作为证据引用，包括 BOPIS 运营成本 $3.50/单、到家配送 $8.50、冲动购买 35% / $25、LTV +$50、SFS 成本 $4.50/$1.20/$7.00/$1.00、DC 成本 $3.00/$1.00/$9.50/$0.80、渠道占比 45%/40%/15%、$8.20/单、投资 $150K–$400K、节约 $320K–$850K 及全部改进目标值。
- 门店数据只作参考，不盲从；决策前须交叉核验（后台实采/门店确认）。
- 备注：兄弟线 1fa 曾将本件只登记为结构（供应链外围 + Python 路由代码面）；本线因任务书明确将到店自提/门店库存即时同步列为检索方向而安装，由协调员 reconciling 时定夺。
