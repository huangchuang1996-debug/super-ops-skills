# 外部深挖总清单、建议新增入口与仍缺口（第二轮六分片合并，2026-12-30）

结论：六分片外部深挖登记 62 行（项目/项目组/法规/二手源），其中 43 行摘机制融合进 references 库，19 行只登记/弃用/待核；许可证逐件登记，禁商用与付费面一律不接入。建议新增入口候选 8 个，全部未建，入口保持 58。04/05/06 融合库已拆写落盘 18 个新 references 文件共 312 行（01/02/03 此前已落盘 16 个），references 总量 209 文件 8096 行 → 243 文件 8921 行（实测）。

## 1 外部深挖项目总清单

深挖程度口径：全文=亲读 README/SKILL/references 原文；页面级=读仓库页/README；摘要级=只看搜索摘要（不写核心）；登记=只记存在与取舍。全部未安装、未运行、未付费、未登录。

### 分片01 平台账号（7 项，融合 7）
| 项目 | 深挖程度 | 融合去向 | 许可证登记 |
|---|---|---|---|
| SupereeeYunjiu/self-media-os | 结构+references 八分域 | 账号总库§1/2/4/5、creator 04 | MIT |
| JuneYaooo/social-account-doctor | 结构+数据源三级（付费/登录面剔除） | 账号总库§8、国内平台库复盘口径 | MIT |
| Tom-wc/FanPost | 结构+形态矩阵（闭源卡密剔除） | 国内平台库§0/7、账号总库§3 | Other/NOASSERTION，个人非商业、商用需书面许可，只登记 |
| wechatsync/Wechatsync | 结构+适配器清单（Cookie 登录态剔除） | 国内平台库§6 | GPL-3.0 |
| xdh5/media-publisher | 结构+平台能力表（自动发布剔除） | 账号总库§3、国内平台库§0 | GPL-2.0 |
| serayudigital/xmind | 结构+评分/回读机制 | 账号总库§4/8 | MIT |
| uSkill B站内容运营（公开技能页） | 单 SKILL 五步全文，阈值降级观察口径 | 国内平台库§2 B站 | 未明示，只登记 |
| 快手本地生活行业报道（界面/亿邦 2023） | 公开报道，数据过旧不引用数字 | 只确认同城/团购入口存在 | — |

### 分片02 题材垂类（登记 10，亲读融合 5）
| 项目 | 深挖程度 | 融合去向 | 许可证登记 |
|---|---|---|---|
| 717281250-lgtm/standup-comedy-writing | SKILL 全文 171 行 | hooks 04 段子法 | 未核，只摘机制 |
| AIPMAndy/FanZhuanSkill | README 全文 423 行 | hooks 04 反转七式 | MIT |
| caicai688/humor.skill | README 全文 376 行（references 五份未逐读） | hooks 04 浓度分档 | MIT |
| wangsalin/salin-skills | README 全文 335 行（references 子文件未逐读） | hooks 04 八元素（用可核七项） | README 明示商用/二次分发先联系，禁商用待确认，只借句式结构 |
| SandeshKale/Monkey-Magic-Storytelling-Skills | SKILL 全文 266 行+2 references | creator 05 故事判定/vlog 错位 | MIT |
| tejalogs/writers-room | 登记未深融合（与 research 库重叠） | — | 未核 |
| rushindrasinha/youtube-shorts-pipeline | 登记（15 niche 配置，含密钥自动上传不采用） | — | 未核 |
| pet-short-video-script | 登记（宠物弱相关） | — | 不明确 |
| Kopariwo/dhikr-agent | 登记（历史/财经频道，与业务无关） | — | 未核 |
| CodeAndCanvasLabs/Daemora | 登记（泛模板与现有骨架重叠） | — | 未核 |

### 分片03 图片设计（9 项，融合 8、登记 1）
| 项目 | 深挖程度 | 融合去向 | 许可证登记 |
|---|---|---|---|
| fantuan-lab/animated-sticker-studio | README+SKILL+scripts/references 目录 | poster/07 表情包 | MIT；生图 key 付费面剔除 |
| lisamsung/agent-meme-forge | README+skill 全套+tests | poster/07 可发送四门/GIF | MIT，字体 OFL |
| pacxio-dev/pacxio | README+src/skill/conventions/tests | poster/08 包装分层刀模 | MIT 核心；云端/PDF 付费服务剔除 |
| youraipulse/Wrap-Studio | README 标签几何与导出 | poster/08 标签公式 | MIT |
| claudia-onchain/Claudia-Skills comics-and-webtoons | SKILL 原件全读 | poster/07 漫画 | MIT；media 付费面剔除 |
| suzheng/k2f k2f-menu | 搜索原件预览 SKILL 正文 | poster/06 菜单蓝图 | 未核到，只借信息架构 |
| Salah-XD/equipt signage-brief | SKILL 原件 | poster/06 视距字高 | 未核 |
| isatimur/sign-md | 本地旧技能+GitHub README | poster/06 字高公式出处 | MIT |
| eachlabs/skills menu-design-generation | SKILL 预览，付费 API 不调用 | 只登记尺寸表对照 | 付费面剔除 |
| 微信表情制作规范（公开归档转引） | 规格核对，缩略图说法不一已标注 | poster/07 规格表，投稿前官网复核 | 官方规范转引 |

