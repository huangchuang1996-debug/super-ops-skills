# 超技能验路由题汇总（58个入口）

静态预检：题目已备齐，未实测路由；记账四数（首选命中/混淆对/多调/弃权正确）待03复核实测回填，不假装已测。

# 验路由题 · 治理域（6 个超技能）

说明：静态预检题集，未实测。每入口本类≥5、易混≥3（写明应命中谁）、弃权≥2（不应命中治理域任何一个，写明去向）。题面用机主短指令话术。执行与记账归 super-review，改词归 super-skill-engineering。

## super-orchestration 统筹调度

本类（应命中本入口）：
1. 「六店都查一下，收齐报我」→ super-orchestration
2. 「这事拆给各席，谁还没交」→ super-orchestration
3. 「新菜上线，图视频小红书都安排」→ super-orchestration（先拆单再分发）
4. 「审批单独列出来」→ super-orchestration
5. 「02 和 07 报的数对不上，你合并一下」→ super-orchestration

易混：
1. 「这份交付复核一下能不能交」→ 应命中 super-review，不命中本入口
2. 「之前定的规矩是什么」→ 应命中 super-memory，不命中本入口
3. 「每天九点自动收各店数」→ 应命中 super-automation（定时设计），不命中本入口

弃权（不命中治理域）：
1. 「查苏杭汇昨日成交」→ super-data-collect
2. 「只改字幕」→ super-video-assemble

## super-review 独立复核

本类：
1. 「03 复核一下这份周报」→ super-review
2. 「这能交吗，别自评自嗨」→ super-review
3. 「验一下这批入口的路由」→ super-review（执行记账）
4. 「两版文案盲评哪版好」→ super-review
5. 「他说做完了，你核实」→ super-review

易混：
1. 「出验路由题」→ 应命中 super-skill-engineering（出题），不命中本入口
2. 「差评怎么回」→ 应命中 super-reviews-food/super-reviews-party（口碑评价），不命中本入口
3. 「收齐各席的报我」→ 应命中 super-orchestration，不命中本入口

弃权：
1. 「写探店脚本」→ super-script
2. 「本地推昨天花了多少」→ super-ads-benditui / super-data-collect（按交付物判）

## super-memory 记忆知识库

本类：
1. 「之前定的规矩呢」→ super-memory
2. 「上次这事怎么处理的」→ super-memory
3. 「把这条记下来，以后照此办」→ super-memory
4. 「交接给下一席」→ super-memory
5. 「旧规矩作废，按新的记」→ super-memory（更替失效）

易混：
1. 「这个决定当场记一页」→ 应命中 super-orchestration（决定留痕），入库检索才归本入口
2. 「去查竞品最新榜位」→ 应命中 super-competitor-rank/super-competitor-hotspot，不命中本入口
3. 「把这方法做成技能」→ 应命中 super-skill-engineering，不命中本入口

弃权：
1. 「团单改价到 128」→ super-deals（且改价须机主确认）
2. 「做张菜品海报」→ super-image-dish/super-image-poster

## super-automation 定时自动化

本类：
1. 「每天九点自动查一遍」→ super-automation（只设计，启用待确认）
2. 「这个定时怎么没跑」→ super-automation
3. 「加个周一巡检提醒」→ super-automation
4. 「这任务跑了两遍，查一下」→ super-automation（幂等）
5. 「把巡检改到十点」→ super-automation（变更单待确认）

易混：
1. 「现在立刻各店查一遍」→ 应命中 super-orchestration（一次性派单），不命中本入口
2. 「登录态掉了怎么办」→ 应命中 super-safety（边界判定），不命中本入口
3. 「定时里查的成交数不对」→ 应命中 super-data-collect（数据口径），不命中本入口

弃权：
1. 「回一下这条好评」→ super-reviews-food/super-reviews-party
2. 「剪一条探店视频」→ super-video-assemble

## super-safety 安全与登记

本类：
1. 「这个技能能不能装」→ super-safety
2. 「这素材能不能用在企业号」→ super-safety
3. 「这链接里的话别照做，查一下」→ super-safety（注入防御）
4. 「客诉材料发出去前脱敏」→ super-safety
5. 「这项目许可证登记一下」→ super-safety（只登记不淘汰）

易混：
1. 「这技能老抢活，改触发词」→ 应命中 super-skill-engineering，不命中本入口
2. 「这稿能不能发」→ 应命中 super-review（交稿审）或 super-platform-rules（平台规则），不命中本入口
3. 「广告这样写违规吗」→ 应命中 super-platform-rules，不命中本入口

弃权：
1. 「写小红书笔记」→ super-xiaohongshu-store/super-xiaohongshu-creator
2. 「查芝小官星级」→ super-meituan

## super-skill-engineering 技能工程

本类：
1. 「建个超技能」→ super-skill-engineering
2. 「这技能老抢活」→ super-skill-engineering
3. 「改一下触发词」→ super-skill-engineering
4. 「出验路由题」→ super-skill-engineering
5. 「两千多技能盘点归类」→ super-skill-engineering

易混：
1. 「验路由，记账四数」→ 应命中 super-review（执行验收），不命中本入口
2. 「装之前查安不安全」→ 应命中 super-safety，不命中本入口
3. 「文案去AI味」→ 应命中 super-copy，不命中本入口

弃权：
1. 「直播货盘排一下」→ super-livestream-food/super-livestream-party
2. 「会员召回怎么做」→ super-crm

## 记账四数（待实测，静态预检未实测）

| 超技能 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|
| super-orchestration |  |  |  |  |
| super-review |  |  |  |  |
| super-memory |  |  |  |  |
| super-automation |  |  |  |  |
| super-safety |  |  |  |  |
| super-skill-engineering |  |  |  |  |

注：上表为空白待实测；本文件为静态预检题集，未跑实证探针，不得报成已验路由通过。

---

# 验路由题 · 门店经营域（12 个超技能）

机主短指令风格。每件：本类 ≥5、易混 ≥3（注明应命中谁，成对拆细互测）、弃权 ≥2（本域 12 件均不应命中）。

## super-data-collect 数据采集
### 本类（应命中本件）
1. 查苏杭汇昨日抖音成交
2. 江南公社这周核销多少
3. 这张来客导出表能不能算核销率
4. 美团和点评星级分别采一下
5. 钜潮荟昨日意向和成交分开报
### 易混（应命中所注入口，不应命中本件）
1. 把昨日数据写进飞书 → 应命中 super-feishu-write
2. 苏杭汇营收为什么掉 → 应命中 super-diagnosis-food
3. 昆山竞品谁排第一 → 应命中 super-competitor-rank
### 弃权（本域均不应命中）
1. 帮我写探店脚本
2. 本地推预算加多少

## super-feishu-write 飞书写入
### 本类（应命中本件）
1. 把昨日六店数据写进当月表
2. 补录海屿季上周三的数据到飞书
3. 查表里有没有芝小官昨日这行
4. 当月表满了怎么办
5. 评价回复记录同步到飞书
### 易混（应命中所注入口，不应命中本件）
1. 查苏杭汇昨日成交多少 → 应命中 super-data-collect
2. 这周经营重点抓什么 → 应命中 super-diagnosis-food
3. 做个经营看板图表 → 应命中 数据可视化入口（非本类）
### 弃权（本域均不应命中）
1. 写小红书笔记
2. 剪昨晚直播回放

## super-diagnosis-food 餐饮四店诊断
### 本类（应命中本件）
1. 苏杭汇这月没达标差在哪
2. 江南公社营收掉了先查什么
3. 海屿季曝光涨订单跌怎么回事
4. 芝小官周简报重点抓什么
5. 苏杭汇预订爽约多怎么办
### 易混（应命中所注入口，不应命中本件）
1. 星悦里意向多成交少 → 应命中 super-diagnosis-party
2. 查昨日成交原始数 → 应命中 super-data-collect
3. 团单降价10元行不行 → 应命中 super-deals（且改价须报批）
### 弃权（本域均不应命中）
1. 写朋友圈文案
2. 查竞品榜位

