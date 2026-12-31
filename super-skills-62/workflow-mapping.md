# 旧34条工作流处置账本（2026-12-30）

结论：旧34条全部处置，淘汰0条。处置分布：改写保留11条、合并10条、拆分改写13条。理由：旧链交付类型仍真实存在，问题在引用旧技能名与粒度太粗，故改写/拆分/合并到62超技能，不整链淘汰；旧技能名已在深度融合中进入各超技能references。

| # | 旧链 | 旧步骤数 | 处置 | 新工作流 | 理由 |
|---|---|---|---|---|---|
| 1 | poster-image 作图/海报 | 9 | 改写保留 | poster-cover/dish-image | 拆海报封面与菜品图，旧作图技能已融合入image域references |
| 2 | product-replacement 产品替换图 | 2 | 改写保留 | product-replacement | 双锁规格保留，步骤换超技能 |
| 3 | video-film 视频/双人舞/宣传片 | 13 | 合并 | video-replica/film-3d-preview/short-drama | 与复刻/短剧/3D重叠，按交付拆分 |
| 4 | media-replica 媒体生产/参考复刻 | 9 | 合并 | video-replica | 并入参考复刻，舞蹈动作细节在script/video-gen库 |
| 5 | dish-gif 菜品GIF | 4 | 改写保留 | dish-gif | 保留，换菜品图+视频生成入口 |
| 6 | xhs-carousel 小红书图文 | 7 | 拆分改写 | xhs-store-loop/xhs-creator-note/xhs-cards-infographic | 门店/半个同事/卡片三路分开 |
| 7 | short-video-marketing 短视频营销 | 9 | 拆分改写 | store-short-video/douyin-account-loop/ecommerce-video/content-topic-calendar | 选题/账号/带货分开 |
| 8 | livestream 直播 | 5 | 拆分改写 | livestream-food-loop/livestream-party-loop/live-clip | 餐饮/PARTYKING/切片分开 |
| 9 | store-data-qa 门店数据问答/周报 | 3 | 拆分改写 | daily-store-loop/weekly-diagnosis/feishu-library | 采集写入诊断分开，旧feishu_bitable_daily_sync已停用剔除 |
| 10 | store-dashboard 门店数据看板 | 4 | 改写保留 | space-dashboard-update | 空间口径+数据+UI+复核 |
| 11 | store-ops-plan 门店经营/营销方案 | 5 | 拆分改写 | weekly-diagnosis/campaign-node-loop | 诊断与活动分开 |
| 12 | platform-ops 美团/抖音门店操作 | 4 | 拆分改写 | douyin-laike-loop/meituan-dianping-loop/reviews-food-loop/reviews-party-loop/deals-lifecycle | 来客/经营宝/评价/团单分开 |
| 13 | copy-deai 文案/去AI味 | 7 | 拆分改写 | copy-deai/talking-head | 去味与口播分开 |
| 14 | ppt-plan PPT/营销方案文档 | 4 | 合并 | documents-ppt | 并入文档PPT |
| 15 | office-doc 办公文档/表格 | 2 | 合并 | documents-ppt | 并入文档PPT |
| 16 | website-design 设计/UI/建站 | 4 | 合并 | website-build | 与品牌站合并 |
| 17 | brand-delivery 品牌/云间创拓 | 3 | 合并 | website-build/brand-vi | 建站与VI分工 |
| 18 | research-teardown 调研/原作拆解 | 4 | 拆分改写 | viral-teardown/research-verification/competitor-rank-loop/hotspot-topic-loop | 拆解/核查/榜位/热点分开 |
| 19 | creative-training 创作训练 | 1 | 改写保留 | creative-training | 保留训练链 |
| 20 | xunhuanjia 循环家 | 2 | 改写保留 | xunhuanjia-listing | 保留，换电商入口 |
| 21 | engineering 工程/排障 | 9 | 拆分改写 | engineering-fix/skill-engineering-maintenance/automation-cron | 工程/技能/定时分开 |
| 22 | automation-team 自动化/搭团队 | 2 | 拆分改写 | cross-seat-dispatch/automation-cron | 派单与定时分开 |
| 23 | footage-edit 实拍剪辑/后期 | 10 | 拆分改写 | video-assemble/subtitle-only/live-clip/audio-voice | 成片/字幕/切片/音频分开，只改字幕唯一命中保留 |
| 24 | life-services 生活服务 | 3 | 改写保留 | life-services | 保留分流链 |
| 25 | ai-short-drama AI短剧/小型电影制作团队 | 18 | 改写保留 | short-drama | 角色一致性保留，步骤换超技能 |
| 26 | cine-motion-preview Blender导演台/motion-v1动作预演 | 7 | 合并 | film-3d-preview | 并入AI影视3D预演 |
| 27 | subtitle-motion 字幕动效/标题字包装 | 3 | 合并 | subtitle-only/video-assemble | 字幕与动效包装分工 |
| 28 | ad-traffic 投流/付费推广 | 3 | 拆分改写 | benditui-loop/tuiguangtong-qianchuan-loop/ads-budget-stoploss | 本地推/推广通千川/预算分开 |
| 29 | private-domain 私域/社群运营 | 2 | 改写保留 | crm-repurchase-loop | 保留扩会员闭环 |
| 30 | mindmap-doc 思维导图/规划图 | 2 | 合并 | documents-ppt | 并入文档图 |
| 31 | menu-pricing 菜单定价/成本测算 | 3 | 合并 | menu-pricing-review/deals-lifecycle | 定价与团单衔接 |
| 32 | wechat-article 公众号推文 | 4 | 改写保留 | wechat-article-content/wechat-ecosystem-loop | 创作与生态承接分工 |
| 33 | store-site-selection 门店选址 | 2 | 改写保留 | store-site-selection | 保留 |
| 34 | workflow-audit 工作流/技能调用打磨 | 1 | 拆分改写 | independent-review/skill-engineering-maintenance | 复核与技能工程分开 |

## 验收8件回放

- a PARTYKING抖音：链 `store-short-video+livestream-party-loop相关步`；选题钩子脚本封面走通；卡一店一档项目事实表→停框架层列待核，不编项目价格。
- b 半个同事vlog：链 `creator-vlog`；口述轻修相似度闸门走通；模拟稿验不了本人经历→标注待本人素材。
- c 探店脚本+小红书：链 `store-short-video+xhs-store-loop`；双平台差异走通；座位招牌待核→具体层待事实表回填。
- d 菜单团购图+封面：链 `poster-cover+menu-materials`；信息架构无字底图走通；对比度未实测→已补对比度检查步。
- e 去AI味改写：链 `copy-deai`；分级检测对照改写走通；无脚本复测分数→验收标注人工复测。
- f 直播货盘话术：链 `livestream-food-loop`；货盘话术漏斗走通；无真实场次→框架交付，价格待核。
- g 评价回复三类：链 `reviews-food-loop`；分级报批走通；未真实发送→唯一发送方复读步保留待实发验证。
- h 竞品榜位+热点：链 `competitor-rank-loop+hotspot-topic-loop`；全城市口径证据纪律走通；无真实榜位→采样步标未能核查不填零。
