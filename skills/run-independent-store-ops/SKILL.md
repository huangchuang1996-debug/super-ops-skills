---
name: run-independent-store-ops
description: Run standalone, evidence-backed daily, weekly, monthly, or full operational checks for Shopify, DTC, and other independent ecommerce stores from uploaded exports, authorized connectors, logged-in read-only views, or optional APIs, then generate a Chinese exception report with P0/P1/P2 priorities, coverage, missing evidence, owners, and approval boundaries. Use when the user asks for a store operations checklist, daily store check, weekly operations review, monthly operations review, exception monitoring, operational risk scan, or automation of recurring checks across sales, abandoned checkout, customer service, compliance, storefront health, inventory, ads, payments, logistics, promotions, reviews, email, competitors, SEO links, backups, retention, web performance, renewals, and strategy.
---

# 独立站运营异常检查

把例行运营从“逐项人工查看”改成“系统检查全部，只把异常和缺失证据交给人”。默认只读，不把未验证项当作正常。

## 先确定边界

- 使用本 Skill 运行每日、每周、每月或全量例行运营检查。
- 把一次性公开页面诊断、完整增长归因报告和供应链战略视为相邻但不同的任务；当前环境有相应工具时可另行处理，没有时说明范围，不要求安装其他 Skill。
- 需要供应链战略、3PL 或团队规划时，转交相应运营战略流程；不要把它混入本次异常检查。
- 本 Skill 不依赖其他 Skill。数据文件、授权连接器、已登录只读页面和 API 都是可选输入；缺少来源时继续生成部分报告并标记 `unknown`。

## 安全规则

- 默认只读取用户提供的文件、已有授权连接器、API 返回值或用户已登录后台中的可见信息。
- 不修改广告预算、价格、库存、促销、网站设置或自动化；不退款、不发信、不联系客户、不发布内容。
- 用户授权读取不等于授权修改。把所有外部变更写成“待审批动作”。
- 不读取、输出或保存密码、Cookie、访问令牌和 API 密钥。
- 不用历史正常结果替代本次缺失数据。缺少当前证据时标记 `unknown`。
- 不把平台提示卡、推荐卡或模型推断当作事实。每条异常尽量保留来源、观测时间和实际值。

## 工作流

### 1. 确定检查周期

使用以下周期之一：

- `daily`：10 项守底线检查。
- `weekly`：6 项趋势和健康检查。
- `monthly`：5 项复盘与风险兜底检查。
- `all`：运行全部 21 项。

始终阅读 [references/check-catalog.csv](references/check-catalog.csv) 获取检查项、默认优先级、负责人和默认动作。运行 `daily` 或 `all` 时同时阅读 [references/daily-evidence-requirements.csv](references/daily-evidence-requirements.csv)，逐项核对最低当前证据。需要生成结构化输入时再阅读 [references/input-contract.md](references/input-contract.md)。

### 2. 收集当前证据

首次运行、用户询问配置方式或当前没有可用证据时，完整阅读 [references/setup-and-data-sources.md](references/setup-and-data-sources.md)，按文件、连接器、已登录页面、API 的顺序选择当前可用模式。不要要求用户先配置所有系统。

优先复用用户已授权的数据源。常见来源包括：

- Shopify 或订单导出：订单、收入、转化、库存、弃购、折扣。
- GA4、广告平台：流量、花费、转化、异常提醒。
- 邮箱、支付、物流、客服、评论平台：风险通知、失败交易、延误、投诉和差评。
- GSC、PageSpeed、站点扫描、备份和续费清单：SEO、性能、失效链接、备份、域名与工具到期日。

只有在来源允许时才读取；没有连接器或权限时继续生成部分报告。用户只是试用 Skill 时，可复制 [assets/example-observations.json](assets/example-observations.json) 运行脱敏示例。

注意数据粒度：

- Google Ads 必须使用 `campaign` 级数据覆盖 Performance Max，并读取活动状态、日预算、主要转化和转化价值；不得把仅来自 `ad_group` 的零转化当作全账户零转化。
- Shopify 的 `FULFILLED` 只说明平台履约，不等于承运商已妥投。物流判断优先使用 Fulfillment events、`estimatedDeliveryAt` 和 `deliveredAt`。
- 库存前台“有货/缺货”不能证明多仓同步；至少需要 `available`、`on_hand` 和更新时间。

### 3. 归一化观察结果

为当前周期生成 JSON。每项状态只能是：

- `alert`：有证据表明需要处理。
- `ok`：有当前证据表明正常。
- `unknown`：证据缺失、过期或不足。
- `not_applicable`：该店铺确实不适用，并说明原因。

不要为了提高覆盖率而填写 `ok`。优先级默认取检查目录；确需覆盖时必须提供 `priority_reason`。

对 `unknown` 填写缺失字段、应补来源、补数动作和负责人。对任何需要修改外部系统的 `alert`，设置 `approval_required` 与 `approval_action`；只读诊断不需要审批。

### 4. 生成异常报告

运行：

```bash
python3 <SKILL_DIR>/scripts/score_alerts.py \
  --input ./store-ops-observations.json \
  --out ./store-ops-report.md
```

用户明确要求“只报告异常、缺失证据和待审批动作”时增加 `--exceptions-only`。需要在报告附上已验证正常项时增加 `--include-ok`；不要同时使用这两个选项。脚本只使用 Python 标准库。

### 5. 验证交付

检查以下内容：

- 报告周期、店铺、生成时间正确。
- 覆盖率基于当前证据，不把 `unknown` 计为已验证。
- P0 在最前，随后是 P1、P2。
- 每条异常包含实际观测、来源/时间、建议动作、负责人和审批边界。
- 每条 `unknown` 包含当前边界、缺失证据、应补来源、补数动作和负责人。
- 报告单列待审批动作，且不把只读诊断列为待审批。
- 没有 P0/P1 时明确写“无需老板立即处理”，但不能把低覆盖率说成运行正常。
- 报告不包含密钥、Cookie、个人敏感信息或长日志。

手工补充报告时使用 [assets/report-template.md](assets/report-template.md)，并保持相同字段。

## 优先级定义

- `P0`：正在造成收入、合规、支付、投放或关键交易链路风险，24 小时内处理。
- `P1`：会在 7 天内影响转化、履约、客户或运营稳定性。
- `P2`：不阻断当前业务的计划性优化，纳入 30 天内排期。

优先级描述的是处理时限，不代表脚本获得了执行权限。

## 交付风格

- 中文优先，先写需要老板关注的 P0/P1，再写运营执行项。
- 正常项默认只报数量；异常、未知和数据限制必须展开。
- 结论要短，证据要可追溯，动作要有负责人。
- 全部正常且覆盖完整时输出简短“本周期未发现异常”；覆盖不完整时仍输出未知清单。

## 典型触发示例

- “运行今天的独立站运营检查，只告诉我异常。”
- “根据这份 Shopify、广告和物流导出生成每日运营报告。”
- “做本周店铺运营巡检，没数据的项目不要猜。”
- “把独立站运营 21 项工作自动化，并区分需要我审批的动作。”