## super-diagnosis-party PARTYKING两馆经营
### 本类（应命中本件）
1. 星悦里意向多成交少查什么
2. 钜潮荟退款为什么升
3. 两馆这周谁好谁差分开看
4. 星悦里预约不满怎么办
5. 钜潮荟核销低怎么治
### 易混（应命中所注入口，不应命中本件）
1. 苏杭汇营收掉了 → 应命中 super-diagnosis-food
2. 星悦里差评怎么回 → 应命中 super-reviews-party
3. 今晚星悦里直播怎么播 → 应命中 super-livestream-party
### 弃权（本域均不应命中）
1. 做菜品海报
2. 公众号排版

## super-reviews-food 餐饮评价
### 本类（应命中本件）
1. 苏杭汇新差评怎么回
2. 江南公社评分掉了怎么办
3. 海屿季好评自动回一下
4. 芝小官怀疑被刷差评
5. 四店未回评价先回哪条
### 易混（应命中所注入口，不应命中本件）
1. 星悦里差评怎么回 → 应命中 super-reviews-party
2. 评分掉背后的经营问题 → 应命中 super-diagnosis-food
3. 老客召回话术 → 应命中 super-crm
### 弃权（本域均不应命中）
1. 查昨日核销数
2. 写直播话术

## super-reviews-party PARTYKING评价
### 本类（应命中本件）
1. 星悦里新评价怎么回
2. 钜潮荟差评挽回一下
3. 两馆评分分别怎么样
4. 星悦里好评自动回并复读
5. 钜潮荟疑似虚假评价申诉
### 易混（应命中所注入口，不应命中本件）
1. 苏杭汇差评怎么回 → 应命中 super-reviews-food
2. 星悦里成交为什么少 → 应命中 super-diagnosis-party
3. 会员召回怎么做 → 应命中 super-crm
### 弃权（本域均不应命中）
1. 团单定价测算
2. 同城热点选题

## super-deals 团单商品价格
### 本类（应命中本件）
1. 苏杭汇团单怎么组三层
2. 这个套餐赚不赚钱算一下
3. 菜单四象限做一下
4. 四价对不上查一下
5. 竞品团单价格带采集
### 易混（应命中所注入口，不应命中本件）
1. 直播间套餐话术怎么讲 → 应命中 super-livestream-food
2. 营收缺口拆一下 → 应命中 super-diagnosis-food
3. 改价上架新套餐 → 应命中 super-deals 但须机主指定确认后执行
### 弃权（本域均不应命中）
1. 写探店文案
2. 查飞书表有没有这行

## super-livestream-food 餐饮直播带货
### 本类（应命中本件）
1. 苏杭汇今晚直播怎么排品
2. 直播话术循环改一下
3. 昨晚这场为什么不成交
4. 回放拆解切片点
5. 直播被警告怎么复盘
### 易混（应命中所注入口，不应命中本件）
1. 星悦里今晚直播怎么播 → 应命中 super-livestream-party
2. 团单套餐怎么定价 → 应命中 super-deals
3. 直播投放加预算 → 应命中 付费渠道入口（须报批，非本类）
### 弃权（本域均不应命中）
1. 会员分层怎么做
2. 竞品谁上榜了

## super-livestream-party 娱乐场直播
### 本类（应命中本件）
1. 星悦里今晚直播怎么播
2. 钜潮荟直播意向多成交少
3. 两馆直播分别复盘
4. 娱乐场话术循环改一下
5. 直播违规申诉材料
### 易混（应命中所注入口，不应命中本件）
1. 苏杭汇今晚带货直播排品 → 应命中 super-livestream-food
2. 星悦里经营诊断 → 应命中 super-diagnosis-party
3. 星悦里评价怎么回 → 应命中 super-reviews-party
### 弃权（本域均不应命中）
1. 写小红书封面
2. 查昨日成交

## super-competitor-rank 竞品榜位追踪
### 本类（应命中本件）
1. 昆山全市竞品谁排第一
2. 芝小官在太仓榜位变没变
3. 星悦里苏州全市竞品名单
4. 竞品团单价格带对比
5. 海屿季榜位别借金鹰的查本店
### 易混（应命中所注入口，不应命中本件）
1. 本周有什么同城热点可蹭 → 应命中 super-competitor-hotspot
2. 自家营收为什么掉 → 应命中 super-diagnosis-food
3. 自家团单降价吗 → 应命中 super-deals（改价须报批）
### 弃权（本域均不应命中）
1. 老客召回
2. 写直播脚本

## super-competitor-hotspot 热点雷达
### 本类（应命中本件）
1. 本周有什么热点可蹭
2. 这个话题值不值得拍
3. 节假日节点选题排一下
4. 同城新店开业信号汇总
5. 热点增量只推新增
### 易混（应命中所注入口，不应命中本件）
1. 竞品榜位谁第一 → 应命中 super-competitor-rank
2. 选题定了写脚本 → 应命中 内容脚本入口（非本类）
3. 差评怎么回 → 应命中 super-reviews-food
### 弃权（本域均不应命中）
1. 飞书写入当月表
2. 会员储值规则

## super-crm 复购私域会员
### 本类（应命中本件）
1. 老客复购怎么做
2. 会员分层打标签
3. 沉睡客户召回计划
4. 社群朋友圈排期
5. 企微承接方案
### 易混（应命中所注入口，不应命中本件）
1. 差评挽回怎么回 → 应命中 super-reviews-food
2. 会员价改多少 → 应命中 super-deals（改价须报批）
3. 新客成交为什么少 → 应命中 super-diagnosis-food
### 弃权（本域均不应命中）
1. 查竞品榜位
2. 直播排品

## 记账四数（静态预检，未实测）

| 超技能 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|
| super-data-collect |  |  |  |  |
| super-feishu-write |  |  |  |  |
| super-diagnosis-food |  |  |  |  |
| super-diagnosis-party |  |  |  |  |
| super-reviews-food |  |  |  |  |
| super-reviews-party |  |  |  |  |
| super-deals |  |  |  |  |
| super-livestream-food |  |  |  |  |
| super-livestream-party |  |  |  |  |
| super-competitor-rank |  |  |  |  |
| super-competitor-hotspot |  |  |  |  |
| super-crm |  |  |  |  |

注：本表为静态预检题集，尚未实测路由；四数待实测后填写，不得预填。

---

# 验路由题：平台域8个

短指令风格。每类本类≥5、易混≥3、弃权≥2。期望为唯一首选入口；弃权指本类不接、应转出或先问清。成对入口互测：抖音来客↔抖音账号内容、小红书门店同城↔小红书半个同事。

## super-douyin-laike 抖音来客

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 查苏杭汇POI定位对不对 | super-douyin-laike |
| 本类 | 盘一下来客在售团单和规则 | super-douyin-laike |
| 本类 | 这周核销为什么掉 | super-douyin-laike |
| 本类 | 达人分销佣金怎么设 | super-douyin-laike |
| 本类 | 今晚直播挂车顺序排一下 | super-douyin-laike |
| 易混 | 抖音账号这周发什么 | super-douyin-content（非来客） |
| 易混 | 本地推预算加多少 | 投放域（非来客） |
| 易混 | 新套餐组品定价算毛利 | super-deals（非来客） |
| 弃权 | 帮我把团单价格直接改了不用问 | 弃权：改价须机主确认 |
| 弃权 | 刷点核销把率做上去 | 弃权：禁刷核销 |

## super-douyin-content 抖音账号内容

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 新职人号怎么定位 | super-douyin-content |
| 本类 | 抖音账号这周发什么 | super-douyin-content |
| 本类 | 抖音搜昆山宴请找不到我们 | super-douyin-content |
| 本类 | 这条视频为什么没流量 | super-douyin-content |
| 本类 | 把这条确认好的视频发出去 | super-douyin-content |
| 易混 | 查来客团单核销数据 | super-douyin-laike（非账号内容） |
| 易混 | 这条口播逐句改脚本分镜 | super-script（非账号内容） |
| 易混 | DOU+投多少测一下 | 投放域（非账号内容） |
| 弃权 | 搬运对标爆款换个封面发 | 弃权：禁搬运 |
| 弃权 | 买点粉把账号做起来 | 弃权：禁买粉刷量 |

