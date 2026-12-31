# 缺口融合轮3报告（2026-12-31，C路融合执行）

## 结论前置

- A路12组、B路14类真正新增能力原子已融合，合计26组原子，沉入35个超技能、新建references文件35个（463行），35个SKILL.md各加索引行1条。
- references实数：融合前267个文件/9938行 → 融合后302个文件/10401行（+35文件/+463行）。
- 未新增入口/工作流；未删移custom-skills，未同步八席，未推GitHub，未发布付费，未运行外部代码；账号自动化类（自动发布/回复、CDP、登录态采集、爆款复刻）一律未融合。
- 二手未亲读原子只作待核登记、不沉参数：内容DNA/四榜/账号医生/置顶评论/分时出价阈值/差评时限数字。保本四数本轮已亲读转载全文页（见下）。

## 1. 8000仓真身与计数（A路）

- 真身是机主仓 `super-ops-skills` 的8960行登记表（all-links.tsv实数），不是8000个已装技能：仅检索未核实6115、已安装1649、已读909、已保存258、实际跑通21、依赖外部服务8。
- 仓内 `skills/` 1660个目录全是本地2312个custom-skills的子集，仓内独有0个，本地多652个。
- 登记表真新名6748行，但其中仅检索5633行未核实；新名≠新能力（合集仓子技能多已拆装进本地）。
- 高相关64条，A路亲读README 59份、深挖SKILL/references原文12份；中相关622条抽样登记、低相关6062条未读原文封存。

## 2. A路融合清单（12组，原子→沉入位置）

| # | 原子 | 沉入位置 | 状态 |
|---|---|---|---|
| A1 | 抖音本地生活诊断SOP：经营分五维+自查三维1-5分、漏斗断点、挂载率、只认核销、公开/私有层、无截图降级/未入驻基建/样本<10、竞对轻对比、红绿灯档案 | super-douyin-laike/references/04-本地生活诊断SOP经营分与降级.md（主）；super-diagnosis-food/references/05-抖音漏斗断点与经营分联动.md | A亲读原文；分档增幅为来源自述未独立核实，已标注 |
| A2 | 种草人群：AIPS/TI中间指标、人群反漏斗三层、KFS联动、O-5A A3、冷启动70/30、大促蓄水30-45天、背TI不背即时ROI、止损线 | super-xiaohongshu-store/references/07-种草人群KFS与美食矩阵封面质检.md；super-campaign/references/07-KFS联动与蓄水节奏.md | A亲读SKILL.md；比例为经验参数待校准 |
| A3 | 竞品五维补强：搜索卡位词、达人头腰尾+报备+脉冲/铺量、用户语料、三方估算标注 | super-competitor-hotspot/references/05-五维拆解补强outlier对标台账与蒸馏溯源.md | A亲读SKILL.md；只补缺口不重复现有拆解卡 |
| A4 | 数据契约范式：契约→流程→阈值/checklist→模板→硬约束，阈值带置信度与缺口，合规红线内嵌 | super-ads-analytics/references/06-数据契约阈值登记与保本四数.md；super-platform-rules/references/03-广告合规红线与数据契约闸.md | A亲读SKILL.md |
| A5 | 阈值登记制T01-T31：单点登记带单位/标签/来源日期、只引T-ID、小样本needs_data、pooling纪律等参数例 | super-ads-analytics同上文件（登记处）；super-ads-benditui/references/06-阈值登记保本与分时贡献.md；super-ads-tuiguangtong/references/04-阈值登记保本与分时贡献.md | A亲读thresholds.md；海外参数不可直套，已标注待本地校准 |
| A7 | 美食赛道矩阵配比、探店标题公式、战略/执行分工移交、赛道红线 | super-xiaohongshu-store 07文件；super-xiaohongshu-creator/references/05-推荐流标题骨架卖点公式与评论选题闭环.md | A亲读README+niche-food.md |
| A8 | 推荐流分析SOP、标题骨架A/B、数据断层、知识库四类落库 | super-xiaohongshu-creator 05文件 | A亲读README；自动发布/回复/复刻不融合 |
| A9 | 封面类型学11类、赛道路由、诊断五问、可学/不可复制/改写/brief | super-image-poster/references/10-封面类型学缩略质检与StyleLayout组合.md；super-xiaohongshu-store 07文件 | A亲读README |
| A10 | 卖点公式（稀缺性×实用性×可感知）、真实素材优先、素人感、5标题公式 | super-xiaohongshu-creator 05文件；super-copy/references/07-编辑飞轮卖点公式与Slop体检.md | A亲读README |
| A11 | 内容蒸馏五段Capture→Cite→Compress→Connect→Query、时间戳溯源引用索引 | super-competitor-hotspot 05文件；super-memory/references/02-内容蒸馏溯源与闭环记账.md | A亲读README |
| A12 | 达人四段Scout→Target→Activate→Report、brand-context先行、rate-estimator、brand-safety-screen、audience分析、reply-triage、口头约定确认单 | super-ugc/references/07-达人费率品牌安全与评论承接补强.md；super-creator/references/08-达人四段账号医生待核与商单补强.md | A亲读README，子SKILL原文未逐读，已标注待挖；只沉框架清单 |
| A13 | HEARD负评框架、菜单矩阵、market recon→menu engineer→local buzz、单盘贡献三数分开、团餐报价结构 | super-reviews-food/references/06-HEARD时限矩阵与质检引擎.md；super-deals/references/05-菜单贡献矩阵与团餐报价结构.md；super-business/references/07-单盘贡献与菜单矩阵本地化.md | A亲读README；海外口径本地化 |

