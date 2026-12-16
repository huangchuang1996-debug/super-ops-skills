# NOTICE — cod-order-confirmation

- 来源：saizul/ecommerce-ops-skills（order-confirmation-calls、cod-return-reduction，MIT License，Copyright (c) 2026 Saizul Amin）。本件为自写中文蒸馏版，只取其方法（发货前确认电话优先级排序、分段退货率分析、原因—补救对照），未逐字复制原文。
- 已剔除/改写的原仓面：孟加拉本地化内容全部未采用（孟加拉语话术、孟加拉手机号校验、地区字段），按国内平台（抖店/淘宝/拼多多/视频号小店）与中文话术重写；`scripts/call_list.py`、`scripts/return_analysis.py` 未随装（本件纯 Markdown，计算步骤以表格与公式给出）；原仓的 courier-selection、inventory-reorder-planning、product-listing-writer 不在本轮范围内，未取。
- 本件不自动打电话、不发短信、不接订单或快递平台 API；客户电话只在本地表格里处理。
- 证据纪律：退货率目标只从用户自己的订单数据里算，行业退货率、标杆数字不当作目标；小样本分段只标注、不下结论。
- 许可：MIT，见 LICENSE。