### 分片04 视频音频（登记 13 行，融合 9、登记/弃用 4）
| 项目 | 深挖程度 | 融合去向 | 许可证登记 |
|---|---|---|---|
| Purelapse/purelapse | README 全文 | assemble 延时去闪三段法 | GPL-3.0 |
| Karry/TimeLapse、hanwenphotograph/Bracketlapse | 登记 | 只登记管线 | GPL-2.0 / GPL-3.0 |
| DRF675717/waypoint-studio | README 全文 | assemble 航拍检查表/镜头表 | Freeware（可商用禁改转售） |
| MrManny/drone-path | 登记 | 只登记遥测复盘 | MIT |
| 《无人驾驶航空器飞行管理暂行条例》+UOM | 法规条文口径 | assemble 航拍合规闸，执行前复核当期条文 | 法规 |
| Optika Film Studios《Mastering Interview Shots》 | 全文 | script 访谈/灯光/收音 | 公开网页，只摘机制 |
| frameandfocal 访谈文两篇 | 全文核查后**弃用**（不可核数字/机构背书） | 不入库 | — |
| Serennity007/awesome-video-creation screen-recording | 页面级 | assemble 录屏参数 | 仓库许可证未核，只摘机制；付费工具价只登记 |
| njraladdin/screen-demo、DougNix/recordly | 登记 | 只登记自动缩放，OBS 免费优先 | MIT |
| unboxing-video-format（Playbook）+collabodesk 开箱文 | 公开网页 | ugc 开箱五拍 | 只摘机制 |
| agentarea product-review skill 页 | 公开网页 | ugc 测评结构 | 只摘机制 |
| zhouxiaoka/autoclip | 二手榜单核 | assemble 切片流程（权利红线另立） | MIT；需 AI key，费用未核只登记 |
| TTS 开源选型组（GPT-SoVITS/CosyVoice/Qwen3-TTS/F5-TTS） | 2026-11 盘点交叉核 | audio TTS 选型登记 | MIT / Apache-2.0 / Apache-2.0 / 代码 MIT 但权重 CC-BY-NC 禁商用只登记 |
| 付费模型组（HeyGen 类/ElevenLabs 类/Veo/Kling/Runway/Seedance） | 只登记不询价 | 沿用 video-gen/05 参数表与报批闸 | 费用未核，用前报批查当期价 |

### 分片05 文字创作（登记 11，融合 7、摘要登记 4）
| 项目 | 深挖程度 | 融合去向 | 许可证登记 |
|---|---|---|---|
| eric-promax/zhihu-writing-suite | README 全文 231 行（子技能未逐读） | copy/04 知乎 | MIT |
| viral-copywriting（微算力收录，liveljack） | SKILL 全文 1463 行 | copy/04 头条、copy/05 公式 | 未标注，只登记；未核平台数字与强制引导剔除 |
| theheavenlyd3mon/hermes-profiles creative-writing-craft | 全文 537 行 | persona/08 小说故事 | MIT |
| narawitsuraphan/master-storyteller | README 全文 213 行（6 子技能未逐读） | persona/08 分工框架 | CC BY 4.0 |
| sovreninc-ai/lumenari comedy-writer | 全文 354 行 | hooks/05 段子 | 未核，只登记 |
| BadGuyFranco/CoProducer speech-writing | 全文 224 行 | documents/07 演讲 | 未核，只登记 |
| all666666all/miaoxiang-music.skill lyrics.md | 全文 171 行 | persona/08 歌词 | 未核，只登记；经典复用型禁用 |
| coinluu/chinese-songwriter-skill、abduallahJamal/qalam-skills、xiongxianfei editor、vasceannie oma-translation | 摘要级 4 件，正文未读 | 只登记存在，细则以本地库为准 | MIT（前两件摘要标注）/未核 |
| 微博/团购文案/新闻稿/情感文 | 无值得深挖专属原件，六店自建模板 | copy/04、copy/05，标自建不冒充外部证据 | — |

