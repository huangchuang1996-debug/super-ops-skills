# V6 社媒数据证据与分析合同

## 先按业务问题选证据

- 找选题：公开搜索、作品/评论、创意案例。输出读者问题、内容机制和未被满足的信息，不推断他人后台转化。
- 复盘本人内容：创作者后台或实际授权连接；记录账号、作品、时间窗、自然/投放来源。公开点赞不能替代曝光、留存或成交。
- 找热点：榜单提供候选；重复观察同一定义指标才形成变化，关联议题需要来源核查。榜单热度/排名不等同播放量。
- 做广告参考：广告库反映投放创意和广告平台所显示指标；不直接推断自然流量内容表现。

采样计划写明关键词、排序方式、地区、账号状态、时间窗、实际可读样本数和失败原因。研究方案可从每类若干篇强样本、普通样本、近作和反例开始，随证据饱和收口；这只是工作量安排，不称统计代表性。评论按真正加载范围记录，不把高赞楼层当全部受众意见。

## 可执行的离线校验

使用 `scripts/social_intelligence.py input.json --output 新输出.json`。它校验已经取得的观测并计算描述性差值；它不登录、采集、发布、启动定时器或预测爆款。原始数据另存，不覆盖。输入应保留：

```json
{
  "sampling_note": "采样方法、实际覆盖范围和局限",
  "requested_ratios": [{"numerator": "likes", "denominator": "views"}],
  "observations": [{
    "platform": "xiaohongshu",
    "post_id": "从URL获得的精确字符串",
    "account_id": "当前授权账号或可见作者ID",
    "observed_at": "2026-12-07T20:00:00+08:00",
    "source_url": "真实来源URL",
    "access_context": "own",
    "metric_definition_version": "本次实际页面口径/导出版本",
    "adapter": "manual",
    "traffic_scope": "organic",
    "metrics": {
      "likes": {"value": null, "meaning": "note_like_count", "unit": "count", "window": "lifetime", "metric_scope_id": "同作品同口径窗口", "cumulative": true},
      "views": {"value": null, "meaning": "note_view_count", "unit": "count", "window": "lifetime", "metric_scope_id": "同作品同口径窗口", "cumulative": true}
    }
  }]
}
```

这里的 null 是模板待采，不可改成造数。`access_context` 允许 public / own / ad_library / synthetic。演练数据必须 synthetic，不能混入真实复盘。

## 2026-12-07 源码发现与修正

| 接入路线 | 原始风险 | 进入分析前的处理 |
|---|---|---|
| OpenCLI douyin search | 可见卡片主要有点赞，plays/comments/shares 固定填0 | 使用 adapter=opencli.douyin.search；这些值转 null 并标 missing_reason |
| OpenCLI douyin detail | 缺失统计字段 `??0` | adapter=opencli.douyin.detail；零值必须附 raw_field_present=true 的原响应证据 |
| OpenCLI douyin hashtag hot | 热榜 hot_value 映射进 view_count | adapter=opencli.douyin.hashtag.hot；改名 hot_value、unit=index，禁止当播放量 |
| OpenCLI xiaohongshu creator-stats | 部分缺失字段 `??0` | adapter=opencli.xiaohongshu.creator-stats；原字段存在后才认真实零 |
| xiaohongshu-mcp 本人后台 | -1 表示该字段不可用 | null+不可用原因；不做零值填补 |
| 格式化计数 | 1.2万、10K+ 并非精确值 | 保留 display、rounded/lower_bound；不输出伪精确增长率 |
| 抖音大整数作品 ID | JavaScript Number 可能舍入 | 保存 URL 中字符串，id_precision=rounded 时阻断；结合标题/发布时间核对 |
| article2media 跨平台汇总 | views 可能合并曝光/播放等不同定义 | 保留平台原义与 definition_version，不直接合并排名 |

源码是当次快照。所选工具升级后复核映射，别把此表当永久平台规范。引用入口见 `assets/social_sources_v6.json`。

## 计算与结论

两次观测必须同平台、同作品、同账号/公开上下文、同指标定义、同流量口径、同窗口。增长率只从可比的精确累计计数计算；负差值记为修正/重置，不能称“热度负增长”。一张截图只能说明当时状态。用户自己的近期内容可以按内容类型、时长、发布年龄、流量来源和受众建立基线；公开样本不可与本人后台直接合并。

点赞/观看等比值是注明分母的描述性比值，不自动命名为平台官方互动率或 CTR；CTR/完播率优先采用后台直接给出的同口径字段。不能宣称点赞、收藏、评论存在通用固定推荐权重，也不能凭少量爆款还原平台算法。YouTube 等平台会调整 views / engaged views / estimated co-view 定义，保存当时官方说明与页面字段。

每个洞察保留 `claim, evidence_ids, observation, interpretation, alternative_explanations, recommended_test, confidence_reason`。对单变量实验注明不同时段、曝光分配和样本规模的影响；未随机分配的前后对比不是严格因果 A/B。
