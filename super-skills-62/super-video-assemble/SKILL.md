---
name: super-video-assemble
description: 把实拍素材/图片/口播剪成成片时使用：粗剪、精剪、卡点、动效包装、响度、多平台导出与交付质检；只改字幕去super-video-subtitle（唯一命中字幕技能）、生成新镜头去super-video-gen、写脚本去super-script、配音选曲去super-audio（本技能只做混排落地）。
---
# 成片组装 剪成片 粗剪精剪 卡点导出 素材拼成视频 多take选条 同一句拍了几条选哪条 标题落词 图形卡词 双人切镜 说话人切镜 接点检查 参考视频复刻量数 10%网格读构图 定向返工只改一段 PySceneDetect切点检测 自动剪停顿 AutoEditor 人物抠像换背景 深度图视差 复刻量数参数表 换角只登记 切点抠像深度参数

## 子模块路由表
| 子模块 | 何时进入 | 产出 |
|---|---|---|
| 粗剪 | 口播/直播回放先去静音呆滞段 | 粗剪版或时间线XML |
| 文本粗剪 | 按逐字稿标删切拼 | 切拼版+响度归一 |
| 口播精修 | 真人口播按句波形精剪 | 精修MP4 |
| 实拍成片 | 一批素材剪vlog/品牌片/燃剪 | 风格定版→分镜节奏→合成成片（节点确认） |
| 卡点剪辑 | 歌曲+素材卡点蒙太奇 | 节拍分析→EDL→渲染版 |
| 动效包装 | 团单卡/价格条/字幕花字/数据条 | HTML动效确定性渲染MP4（本地） |
| 分镜成片链 | 分镜JSON/商品图组装带货视频 | 配音占位+字幕+响度+三平台导出 |
| 交付质检 | 成片交付前验收 | 时长/分辨率/音频/联络图质检报告 |

## 核心步骤
1. 先盘素材对账：文件、时长、画幅、音轨、授权逐项登记，缺素材先报不拿生成图冒充实拍凑数。
2. 定风格与节点：方案、配乐节拍、调色风格帧、分镜节奏逐节点确认再合成，不一口气剪完才返工。
3. 粗剪分工：响度/运动自动切静音呆滞（无转写依赖）或按逐字稿标删切拼，口播精修按句波形对齐；卡点先析节拍再排EDL。
4. 组装链确定性优先：分镜JSON→逐句配音占位→图片推拉/转场→ASS字幕→BGM闪避→两遍响度约-14 LUFS→多平台安全区导出；图文动效级成片须明说不是实拍级。
5. 动效包装走本地HTML渲染（团单卡/价格条/数据条），只用本地CLI不接云端账号；价格条数字对事实表逐字核。
6. 交付前质检：时长分辨率帧率音频、切点密度、联络图抽帧、字幕遮挡、响度峰值；质检不过不交付，发布另等确认。

## 参考库路由（分片4深度融合，2026-12-30）
| 需要 | 读 |
|---|---|
| 粗剪/卡点/转场/动效/ffmpeg命令/编码/平台导出/质检阈值 | `references/剪辑参数表.md` |
| 按输入选路线、七步流水线、引擎选型、专项要点、发布闸 | `references/成片流水线.md` |
| 成片支脚本路径/依赖/输入输出 | `references/脚本登记.md`（全部未审，不推荐直接运行） |
- 融合范围：super-video-edit 151 个中 138 个成片支亲读并入（另 12 字幕支去 super-video-subtitle、1 音轨支去 super-audio）；代码动效/切片/通用教材类已去重合并为一条主线。
- 入口淘汰（原子已并入）：capcut-edit、clipit、edit-video、lower-thirds、tutorialize；投放/公关/监测等误归件账本标转出建议，不在本技能触发。
- 账本：`fusion-parts/04-content-edit.tsv` 逐行登记原子、去重、处置与脚本。