### 分片06 变现运营（登记 9 行+淘汰 3，融合 7）
| 项目 | 深挖程度 | 融合去向 | 许可证登记 |
|---|---|---|---|
| LPahang/everything-claude-marketing ugc-strategy | SKILL 原件 443 行 | ugc/06 征集八件 | 仓库许可证未核实，登记待核 |
| CraftOS-dev/craftbot-agent-bundles ugc-reposting-policy | SKILL 原件 | ugc/06 权利状态机 | 未核实，登记待核；付费工具不采用 |
| Deepak-ai-93/deepak-skill sponsorship-pipeline | 原件 211 行（脚本不运行） | creator/06 商单卖方包 | MIT（页内自述） |
| manojbajaj95/claude-gtm-plugin community-building | 原件 717 行 | crm/07 社群仪式旅程 | MIT（二手转述，待核原件 LICENSE） |
| ResourceSpace / Pimcore（DAM） | 字段与流程设计 | brand/07 素材台账字段，只借设计不部署 | ResourceSpace BSD 式带商标限制；Pimcore POCL 年营收门槛以上付费，禁商用/受限只登记 |
| Postiz / Mixpost（多账号排期） | 二手对比页 | social 矩阵台账/日历字段，不接账号不自托管 | Postiz AGPL-3.0；Mixpost Lite MIT、Pro 商业授权只登记 |
| 《人工智能生成合成内容标识办法》+GB 45438-2025 | 二手解读转引官方，条文待回官方原文复核 | brand/07 §3.10 检查表，细节数字标注待复核 | 法规，2025-09-01 施行 |
| 抖音/小红书处罚申诉二手文（ucjz.com、ydtgop.cn） | 可信度低，数字无官方出处 | 不进库，只留与现库一致流程 | — |
| bashkos/crystal、apimage-skills、海外联盟佣金类 | 未深挖/淘汰（量级不符/付费 API/已淘汰维持） | — | — |

合计口径：62 行登记（01:7、02:10、03:9、04:13、05:11、06:12 含淘汰 3；组内多仓如 TTS 组 4 仓、DAM 2 仓按一行计），融合摘机制 43 行，只登记/弃用/淘汰 19 行。

## 2 建议新增入口清单汇总（全部未建，待机主定）

| 候选入口 | 来源分片 | 触发条件（分片原建议） | 本轮处置 |
|---|---|---|---|
| super-kuaishou / super-bilibili | 01（建议新增 0，条件式） | 快手同城或 B站深度连续一月有承接数据 | 未建，挂 super-social 国内平台库 |
| super-comedy | 02（不建议新增，条件式） | 半个同事搞笑/访谈成主垂类 | 未建，挂 super-creator/hooks |
| super-party-content | 02（条件式） | PARTYKING 短视频量起来，与直播入口分开 | 未建，挂 script/ugc 垂类库 |
| super-image-sticker | 03（不建议新增，候选） | 表情包/GIF/漫画连续 4 周每周 ≥3 单 | 未建，挂 poster/07 |
| super-image-offline | 03（候选） | 菜单/门头/物料/包装连续 4 周每周 ≥3 单（线下改造季） | 未建，挂 poster/06、08 |
| super-shooting（实拍现场） | 04（建议新增 1） | 六店实拍量上升；弱项 5/8 集中于此 | 未建，先用 script/05+assemble 库承接 |
| super-longform（长视频/播客/有声书） | 04（建议新增 2） | 半个同事做长内容 | 未建，挂 assemble/audio |
| super-zhihu-toutiao | 05（建议新增 1） | 六店或半个同事常态化运营知乎/头条/微博 | 未建，挂 super-copy/04 |
| super-fiction-poetry | 05（建议新增 2） | 半个同事虚构创作成固定栏目 | 未建，挂 persona/08+creator |
| （06 明确不新增） | 06 | 素材台账真实跑满一月且跨店调用频繁再评估独立 | 未建，挂 brand/07 等 |

候选共 9 个命名（01 两个条件式计 2），分片正式建议新增为 04 的 2 个 + 05 的 2 个，其余为条件式候选；全部未建，入口保持 58，避免与现有入口抢路由。

## 3 本轮合并落盘清单（04/05/06，实测行数）

