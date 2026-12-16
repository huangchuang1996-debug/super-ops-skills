# 全领域工作流入口

先看用户要交什么，沿用现有项目、已选版本与否决项。复杂任务只用必要职责，最终一人整合。链的机读版在 `chains/chains.jsonl`，每条链写明触发话、步骤技能、每步产出、传给下一步什么、验收与门槛。

| 交付 | 主链（按顺序自动调动） | 实际检查 |
|---|---|---|
| 作图 / 海报 | `layman-prompt-library` 翻提示词 → `ai-image-prompting` 细化 → `canvas-design` 定版式 → Muse 自身作图 → `gpt-taste` 审美校验 → `review-before-delivery-cn` 交付核对 | 逐字核图内文字、主体、Logo、画幅；轻改只改被指部分，其余锁定；品牌海报光学虚化／颗粒／折射保护商品文字标志 |
| 产品替换图 | `reference_faithful_still_image` 双锁（场景/机位/动作抄参考、产品身份只认底图）→ Muse 作图 → 逐项对照 | 无文字水印、不编造招牌、画幅与参考一致；失败先说瑕疵再重做 |
| 视频 / 双人舞 / 宣传片 | 纯新编无指定真人：`muse-video-prompt-skill` 分段计划 → `muse-video-skill` 分镜 → `video-shotcraft` 选镜头 → 生成 → `ffmpeg-skill` 拼接校验 → `moodreel` 对照参考；带复刻或指定真人先转下行＋AI短剧角色链 | 抽帧核时长、帧率、脸、动作、字幕；单段约 10 秒 720p/24fps 的上限先说清；只改字幕跳过生成、只走后期；微表情精调才用 FACS 描述（非硬控制） |
| 媒体生产 / 参考复刻 | 先保留原片可用部分 → `media-production-router` 写交付口径 → `media-reference-video` 分析原片 → 指定真人按角色绑脸图＋全身图并先核同框 → `media-dance-choreography` 动作时序＋`media-motion-reference` 核能否同时输入原动作与独立人物 → 短样 → `media-audio-beats` 卡点 → `media-video-qc` 验收 | 双输入缺口如实停，不默认白模或提示词模拟；长片只用已验尾帧、切镜重挂原定妆、查接缝与累计漂移；先样本后批量 |
| Blender 导演台 / 动作预演 | `media-production-router` 定口径 → 定妆门（角色链）→ `media-motion-reference` 核动作 → `cine-motion-workbench` motion-v1 校验切片与 Blender 体块预演 | 定妆/动作/成片分验；任意人数帧率机位；独立 yaw；未知缺失、估算标注；不调用生成额度 |
| AI短剧 / 小型电影团队 | `character-anchor` 选角建库 → `character-consistency` 三联设定图 → `character-continuity` 场记与漂移诊断 → `video-prompt-director`＋`muse-video-prompt-skill` 分镜提示词 → Muse 生成 → `character-continuity` 审计 → `media-video-qc` 验收 | 同一角色跨镜可辨认、服装道具一致、先样本后批量；无锁脸保证，不接外部付费视频 API |
| 菜品 GIF | `reference_faithful_short_video` 锁参考风格 → `motion-design` 定节奏 → 生成 → `ffmpeg-skill` 校验 | 食材拆到最小粒度、定格标注与菜名、底部版式与参考一致 |
| 小红书图文 | `xhs-visual-director` 定视觉 → `layman-prompt-library`＋`ai-image-prompting` 出图提示词 → `baoyu-xhs-images` 拆卡片 → `hook-writer`/`caption-writer` 写文案 | 标题正文兑现、封面缩略图可读、无 AI 味说明书腔；发布单独授权 |
| 短视频营销 | `local-store-short-video` 定打法 → `short-form-video-script` 写脚本 → `muse-video-prompt-skill` 出片 | 开头承诺可兑现、真实实拍优先、团购带货守平台规范 |
| 直播 | `content-calendar` 排期 → `livestream-and-realtime` 执行法 → `douyin-live-control-room` 场控 → `video-highlights` 切片 | 曝光与转化分开看；排期/投放变更须用户确认，不自行恢复已删任务 |
| 门店数据问答 / 周报 | `feishu_bitable_daily_sync` 确认库与截止日 → `five_store_weekly_comparison` 对比 → `data-quality-auditor` 核缺数与口径 → 全盘口径回答 | 缺数不填零、注明冻结截止日、逐店分开、合计从日行重加；周报用表格文档图表不用 PPT |
| 门店经营 / 营销方案 | `store-ops-miaoshou` 经营诊断 → `review-reputation-card` 口碑 → `ad-campaign-analyzer` 投流 → `marketing-plan` 成案 → `data-visualization` 呈现 | 可执行活动方案、逐店分开写、不编造价格毛利 KPI；数据只作参考须交叉核验 |
| 美团 / 抖音门店操作 | `meituan-jingyingbao-ops` 核入口与门店 → 只读采样 → 用户给准确内容/价格/预算 → 一事一确认提交 | 店名与 ID 先核、提交与回读分开、未确认不发布不投放 |
| 文案 / 去 AI 味 | `copy-editing` 或 `humanizer-zh`（商业）/ `de-ai-copy-gate` → 口播读一遍 | 保留限定与数据、删套路转折；`lieflat-less-ai-tone` 仅个人非商业 |
| PPT / 营销方案文档 | `ppt-master` 出结构 → `theme-factory`/`frontend-design` 定主题 → 内容技能填内容 → 回读页数与数字 | 重开成品逐页查溢出、公式、图表与合计 |
| 办公文档 / 表格 | 系统 `documents` → 按格式核模板、公式、单位与日期 | 区分编辑源与预览；数字与合计回读 |
| 设计 / UI / 建站（品牌动态网页先 `--route` 裁决） | `ui-ux-pro-max` 定设计系统 → `frontend-design` 实现 → `apple-hig-review` 复查（苹果端） | 正式站用真实素材、图片主导，不做演示站凑说明文案；品牌网页动效检移动端与减弱动态 |
| 品牌 / 云间创拓 | `store-voice-profile` 定口吻 → `formal_real_material_website` 建站 → `material-license-check` 核素材 | 只用真实材料、不编造案例与数据 |
| 调研 / 竞品 | `wide-research` 或 `agent-reach`/`x-post-reader` 取原帖 → `viral-post-teardown` 拆解 → 事实/假设/反例分开 | 只拆亲读原作，新闻财报只作背景；关键结论双源交叉 |
| 创作训练 | `original_first_creative_training` 先找可亲读原作 → 内部实作 → 独立复审 | 不给用户递稿、不问选题；以受众看懂、愿看下去或分享、有独到判断为准 |
| 循环家 | `xunhuanjia-listing-kit` 上架准备 → `viral-post-teardown` 内容对标 | 先答生意本质、赚钱层次、最小闭环与先后顺序；真实照片真实价格才发布 |
| 工程 / 自动化 / 团队 | 先查重与断点 → 最小复现 → 修复 → 测试 → 回读；团队只设计不启用，外部派单须当次明确指定 | 记录提交、领取、产物、回读、验收；不可用不装作成功 |
| 生活服务 | 系统技能按需：`shopping`、`trip-planning`、`flight-booking`、`hotel-booking`、`restaurant-reservations`、`scheduling`、`email-management` | 价格库存以实时核查为准；付款与对外发送须用户确认 |

## 链的执行规矩

- 每步只做本步的事，上一步产出原样传给下一步；上一步没产出就停下来说明，不空转。
- 链上技能未装或未验证时，整条链不断：先用已装且可验证的步顶上，同时告诉用户缺的那一步是什么、装它要什么。
- 收尾按验收项自查，不过不交付；实测数值写进回复，瑕疵先自己说。
- 已有 15 条链源自 `skill-router/catalog.yaml` 的 workflows，本包在其基础上扩到全领域；冲突时以本包 `chains/chains.jsonl` 与用户最新要求为准。
