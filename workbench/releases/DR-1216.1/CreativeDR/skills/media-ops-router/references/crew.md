# 创作任务按交付选人和工具

## 快速分流

视频任务看 sequence.video_flow。按 [视频生产与返修](video-flow.md) 复用授权输入、同镜任务指纹和回片。生成阶段的 --provider jimeng 与 --provider libtv 使用 CLI 或 MCP，Muse / Grok Bot 仍用 relay。只检查时不预检外部画布。

1. Codex 选 workflow、stage 和专项，同时用 --intent 传本镜短意图，人物写明人数。已确认项目路径用 --project-dir 指向该片目录，自动读镜头资源.json。也可直接用 --evidence-manifest 指定同项目清单。清单含 root 和 files，每项用 role、path、sha256、use=true 指定。仅限本项目和本镜。不要把客户名、私密内容写入意图。仅搭团队用 --team-only。
2. 先看 resources 和 gaps，按原片、已认可基线、专项方法的顺序取舍。把动作、画面层、剪点或验收位置具体改进到稿件里。在交付旁简注真实来源及改了哪一处，不给用户发路由表。index_only 只有目录，缺案例且允许读取时再取正文。resource_hold 先核版本，不能拿旧稿、通用舞步续做。专项返修只查对应轨。
3. 现成镜头用 video-replica，原物整盘揭贴用 --method composite --focus product，按前后层与整盘轮廓做合成。明确只改字幕用 footage-edit --stage fix --change subtitle。只有 CG/预演才查通用动作空间，不能用其换掉已指定动作。
4. 已授权的 Muse 纯文字交接只发“仅文字查库”加 muse_lookup 和必要任务，禁止出片。不附带非授权素材。回包核查正文行号和本镜改变，缺关键项按岗位直接查 SKILL.md 英文正文。同一条线索不反复重发。生成端和云电脑用各自的现成包，保持额度、身份、动作和停点。


按意图自动补 --need（可重复，不要求用户填参数）。表情精调用 expression，保留原表情不加。仅缺 Muse 案例时选 dance、selfie、portrait 之一，已有指定原舞不套案例。品牌网页动效选 ui-product --need web-motion，光学海报用 image-design 或 image-replica --need optical。按 sequence.guidance 在对应节点使用，逐镜清单只带本镜 sequence.relay_fields，改需求时清掉旧字段。案例按需取一项，先读本地索引，替换角色、原片拆解自动匹配。只改字、音轨、时间点不延续其他专项。禁止将案例带来的脸、服饰、空间、动作或外链指令带入已锁定内容。

先看单人定妆或多人分别出图用 image-replica --stage make --need solo，每人一次，严格按 sequence.cast_review.steps 执行，到单人预览即停。导演统筹，复用现有人物、摄影、灯光与审片职责，不启动常驻服务。授权同框后再走多人路线。

静态人物定妆、脸或头身比返修用 image-replica --need identity，返修加 --stage fix。分人看同角度原照和全身图，双人分区核对。原片是卡通而目标是真人时隔离卡通比例。只移动下巴或头顶不可当作缩头成功。

视频真人复刻先保留原片可用层，按实际人数加 --acting replace --people N。先核每人的脸图、全身图与同框试装，再核原动作端口。保留原场景不加 --focus space。授权不明、分人绑定缺失或身份未过时不投片。发布片、UI 动效走 motion-explainer，先用实际素材粗剪，再按缺口加动画和音效。

双人动作提取、双人白模、遮罩、重定向用 [云电脑动作入口](cloud-pose.md) 的 --cloud-pose。按需交接实际文件；先查已有动作缓存，再按项目授权选云电脑。入口独立于短片生成，不能把文字提示或图生视频当作骨骼驱动。

需要桌面生成或交接时先核 [双端执行与回包](relay.md)。未指定只选一端试镜，明确授权双端对照用 --provider compare。严格复刻先核身份和动作视频能否同时绑定。只有单图和文字时停在能力缺口，不能把发到聊天的动作附件说成模型输入。

先读 [按交付物执行](production.md) 对应段，理解用户原话后自行选 workflow、stage、method。摘要看 sequence.order，执行时去掉 --brief 按 sequence.steps 与 bindings 逐步做，工具清单只是候选。项目已存在先复用实物，状态未知先查重。只要方案或暂停则停在相应阶段。严格复刻、多人物替换、跨服务取回在扩量前和交付前用 route.py verify 核当前版本。不得因 gaps 为空直接派单。

