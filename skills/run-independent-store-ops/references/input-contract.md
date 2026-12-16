# 输入契约

把不同连接器、后台或导出文件的结果归一化成一个 JSON 文件，再交给 `score_alerts.py`。

## 顶层字段

```json
{
  "store": "Example Store",
  "period": "daily",
  "generated_at": "2026-08-01T09:00:00+08:00",
  "currency": "USD",
  "observations": []
}
```

- `store`：必填，店铺或站点名称。
- `period`：必填，只能是 `daily`、`weekly`、`monthly`、`all`。
- `generated_at`：必填，包含时区的 ISO 8601 时间。
- `currency`：可选，仅用于解释金额。
- `observations`：必填，观察结果数组。

## 观察结果

```json
{
  "id": "paid-media-overspend",
  "status": "alert",
  "summary": "Google Ads 今日 09:00 已花费日预算的 92%，尚无订单",
  "observed_value": "Spend $184 / daily budget $200; orders 0",
  "source": "Google Ads + Shopify",
  "observed_at": "2026-08-01T09:00:00+08:00",
  "recommended_action": "检查搜索词和落地页；暂停或调预算前提交审批",
  "owner": "投放负责人"
}
```

必填字段：

- `id`：必须存在于 `check-catalog.csv`。
- `status`：`alert`、`ok`、`unknown`、`not_applicable` 之一。
- `summary`：简短描述观测或缺失原因。

推荐字段：

- `observed_value`：原始值或可复核摘要。
- `source`：数据源、报表或后台名称。
- `observed_at`：来源数据的观测时间。
- `recommended_action`：基于证据的下一步动作。
- `owner`：负责人角色。

`unknown` 推荐补充：

```json
{
  "id": "inventory-sync",
  "status": "unknown",
  "summary": "只有前台库存状态，无法验证多仓同步",
  "missing_evidence": ["available", "on_hand", "updated_at"],
  "evidence_source": "Shopify InventoryLevel + 3PL",
  "next_action": "导出多仓库存与最近同步时间",
  "owner": "供应链负责人"
}
```

- `missing_evidence`：缺少的字段或检查证据，使用非空字符串数组。
- `evidence_source`：应补数据的系统、连接器或导出文件。
- `next_action`：补数动作，不是外部修改授权。

需要外部修改的 `alert` 推荐补充：

```json
{
  "id": "paid-media-overspend",
  "status": "alert",
  "summary": "广告持续花费但购买回传异常",
  "approval_required": true,
  "approval_action": "修复 Purchase 转化设置；修改预算前另行确认具体活动与金额"
}
```

- `approval_required`：布尔值，仅 `alert` 可用。
- `approval_action`：需要老板明确批准的外部变更；`approval_required` 为 `true` 时必填。
- 只读诊断、读取现有导出和生成本地报告不写成待审批动作。

可选覆盖：

```json
{
  "priority": "P0",
  "priority_reason": "域名将在 12 小时内到期且自动续费失败"
}
```

仅对 `alert` 使用优先级覆盖。覆盖目录默认级别时必须说明原因。

## 规则

- 同一个 `id` 只能出现一次。
- `not_applicable` 必须在 `summary` 中写明原因，并从覆盖率分母中排除。
- 未提供的本周期检查项由脚本自动列为 `unknown`。
- `alert` 缺少来源、时间或实际值时仍保留异常，但报告会标记“证据不完整”。
- `unknown` 应尽量列明 `missing_evidence`、`evidence_source`、`next_action` 和 `owner`。
- 需要修改预算、标签、库存、折扣、订单、网站或外部自动化时，必须设置审批字段。
- 不要写入客户姓名、邮箱、电话、地址、支付信息、Cookie、令牌或长日志。
