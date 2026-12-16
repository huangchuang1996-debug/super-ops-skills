# NOTICE — markdown-optimization

- 来源：`kishorkukreja/awesome-supply-chain` 仓内 `skills/markdown-optimization/SKILL.md`，MIT 实读（Copyright (c) 2026 Kishor Kukreja，GitHub API 核验）；原文 1041 行，含 Python 弹性分析/多 SKU 优化/门店决策代码（需 numpy/pandas/scipy）。
- 本件为自写中文蒸馏版，非原文复制：盘点四组、降价五目标、降价生命周期、决策四问、售罄率触发器、弹性建模、多 SKU 排优、门店级差异、常见坑与对策、降价清仓报告、提问清单，方法取自原文；已本地化为餐饮门店与电商语境（季末菜品、团购券临期、礼盒清仓）。
- 窄增量：库内首个降价清仓节奏件——`discounts` 只管折扣字面怎么写，`discount-marketing-strategy` 只管折扣结构选型，`ecom-promo-roi` 只管促销事后 ROI，`breakeven-pricing-cn` 只管保本售价；本件补“慢销品降不降、降多少、什么时候降、哪些先降、哪家店降”。
- 脚本未随装：原文 Python 代码（弹性分析器、多 SKU 优化器、门店决策、调度器）需第三方包且为零售批量场景，本件只保留公式与决策规则（售罄率、预计售罄率、剩余周数供应量、弹性公式），供手工或表格测算；不运行代码。
- 数字处理：原文降价节奏（首降 10–25%、二降 30–50%、清仓 50–75%、战略上限 40–50%、目标售罄率 70%、中等弹性起点 1.0–1.5）已保留但明确标注为作者节奏/起点，须按自家毛利核定；原文示例美元金额（库存总值、回款、SKU 级示例价）一律未入本件；目标只用用户提供的数。
- 厂商工具（Revionics、Blue Yonder、Oracle、Competera、Pricefx 等）只作原文工具举例，未入方法；本件无脚本、无 API、无账号。
- 范围说明：本件是价格/促销本体（降价清仓定价），不含采购、补货、物流等供应链内容。
- 外部数字禁用；真实改价、上架、投放、群发须批准。
