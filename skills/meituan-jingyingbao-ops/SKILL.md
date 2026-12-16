---
name: meituan-jingyingbao-ops
description: '美团经营宝门店操作：先核对门店名和 ID 再取数，装修、套餐、推广通、笔记都要用户给准内容再确认才提交。'
---

# Meituan Jingyingbao Operations

Use this skill for Meituan merchant-backend work for the user's stores: read-only trial sampling, store-page decoration, package (set-meal) changes, promotion / local-push advertising, notes, and fresh-news publishing. The same flow repeats per store; do not carry one store's data, price, or account into another store.

## Verified entry — do not start in Jingying Canmou alone

- Real Meituan Jingyingbao home: `https://ecom.meituan.com/meishi` (title: 美团经营宝｜美团商户线上经营平台). Jingying Canmou (`https://ecom.meituan.com/bizguide/portal`) is only one sub-function reached from the home left nav. Enter the home first, confirm the merchant and the store, then go into a module.
- Login is per merchant account, in the cloud browser's default profile. A login stays in that profile; do not copy cookie text out of the browser, and do not put a password in chat, a file, or a browser assignment. If login needs a scan, a code, or a new-device check, stop at the official login page and ask the user to take over or supply what only they can supply.
- Verified 2026-11-23 for Suhanghui: account `A15501651555` holds exactly one store in its store switcher and in Jingying Canmou's store selector — 苏杭汇·精致江南菜（首创奥莱店）, Meituan/Dianping store ID `192641597`, address 苏州市昆山市东城大道501号首创奥特莱斯东北角F1-G20B, business name 苏州首盛餐饮管理有限公司. Haiyu Ji (ID `936443309`) was NOT in that account: searching it in the store selector returned nothing. Do not export or edit Haiyu Ji data from the Suhanghui account. Another store needs its own account / authorisation; confirm that before starting it.

## First step on every store: verify, then read-only

1. Open `https://ecom.meituan.com/meishi`, read the logged-in account, the store switcher, and the store-qualification page. Record the store name, store ID as a string, address, and business name. Stop if the target store is not listed.
2. Do a read-only pass first: open the module you will work in, read its current state, and report it. Never invent a price, a package, a budget, or copy for a store you have not opened.
3. Keep every export original. Record entry URL, store, store ID, actual date (Beijing time), module, field names as shown, currency/unit, export file name, file size, and generation time. Do not拆解 an export file to claim row counts the page did not show.

## Read-only trial sampling (verified 2026-11-23, Suhanghui)

- Path: Jingying Canmou → 报表 → 报表集市 → 取数报表. Settings used: time period 每日, range one day, platform 美团+点评, store 按门店查看 (all stores in that account), product 全部商品. Click 立即下载; the download list shows the generated file.
- Verified export: file `20261114_20261114_取数报表_A15501651555_20261123104547`, 24 KB, generated 2026-11-23 10:45:47, for 2026-11-14.
- Verified 2026-11-14 Suhanghui figures (Meituan+Dianping, yuan): 成交金额(优惠后) 28,985; 成交订单数 72; 单均价(优惠后) 402.57; 用户实付金额 28,660; 平台补贴金额 325; 消费金额 27,297; 消费笔数 198 (consumption = redemption); 成交金额(优惠前) 29,096; 退款金额 7,240; 退款订单数 5. Traffic that day: 曝光人数 12,713, 访问人数 684, 购买人数 40, 打卡人数 80, 收藏人数 25, 新增评价数 8.
- Reviews are split by channel and must not be mixed: 2026-11-14 Dianping new reviews 8, all good, average 4.80; Meituan new reviews 0, average 5.0. Cumulative totals are different numbers: Meituan 1,448 reviews / 5.0, Dianping 3,055 reviews / 4.8. Do not send or reply to reviews in a sampling task; review sending is a separate, later acceptance.
- Caution from the verified run: modules default to the current date (2026/11/22 in that run). Reset the date in each module to the target date and wait for it to load. A briefly-shown 0 on the overview while loading is not the result; use the stable 交易概览 figure.

## Navigation inventory (verified as names / pages opened, 2026-11-23)

Home top: search, platform notices, online chat, downloads, customer service, voice broadcast; account menu has 我的账号管理, 子账号管理, 门店资质, 我的合同, 退出. Home: 输码核销 (12-digit coupon code + verification history), 经营数据, 经营诊断, 经营待办, 营销工具 (立减, 远程锁客).

Main navigation, sub-items recorded (only the ones marked opened were opened; the rest are names only — open and verify in the browser before using them):

