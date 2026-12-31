# 国外营销 MCP 与本地商家工具雷达（r4-5 国外生态，2026-12-31）

来源：亲读 jmedia65/awesome-ai-marketing README（MIT 28星，2026-11 更新）、Ryze GBP 仓 README（MIT 92星）、Jakeschincariol/x-agent-skill README（MIT 165星）；二手：Hermoso/full-funnel 清单页、PH 本地商家发布页、视频 MCP 对比（2026-12-24/25 厂商页转述）。付费只登记不接入，海外平台专属只登记计数。

## 1. 清单读法（awesome-ai-marketing 机制）
- vendor-backed 标注：开源件主要为导流付费产品时明标，不贬低但知情；本队选型表沿用此列。
- MCP 数据源三原则：官方服务器优先、只读先行、看它干过活再给写权限（广告账户尤其）。
- 官方 MCP 地图（登记）：GA4、Google Ads、Search Console（社区件）、HubSpot CRM、Klaviyo 邮件短信、Semrush/Ahrefs/DataForSEO（付费）、Firecrawl/Apify/Bright Data（抓取类，合规边界内只登记）、Zapier/n8n 胶水层。六店对应物是美团/抖音/小红书后台，无官方 MCP，不硬套；借的是「官方优先+只读先行」次序。

## 2. 全漏斗语义层（full-funnel-ai-analytics，清单级）
- dbt MetricFlow 语义层统一指标定义，MCP 只查语义层不直查各平台原始表；多触点归因四模型并排比、不单报一个数；CRM+广告+分析同层联查。
- 借法：六店指标先定语义（成交/核销/退款/意向分开、美团点评不合并已有规矩），再谈工具；归因报模型名+口径，不报裸 ROI。

## 3. 一体化营销 MCP 的安全形态（Hermoso，清单级）
- 广告创建默认暂停+回读确认；发布队列防重复发（幂等）；转化回传广告平台闭环；研究/创意/投放/发布/CRM/分析分包、一个 MCP 出口。
- 借法：任何自动化写操作三件套——默认暂停态、执行后回读、幂等防重发；缺一件不启用。

## 4. 本地商家审计法（GBP 仓亲读，转六店口径）
- owner-confirmed 真值表 vs 平台存档值逐字段比对：差异清单+未知字段单列（示例：两店四差异、15 字段待确认）；先离线文件审计、后接账号（offline-first）；评价先排队列（哪条先回）再拟稿、人工确认后发；写/删工具设 Needs approval。
- 地理网格排名（PH LocalPanda/LocalRanks）：同城多点位查地图排名而非单点，49 点位周查（二手）；转六店=全城市口径下多商圈点位采样看榜位分布，不拿单点冒充全城。
- AI 可见度核查（PH AI VisiScore/LocalPanda）：问多个 AI「推荐哪家」并核事实错误（地址/营业时间/价格说错）+错源定位；转六店=定期问主流 AI 六店信息、错事实清单+可修正源（自家主页/团单页）先改。只查不刷、不做虚假推荐。
- 评价工具 PH 群（Review Autopilot/ReviewLens/Responsly 等登记计数）：低分即时预警、按星级分流自动/人工、主题情感归类——与现有差评时限矩阵重复，只补「低分预警触发时限计时」一条。

## 5. 视频/数字人 MCP 登记（付费不接）
- HeyGen（mcp.heygen.com）、ElevenLabs（api.elevenlabs.io）、Runway（mcp.runwayml.com）均官方托管 MCP、账号 credits 计费；Kling 官方技能+MCP 生成前先报 credit 成本（awesome-ai-marketing 亲读条目）。
- 借法：付费生成前报价确认（预计 credits/金额→批准→生成→回读余额），与本队额度预算合并；目录版与完整版功能差（如 ElevenLabs 在 Claude 目录为受限版）接入前核对，不拿目录页当全功能。
- 数字人/头像类仍走 AI 标识红线，海外工具不改变口径。

## 6. X 英文圈方法增量（x-agent-skill 亲读，平台专属部分只登记）
- 审计按每千曝光的回复/分享排、不按曝光排；每条结论带样本量 n；样本太少账号跳过不排名（噪声纪律）。
- top-third vs bottom-third 对照拆钩子/结构/格式；分类不了的钩子单列——新公式藏在未分类里。
- 排名权重读法：权重乘的是单用户动作预测概率，不是动作计数比（「回复值10个赞」是错读法），只读方向。
- voice.md 先行：五条本人帖子蒸馏声音文件、全技能共读；无声音文件产出同质化——对应 super-persona 先行纪律。
- 海外专属登记不深挖：X/IG/LinkedIn 技能包、Buffer 排期、GBP/Yelp 直连、Listings API/RepSaaS 等付费本地 SaaS（PH 2026-12 群）只计数。
