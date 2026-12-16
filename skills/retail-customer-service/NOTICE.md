# NOTICE

来源: ramondevmoura/agent-skills skills/retail-customer-service (MIT)
许可证: MIT (LICENSE 文件为上游原文逐字复制, 2026-12-11实读)
安装: 客服二十二轮 (2026-12-11), 22轮最后一面

## 使用注意
- 本技能只出方法与草稿, 不自动发送、不自动退款、不代用户操作任何平台后台;
  退款/补偿/对外承诺须经用户批准后才动。
- 文中数字、阈值、比例均为作者经验法则, 未经验证, 不得当作平台规则、
  行业基准或本店数据引用; 一律以用户提供的真实数据与后台口径为准。
- 门店数据只做参考, 不得盲从。

- scripts/store.py 与 scripts/import_catalog.py 已审: 纯 Python 标准库, 无网络、无环境变量、无凭证; store.py 只读, import_catalog.py 只写用户指定的 store 目录。
- 回答价格/库存/促销/订单状态一律以脚本输出为准, 不得自行编造; 订单查询须先核验订单号+邮箱/电话; 示例店 assets/example-store 为虚构单车店, 仅供试用。
- tests/retail_customer_service 随装(自检用); fixtures/nuvemshop.csv 上游为符号链接, 经 MCP 无法取回, 未装, test_import.py 中涉及其的用例会因此缺失, 其余用例应通过。