- 订单管理: 待办订单 (opened — 待办订单 / 订单纠纷, 待处理订单 / 全部订单, 全部业务 filter), 套餐代金券, 买单订单, 配送/电商.
- 顾客评价: 评价管理 (opened — 美团评价 / 点评评价 / 评价下载 tabs, AI评价洞察, 评价拦截, reply templates recorded only, no reply clicked), 评价工具, 评价诚信.
- 商品管理: 套餐管理, 代金券管理, 买单管理, 套餐接单设置, 菜品管理. Jingying Canmou → 商品 → 商品分析 has 商品流量分析, 商品交易分析, 商品评价分析.
- 门店管理: 门店信息管理, 预订, 排队, 自提/配送, 子账号管理, 门店运营工具, 门店违规管理, 资质管理 (opened — store list and qualification page).
- 门店装修: 门店招牌, 内容营销, 门店批量装修, 商户通. Not opened in the verified run — open before any decoration work.
- 财务管理: 账单管理, 付款记录, 发票管理, 收款账户.
- 营销中心: 自营销活动, 平台活动, 美团联盟, 线下合作.
- 推广中心: 推广中心, 推广数据. Jingying Canmou → 推广 jumps to the Dianping promotion report; in the verified run it kept loading and showed no promotion data — report that, do not invent it.
- 商家成长: 餐饮课堂. 内容营销: 笔记营销, 直播经营. 美团赚赚: 服务导航, 交易查询, 结算管理, 产品管理, 签约信息, 发票管理. 企业业务: 发票管理, 订单明细.
- Jingying Canmou modules: 总览, 诊断 (desktop shows only 经营诊断 and says the full version is in the Jingyingbao app — do not claim desktop diagnosis content), 流量, 交易, 商品, 评价, 人群 (customers 3,470, repurchase 17.37% in the verified run), 神券, 行业竞争 (kept loading in the verified run — report as not fully shown), 报表.
- 榜单 (opened): 点评热门榜 / 好评榜 / 销量榜 / 回头客榜 / 打卡人气榜, 美团人气榜 / 好评榜, 点评口味榜 / 环境榜 / 服务榜 / 新店榜. Verified: Suhanghui ID 192641597, 昆山开发区江浙菜热门榜 / 苏浙菜热门榜 rank 2, on the list 3 days.

## Write operations — one item, one confirmation

These are live, sometimes paid or public changes. Never batch them blind, never guess content, and never treat a navigation name as proof a button or a field works.

1. Ask the user to pick one item first (store-page decoration, package change, promotion, notes, or fresh news), and to give the exact change: which store, which page/package/campaign, the exact text, images, prices, dates, and budget.
2. Open that module read-only, read the current value, and show the user the before-state and the exact change you will submit. Wait for their confirmation before clicking submit / publish / save / pay.
3. Do one item as a sample, report the result with a screenshot or the page's own confirmation, and wait for their verdict before doing the next item or the next store.
4. Do not do any of these without that confirmation: publish or take down a package, change a price, start or change a paid promotion, publish a note or fresh-news post, change store decoration, change store info, or reply to a review.
5. If a module will not load, a button does not respond, or a step needs a scan / code / app-only action, stop, name the exact module and step, and ask the user to take over that step or give the missing input. Do not work around it silently.

## Per-store repeat checklist

For each new store, repeat in order: log in with that store's account → verify store name + ID + business name → read-only pass of the target module → show before-state and exact change → user confirms → do one sample → report result and wait for verdict → then continue. Record the account, store ID, and what was verified for that store; a store that is not in the current account is a blocker, not a reason to use another store's data.

---

## 大众点评图库矩阵 + 推广通周复盘卡（2026-12-10 追加）

背景：飞书知识库里美团/点评判断层深，但图库矩阵、问答运营无卡，推广通出价/预算/搜索词复盘薄。本节补两张执行卡。**本节所有写操作继续遵守上文 one-item-one-confirmation：先只读看现状、报 before-state 与确切改动、用户确认后才提交，一次一项、一样板先行。**规则类数字（榜单口径、推广通机制）以经营宝后台与美团学堂官方为准，引用前查 platform-norm-profiler 规范卡状态，过期先复核。

### 点评图库矩阵
目标：门店图库按用途成矩阵，不再随手传图；图片只用真实门店/菜品实拍，AI 图不冒充真实出品，客人图须授权。
- 矩阵维度：类目（门头/环境/包厢/招牌菜/宴会场景/后厨明档/团队服务）× 用途（店页头图/套餐图/笔记配图/榜单展示）。
- 每格要求：数量下限、横竖版、清晰度、是否带水印/文字（默认不带促销字）、更新节奏（换季菜单、装修变更后必换）。
- 盘点步骤（只读先行）：进经营宝门店装修/图库相关模块看现状（模块名以实开为准，未开过的先开验再用），逐格记现有张数与质量问题，输出缺口清单；补图/换图逐项报用户确认后执行。
- 验收：头图与招牌菜图为真实实拍且当季；无过期价格/活动字样残留；矩阵缺口清零或有明确补拍计划。

### 推广通周复盘卡
目标：推广通花钱有账：每周一张卡判砍/扩/测，不凭感觉续投。判读方法接 ad-campaign-analyzer。
- 卡面字段（按店按周）：花费、曝光、访问、购买/核销、单均获客成本、搜索词 Top 与浪费词、出价与预算变更记录、与上周对比。
- 数据来源：经营参谋/推广数据只读采样（注意上文记录：推广报表曾持续加载无数据——读不到就报读不到，不编数；模块日期逐个重置、等加载稳定再取数）。
- 判读规则：单获客成本超预设上限且样本足够→砍或降预算；搜索词与门店品类无关→加否定/调词（写操作逐项确认）；达标才扩且扩幅预设。
- 预算与出价变更：金额由用户确切给定并确认后才执行，一项一确认；复盘卡只给建议与依据，不自动改投放。
- 验收：卡面数字可回溯到后台采样日期与口径；砍/扩/测每项有数据依据；变更记录与用户确认一一对应。

> 许可：自研原创（本机创建，无第三方许可问题；2026-12-11 许可补核第四批登记）。
