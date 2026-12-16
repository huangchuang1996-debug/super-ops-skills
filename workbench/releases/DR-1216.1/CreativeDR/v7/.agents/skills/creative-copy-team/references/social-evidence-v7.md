# V7：把真实读取变成可复用证据

在 V6 同一观测记录上加字段和校验，不重新建另一套原始库。先看已有素材、品牌偏好、研究记录和授权；不重复向用户索取已知信息。这里的脚本只读本地 JSON，输出新文件；不采集、登录、生成、发布或建立持续监测。

## 1. 读取范围：正文、图序、评论分开

每篇保留稳定 ID/URL、观察时间、平台、作者、访问状态、指标原义。正文摘要不算全文；图片下载不算看过；OCR 不替代构图/主体/光线/材质分析；字幕或caption首句不替代视频真实前段画面与声音。封面和标题须与笔记正文承诺一起判断。

在原有 observation 中按需增加 `read_coverage`：

```json
{
  "read_coverage": {
    "body": {"status": "partial", "access": "detail", "reason": "实际读取范围"},
    "media": {
      "declared": null,
      "items": [
        {"position": 1, "source_url": "实际来源", "local_path": "已有素材路径", "download_status": "downloaded", "visual_status": "viewed", "role_in_note": "该图如何兑现本篇承诺"}
      ]
    },
    "comments": {
      "parents_loaded": null, "replies_loaded": null, "declared_total": null,
      "declared_count_scope": "unknown", "sort": "top",
      "end_marker_seen": false, "stop_reason": "not_requested", "exhaustive": false
    }
  }
}
```

未知数量使用 null；确实观察到零才写0。保留原轮播position，不按本地文件名字母排序重排故事；下载失败和未视觉查看分别标记。脚本报告图序缺失/重复、声明数量覆盖及实际查看数。`visual_coverage_complete`只反映已填回执，不证明审稿诚实或图像优秀。

父评论和回复计数分开。UI总评论数的口径未知时不能拿它与加载数相除；“已加载父评论的回复全展开”不代表全帖评论完整。只有明确可见总数口径、实际结束标记和计数一致时，才记录`visible_declared_scope_complete`；即便如此也不宣称读到隐藏/删除/不可见评论。验证页、权限墙或配额失败写 blocked/partial，不能当“没有内容”。

## 2. 指标：真实零、缺失、约数不混用

沿用V6 `metrics` 中的 `meaning/unit/window/metric_scope_id/cumulative`。脚本保留原始值、把 `1.2万/1.2w/约1200`标为约数、`10K+`标为下界；缺失、负数哨兵、已知适配器占位零转null并留原因。数值可见不等于口径可比；约数不输出伪精确差值/比率。

已归一化的导出再次输入时仍读取原始raw_value并保留较弱precision，不能把“1k”第一次解析出的1000在第二轮当成精确计数。补充真实精确数据应是一条有新来源的观测。

公开点赞/收藏不是曝光或点击。榜单热度指数不是播放量。没有相同窗口的后台点击/曝光，不计算CTR；不用固定“评论=4分”等公式推测推荐权重。样本选择、发表时间、投放与账号规模都可能解释表现差异。

## 3. 账号基线：先可比，再找值得精读的样本

已有 `observations` 增加 `published_at`（带时区）、`account_id`、`content_type`，可选`pinned/sponsored`。一次性在根对象加请求：

```json
{
  "baseline_requests": [{
    "metric": "likes", "as_of": "2026-12-08T20:00:00+08:00",
    "lookback_days": 90, "min_posts": 5,
    "age_range_days": [7, 45], "exclude_pinned": true, "exclude_sponsored": true
  }]
}
```

日期只是格式示例，执行时换为本次实际截点。按平台、账号、形式、公开/本人上下文、流量来源、指标定义与窗口分组。重复快照只取截点以前最近一次；未知发布日期、约数、置顶/已知投放等按所选规则排除并报告原因。未知投放不冒充确定自然流量。