## 积木来源
- 现有技能（核心模块，亲读）：footage-to-vlog（素材盘点→风格节点→合成自审）、video-edit（词级切点+HTML动效锁词）、talking-head-video-editor（口播按句精修）、transcript-rough-cut（标删切拼+响度+烧字幕）、beat-sync-edit（节拍四段流水线）、edit-delivery-qa（交付质检与联络图）。
- 现有技能（核心候选/参考，亲读）：auto-editor（Unlicense，响度粗剪/时间线导出，GUI付费版不用）、media-hyperframes-local（本地HTML动效导出校验）、hyperframes-motion-reel（动效包装方法，Apache-2.0引擎）。
- GitHub摘机制：ecommerce-video-skills 本地成片链（storyboard.json→配音→ASS→响度→三平台导出，MIT，parts/03亲读，剔推广链接、edge-tts标注联网只作草稿音轨）；hyperframes只用本地CLI不接Studio账号；Popost/MoneyPrinterTurbo/autoclip只参考不装（账号/自动更新/图库拼贴不合门店真实素材）。
- 自建：六店导出规格与价格条核对口径。
- 亲读证据口径：上列现有技能均已亲读 ~/workspace/custom-skills/<dir>/SKILL.md（frontmatter+正文关键段）后重写拼装，禁止整段复制原文；GitHub项目只摘机制不运行其代码、不安装、不接账号，推广/引流链接一律剔除。
- 许可证只登记不淘汰（个人用途口径）：禁商用件恢复使用并在对应条目标注，如 lieflat-less-ai-tone、太上老君（CC BY-NC 4.0）、xxd-brand-system（GPL登记）、MMAudio权重（CC-BY-NC 4.0）。

## 验收标准
- [ ] 素材对账齐全，成片类型（实拍/图文动效/AI）明说不冒充。
- [ ] 响度/字幕/安全区/价格条质检通过，联络图抽查无废帧。
- [ ] 多平台导出版本与命名清单齐全。
- [ ] 事实核对：菜品/价格/活动/地址逐项对回事实表，无编造、无过期口径。
- [ ] 状态分开汇报：已制作≠已审核≠已认可≠已上线≠有效果，交付时逐项标明。

## 禁区与报批闸
- 发布须机主确认：本技能只产出稿件/素材/成片文件，制作、审核、认可、上线、效果分开说，未经确认不发布、不投放、不改价。
- 付费生成模型另批：第三方生图/生视频/TTS/数据API、托管服务、新增订阅一律先报批，默认走已有通道与本地工具。
- 不编造菜品、价格、套餐内容、销量、榜位、顾客评价；事实只出自门店事实表/机主提供材料，缺失标「待核」不用占位数字冒充。
- 拟真UGC/AI生成内容按平台规则打AI标识，不伪造顾客证言、不冒充真实探店体验、不冒充真人身份。
- 借机制不抄原文：竞品/爆款只拆结构与机制，实体词换本店真实菜品场景；相似度过高判洗稿重写。
- 凭据、密码、验证码、密钥永不写入稿件、文件名与交付说明。

## 内容二轮合并落盘 references（分片04/05/06，2026-12-30）
- `references/延时航拍录屏长视频与二创.md`：延时/航拍合规/录屏/长视频切片/混剪二创权利/调色（分片04）。

## 新入口分流（2026-12-30 机主批准，58→62）
- 易混指向：实拍现场（灯光/收音/出镜/机位/延时拍摄/航拍合规）去 super-shooting，本技能只剪辑调色成片；长视频章节结构/切片选片规划/播客有声书去 super-longform，本技能只做剪辑落地与导出质检。

## 缺口融合轮3 references（2026-12-31）
- `references/05-steal测量broll库与成片质检.md`：steal测量/broll库/10项质检（B亲读）。

## 纯代码视频10件第二轮深度融合 references（2026-12-31，融合透）
- `references/ffmpeg滤镜编码深度库.md`：FFmpeg滤镜链/xfade-concat/loudnorm两遍/编码参数/HDR/抽帧质检/平台导出/六店配方；构建探针先行。
- `references/06-ffmpeg-skill56多take与词级同步.md`：ffmpeg-skill 5.6深挖融合（Rust多take/land_on_word/访谈切镜/19专家操作/Remotion·HyperFrames集成/量化质检，本体未装只登记机制）。

## C组denis深挖 references（2026-12-31）
- `references/07-参考视频量数复刻与定向返工.md`：先量数再写提示词/10%网格读构图/抽象词翻译/双档模板/交付五件/定向返工只改1–2段（Jasper1277/muse-video-replica MIT亲读README）。

## 深挖融合E references（2026-12-31）
- `references/08-切点检测抠像深度与自动剪停顿.md`：PySceneDetect检测器选型/Auto-Editor标签模型与margin/RVM抠像只登记（GPL）/Video-Depth-Anything深度分档（Small Apache、Large NC只登记）（本体未装）。

## 融合透第二轮 references（2026-12-31账本G2/G4）
- `references/09-denis复刻换角子文件增量.md`：量数参数/5硬坑/终检8项，muse-swap无许可证只登记。
- `references/10-切点抠像深度自动剪子文件增量.md`：PySceneDetect BSD-3/Auto-Editor Unlicense/RVM GPL/VDA权重分档。