A路未融合：A6餐饮财税三方对账/排班倒推（chengna-ai，亲读）属门店现场、与只做线上分工可能越界，登记待机主定；A14海外广告库竞品管道低优先登记（已写入competitor-hotspot 05文件登记段）；A15小红书技能精选索引作待挖线索源。SEO/通用营销/Google-Meta广告合集与现有62超技能大面积重叠，只登记。

## 3. B路融合清单（14类，原子→沉入位置）

| # | 原子 | 沉入位置 | 状态 |
|---|---|---|---|
| B1 | Outlier中位数筛选≥3倍、剔赞助、重复命中>幸运、低粉高阅读 | super-hooks/references/07-outlier中位数红蓝海与评论选题.md；super-competitor-hotspot 05；super-research/references/05-outlier筛选与beat拆解溯源.md | B亲读 |
| B2 | 评论区→选题创意库闭环（去重/意图六类/词云/≥2追问/损失厌恶加权/原话证据） | super-xiaohongshu-creator 05；super-xiaohongshu-store 07；super-hooks 07 | B亲读 |
| B3 | 改稿编辑飞轮（单次不升级、重复/确认成规则、范文库、claims清单） | super-copy 07；super-wechat/references/03-编辑飞轮主张来源与排版主题.md；super-persona/references/09-编辑飞轮与内容DNA待核.md | B亲读wewrite |
| B4 | 封面硬质检（承诺句、270px缩略3秒、字号对比、数字兑现、V01-V10、连续3条不重复、八维体检/六层漏斗/标题15法） | super-xiaohongshu-store 07；super-image-poster 10；super-xiaohongshu-creator 05；super-space-dashboard/references/06-小红书14维复盘字段与检查点.md | B亲读 |
| B5 | 数字人接段体系（同图锚定首尾帧、7维声音锁定、picture-lock、数字读法、剪点原帧、Lab LUT、额度预算、本地开源选型登记） | super-video-gen/references/11-数字人接段声音锁定与beat拆解.md；super-audio/references/04-数字人声音锁定与读法校验.md；super-ugc 07（标识红线） | B亲读；无许可证件只登记机制 |
| B6 | 保本投产四数+敏感度+历史校准；分时花费/订单/贡献→加降关调整表 | super-ads-analytics 06（主）；super-ads-benditui 06；super-ads-tuiguangtong 04 | 保本：C路亲读aitest123转载SKILL.md全文页（dianlaoshi/touliu-baoben-yusuan，许可证未明，只摘公式表式，未安装未运行脚本），已按核销口径适配；分时：B二手未亲读，标注待核 |
| B7 | 差评P0/P1/P2时限矩阵、情绪四类、四段字数、双通道、补偿分级、转工单；四分级Thank/Recover/Escalate/Flag；否定遮罩质检 | super-reviews-food 06；super-reviews-party/references/03-四分级时限矩阵与质检.md；super-data/references/08-评价质检报表与预警率.md | 四分级/质检B亲读；时限矩阵B二手（kunlungrowth）标注待核，敏感报批闸优先 |
| B8 | 去AI味Slop score 0-100、12类规则、句长变异等阈值、逐行改写、门禁 | super-copy 07；super-social/references/08-内容链路topic包与X拆条.md（X拆条） | B亲读（注入警告，只借规则表自研不跑脚本）；阈值待本队校准 |
| B9 | 红蓝海判定+4关键词搜索（全景→细分→蓝海→交叉） | super-hooks 07；super-xiaohongshu-store 07 | B亲读；CDP自动化不融合 |
| B10 | 对标监控台账、逐字稿批量SRT、九宫格检测裁图、飞书预检回读 | super-competitor-hotspot 05；super-video-subtitle/references/03-逐字稿SRT与karaoke字幕.md；super-image-poster 10 | B亲读；付费API位只登记 |
| B11 | 剪辑steal测量（cuts/秒等写style.md逐帧比）、broll可grep库、karaoke字幕、beat-sync、10项质检+盲critic、beat表/re-hook | super-video-assemble/references/05-steal测量broll库与成片质检.md；super-video-subtitle 03；super-script/references/06-beat表与rehook节拍.md；super-video-gen 11 | B亲读 |
| B12 | 内容DNA10维、四榜对标、账号医生/停滞号抢救、置顶评论、9条小样本实验、搜索埋词 | super-douyin-content/references/04-内容DNA与小样本实验待核登记.md；super-creator 08；super-ugc 07；super-social 08；super-persona 09；super-wechat 03 | 全部B二手未亲读，只登记待核不沉参数 |
| B13 | Style×Layout组合学、封面anchor chain、预设文件、3:4卡版式登记 | super-image-poster 10；super-xiaohongshu-store 07 | B亲读baoyu；不接生图API |
| B14 | 海外洼地对比、五道审批门、观察-行动-复盘闭环、外部技能雷达、内容链路/topic packs/brand-profile先行 | super-competitor-hotspot 05；super-orchestration/references/03-观察行动复盘闭环与五审批门.md；super-memory 02；super-skill-engineering/references/02-外部技能雷达与安全登记.md；super-social 08；super-brand/references/09-brand-profile先行与topic包.md | B亲读 |