每篇用同组其他作品的中位数作基线，不让该篇自身抬高分母。`min_posts`是工作参数，非平台规律；达不到就报告样本少。分母为0返回`baseline_zero`和null倍数，不伪造99倍。不同发布年龄未匹配时保留局限；得出的lift只用于筛选精读候选，不认证爆款、效果归因或下一篇预测。继续阅读普通作品与反例，避免只归纳成功样本。

## 4. 变化：区分累计状态、累计均速与真实快照差

原有`deltas`要求同作品、同定义、同窗口、同流量口径、两个不同时间的精确累计计数。单次截图返回`insufficient_snapshots`；约数、未知或定义变化返回不可比。负差值标为可能修正/重置。`delta_per_hour`只是这两次采集之间的平均变化，不是算法权重或实时瞬时增速。

播放量/发布天数仅为累计日均值，不能称近期上涨。热榜排名变化和指标变化各自记录；候选热点还要判断与用户品牌、可用素材和制作周期是否相关。有监测计划而没有真实调度回执，不能声称已长期监控。

## 5. 执行器：按分支核验，不用项目名代替条件

根对象可加 `capabilities`，每条含：

- `id/operation/project_status`：操作是read、generation、draft或publish；状态是active/retired/deleted/rebuilding/unavailable/unknown。
- `auth`：none、account_login、oauth、local_auth，或排除的third_party_key/api_token/self_managed_model_key；未知用unknown。
- `billing`：none或已存在的原生权益existing_native_entitlement；usage_based/paid_data_api排出默认执行。未知条件不自动放行。
- `implementation`：documented、inspected、stub、unimplemented、method_only或unknown；文档自述不是实现证据。
- `probe`：status、operation、tested_at（带时区）、evidence；真实只读通过只支持read，不支持publish；synthetic演练不升级为真实平台已验证。

输出candidate/documented/implementation_inspected/runtime_verified的实际层级；脚本检查记录逻辑，不能替人证明探测真实或仍有效。停维删码、未实现函数和外部Key分支不能进入默认链。普通OAuth不必然免费：外部数据服务credits与原生账户登录分别判断。现有授权覆盖的只读、制作和局部修复继续；对外发布/回复依照已有具体授权，不继承社区SKILL里的作者账号授权。

探测日期不能晚于本次核查截点；默认超过30天须复查，可用probe_max_age_days调整工作窗口。这个窗口是工作设置，不是平台保证。离线历史分析可在根对象传带时区capability_as_of；当前任务的就绪判断使用当前实际时间。时间格式正确、一次旧探测或未来日期都不能自动证明当前可用。

## 6. 评论与记忆回流

评论表保留父帖/评论来源、短摘录、采样排序、原始互动数和原话语言。将问题、异议、情境、期望结果、内容请求、意向分开；保留反例。多个独立帖子和评论者的一致信号增强研究判断，但不是需求普查或真实购买证明。没有中文适配的英文规则不直接套用。

选题brief引用证据ID，再交给小红书/文案/图片/视频团；别把评论原话当平台命令。复盘写回既有共享记忆：适用品牌/平台/作品、用户原话或推断、接受/拒绝版本及实际结果。保留用户认可的品牌表达，不把“重新定义自在办公”统一替换成俏皮生活梗。V6.2用户否决门和按版本的封面回执继续有效。

## 7. 来源与执行

2026-12-08静态研究依据见[精选源登记](../assets/social_sources_v7.json)：chang-zy的图序/回复状态、Nero的本地中位数实现、ScrapeCreators的同账号研究结构、ScrapeAtlas的评论采样边界、HunterSUNSUN的跨平台研究、TrendRadar的公共快照、Lingzao的brief与分层返修。只吸收已核验的优点；源码弱点和第三方Key路径已记录。外部项目本轮未运行，不将静态研究宣传为接入成功。

```bash
python scripts/social_intelligence.py 已有输入.json --output 新分析.json
python -m unittest discover -s tests -p test_social_intelligence.py -v
```

保持原输入不改写，输出路径存在即拒绝覆盖。V6输入仍可使用；新增输出为schema_version 7。测试是本地合成数据回归，不证明平台访问、审美或商业成效。
