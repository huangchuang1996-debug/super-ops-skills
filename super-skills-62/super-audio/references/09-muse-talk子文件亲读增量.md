# muse-talk 子文件亲读增量（super-audio references/09，第二轮）

> 来源亲读（2026-12-31 克隆快照 `9b0f4bf`）：nyosegawa/muse-talk skills/muse-talk/SKILL.md+references 4 件（faces/skin/space/voice）全文，scripts 4 件与 template 核心只读接口，README 五语许可证段。代码 Apache-2.0（LICENSE 原文 Version 2.0，含专利授权与保留声明要求）；语音/识别模型各有许可证逐个登记见 §4，商用前逐项核未核不用。非官方项目；不装本体、不下载模型（1.6–1.7GB）、不建空间。第一轮 references/07 已有十表情句级同步/降级/诚实线，本文件只补子文件参数。

## 1. 语言与引擎路由表（立项评估先定语言）
| 角色语言 | 说（VM 内） | 迟到句 | 听（浏览器内） | 首次下载 |
|---|---|---|---|---|
| ja | irodori-cpu | 备用声 chibi-tts（mio/yamato 二选一，默认 mio，声线像另一人须明示） | chibi-asr | 18MB |
| en/zh-Hans/ko/es | koneko-cpu | 先显文字、声到再播 | Moonshine | es/zh 36MB、en 49MB、ko 76MB |

中文角色走 koneko-cpu=Kitten-TTS 2 模型，商用条件未核不用（§4）；koneko 所有情绪同声读，irodori 可按情绪设 styleByEmotion 指令——中文虚拟店员若要情绪声线，此路线不满足，明说不 oversell。
架构机制：页面 talk 动作 spawnTask 另起 agent（非当前对话），prompt 携带角色设定+近几轮+记忆；agent 先 saveReply 逐句（每句一情绪标签）再跑 speak-reply 写 shared/voice/turn-<id>-<n>.wav，页面文件落地即读逐句播；privileged handler 每次冷启且够不到 127.0.0.1 故不能自己发声（日语备用声在 handler 内读本地模型）。语音文件保留一天自动清旧。VM 重启停语音服务，闲置 10 分钟后开空间起小任务预热约 20s，期间日语备用声/其他语言先文字。双语言双角色同 VM 内存只容一引擎，切换停旧启新首句延迟。
character.json 字段：language/name/title/userName/firstPerson/persona/speakingStyle/greeting/voice（ja: irodori.voiceFile+chibi.voice+styleByEmotion；其他: koneko.voiceFile）/install.repoDir/install.spaceDir；人读字段用角色语言写。记忆经 remember/listMemories/forget 动作，角色在空间内不能执行任务查资料，人格靠注入设定+近期对话。

## 2. 表情子文件参数
十表情文件全须存在：neutral/happy/laugh/shy/surprised/sad/angry/thinking/troubled/sleepy，产物 512px webp 圆形图标，源图存 faces-src 备单张重做。底图 neutral 先行给用户确认（其余九张全抄它）：参考图+文字特征双写（模型保特征更好）、正脸胸上构图头居中、平静闭口微笑至多、纯色平背景无渐变描边道具文字水印；无图出 2–3 候选选定再继续；生成尺寸/构图偏差只要脸完整可接受。九表情只改表情槽位：happy 微张口弯眼轻腮红/laugh 闭眼上弧大笑/shy 强腮红视线侧移闭口小笑/surprised 睁大眼挑眉小 o 嘴/sad 眉心上抬眼低含泪不落泪嘴角下/angry 嘟嘴眉向中心斜腮微鼓小皱眉/thinking 眼上侧看单眉微挑嘴偏一侧/troubled 眉抬聚弱笑眼低/sleepy 半闭眼眉松小哈欠；同框同头位大小同发型饰品衣服同背景同画风，禁文字符号汗滴特效道具。逐张看：角色变/出文字特效/头移位变大重做，小移位靠裁切修正。裁切：底图叠网格读方框（发顶到下巴下、脸居中），十张同框 x,y,size 裁，拼 sheet 检查，单张偏高偏大单独框，嘴下巴被切放大框；sheet 给用户确认，不满意单张重做同框裁。十脸同页叠放切换显隐，换 src 会闪烁不用。