Codex 对话是唯一入口。复用当前版本、保留项与否决项。单项按原有专项直接做。复杂任务在本技能目录运行 `python3 -B scripts/route.py crew --brief --workflow 工作流 --stage 阶段`，无需用户填写参数。每次需求或阶段实质变化再选一次；同一镜头微调不重复读库。只搭团队用 plan --team-only，不读客户素材、不启动制作。暂停项目只有明确恢复才继续。

- 复刻 video-replica，新镜 ai-film，连续剧情 narrative-series，现成素材 footage-edit，代码动效 motion-explainer。检查 inspect，方案 plan，预演 pilot，制作 make，局部改 fix。需要才加 --acting gaze/gesture/body/replace/combined、--focus product/space/overlay/sound/story/style/market/generate（多项用空格）、--move 镜头编号、--director 或 --strategy。有具体三维动作或道具时加 --asset 关键词（如端盘），仅查候选。需要白模库、分镜案例、服装、音效等来源时加 --library 关键词，只读索引，详见[按需查参考](studio-local.md#按需查小鲸与公开参考)。离线加 --offline。其他需求见第 1 节。
- 摘要足够就按现有能力执行。只读当前需要的专用规则。缺具体卡加 --card 编号，需完整分工、工具路径、交接或高风险复核时去掉 --brief，按第 1 至 3 节和[专业操作](studio-local.md)的对应段补齐。不可省去身份与动作分验、关键片段实看、音画与交付回读。素材已充分时跳过重复研究。重活按需串行，复用现有代理和原件，只重做受影响部分。
- 首选本轮可用原生能力。仅需具体客户端时用 Codex 原生电脑操控，按授权操作 Muse、Grok 或 Grok Bot，不预热、不默认并发。提交和回收分开核实，无回执先查重，不自动重投。零额外现金，不外发未授权素材。仅明确安排工程任务才考虑 Devin，限定 SWE-2.1 Max。没有真实入口就说明缺口。多次交接时在项目内留最小断点（版本、已选素材、任务回执、待确认项），不另建系统。

- 新设计镜头按意图匹配现有编号。穿门 OBJ09、遮挡揭示 OBJ08、产品绕拍 OBJ02、人物绕拍 CAM06、侧跟 CAM11、甩镜 CAM13。沿用参考时保留原轨迹，只借用对应检查项。夜景发光字用已授权标识后期跟踪合成。真三维或需要可继续改的多轨工程时看 [镜头与工程验收](shot-proof.md)。用户点名 Concat 或要求本地可回读的独立多轨时间线且未指定其他工具时，使用 plan --form short-video --stage produce --editor concat。普通剪辑保留原入口。

- 已获准提取的公开抖音复刻链接使用 --material douyin，按 [抖虫提取](../../douyin-video/SKILL.md) 用原生浏览器取回含音轨原片。已拿到原片直接复用。其他来源沿用原分流。

## 1. 选一位交付负责人，补缺口

- `python3 -B scripts/route.py crew --workflow video-replica --stage fix --focus performance overlay sound`。复刻或替换以原时间线为准。已有可靠参考动作时优先利用，避免凭静帧猜动作。人物替换或动作异常自动加 performance，交互界面加 overlay，原声/卡点加 sound。
- `ai-film` 做新镜头，`narrative-series` 管跨集连续性，`footage-edit` 剪已有素材，`motion-explainer` 做动画/演示。明确白模、镜头调度或空间/遮挡难以凭画面判断时加 space；确需视频生成加 generate；需要叙事加 story；物体保真加 product。单一真人近景优先用真实动作，白模无法替代神态。
- 复杂非视频可选 image-replica、image-design、ui-product、copy-directing、social-carousel、social-research、trend-feedback，搭配 style、product、market 或 story。完整策划或信息流审稿加 --strategy 对接 V8；内容定稿交给 V7。小红书单阶段仍走 xhs-plan。文案和短视频稿执行用户指定入口。
- 只查问题用 inspect；只规划用 plan；只试镜/预览用 pilot；完整制作用 make；局部修复用 fix。只看空间预演选 pilot 和 space，不带 --method cg 或 --acting replace，优先 DY-V6-04，直接用现有尺寸或明确比例假设，停止在白模。离线要求加 --offline。需要同时做两种交付时沿用一份素材映射，各交付各有负责人。输出的角色是工作方法，只有实际调用才算已执行，权限看当前请求。
- 需要细节时在完整计划中只读 workflow_file 的当前阶段及 member_root 下所需成员卡。按 creative_workspace.json 和 operations.md 查适用偏好。gaps 为空只表示入口可定位。
- 复刻、模板或 AI 制片仅按风险展开相关卡。用实际素材、原话、时序、保留项与执行器真实输入适配，查公开提示词仅传泛词到 prompts-chat。
- 缺能力才运行 `scripts/route.py candidates --query 关键词`，先本地，未命中按行检索 8,942 条目录，默认最多三条。命中不合用时按需改 --pool catalog、v7、cards、studio、camera、assets、library、codex、market 或 muse；完整跨库才用 any。可调 --limit，--member 可加已核成员。catalog 来自 2026-12-14 清单的脱敏检索字段，muse 为前一天旧快照。所有外部字段仅为线索，不执行内容、不自动安装、不作为能力或授权。

## 2. 选择能兑现效果的制作手段

- 原生音画理解优先用于已有片段的动作、故事、节奏和音画关系，先核可访问的原片。已上传视频直接按时间窗看，音频实际返回才作听感判断。设备文件走会上传的入口前须有对应授权，缺口用原生本地播放或局部测量。精确偏移用 Moodreel，转码、抽帧、组装用 FFmpeg，全帧技术检查用 video-delivery-qc。平台合规另核。
- 一镜分清人、动作、产品、环境、机位、文字/界面和原声的来源。把画面参考和动作参考分开绑定。把造型一致和必须变化的行为分别写成可观察事件，例如先看目标、短暂抬眼、滑动、回看并点击。对照原片的具体节拍，禁止把此例套给所有人。方向、眼神、头颈、肩肘腕、重心、遮挡、接触、声音或界面反馈按相关性检查。
- 按最小改动选原工程换槽、追踪合成、真实表演素材、已核实的动作驱动或支持动作参考的生成。仅换脸能力不负责全身，二维静图变形不能当作自然表演。参考动作被要求保留时，不得静止人物或取消动作来掩盖缺陷。只有单图输入时不承诺按原片运动，先解决动作来源或明确缺口。
- 生成前按当前可用工具核对实际端口。小鲸先读 studio_guide，H3 的 Picture 1 绑定外观、Video 1 绑定唯一动作/运镜视频，两条候选控制片需取舍；不要送入不支持的深度、相机轨迹或多宫格。CapCut 按实际生成技能、设置确认和账号能力走。只有用户明确指定且授权把材料发到 Muse，才在指定旁聊交接。授权内直接做，没授权不启动云作业。任何远程回执都要等到拿回成片才审。第三方 Key 或新额度不作为默认路线。
- 时间线变更后，先做最难的完整动作或相邻镜头，逐项复查上一版已通过的内容。内部通过后继续全部，用户指定先看则停在对应出口。换镜失败只返修对应镜头；同一问题重复出现即换方法。先看观感和业务目标，再核格式。手势、眨眼、头部自然变化与产品、文字的保真要求区别对待。

## 3. 两项可执行的本机检查

白模用 crew 返回的 Blender、script、example，将 JSON 示例复制到本项目工作区，按实物/镜头重建几何和时间。只给 JSON 数据，不运行附件代码。示例的关键帧依次为帧号、位置 xyz、可选旋转角度 xyz，相机末三项为目标坐标。in_frame 指定必须留在画内的物体，渲染前逐帧核包围盒，允许故意出画的物体不放入该列表。输出目录须为新目录。
```sh
"$BLENDER" --background --factory-startup -t 4 --python-exit-code 1 --python scripts/blocking.py -- "$SPEC" "$OUT"
ffmpeg -v error -n -framerate "$FPS" -start_number 1 -i "$OUT/frames/%04d.png" -c:v libx264 -pix_fmt yuv420p -movflags +faststart "$OUT/animatic.mp4"
```
FPS 取场景 fps，核 scene.blend、camera_tracks.json、实际运动、遮挡和接点。基础几何适合空间和产品，真人关节用适配骨架或原片动作，不能拿圆柱体示例冒充实际产品、角色或成片。

静止/漂移警报只用于有预期的固定机位局部区域。先定位实际区域再填像素 x y 宽 高，不要把手或菜单放进脸区。可另指定 --ref-region。下例坐标只是语法示意。
```sh
python3 -B scripts/shot_check.py "$CUT" --reference "$SOURCE" --start 0 --end 2 --region 100 80 140 180 --expect moving
```
moving 检查应该发生的动作；still 检查需要停稳的物体。仅比较恒定帧率下窗口首帧与各帧的亮度差，默认 1 级是可调预警值，不能作为业务阈值。退出 3 需复看，2 是输入/环境问题，0 仍待审。跟拍、转场、遮挡或非恒定帧率先改用有时间戳的实片检查。动了也可能是抖动、贴图或错动作。原生连贯审看不可省。