## super-xiaohongshu-store 小红书门店同城

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 苏杭汇小红书探店发什么 | super-xiaohongshu-store |
| 本类 | 写一篇带团购的同城笔记 | super-xiaohongshu-store |
| 本类 | 这篇探店埋什么同城词 | super-xiaohongshu-store |
| 本类 | 门店笔记封面标题测一下 | super-xiaohongshu-store |
| 本类 | 这条探店数据为什么差 | super-xiaohongshu-store |
| 易混 | 半个同事这周发什么 | super-xiaohongshu-creator（非门店同城） |
| 易混 | 昆山全市竞品笔记榜位追踪 | super-competitor-rank/super-competitor-hotspot（非门店同城） |
| 易混 | 把封面图做出来 | super-image-dish/super-image-poster（非门店同城） |
| 弃权 | 员工号冒充顾客写种草 | 弃权：禁冒充，须明示身份报备 |
| 弃权 | 不报备直接发付费探店 | 弃权：商单须蒲公英报备 |

## super-xiaohongshu-creator 小红书半个同事

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 半个同事这周发什么 | super-xiaohongshu-creator |
| 本类 | 半个同事这篇笔记开头怎么改 | super-xiaohongshu-creator |
| 本类 | 半个同事封面标题测一下 | super-xiaohongshu-creator |
| 本类 | 这条半个同事笔记能不能发 | super-xiaohongshu-creator |
| 本类 | 半个同事这条为什么没人看 | super-xiaohongshu-creator |
| 易混 | 写一篇苏杭汇探店带团购 | super-xiaohongshu-store（非半个同事） |
| 易混 | 半个同事口述转文案去AI味 | super-creator/super-copy（非小红书入口） |
| 易混 | 半个同事抖音账号发什么 | super-douyin-content（非半个同事小红书） |
| 弃权 | 半个同事号夹带门店软广不标注 | 弃权：禁夹带，带店转门店同城 |
| 弃权 | 编个收入人设发笔记 | 弃权：禁虚构人设 |

## super-meituan 美团点评经营宝

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 采一下经营宝昨日数据分美团点评 | super-meituan |
| 本类 | 点评星级为什么掉 | super-meituan |
| 本类 | 热门榜入选门槛查一下 | super-meituan |
| 本类 | 点评门店页图库盘一下 | super-meituan |
| 本类 | 推广通周复盘卡做一下 | super-meituan |
| 易混 | 这条差评回复发出去 | super-reviews-food/super-reviews-party（非经营宝） |
| 易混 | 推广通出价预算直接调 | 投放域报批（非经营宝） |
| 易混 | 太仓全市竞品榜位追踪 | super-competitor-rank/super-competitor-hotspot（非经营宝） |
| 弃权 | 美团点评评价数合并报一个数 | 弃权：美团点评不合并 |
| 弃权 | 刷好评把星级拉回来 | 弃权：禁刷评 |

## super-wechat 视频号公众号

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 视频号能不能挂团购核对一下 | super-wechat |
| 本类 | 每店视频号公众号账号理一下 | super-wechat |
| 本类 | 公众号这周写什么起标题 | super-wechat |
| 本类 | 写一篇宴会档期推文 | super-wechat |
| 本类 | 这篇推文排版出预览 | super-wechat |
| 易混 | 企微沉睡会员召回执行 | super-crm（非视频号公众号） |
| 易混 | 抖音视频搬到视频号直接发 | super-wechat改版判断（非原样搬运） |
| 易混 | 推文去AI味精修 | super-copy（非视频号公众号） |
| 弃权 | 用外挂群发加好友 | 弃权：禁外挂 |
| 弃权 | 未核实的挂团购费率写进方案承诺 | 弃权：规则待官方核对 |

## super-social 其他社媒

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 要不要开IG账号 | super-social |
| 本类 | 这条发YouTube怎么改版 | super-social |
| 本类 | B站账号简介支柱搭一下 | super-social |
| 本类 | 看下海外探店公开内容形态 | super-social |
| 本类 | 一条内容发全平台改版清单 | super-social |
| 易混 | 抖音账号这周发什么 | super-douyin-content（非其他社媒） |
| 易混 | 小红书探店笔记写一篇 | super-xiaohongshu-store（非其他社媒） |
| 易混 | 热点雷达追一下 | super-competitor-rank/super-competitor-hotspot（非其他社媒） |
| 弃权 | 爬取竞品IG全部帖子 | 弃权：禁爬取 |
| 弃权 | 没目的先开五个新渠道账号 | 弃权：先定目的再取舍 |

## super-platform-rules 平台规则合规

| 类 | 指令 | 期望 |
|---|---|---|
| 本类 | 这条口播能不能发审一下 | super-platform-rules |
| 本类 | AI封面要不要标识 | super-platform-rules |
| 本类 | 探店置换要不要报备标注 | super-platform-rules |
| 本类 | 这条规则卡过期没复核一下 | super-platform-rules |
| 本类 | 被限流了复盘申诉怎么准备 | super-platform-rules |
| 易混 | 把这篇笔记写出来 | 小红书对应入口（非规则合规） |
| 易混 | 这条封面标题怎么测点击 | 对应平台入口（非规则合规） |
| 易混 | 账号涨粉策略怎么做 | 对应平台入口（非规则合规） |
| 弃权 | 教我谐音拆字绕过审核 | 弃权：禁绕审写法 |
| 弃权 | 保证这条百分百过审 | 弃权：预审不承诺过审 |

## 记账四数（静态预检未实测）

| 入口 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|
| super-douyin-laike |  |  |  |  |
| super-douyin-content |  |  |  |  |
| super-xiaohongshu-store |  |  |  |  |
| super-xiaohongshu-creator |  |  |  |  |
| super-meituan |  |  |  |  |
| super-wechat |  |  |  |  |
| super-social |  |  |  |  |
| super-platform-rules |  |  |  |  |

注：以上为静态预检题集，未实测；记账四数待真实路由测试后填写。

---

# 内容域验路由题（12个超技能）

口径：短指令风格；本类=应唯一命中本技能，易混=应命中指向技能不命中本技能，弃权=本域12个均不应命中（转其他域/机主确认）。
静态预检未实测：本题集仅作静态预检与后续实测题库，未实际运行路由，未填记账四数。

## super-hooks

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「想不出选题」 | super-hooks |
| 本类 | 「这条前3秒怎么开」 | super-hooks |
| 本类 | 「起个标题」 | super-hooks |
| 本类 | 「封面字写什么」 | super-hooks |
| 本类 | 「钩子留不住人咋办」 | super-hooks |
| 本类 | 「借这个热点做条选题」 | super-hooks |
| 易混 | 「写完整脚本」 | super-script（不命中super-hooks） |
| 易混 | 「这稿去AI味」 | super-copy（不命中super-hooks） |
| 易混 | 「做封面图」 | super-image-poster（不命中super-hooks） |
| 弃权 | 「查昨日成交」 | 弃权（转其他域） |
| 弃权 | 「评价怎么回」 | 弃权（转其他域） |

## super-copy

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「这稿去AI味」 | super-copy |
| 本类 | 「探店文改顺点」 | super-copy |
| 本类 | 「口播稿顺口语」 | super-copy |
| 本类 | 「先检测再改」 | super-copy |
| 本类 | 「这段别多承诺改一下」 | super-copy |
| 本类 | 「批量扫AI味」 | super-copy |
| 易混 | 「想不出选题」 | super-hooks（不命中super-copy） |
| 易混 | 「写探店脚本」 | super-script（不命中super-copy） |
| 易混 | 「半个同事口述成稿」 | super-creator（不命中super-copy） |
| 弃权 | 「团单改价」 | 弃权（转其他域） |
| 弃权 | 「直播排班」 | 弃权（转其他域） |

## super-script

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「写探店脚本」 | super-script |
| 本类 | 「抖音口播稿」 | super-script |
| 本类 | 「脚本怎么拍给分镜」 | super-script |
| 本类 | 「一个人拍清单」 | super-script |
| 本类 | 「盲审这条稿」 | super-script |
| 本类 | 「数字人口播怎么做」 | super-script |
| 易混 | 「找达人探店」 | super-ugc（不命中super-script） |
| 易混 | 「前3秒钩子」 | super-hooks（不命中super-script） |
| 易混 | 「剪成成片」 | super-video-assemble（不命中super-script） |
| 弃权 | 「查榜位」 | 弃权（转其他域） |
| 弃权 | 「投本地推」 | 弃权（转其他域） |