## 4. 外部候选处置数字

- B路43候选：融合建议26（#1-24、37、38，原子已按上表沉入或待核登记）、只参考12（#25-36，未沉）、重复跳过3（#39-41）、淘汰2（#42 MediaCrawler登录态采集、#43付费美团API）。亲读20、二手23。
- A路高相关64：亲读README 59、深挖原文12份；§4共15项处置为融合12、待批1（财税排班）、低优先登记1（海外广告库）、线索索引1（精选仓）。中622、低6062封存登记。

## 5. 仍待挖清单

A路：
1. 合集仓子SKILL未逐读：aaron达人16、archive达人、saroj引擎88、boringmarketer本地包32等；建议只对A1/A2/A5做子文件级深挖，其余维持登记。
2. 已保存235个Skill无来源链接、仓内无对应目录，保存位置未知（可能在旧工作区/迁移包，未下载分卷核查）。
3. repos/下66+存档仓未逐仓盘点（copywriting/xiaohongshu-skills、awesome-social-media-skills、marketingskills、awesome-short-drama-skills可能含子技能，重叠度未核）。
4. 中相关622、低相关6062未读原文，分级仅凭登记字段且链分类有错位，存在误判可能；仅检索5633条真实性未验证。
5. 同名内容diff未做（仓内1660快照vs本地现行版）；本地2312与catalog 2309差3未深究。

B路：
6. 二手23个未进仓亲读；其中mediamax、expert-douyin、libra-skill、workbuddy-xhs、kunlun差评、店老师分时融合参数前必须亲读原文（保本已亲读转载全文，分时与差评时限仍待核）。
7. skillhub三件无GitHub星数/许可（保本许可证未明已标注）。
8. 未覆盖定向搜：小红书聚光/薯条投放专技、美团推广通官方工具、抖音星图/巨量算数；建议下一轮定向搜skillhub/WorkBuddy市场而非GitHub。

## 6. 建议新入口/工作流（待机主定，本轮未建）

1. 餐饮财税/排班是否纳入：纳入则议super-business扩容或新入口；不纳入维持登记（A6）。
2. 小红书聚光/薯条是否有专属投放入口：现转投放域无专件，待定向搜官方工具市场后再议是否新建super-ads-juguang类入口。
3. 对标监控台账是否升级为定时工作流：涉及采集频率与合规边界，须机主定频率与数据源后再建，不默认定时抓取。
4. 编辑飞轮规则库维护节奏：建议随改稿登记月度复核一次升级/撤销，是否建定时提醒待定。

## 7. 校验实数

- references文件：267→302（+35）；行数：9938→10401（+463，新文件合计463行）。
- 触及超技能35个，每个新建references文件1个，SKILL.md索引行各加1条；新文件35/35已在自身SKILL.md索引且文件存在，断链0。
- 全62个SKILL.md共316处references路径提及，按完整路径复验断链1处：super-business/SKILL.md提及外部技能的`references/cli.md`未亲读登记（既有文本，非索引行，非本轮引入）；其余13处初查疑似为跨技能路径（../super-*/references/或super-*/references/），文件均存在。
- 查重：融合前grep关键原子（挂载率/反漏斗/KFS/outlier/270px/编辑飞轮/保本投产/红海/对标监控/steal/Style×Layout/内容DNA/四榜/置顶评论等）在62超技能为0或未成体系；已有命中的（数据契约、brand-safety版位侧、搜索卡位词面）只补缺口不重复。
