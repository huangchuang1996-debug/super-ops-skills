# NOTICE（本机安装治理，2026-12-11 用户放行安装）

- 上游：g305595965/cn-ecommerce-ops，MIT（LICENSE 随附实读）。
- 已剔除 `scripts/live.py`（含 urllib 网络直连演示）与 tests/assets，未运行任何脚本；其余 7 个计算器脚本经审查为纯本地标准库计算（pricing/ad_calc/diagnose/product_score/compliance/title_gen/inventory/platform_fees），无网络/凭证/API Key，安装不等于运行，运行前仍须核输入。
- references 与 SKILL.md 中的平台费率、佣金率、类目退货率、搜索量等外部经验数字全部禁用为判据/参数，只取结构；真实费率以后台公示与商家后台只读核为准。门店数据只作参考不盲从。
- SKILL.md 描述中的 live.py 实时桥接在本机不生效（已剔除），不得据此联网拉数。