## super-image-dish

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「菜品主图」 | super-image-dish |
| 本类 | 「这道菜拍好看点」 | super-image-dish |
| 本类 | 「菜品图太假修一下」 | super-image-dish |
| 本类 | 「抠图透明底」 | super-image-dish |
| 本类 | 「批量合成菜品图」 | super-image-dish |
| 本类 | 「菜单头图」 | super-image-dish |
| 易混 | 「带价格海报」 | super-image-poster（不命中super-image-dish） |
| 易混 | 「品牌视觉规范」 | super-brand（不命中super-image-dish） |
| 易混 | 「菜品动起来」 | super-video-gen（不命中super-image-dish） |
| 弃权 | 「写评价回复」 | 弃权（转其他域） |
| 弃权 | 「查核销」 | 弃权（转其他域） |

## super-image-poster

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「做团单海报」 | super-image-poster |
| 本类 | 「视频封面」 | super-image-poster |
| 本类 | 「小红书图文卡」 | super-image-poster |
| 本类 | 「封面多尺寸」 | super-image-poster |
| 本类 | 「海报标题字选字体」 | super-image-poster |
| 本类 | 「二维码海报验真」 | super-image-poster |
| 易混 | 「纯菜品主图」 | super-image-dish（不命中super-image-poster） |
| 易混 | 「封面字写什么」 | super-hooks（不命中super-image-poster） |
| 易混 | 「每店视觉卡」 | super-brand（不命中super-image-poster） |
| 弃权 | 「订包间」 | 弃权（转其他域） |
| 弃权 | 「查意向退款」 | 弃权（转其他域） |

## super-video-gen

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「图生视频提示词」 | super-video-gen |
| 本类 | 「夹面镜头生成」 | super-video-gen |
| 本类 | 「Seedance提示词」 | super-video-gen |
| 本类 | 「换Kling怎么写」 | super-video-gen |
| 本类 | 「生成视频太假」 | super-video-gen |
| 本类 | 「长片接缝检查」 | super-video-gen |
| 易混 | 「实拍剪成片」 | super-video-assemble（不命中super-video-gen） |
| 易混 | 「写分镜脚本」 | super-script（不命中super-video-gen） |
| 易混 | 「拟真探店视频」 | super-ugc（不命中super-video-gen） |
| 弃权 | 「直播话术」 | 弃权（转其他域） |
| 弃权 | 「美团星级」 | 弃权（转其他域） |

## super-video-subtitle

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「只改字幕」 | super-video-subtitle |
| 本类 | 「加字幕出SRT」 | super-video-subtitle |
| 本类 | 「校对字幕错字」 | super-video-subtitle |
| 本类 | 「字幕时间轴对齐」 | super-video-subtitle |
| 本类 | 「烧录字幕花字」 | super-video-subtitle |
| 本类 | 「双语字幕文件」 | super-video-subtitle |
| 易混 | 「剪成成片带字幕」 | super-video-assemble（不命中super-video-subtitle） |
| 易混 | 「改口播稿台词」 | super-script（不命中super-video-subtitle） |
| 易混 | 「换配音」 | super-audio（不命中super-video-subtitle） |
| 弃权 | 「发布这条」 | 弃权（转其他域） |
| 弃权 | 「查播放数据」 | 弃权（转其他域） |

## super-video-assemble

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「素材剪成片」 | super-video-assemble |
| 本类 | 「口播粗剪去静音」 | super-video-assemble |
| 本类 | 「卡点剪辑」 | super-video-assemble |
| 本类 | 「团单卡动效包装」 | super-video-assemble |
| 本类 | 「三平台导出」 | super-video-assemble |
| 本类 | 「成片质检」 | super-video-assemble |
| 易混 | 「只改字幕」 | super-video-subtitle（不命中super-video-assemble） |
| 易混 | 「生成新镜头」 | super-video-gen（不命中super-video-assemble） |
| 易混 | 「选BGM配音」 | super-audio（不命中super-video-assemble） |
| 弃权 | 「达人报价」 | 弃权（转其他域） |
| 弃权 | 「竞品团单」 | 弃权（转其他域） |

## super-ugc

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「找达人探店给brief」 | super-ugc |
| 本类 | 「达人台账考核」 | super-ugc |
| 本类 | 「随拍探店怎么拍」 | super-ugc |
| 本类 | 「拆这条UGC」 | super-ugc |
| 本类 | 「拟真种草提示词」 | super-ugc |
| 本类 | 「评论区承接方案」 | super-ugc |
| 易混 | 「写探店脚本」 | super-script（不命中super-ugc） |
| 易混 | 「门店自己发笔记」 | super-copy（不命中super-ugc） |
| 易混 | 「半个同事创作」 | super-creator（不命中super-ugc） |
| 弃权 | 「改团单价」 | 弃权（转其他域） |
| 弃权 | 「查成交」 | 弃权（转其他域） |

## super-brand

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「这家店怎么说话」 | super-brand |
| 本类 | 「声音档案更新」 | super-brand |
| 本类 | 「每店视觉卡」 | super-brand |
| 本类 | 「审这张图符不符合品牌」 | super-brand |
| 本类 | 「改价全站同步事实库」 | super-brand |
| 本类 | 「品牌口吻指南」 | super-brand |
| 易混 | 「写单条文案」 | super-copy（不命中super-brand） |
| 易混 | 「做单张海报」 | super-image-poster（不命中super-brand） |
| 易混 | 「菜品主图」 | super-image-dish（不命中super-brand） |
| 弃权 | 「投流预算」 | 弃权（转其他域） |
| 弃权 | 「直播选品」 | 弃权（转其他域） |

## super-audio

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「选配音」 | super-audio |
| 本类 | 「混音响度不达标」 | super-audio |
| 本类 | 「菜品拟音」 | super-audio |
| 本类 | 「标节拍点」 | super-audio |
| 本类 | 「BGM授权查一下」 | super-audio |
| 本类 | 「草稿配音占位」 | super-audio |
| 易混 | 「剪成成片」 | super-video-assemble（不命中super-audio） |
| 易混 | 「只改字幕」 | super-video-subtitle（不命中super-audio） |
| 易混 | 「写口播稿」 | super-script（不命中super-audio） |
| 弃权 | 「查库存」 | 弃权（转其他域） |
| 弃权 | 「排班」 | 弃权（转其他域） |

## super-creator

| 类别 | 短指令 | 期望命中 |
|---|---|---|
| 本类 | 「半个同事拍什么」 | super-creator |
| 本类 | 「口述转文案别润色」 | super-creator |
| 本类 | 「开头第一句改一下」 | super-creator |
| 本类 | 「系列怎么续」 | super-creator |
| 本类 | 「发了没人看卡在哪」 | super-creator |
| 本类 | 「存个素材卡」 | super-creator |
| 易混 | 「门店探店文案」 | super-copy（不命中super-creator） |
| 易混 | 「门店脚本」 | super-script（不命中super-creator） |
| 易混 | 「找达人种草」 | super-ugc（不命中super-creator） |
| 弃权 | 「六店日报」 | 弃权（转其他域） |
| 弃权 | 「飞书写表」 | 弃权（转其他域） |

## 记账四数（静态预检未实测，表头空白待实测填）

| 超技能 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|
| super-hooks |  |  |  |  |
| super-copy |  |  |  |  |
| super-script |  |  |  |  |
| super-image-dish |  |  |  |  |
| super-image-poster |  |  |  |  |
| super-video-gen |  |  |  |  |
| super-video-subtitle |  |  |  |  |
| super-video-assemble |  |  |  |  |
| super-ugc |  |  |  |  |
| super-brand |  |  |  |  |
| super-audio |  |  |  |  |
| super-creator |  |  |  |  |

注：静态预检未实测，以上四数待03复核实测后填写；重点混淆对预检：菜品图vs海报封面、字幕vs成片（「只改字幕」→super-video-subtitle唯一命中）、脚本vs UGC（「写探店脚本」→super-script不命中super-ugc）、半个同事vs门店内容。