## 3. 声音/空间/皮肤子文件参数
声音制作：录音须本人或已同意者（模型许可证禁未同意模仿，拒绝代做）；日语录音或文字描述候选（candidates 出候选文件用户选，agent 听不见不代选），选定存 voice.gguf+notes 登记；其他语言录音 10–20s WAV+准确逐字稿（录音语言可异于角色语言），文字设计声须先经 irodori 出声再录一句转 koneko 克隆（prompt-seconds 10），中文角色非中文录音须加中文朗读模式参数否则听不懂；试听两句（喜悦/平静）用户确认。引擎体积：irodori 约 1.7GB、koneko 约 1.6GB、克隆另加 0.6GB、文字设计声再加 irodori 1.7GB；样例角色五语声线现成可跳制作。启动 speak-reply --config character.json --setup 预热（约 15s），声线文件变更自动重启服务、--setup 立即重启免首句等。故障表：无回复查 task 与 saveReply 重试一次；总备用声/无声查 status.json 与 serve.log 重跑 setup 或声线文件移位；仅首句备用声为预热未完；备用声慢为本地模型缺失走 fetch；页面自刷新为 agent 动作误调 invalidateQueries；无麦克风按钮为屏幕不支持打字仍可；双语角色首句迟为引擎切换。
空间搭建登记（不建）：core 与 user 文件分界（core 更新覆盖、character.json 与 faces/skin 为用户文件不覆盖）；依赖 chibi-runtime 0.4.0+onnxruntime-web 1.31.1 无论语言都加，handler 按文件 URL 导入 tts 模块（打包丢 wasm）；build 规则 schema 写在 contract 内、input 带字段 props、ears worker 单独打包、agent 动作不 invalidate 页面轮询。更新流程：先拉新版、非日语重跑 fetch-koneko（首版声哑、旧目录 0.3GB 可删）、只覆 core 清单、skin 改过先问、删模板已无文件、重建+scripts 变过重跑 setup；旧 character.json 无 language 按日语、无 koneko 声线保持纯文字待制声。
皮肤接口登记：skin 只改外观 core 不动（改 core 坏回复且更新覆盖）；useTalk 给 mood/emotion/line/turns/voiceSource/notice/needsTap 等，talk.load 挂载调一次、send/unlock 须用户手势触发才许出声、needsTap 显按钮；audioLevel 每帧读做声浪动效；页面词取 text 多语表、无声时不显声音相关、备用声时明示 voiceSource；脸位不随句长移、消息浮层不占流；PC 无麦无剪贴板不依赖（麦钮按 micSupport 显、复制改显文字自选）；根 fixed inset 0 防宿主内边距顶出、手机约 390px 宽查溢出与键盘安全区；背景图生图无人物无文字中部低细节留脸与气泡，昼昏夜横竖各一 webp<100KB 本地导入不外链。
脚本接口（只读未运行）：faces.py grid/crop（--box x,y,size 或 NAME=x,y,size、--out、images 多张，依赖 Pillow）；fetch-chibi.py <space> 按固定 revision/大小/哈希下备用声模型约 10MB（无本地模型每句远程取约 8s）；fetch-koneko.py [--clone] 下最新 release 校验 SHA256SUMS 后跑其 setup 取模型；speak-reply.py --config 必填/--setup/--turn/--seg 情绪:句子可多次，本地端口服务、原子写 wav、status.json、清一天前旧声。风险：fetch 类脚本联网下载并执行下游 setup，立项批准前不运行。

## 4. 模型许可证逐个登记（商用闸）
| 组件 | 用途 | 许可证口径（据仓内 README/代码注释，2026-12-31） | 本队口径 |
|---|---|---|---|
| muse-talk 代码 | 空间/技能 | Apache-2.0 | 可借机制，保留声明 |
| Irodori-TTS（irodori-cpu 模型） | 日语发声/文字设计声 | 自有许可证，仓内未附原文 | 商用前核原文 |
| Kitten-TTS 2（koneko-cpu 模型） | 非日语发声（含中文） | 对商用设条件（仓内明示，链接 HF LICENSE.md） | 未核条件不用，中文店员路线先核此项 |
| chibi-tts / chibi-yomi | 日语备用声 | 自有许可证，仓内未附原文 | 商用前核原文 |
| chibi-asr / chibi-runtime | 日语识别/运行时 | 自有许可证，仓内未附原文 | 商用前核原文 |
| Moonshine 识别模型 | 非日语识别 | 多数 MIT，韩语模型 Moonshine Community License 对商用设条件（代码注释明示，固定 revision 取文件） | 韩语不用或先核，余语核版本 |
| onnxruntime-web | 浏览器推理 | 仓内未登记 | 立项时核 |
| 样例角色声线/表情 | 示例资产 | 录音为合成声非真人（examples README 明示），资产授权仓内未单独声明 | 不直接商用样例形象声线 |

共同红线：未经同意不模仿他人声音（模型许可证与本队授权闸双重）；虚拟店员明示 AI 身份不冒充真人员工；无口型同步不宣称数字人播报。
