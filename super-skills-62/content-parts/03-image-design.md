# 图片设计深度融合第二轮（2026-12-30）
结论：24类型盘完，强9/中8/弱6/无证据1；弱无7类已深挖GitHub原件9个并融合8个新references文件进6个现有超技能，入口仍58个不变。未安装未运行未登录未付费，禁商用/付费面只登记剔除。

## 1 逐类型评级（第二轮前证据→融合后）
评级口径：强=专用references+参数/检查表；中=有模块但薄或分散；弱=仅参考句或旧技能未融合；无证据=超技能内无。
|#|类型|前|证据文件|融合后去向|
|---|---|---|---|---|
|1|海报|强|super-image-poster/references/01,02,05|不变|
|2|封面(抖音小红书视频号)|强|poster/01七类模板,03规格安全区|不变|
|3|菜品图|强|super-image-dish/references/01-04|不变|
|4|团购图|中|poster/05电商海报,无平台团单规格|poster/06§3团购图|
|5|菜单价目|弱|只有super-deals菜单工程算账,无版式|poster/06§1|
|6|品牌VI标识|中|super-brand/references/02标志链原子|brand/06生产包+六店矩阵|
|7|字体排版|强|poster/02授权T0/T1/T2+精确排版|brand/06字阶补|
|8|配色系统|强|poster/02传统色526+WCAG+token|不变|
|9|摄影构图|强|dish/02导演+光线词库|不变|
|10|修图调色|强|dish/03抠图参数+收尾|不变|
|11|AI生图提示词(各模型)|中|dish/01结构强,模型差异仅一句|dish/05五模型编译表|
|12|图文卡片组图|强|poster/04+super-xiaohongshu-creator/03|不变|
|13|信息图图表|强|poster/04 21x21+documents/03|不变|
|14|PPT视觉|中|super-documents/references/02叙事为主|documents/06版式参数|
|15|空间仪表盘视觉|中|super-space-dashboard三库+super-uiux|space/dashboard-visual-params|
|16|包装设计|弱|poster/04仅2行参考|poster/08§1刀模分层|
|17|门头店招|弱|sign-md仅A4-A2小标识|poster/06§2视距字高|
|18|活动物料(立牌桌贴)|弱|collateral通用物料无门店表|poster/06§3|
|19|表情包贴纸|无证据|超技能内无,旧技能亦无专用|poster/07§1|
|20|GIF动图|弱|旧slack-gif-creator(263行)未融合|poster/07§2|
|21|漫画插画|弱|旧comic-artist仅27行|poster/07§3|
|22|3D渲染图|中|super-3d生产强,单张渲染弱|super-3d/06|
|23|人物写真|中|dish/01§5参考级|dish/05§2|
|24|产品图电商主图详情页|中|主图强(poster/03)详情长图弱|poster/08§2|
复核数：旧技能2312个目录，图片分片账本fusion-parts/02-content-image.tsv 145行，超技能58个（ls计数）。

## 2 弱/无外部深挖（原件：目录/README/核心文件/活跃/费用）
|项目|深挖原件|活跃/许可/费用|取舍|
|---|---|---|---|
|fantuan-lab/animated-sticker-studio|README+根目录SKILL.md,scripts/gen_atlas.py,cut_atlas.py,build_pack.py,sticker_core.py,references/,examples/onigiri-cat|82星14fork13commit,2026-11建,MIT;生图key付费面|借4关键帧/22动效/4帧自审/多平台规格,剔key与邀请链接|
|lisamsung/agent-meme-forge|README+skills/generate-meme-gif-pack/(SKILL,scripts/meme_pack.py,references6件)+tests|97星47commit,MIT,字体OFL;本地渲染免费|借可发送四门/4姿势→16帧/模型不画中文/QC门,剔自动上传|
|pacxio-dev/pacxio|README+src/pacxio,skill/packaging-prepress,conventions,profiles,tests|22星32commit,MIT核心;云端分层/PDF付费服务|借结构文案图形工艺分层/刀模先批/预检,剔云服务不登录|
|youraipulse/Wrap-Studio|README标签几何与导出|MIT,2026-12-21建,星数未核|借圆柱标签宽公式/锥杯弧带|
|claudia-onchain/Claudia-Skills comics-and-webtoons|SKILL.md原件全读(步骤/模板/检查/坑)|MIT,2026-10-12版;media付费面|借四格竖滚规格/角色表风格锚/无字格真字气泡,剔付费CLI|
|suzheng/k2f k2f-menu|搜索原件预览SKILL正文|7星2fork,许可证未核到|只借菜单蓝图信息架构,不安装|
|Salah-XD/equipt signage-brief|SKILL.md原件|许可证未核|只借视距字高表与3秒可读原则|
|isatimur/sign-md|本地旧技能+GitHub README|MIT|已融合,补5.8mm/m字高公式出处|
|eachlabs/skills menu-design-generation|SKILL预览|付费API调用面|剔除不调用,仅登记其尺寸表与本地表对照|
微信表情规格另核公开归档（官方制作规范转引，2026-08抓取）：主图240x240≤500KB/封面240透明/图标50x50≤100KB/横幅750x400≤500KB，投稿前官网复核，各源缩略图说法不一已标注不写死。团购/电商尺寸公开资料多为待核实建议值，已标注以后台当期为准。

## 3 融合成库（8新文件，6个SKILL.md路由已更新）
- super-image-poster/references/06-菜单价目门头物料.md：菜单蓝图+版式字号表、门头视距字高表、立牌桌贴窗贴易拉宝表、团购图纪律。
- super-image-poster/references/07-表情包GIF漫画插画.md：可发送四门、微信/Slack规格表、GIF参数、漫画格式脚本气泡参数。
- super-image-poster/references/08-包装刀模电商详情.md：包装分层刀模预检、主图5张分工、详情8-12屏说服链。
- super-image-dish/references/05-AI模型差异人物写真.md：GPT/MJ/SD/Flux/Ideogram/Nano Banana编译表、写真授权低塑料感。
- super-brand/references/06-VI应用矩阵与标识生产.md：标识交付包、小尺寸测试、吉祥物状态机、六店VI矩阵（全标待核不编）。
- super-documents/references/06-PPT视觉版式参数.md、super-space-dashboard/references/dashboard-visual-params.md、super-3d/references/06-3D渲染图单张.md：参数补强。
路由更新：super-image-poster/super-image-dish/super-brand/super-documents/super-space-dashboard/super-3d 共6个SKILL.md各追加第二轮行；入口数复核58不变。

## 4 建议新增（单独列，不在本轮建）
不建议新增入口：弱项已成库且频次低于海报菜品，拆入口会稀释路由。若机主坚持拆细，候选2个：①super-image-sticker（表情包/GIF/漫画，IP运营高频时）②super-image-offline（菜单/门头/物料/包装，线下改造季时）。触发条件建议：任一类连续4周每周≥3单再拆。

## 5 未验与风险
外部项目均未安装运行，脚本未审；平台规格（微信表情/美团抖音团购/电商）投稿上架前须后台或官网复核；门头施工/包装首单须实测打样与厂商复核；六店VI现状全待核，需各席回填源文件位置后矩阵才可用。