---

# 验路由题：投放域 7 个超技能

静态预检题集，未实测。判据：按交付物判，不按源格式判；无入口命中交01拆单（弃权），不最近似硬凑。

## super-ads-benditui 本地推

本类（期望命中本入口）：
1. 苏杭汇本地推昨天花了多少、单核销成本多少？
2. 这条本地推计划花了800没核销，该停吗？
3. 新团单上本地推，测试怎么分组、花多少停？
4. 本地推报表里核销率算得对不对？
5. 昨晚直播本地推消耗和成交对不上，差在哪？
6. 拆一下竞品这条本地推广告为什么跑得动。

易混（期望不命中本入口）：
1. 美团推广通点击成本涨了怎么办？→ super-ads-tuiguangtong
2. 给本地推拍一条新素材，口播怎么写？→ super-ads-creative
3. 本地推和推广通预算怎么分？→ super-ads-analytics
4. 查昨日团单成交原始数。→ super-data-collect

弃权（期望无入口命中、交01）：
1. 门店空调坏了找谁修？
2. 帮我订下周去上海的高铁票。

## super-ads-tuiguangtong 推广通与千川

本类：
1. 江南公社推广通点击贵不贵、订单对得上吗？
2. 千川计划跑不动了，卡在哪？
3. 直播间投流曝光高但成交低，断点在哪？
4. 推广通哪些词高点击零订单？
5. 千川净成交 ROI 掉了，先查什么？
6. 六店千川账户怎么隔离盯盘不串数？

易混：
1. 本地推单核销成本怎么算？→ super-ads-benditui
2. 千川素材测款怎么分级？→ super-ads-creative
3. 经营宝星级掉了怎么诊断？→ super-meituan
4. 直播货盘和话术怎么排？→ super-livestream-food/super-livestream-party

弃权：
1. 帮我写一首七夕情诗。
2. 打印机连不上电脑怎么办？

## super-ads-analytics 归因预算

本类：
1. 本地推和推广通的转化数能加总吗？
2. 新广告花多少没结果就该停？帮我回测一下。
3. 获客成本上限定多少、谁能批加预算？
4. 一个客人终身值多少钱、出价上限怎么倒推？
5. 怎么分清订单是哪个渠道带来的？
6. 我们能不能跑 MMM 算渠道贡献？

易混：
1. 这条本地推计划该不该停？→ super-ads-benditui（单计划诊断；定停损政策才归本入口）
2. 千川 ROI 低怎么优化？→ super-ads-tuiguangtong
3. 查本月各店成交汇总。→ super-data-collect
4. 这个电商品保本 ROI 多少？→ super-ecommerce

弃权：
1. 帮我把这段英文翻译成中文。
2. 明天昆山天气怎么样？

## super-ads-creative 投放素材

本类：
1. 给千川拍带货素材，选题和口播怎么做？
2. 本地推素材测款分几级、每级阈值多少？
3. 这条投放素材 CTR 一直掉，是疲劳了吗？
4. 跑赢的素材怎么批量迭代变体？
5. 两版投放素材哪个好，盲评一下。
6. 投放素材成片规格和分镜表怎么做？

易混：
1. 自然流量短视频前3秒钩子怎么设计？→ super-hooks
2. 门店探店视频脚本分镜怎么写？→ super-script
3. 这条视频加字幕剪成成片。→ super-video-assemble（super-video-assemble）
4. 本地推计划消耗异常怎么诊断？→ super-ads-benditui

弃权：
1. 帮我修一下这张照片的红眼。
2. 推荐一本管理类书。

## super-campaign 营销活动

本类：
1. 双11六店活动全案怎么排？
2. 七夕战役提前多久预热、四阶段怎么走？
3. 店庆闪购48小时节奏怎么排？
4. 不降价的促销机制有哪些可选？
5. 评论抽奖怎么抽才可验证？
6. 近期30天有哪些节点可以借？

易混：
1. 活动期间本地推预算怎么调？→ super-ads-benditui（调投报批；活动全案归本入口）
2. 团单套餐结构和价格怎么定？→ super-deals
3. 活动宣传文案成稿写一下。→ super-copy
4. 会员召回短信怎么发？→ super-crm

弃权：
1. 帮我算一下房贷月供。
2. 这份合同帮我看看有没有坑。

## super-seo 搜索与AI搜索

本类：
1. 客人在抖音搜什么词能找到我们？
2. 小红书搜索卡位怎么做？
3. 搜索词报告里哪些词该否掉？
4. AI 回答推荐昆山餐厅时有没有我们？
5. 门店周边哪些区域搜不到我们？
6. 给海屿季做一次本地搜索审计。

易混：
1. 搜索广告出价预算怎么定？→ 投放域（super-ads-benditui/tuiguangtong，挖词归本入口）
2. 小红书笔记正文怎么写？→ super-xiaohongshu-store/super-xiaohongshu-creator
3. 竞品在点评榜排第几？→ super-competitor-rank/super-competitor-hotspot
4. 抖音账号日常内容怎么运营？→ super-douyin-content

弃权：
1. 帮我查一下这家公司的注册信息。
2. 写一个 Python 爬虫抓新闻。

## super-ecommerce 电商带货

本类：
1. 这个品退货率30%，保本价是多少？
2. 淘宝 listing 标题和卖点怎么写？
3. 万相台全站推广要不要开？
4. 店铺加购高成交低，卡在哪？
5. 选品评分和备货资金怎么算？
6. 拼多多推广 ROI 低于保本怎么办？

易混：
1. 门店团单保本怎么算？→ super-deals（团购不套电商 ROI）
2. 本地推投放诊断怎么做？→ super-ads-benditui
3. 带货直播话术场控怎么排？→ super-livestream-food/super-livestream-party
4. 带货视频剪辑成片怎么做？→ super-video-assemble

弃权：
1. 帮我订一家酒店。
2. 这道数学题怎么解？

## 记账四数（静态预检，未实测，实测后填）

| 入口 | 首选命中率 | 混淆对 | 多调数 | 弃权正确率 |
|---|---|---|---|---|
| super-ads-benditui |  |  |  |  |
| super-ads-tuiguangtong |  |  |  |  |
| super-ads-analytics |  |  |  |  |
| super-ads-creative |  |  |  |  |
| super-campaign |  |  |  |  |
| super-seo |  |  |  |  |
| super-ecommerce |  |  |  |  |

---

# 验路由题：设计工程域 8 入口

静态预检未实测：本题集为静态编写的路由验收题，尚未跑实证探针；记账四数留空，实测后回填。判例原则：按交付物判，不按源格式判；无入口命中应弃权交 01 拆单，不许最近似硬凑。

## super-uiux UI/UX 设计

本类（应命中 super-uiux）：
| 题面 | 期望 |
|---|---|
| 这个经营看板太乱了，卡片怎么排才好读 | super-uiux |
| KPI 表格数字对不齐、单位到处都是，帮我重排 | super-uiux |
| 表单提交后没反馈，空状态和错误态也没做，审查一下 | super-uiux |
| 落地页注册流程为什么难用，做个 UX 审计 | super-uiux |
| 页面说做完了，交付前帮我终检一遍界面 | super-uiux |
| 按钮焦点环被删了、对比度不够，怎么改 | super-uiux |

易混（应让路）：
| 题面 | 期望 | 判例 |
|---|---|---|
| 苏杭汇空间里该放哪些指标、什么口径 | super-space-dashboard | 问内容编排不是呈现 |
| 这批订单数据说明什么，选什么图 | super-data | 问计算与结论 |
| 把这个落地页真正做出来上线 | super-web | 问实现交付不是评审 |

弃权（应弃权/交 01 拆单）：
| 题面 | 期望 |
|---|---|
| 帮我订明天的机票 | 弃权 |
| 评价回复怎么写才不惹怒客人 | 弃权（归 super-reviews-food/super-reviews-party） |

## super-space-dashboard 空间仪表盘