| 新 references 文件 | 来源 | 行数 |
|---|---|---|
| super-script/references/05-实拍现场访谈与数字人.md | 04 §4.0/4.1/4.2/4.7数字人/4.8节选 | 32 |
| super-video-assemble/references/延时航拍录屏长视频与二创.md | 04 §4.3/4.4/4.5/4.9/4.11 | 32 |
| super-ugc/references/05-开箱测评产品演示.md | 04 §4.6 | 11 |
| super-audio/references/数字人TTS播客有声书.md | 04 §4.7 TTS/4.10 | 13 |
| super-video-gen/references/09-延时航拍访谈感生成与MV动画.md | 04 §4.12/4.8节选 | 13 |
| super-copy/references/04-知乎头条微博情感新闻文体库.md | 05 §4.1/4.2/4.3/4.4/4.7/4.11 | 45 |
| super-copy/references/05-广告带货团购菜单品牌与审校库.md | 05 §4.9/4.10/4.14/4.15 | 29 |
| super-persona/references/08-小说故事诗歌歌词库.md | 05 §4.6/4.13 | 18 |
| super-hooks/references/05-搞笑段子机制库.md | 05 §4.8 | 11 |
| super-documents/references/07-演讲稿库.md | 05 §4.12 | 10 |
| super-social/references/x-thread-copy-slots.md | 05 §4.5 | 8 |
| super-brand/references/07-素材库与授权到期.md | 06 §3.1/3.10 | 15 |
| super-creator/references/06-商单卖方包.md | 06 §3.2 | 11 |
| super-social/references/account-matrix-ledger-calendar.md | 06 §3.3/3.9 | 14 |
| super-ugc/references/06-UGC征集活动.md | 06 §3.4 | 11 |
| super-crm/references/07-粉丝社群与引流登记.md | 06 §3.5/3.6 | 14 |
| super-competitor-hotspot/references/03-选题AB与竞品拆解卡.md | 06 §3.7/3.8 | 13 |
| super-data/references/07-content-review-onepager.md | 06 §4 | 12 |
| 合计 | 18 文件 | 312 |

SKILL.md 路由指针：15 个入口加本库指针（script/assemble/ugc/audio/video-gen/copy/persona/hooks/documents/social/brand/creator/crm/competitor-hotspot/data），另 3 个跨入口指针（platform-rules→brand/07 检查表、deals 与 ads-creative→copy/05 团购广告文案），共改 18 个 SKILL.md，只追加不删改原内容。routing/内容.md 追加「内容二轮合并落盘路由」节（04 短指令表+06 短指令+05 落盘位置更新）。

实测复核：入口 `ls -d super-*` = 58；references `find -path '*/references/*.md'` = 243 文件，`cat | wc -l` = 8921 行。基线 209 文件 8096 行 + 01/02/03 落盘 16 文件 513 行（225/8609，合并开始时实测）+ 本轮 18 文件 312 行 = 243 文件 8921 行，账实相符。

## 4 仍缺口清单

1. 登记垂类无内容库：宠物、汽车、房产、财经、三农（只有路由与合规闸；六店/半个同事弱相关，出现真实业务再补）。
2. 维持弱评级：Pinterest、LinkedIn/FB/Reddit、游戏内容、美妆穿搭、健身健康、体育户外（低频/弱相关，未深挖）。
3. 未实测验收：全部升档为成库推定；路由短指令未跑实测（routing 记账四数仍空白待 03 复核）；真实选题产出验收未做（建议 PARTYKING 娱乐选题、半个同事 vlog、延时/访谈实拍各一条）。
4. 官方口径待复核：微信表情/团购/电商规格、平台字数时长费率、各平台申诉入口时限、AI 标识法规细节数字、航拍 UOM 空域与属地规定——使用前逐项核官方/后台当期口径。
5. 待回填：六店 VI 现状与源文件位置（brand/06 矩阵）、账号矩阵台账真实账号行、素材库台账存量素材登记。
6. 外部件未读完：salin-skills references、humor.skill 五份技法、zhihu-writing-suite 子技能、master-storyteller 6 子技能、05 摘要级 4 件正文、旧技能 2312 件未逐份通读（目录名+description 机检）。
7. 许可证待核：standup-comedy-writing、uSkill B站、k2f-menu、equipt、comedy-writer、speech-writing、lyrics.md、ugc-strategy、craftbot、community-building 原件 LICENSE——只摘机制不整包，商用前逐件复核；FanPost、salin-skills、Pimcore、Mixpost Pro、F5-TTS 权重为禁商用/受限登记。
8. 付费面未核价：数字人/TTS/生视频付费模型、TikHub/Zernio 通道、ScreenFlow/Camtasia 等——用前报批并查当期价，本轮零付费零登录零安装。
9. 旧件深融未完：color-grading-finishing shot matching/保护色、podcast/audiobook/music-video 等 16 件旧技能（04 §3 清单）只引用登记，机制待逐条融。