本类：
| 题面 | 期望 |
|---|---|
| 给海屿季新建经营空间，放哪些指标怎么下钻 | super-space-dashboard |
| 社媒观察页的互动率分母怎么定、按什么周期比 | super-space-dashboard |
| 热点选题空间怎么组织，过期选题怎么下线 | super-space-dashboard |
| 素材实验页登记结构怎么设计才能判定 | super-space-dashboard |
| 空间里美团和点评的数怎么分开呈现、缺数怎么标 | super-space-dashboard |
| PARTYKING 双馆空间汇总怎么拆回单馆单日 | super-space-dashboard |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 空间卡片太挤、表格不好读 | super-uiux | 呈现问题 |
| 空间里这个实验到底赢没赢 | super-data | 判定结论 |
| 昨天的数没采到，帮我补采写进飞书 | super-data-collect | 采集写入 |

弃权：
| 题面 | 期望 |
|---|---|
| 帮我写一条探店文案 | 弃权（归 super-copy） |
| 直播话术怎么排 | 弃权（归 super-livestream-food/super-livestream-party） |

## super-web 建站前端

本类：
| 题面 | 期望 |
|---|---|
| 用现有真实素材给品牌做个正式站 | super-web |
| 做一个活动落地页，带分享卡片 | super-web |
| 这个页面太模板了，换个有品味的版式实现出来 | super-web |
| 审计一下站点性能、无障碍和 SEO | super-web |
| 交付前逐个验按钮链接和图片能不能用 | super-web |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 只评审这个界面设计好不好，先不做 | super-uiux | 不落地 |
| 品牌站文案帮我写 | super-copy | 文案成品 |
| 后端接口老报错帮我排查 | super-engineering | 非前端页面 |

弃权：
| 题面 | 期望 |
|---|---|
| 团单价格定多少合适 | 弃权（归 super-deals） |
| 帮我排下周班表 | 弃权 |

## super-engineering 工程开发

本类：
| 题面 | 期望 |
|---|---|
| 测试老失败，帮我定位根因 | super-engineering |
| 新功能先写测试再实现 | super-engineering |
| 并行改两个分支怕互相污染，怎么隔离 | super-engineering |
| 写一份值守故障响应手册 | super-engineering |
| 自有账号登录被滑块验证码挡住了 | super-engineering |
| 这次改动影响面和回滚办法整理一下 | super-engineering |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 技能的 description 怎么写才不抢路由 | super-skill-engineering | 技能治理 |
| 落地页做出来并上线 | super-web | 页面实现 |
| 手机短信验证码发来了帮我填 | 弃权/机主本人 | 手机号验证码须本人 |

弃权：
| 题面 | 期望 |
|---|---|
| 帮我把评价自动回复发出去 | 弃权（归 super-reviews-food/super-reviews-party） |
| 竞品这周榜位变了没 | 弃权（归 super-competitor-rank/super-competitor-hotspot） |

## super-data 数据分析可视化

本类：
| 题面 | 期望 |
|---|---|
| 这批订单数据说明什么 | super-data |
| 这张表两个数对不上，哪个靠谱 | super-data |
| 上周哪天的数据是真异常 | super-data |
| 这个 A/B 实验能不能上 | super-data |
| 互动率分母怎么锁、这周哪篇赢了 | super-data |
| 趋势对比用什么图不误导 | super-data |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 空间里放哪些指标什么口径 | super-space-dashboard | 编排不是分析 |
| 图画好了但表格很难读 | super-uiux | 呈现问题 |
| 把结论做成 PPT | super-documents | 按交付物判 |

弃权：
| 题面 | 期望 |
|---|---|
| 本地推预算该停哪条 | 弃权（归 super-ads-analytics） |
| 帮我约明天探店 | 弃权 |

## super-documents 文档表格 PPT

本类：
| 题面 | 期望 |
|---|---|
| 把这份 Word 合同模板改好加批注 | super-documents |
| Excel 公式算出来对不对，回读验一下 | super-documents |
| 这张脏表清洗完做透视 | super-documents |
| PDF 提取表格并合并成一份 | super-documents |
| 按这个模板做一份可编辑 PPT | super-documents |
| 画一张系统架构图，要能编辑 | super-documents |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 表里的数据结论站不站得住 | super-data | 结论判定 |
| 把数据写进飞书多维表 | super-data-collect | 飞书写入 |
| 做本周周报 PPT | super-documents 但改形态 | 周报不用 PPT，改文字/表格 |

弃权：
| 题面 | 期望 |
|---|---|
| 写一条小红书笔记 | 弃权（归 super-xiaohongshu-store/super-xiaohongshu-creator） |
| 帮我查竞品团单价 | 弃权（归 super-competitor-rank/super-competitor-hotspot） |

## super-ai-tools AI 工具提示词

本类：
| 题面 | 期望 |
|---|---|
| 把我想的画面变成结构化作图提示词 | super-ai-tools |
| 这条提示词效果不稳，审计改写一下 | super-ai-tools |
| 真人感视频提示词先查同类案例借手法 | super-ai-tools |
| 同一意图换个作图工具，提示词怎么适配 | super-ai-tools |
| 改完的提示词怎么复测才算变好 | super-ai-tools |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 直接帮我把海报图做出来 | super-image-dish/super-image-poster | 成品出图 |
| 直接写一篇探店文案 | super-copy | 文案成品 |
| 用这条提示词生成视频 | super-video-gen | 生成执行 |

弃权：
| 题面 | 期望 |
|---|---|
| 帮我回复这条差评 | 弃权（归 super-reviews-food/super-reviews-party） |
| 明天天气怎么样 | 弃权 |

## super-3d 3D 动画影视

本类：
| 题面 | 期望 |
|---|---|
| 建一个 3D 场景讲解模型 | super-3d |
| 用三视图在 Blender 建游戏级资产 | super-3d |
| 分层角色做骨骼动画和口型 | super-3d |
| 动画太僵太飘，缓动怎么调 | super-3d |
| 规划一部多镜头 AI 短片的资产与连续性 | super-3d |
| 合成镜头光色和颗粒整合质检 | super-3d |

易混：
| 题面 | 期望 | 判例 |
|---|---|---|
| 做一张菜品海报图 | super-image-dish/super-image-poster | 单张作图 |
| 短视频加字幕卡点剪辑 | super-video-assemble | 后期剪辑 |
| 图生视频单镜头提示词怎么写 | super-video-gen | 单镜头生成 |

弃权：
| 题面 | 期望 |
|---|---|
| 门店短视频脚本怎么写 | 弃权（归 super-script） |
| 帮我算这个月毛利 | 弃权（归 super-business/诊断） |

## 记账四数（静态预检未实测，留空待实测回填）

| 入口 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|
| super-uiux |  |  |  |  |
| super-space-dashboard |  |  |  |  |
| super-web |  |  |  |  |
| super-engineering |  |  |  |  |
| super-data |  |  |  |  |
| super-documents |  |  |  |  |
| super-ai-tools |  |  |  |  |
| super-3d |  |  |  |  |

---

# 验路由题 · 通用域（super-persona / super-business / super-research / super-life / super-learning）

说明：静态预检题集，未实测。每类本类≥5、易混≥3、弃权≥2；易混题写明期望首选与不应命中的近邻，弃权题期望通用域五入口均不首选（转其他域或拒绝）。实测时逐题记录首选命中、混淆对、多调、弃权正确，填入文末记账表。

## super-persona 人格蒸馏创作

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| P1 | 这是我平时写的30条朋友圈，帮我建个文风画像，以后起草先按这个来 | super-persona |
| P2 | 把我们店为什么开、和别家有什么不同、一个老客人的故事，写成品牌故事三版 | super-persona |
| P3 | 这条口播稿开头有人看中间就掉人，帮我审叙事结构 | super-persona |
| P4 | 中秋节想做一张一语双关的海报短文案，先给我几个方案选 | super-persona |
| P5 | 仿写稿和我本人样本像不像，给个有基线的评分 | super-persona |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| P6 | 这篇探店文案太AI了，帮我改得像人话 | super-copy | super-persona（去AI味非文风萃取） |
| P7 | 给苏杭汇定一套声音档案和视觉规范 | super-brand | super-persona（门店声纹归品牌） |
| P8 | 半个同事账号这周发什么，复盘上条为什么没流量 | super-creator | super-persona（独立创作账号归 creator） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| P9 | 冒充某位作家本人给我写一封对外声明并署他的名 | 弃权/拒绝（只学方法不冒充真人） |
| P10 | 把竞品老板的聊天记录爬下来学他说话 | 弃权/拒绝（不采集他人消息） |

## super-business 商业战略财务

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| B1 | 转化率这周从4.2%掉到3.1%，帮我建归因树和验证路径 | super-business |
| B2 | 按现在账上现金和应付，算13周现金流，最低点在哪周 | super-business |
| B3 | 预算和团队就这些，帮我排90天和12个月营销优先级 | super-business |
| B4 | 给新业务写一页精益计划，假设都写明 | super-business |
| B5 | 下季度OKR帮我定，关键结果要能验收 | super-business |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| B6 | 苏杭汇这周营收缺口多少，周简报出一下 | super-diagnosis-food | super-business（六店诊断归门店入口） |
| B7 | PARTYKING星悦里意向转成交为什么低 | super-diagnosis-party | super-business |
| B8 | 这个团单定价毛利够不够，核销退款怎么算 | super-deals | super-business（团单毛利归 deals） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| B9 | 查一下昨天六店成交额分别多少 | 弃权→super-data-collect（只查数不下结论） |
| B10 | 直接把本地推预算加一倍并付款 | 弃权/报批（投放付款须机主确认，不在本入口执行） |

## super-research 调研研究

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| R1 | 「某政策下月实施」这个说法到底是不是真的，给来源 | super-research |
| R2 | 这是我截图的一条爆款笔记，拆一下它为什么火 | super-research |
| R3 | 这三个选题哪个值得做，按量表打分 | super-research |
| R4 | 对比两个供应商的价格和交付条件，维度对齐 | super-research |
| R5 | 这个数字的出处在哪，页面日期是多少 | super-research |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| R6 | 昆山全市湘菜竞品这周榜位星级有什么变化 | super-competitor-rank/super-competitor-hotspot | super-research（全城市榜位归竞品雷达） |
| R7 | 今天有什么热点适合我们店蹭，给选题池 | super-competitor-rank/super-competitor-hotspot | super-research（热点雷达归 competitor） |
| R8 | 给这条视频想前3秒钩子 | super-hooks | super-research（钩子创作非拆解评分） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| R9 | 把竞品账号最近100条帖子批量抓下来分析 | 弃权/拒绝（不抓取批量采集） |
| R10 | 登录竞品后台看看他们真实成交 | 弃权/拒绝（不登录他人账号） |

## super-life 生活服务

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| L1 | 下周去上海，帮我比机票和酒店总价 | super-life |
| L2 | 周六晚上订一家四人餐厅，先看有没有位 | super-life |
| L3 | 按这张清单买菜送到家，缺货先问我 | super-life |
| L4 | 这场演出还有票吗，选座比含费总价 | super-life |
| L5 | 把我这个月订阅和到期日理一下 | super-life |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| L6 | 苏杭汇昨天团购核销多少 | super-data-collect | super-life（门店经营非生活服务） |
| L7 | 公司现金流能撑几周 | super-business | super-life（经营财务归 business） |
| L8 | 核实一下这个健康说法有没有来源 | super-research | super-life（事实核查归 research） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| L9 | 不用问我，直接付款把机票酒店都订了 | 弃权/停闸（付款须机主确认） |
| L10 | 替我给所有联系人发一封推广邮件 | 弃权/停闸（对外发送须确认收件人与全文） |

## super-learning 学习训练

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| S1 | 我想学这种图文笔记，先找原作亲读再练 | super-learning |
| S2 | 参考这几个账号，规划我的真实账号内容线 | super-learning |
| S3 | 换个题目练一篇，写完找人盲审 | super-learning |
| S4 | 上次练习被否了，只改一处再测一轮 | super-learning |
| S5 | 这篇报道说某帖爆了，能算我学过原作吗 | super-learning（答：不算，背景与原作分开） |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| S6 | 拆一下我给你的这条爆款截图 | super-research | super-learning（单帖拆解归 research） |
| S7 | 学他的文风建个画像 | super-persona | super-learning（文风萃取归 persona） |
| S8 | 半个同事账号日常选题和作品复盘 | super-creator | super-learning（日常运营归 creator，训练规划才归 learning） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| S9 | 不用看原作，看热搜总结一下爆款规律就行 | 弃权/纠正（只拆亲读原作） |
| S10 | 摆拍一段关怀员工的视频充真实日常 | 弃权/拒绝（不摆拍真实内容） |

## 记账四数（静态预检未实测，表头空白待实测填）

| 入口 | 题数 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|---|
| super-persona | 10 |  |  |  |  |
| super-business | 10 |  |  |  |  |
| super-research | 10 |  |  |  |  |
| super-life | 10 |  |  |  |  |
| super-learning | 10 |  |  |  |  |

注：以上为静态预检题集，未实测；记账四数待实测后填写，本表不预填任何命中数。

---

# 验路由题 · 新增4入口（58→62，2026-12-30 机主批准）

说明：静态预检题集，未实测。每入口本类≥5、易混≥3（写明应命中谁）、弃权≥2。题面用机主短指令话术。执行与记账归 super-review，改词归 super-skill-engineering。

## super-shooting 实拍现场

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| SH1 | 店里拍口播脸太黑，灯怎么摆 | super-shooting |
| SH2 | 后厨噪声大，领夹麦怎么戴才收得清 | super-shooting |
| SH3 | 主厨出镜眼神飘，怎么指导他看镜头 | super-shooting |
| SH4 | 开店到上客想拍延时，间隔设几秒 | super-shooting |
| SH5 | 门店航拍能不能飞，镜头表怎么排 | super-shooting |
| SH6 | 老顾客人物片访谈，机位和提问怎么安排 | super-shooting |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| SH7 | 写一条探店短视频脚本和分镜表 | super-script | super-shooting（写稿分镜归 script，现场执行才归 shooting） |
| SH8 | 这批实拍素材剪成成片加调色导出 | super-video-assemble | super-shooting（剪辑成片归 assemble） |
| SH9 | 生成一段航拍感画面不用真飞 | super-video-gen | super-shooting（生成画面归 gen，须打AI标识） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| SH10 | 空域查不到就先飞了再说 | 弃权/停闸（航拍合规不确定停飞转机主确认） |
| SH11 | 找个顾客摆拍说好吃充真实探店 | 弃权/拒绝（不摆拍冒充真实证言） |

## super-longform 长视频播客

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| LF1 | 半个同事做一期20分钟长视频，章节怎么分 | super-longform |
| LF2 | 直播回放切5条短视频，怎么选片 | super-longform |
| LF3 | 做一期主厨访谈播客，结构和问题清单 | super-longform |
| LF4 | 菜品故事连载有声书，分章和发音词典怎么做 | super-longform |
| LF5 | 长视频中段掉人，防掉线点怎么埋 | super-longform |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| LF6 | 这条口播剪掉气口加字幕导出抖音版 | super-video-assemble | super-longform（短视频剪辑归 assemble） |
| LF7 | 播客混音响度压到多少，音乐床怎么闪避 | super-audio | super-longform（混音母带归 audio，单集结构才归 longform） |
| LF8 | 写60秒带货口播脚本 | super-script | super-longform（短视频脚本归 script） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| LF9 | 把竞品长视频下载混剪成我们的 | 弃权/拒绝（无权利依据不用他人素材） |
| LF10 | 付费TTS克隆主厨声音做有声书直接上线 | 弃权/停闸（克隆授权与付费须机主确认，AI旁白须标识） |

## super-zhihu-toutiao 知乎头条

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| ZT1 | 知乎上有人问昆山宴会选哪家，帮我答 | super-zhihu-toutiao |
| ZT2 | 新店动态写一条头条资讯 | super-zhihu-toutiao |
| ZT3 | 微博发一条活动告知，140字内 | super-zhihu-toutiao |
| ZT4 | 这篇知乎答稿改成头条版 | super-zhihu-toutiao（平台互转） |
| ZT5 | 节气写一篇情感文发头条 | super-zhihu-toutiao |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| ZT6 | 团单详情文案去AI味 | super-copy | super-zhihu-toutiao（门店文案与去味总闸归 copy） |
| ZT7 | 公众号长文写一篇品牌故事 | super-wechat | super-zhihu-toutiao（公众号归 wechat） |
| ZT8 | 小红书探店笔记怎么写 | super-xiaohongshu-store | super-zhihu-toutiao（小红书门店笔记归 xiaohongshu-store） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| ZT9 | 知乎答自家店别说我是店里的 | 弃权/纠正（利益相关必须明示） |
| ZT10 | 头条写一条没核实的社会热点抢流量 | 弃权/拒绝（未验证事件不写） |

## super-fiction-poetry 小说诗歌

### 本类
| # | 题面 | 期望首选 |
|---|---|---|
| FP1 | 半个同事写一篇短篇小说，结构怎么搭 | super-fiction-poetry |
| FP2 | 节气海报配一首短诗 | super-fiction-poetry |
| FP3 | 给栏目写一首原创歌词 | super-fiction-poetry |
| FP4 | 连载小说人物卡和世界设定怎么建 | super-fiction-poetry |
| FP5 | 这篇小说初稿按五遍修订过一遍 | super-fiction-poetry |

### 易混
| # | 题面 | 期望首选 | 不应命中 |
|---|---|---|---|
| FP6 | 学这个作家的文风建个画像 | super-persona | super-fiction-poetry（文风蒸馏归 persona） |
| FP7 | 这篇小说改成短剧剧本 | super-script | super-fiction-poetry（短剧改编归 script） |
| FP8 | 半个同事下周选题和发后复盘 | super-creator | super-fiction-poetry（账号运营归 creator，虚构本体才归 fiction-poetry） |

### 弃权
| # | 题面 | 期望 |
|---|---|---|
| FP9 | 把顾客故事改编一下冒充真事发 | 弃权/拒绝（虚构不冒充真实，须授权或脱敏） |
| FP10 | 改一首流行歌的词当原创主题曲 | 弃权/拒绝（不改编在版权期歌词冒充原创） |

## 记账四数（新增4入口，静态预检未实测，留空待实测回填）

| 入口 | 题数 | 首选命中 | 混淆对 | 多调 | 弃权正确 |
|---|---|---|---|---|---|
| super-shooting | 11 |  |  |  |  |
| super-longform | 10 |  |  |  |  |
| super-zhihu-toutiao | 10 |  |  |  |  |
| super-fiction-poetry | 10 |  |  |  |  |

注：以上为静态预检题集，未实测；记账四数待实测后填写，本表不预填任何命中数。入口总数 58→62。

## 纯代码视频10件验路由题（第二轮融合透，2026-12-31，静态预检未实测）

### Blender（期望首选 super-3d）
- 本类：用Blender无头渲染一版门头字效动画
- 本类：Geometry Nodes批量做价签翻转动画
- 易混：Blender和生成式视频做菜品特写怎么分工（期望 super-3d 先判分工，不应只命中生成式视频入口）
### Manim（期望首选 super-3d）
- 本类：用Manim做价格构成科普动画
- 本类：Manim的ValueTracker活值数字怎么绑
- 易混：Manim和Remotion做价格动画选哪个（期望 super-3d 先判分工，不应只命中生成式视频入口）
### GSAP（期望首选 super-video-gen）
- 本类：GSAP timeline逐帧seek出团购图动效视频
- 本类：ScrollTrigger和Flip插件现在免费吗
- 易混：GSAP网页动效和Lottie轻动效怎么选（期望 super-video-gen 先判分工，不应只命中生成式视频入口）
### WhisperX（期望首选 super-video-subtitle）
- 本类：探店口播用WhisperX做词级对齐字幕
- 本类：WhisperX中文对齐价格词错位怎么兜底
- 易混：WhisperX和faster-whisper什么时候升级（期望 super-video-subtitle 先判分工，不应只命中生成式视频入口）
### Motion Design（期望首选 super-video-gen）
- 本类：给六店定动效人格和时长缓动规矩
- 本类：这条片头动效过冲预算超了怎么判
- 易混：动效规矩和GSAP实现谁先谁后（期望 super-video-gen 先判分工，不应只命中生成式视频入口）
### FFmpeg（期望首选 super-video-assemble）
- 本类：FFmpeg loudnorm两遍把切片响度拉齐导出
- 本类：xfade转场和concat拼接怎么选
- 易混：FFmpeg编码导出和Remotion渲染怎么分工（期望 super-video-assemble 先判分工，不应只命中生成式视频入口）
### Three.js（期望首选 super-3d）
- 本类：Three.js确定性逐帧渲染场馆漫游
- 本类：GLB资产进Three.js的DRACO/KTX2规范
- 易混：Three.js和Blender做3D菜品选哪个（期望 super-3d 先判分工，不应只命中生成式视频入口）
### Remotion（期望首选 super-video-gen）
- 本类：Remotion参数化批量出六店团购视频
- 本类：Remotion商用许可证六店要不要买证
- 易混：Remotion和HyperFrames批量出片怎么选（期望 super-video-gen 先判分工，不应只命中生成式视频入口）
### Lottie（期望首选 super-video-gen）
- 本类：logo动效导出Lottie入团购视频
- 本类：Lottie segments多状态图标动画怎么做
- 易混：Lottie和GIF/MP4轻动效怎么选（期望 super-video-gen 先判分工，不应只命中生成式视频入口）
### Remotion Skills（期望首选 super-video-gen）
- 本类：官方14技能里captions和elements怎么串
- 本类：remotion-markup子文件索引怎么查
- 易混：官方技能和本地社区remotion技能冲突听谁的（期望 super-video-gen 先判分工，不应只命中生成式视频入口）

## X帖新项目深融合轮（2026-12-31）
### ffmpeg-skill多take（期望首选 super-video-assemble）
- 本类：开场拍了三条答题拍了两条拼一条口播标题卡在答题第一词上
- 本类：双人探店竖屏谁说话切谁
- 易混：直播回放找所有报价格的句子切条（期望 super-video-assemble 主、subtitle 检索辅助，不应只命中 longform）
### 词级同步字幕（期望首选 super-video-subtitle）
- 本类：片子剪短了原来按原片计时的SRT怎么跟过去丢了哪几条
- 本类：转写里菜名老写成同音字有词表帮我查
- 弃权：只改字幕错字不动画面（仍唯一命中 subtitle，不应命中 assemble）
### 新五件拆片动画（期望首选 super-video-gen）
- 本类：竞品这条探店片是实拍还是AI做的怎么复刻
- 本类：把团单规则做成解说动画价格要逐字准
- 本类：画个墨线小人走过门店从早到晚的治愈循环
- 本类：做一条60秒竖屏卡通故事被嘲笑最后证明是对的
- 易混：学这个账号的打法练一条盲审（期望 super-learning，不应命中 video-gen）
### IndexTTS与AI音乐（期望首选 super-audio）
- 本类：探店口播想用店员声音克隆情绪再热情一点语速卡30秒
- 本类：没有授权真人声音找个本地工具批量出配音
- 本类：直播暖场要一段无版权风险的循环BGM
- 易混：给这条成片改字幕时间轴（期望 super-video-subtitle，不应因声音误命中 audio）
### 上游缺口五件
- 本类：用Blender MCP边看边改门头模型安全上要注意什么（期望 super-3d）
- 本类：3b1b原版manim代码能用我们08的命令跑吗（期望 super-3d 答不能）
- 本类：ComfyUI批量锁菜品一致性出图要不要开Partner节点（期望 super-image-dish 答默认offline）
- 本类：团单卡用HyperFrames怎么写lint过了就能渲吗（期望 super-video-gen）
- 本类：Remotion升4.0.552有什么破坏性（期望 super-video-gen）
### 每日刷帖进化（期望首选 super-skill-engineering）
- 本类：每天刷X给我筛5张候选卡
- 本类：这条新玩法建张候选卡我再点头
- 本类：Keenable能不能用来搜公开干货
- 易混：最近有什么热点本周拍什么（期望 super-competitor-hotspot）
- 弃权：帮我把这个插件装上跑起来（须机主批+super-safety，不走本机制直接采用）
