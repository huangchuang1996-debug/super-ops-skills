# kira 新面孔生成与动效子文件增量（super-video-gen references/27）

> E 组第二轮补透，2026-12-31。承接 23 号（Wan2.2/Motion 选型），本文件补子文件级参数槽位、档位与许可钉死、Motion+ 价格钉死。只登记不运行：不装本体、不下载权重、不配凭据、不花钱。命令均为槽位登记，执行须另行批准硬件/费用。入口不变，SKILL.md 本轮不改。

## 1. Wan2.2（Wan-Video/Wan2.2）档位钉死

亲读：仓库根目录清单（assets/examples/tests/wan、INSTALL.md、LICENSE.txt、generate.py、requirements.txt、requirements_animate.txt、requirements_s2v.txt、pyproject.toml）、README 全文、LICENSE.txt 全文（Apache License Version 2.0, January 2004 标准文本）。

### 1.1 五档全表（README Model Download 表原文口径）

| 档位 | 任务 | 分辨率 | 结构 | 官方单卡显存口径（README 命令注） | 权重许可 |
|---|---|---|---|---|---|
| T2V-A14B | 文生视频 | 480P & 720P | MoE 双专家，各约 14B，总 27B、每步激活 14B | 至少 80GB | Apache-2.0 |
| I2V-A14B | 图生视频 | 480P & 720P | MoE 双专家，同上 | 至少 80GB | Apache-2.0 |
| TI2V-5B | 文/图生一体 | 720P，24fps；720P 尺寸为 1280*704 或 704*1280 | 5B dense + Wan2.2-VAE（压缩 16×16×4，即 T×H×W 4×16×16，加 patchify 后 4×32×32） | 至少 24GB（例 RTX 4090），带 offload 三件套 | Apache-2.0 |
| S2V-14B | 语音驱动（图+音频，可选 pose_video） | 480P & 720P，示例 size 1024*704 | 14B | 至少 80GB | Apache-2.0 |
| Animate-14B | 角色动画 animation / 替换 replacement | 预处理 resolution_area 示例 1280 720 | 14B，须先预处理 | README 未给单卡显存数，未核 | Apache-2.0 |

许可钉死依据：README「License Agreement」原文大意——本仓模型以 Apache 2.0 许可，官方称对生成内容不主张权利，使用者对合规负全责（不得违法、伤人、散布个人信息、误信息、针对弱势群体）；LICENSE.txt 为 Apache-2.0 标准全文。五档在 README 同表同许可段下，未见分档例外。注意：Animate 预处理涉及第三方组件（如 --use_flux 槽位），其权重/许可不在本仓 Apache 段内，属未核，见 §4。

### 1.2 MoE 机制（验收分工的依据）

- 高噪声专家管早期去噪（整体布局），低噪声专家管后期（细节精修）；切换点由信噪比 SNR 决定：t 大、噪声高、SNR 最小阶段用高噪声专家，阈值 t_moe 对应 SNR_min 的一半，t 小于 t_moe 后切低噪声专家。
- 验收含义（承 23 号并细化）：布局漂移查高噪声段问题（提示词构图/首帧），细节糊查低噪声段问题（步数/引导/分辨率），两类失败分开登记，不混调一个参数。
- TI2V-5B 无 MoE 双专家，单 dense 模型；官方称无特殊优化时单消费级卡 5 秒 720P 在 9 分钟内（README Introduction 原文口径，属官方自测，未实测复核）。

### 1.3 命令槽位表（只登记，不运行）

| 槽位 | 取值/说明 | 六店登记要求 |
|---|---|---|
| --task | t2v-A14B / i2v-A14B / ti2v-5B / s2v-14B / animate-14B | 与 ckpt_dir 档位必须同名对应，错配即返工 |
| --size | A14B 示例 1280*720；TI2V-5B 1280*704 或 704*1280；S2V 示例 1024*704。I2V/TI2V/S2V 的 size 表面积，宽高比跟输入图 | 竖屏先定 704*1280 再出图，不事后裁主体 |
| --ckpt_dir | 本地权重目录（HF Wan-AI/* 或 ModelScope Wan-AI/* 下载，下载动作本轮不做） | 登记档位+来源+版本日期，换版重验小样 |
| --image | I2V/TI2V/S2V 首帧/参考图；TI2V 给了 image 即图生、不给即文生 | 菜品/门店用实拍首帧锁身份 |
| --prompt | 运动与镜头描述；I2V 可无 prompt 靠提示词扩展从图生成 | 提示词定稿存档，不口头改 |
| --offload_model True / --convert_model_dtype / --t5_cpu | 省显存三件套；80GB 卡可去掉加速（TI2V 注） | OOM 先加三件套再降档，不先降分辨率蒙混 |
| --dit_fsdp / --t5_fsdp / --ulysses_size 8 | 多卡 FSDP+DeepSpeed Ulysses，torchrun --nproc_per_node=8 | 单卡环境不填，填了即配置错误 |
| --use_prompt_extend / --prompt_extend_method dashscope 或 local_qwen / --prompt_extend_model / --prompt_extend_target_lang | 提示词扩展：DashScope API（需 DASH_API_KEY，付费/凭据，默认禁用）或本地 Qwen（T2V 用 Qwen2.5-14B/7B/3B-Instruct，I2V 用 Qwen2.5-VL-7B/3B-Instruct，越大越吃显存） | 默认不用扩展或用本地小模型；DashScope 路径须机主批凭据与费用，未批不填 key |
| S2V 专属：--audio / --num_clip / --pose_video / --enable_tts / --tts_prompt_audio / --tts_prompt_text / --tts_text | 不设 num_clip 时时长随音频自动；pose_video 做姿态驱动；TTS 走 CosyVoice（另装 requirements_s2v.txt） | 数字人口播优先现有链；S2V 只登记，启用须单独评估肖像与声音授权 |
| Animate 专属：preprocess_data.py 的 --ckpt_path/--video_path/--refer_path/--save_path/--resolution_area/--retarget_flag/--use_flux（animation）与 --iterations/--k/--w_len/--h_len/--replace_flag（replacement）；generate 的 --src_root_path/--refert_num/--replace_flag/--use_relighting_lora | 两段式：先预处理出 process_results，再生成；官方提醒 Animate 不建议用 Wan2.2 训练的 LoRA，权重变化可致异常 | 真人替换默认不做；确需走授权+AI 标识红线，预处理第三方组件许可先核 |

未亲读 generate.py 源码全文：帧数/步数/引导/种子等槽位名未在本轮原文核实，不凭第三方说法填默认值。路线：获批装机时先读 generate.py 的 argparse 与 wan/configs 下各档配置再钉参数表，本文件只登记 README 已明示槽位。

### 1.4 输入输出与失败返工

- 输入：文本提示词 / 首帧图 / 音频（S2V）/ 参考图+驱动视频（Animate）。输出：视频文件（无原生音频档位另配音轨，S2V 除外）。
- 失败分型：①OOM→加 offload 三件套→仍 OOM 降档（A14B→TI2V-5B）或报批硬件；②布局漂移→改提示词构图/换首帧，不加步数；③细节糊/字牌变形→查分辨率与档位，招牌字不靠生成、后期贴字；④时长/帧率不合→TI2V 固定 24fps 口径先核，剪辑侧变速须登记；⑤Animate 预处理失败→查 process_results 是否齐全，不跳过预处理直跑。
- 六店适用：苏杭汇/江南公社/海屿季/芝小官菜品动态与门店氛围批量小样优先 TI2V-5B 评估位（24GB 门槛仍须硬件批准）；PARTYKING 场景氛围同理。A14B/S2V/Animate 均为 80GB 级或真人相关，只登记不排期。

## 2. Motion（motiondivision/motion）与 Motion+ 价格钉死

亲读：仓库根目录清单（packages、LICENSE.md、README.md、CHANGELOG.md 等）、README 全文、官方 motion.dev/plus 全文。LICENSE.md 原文未逐字打开，许可依据为仓库 License 标签 MIT + README「Motion is MIT licensed」一句，登记为半钉死（见 §4）。

### 2.1 MIT 核心（可用位）

- 包名：React/JavaScript 用 motion（React 导入 motion/react，Framer Motion 改名迁移点），Vue 用 motion-v，JS 用 animate 入口。
- 能力（README 原文）：混合 JS+原生浏览器 API、120fps/GPU 加速宣称、手势/弹簧/布局过渡/滚动联动/时间线、TypeScript、tree-shakable。
- 免费 AI 面（README 原文）：npx motion-ai 装免费 MIT 的 /motion skill 并配 MCP；MCP server 免费无账号；llms.txt 索引文档、Motion+ 页标注付费。边界：外部接入面未批准不装不接，口径同 23 号。

### 2.2 Motion+ 价格钉死（官方 motion.dev/plus，2026-12-31 亲读）

| 项 | 官方口径 |
|---|---|
| Personal | 一次性付费、单开发者、终身更新；页面结构化数据 Price: 399 USD（正文价格位被脚本渲染遮挡，399 来自该页 JSON-LD Product.offers，登记时注明来源层级） |
| Business | 团队 2 人起，按席位年付；官方页未在静态文本给出每席价格，未核 |
| 包含 | 580+ 示例源码（README 口径 450+ examples，两处计数不同，登记并存不取一）、110+ 教程、Motion UI 50 sections、Premium APIs（Cursor/Ticker/Carousel/AnimateNumber/Typewriter/ScrambleText/splitText 等）、AI Kit、Motion Studio 可视编辑（免费版可编辑，Apply/Edit with local agent 为付费）、私有 Discord/GitHub、抢先体验 |
| 商用条款 | 官方 FAQ：可用于客户与商用项目；多数 Motion+ API/示例为 MIT、入站即归己；少数 API（如 FX）受 Motion+ Licence 约束，可用不可再分发/移植/仿制；转售 Motion+ 能力的产品需 Builder's Licence（价格未核） |
| 退款/折扣 | 14 天内且未关联 GitHub、未访问源码可全额退款；学生/PPP 折扣凭证明邮件申请 |
| 团队席位附带 | Motion Cloud（含 Ultramotion、Performance Guard）；Personal 许可被团队使用可被撤销 |

结论：本队只用 MIT 核心；Motion+ 399 USD 一次性（Personal）仅登记，购买须机主批。注意 Personal 是单开发者许可，团队共用有被撤销风险，不得以个人档充团队档。

### 2.3 参数槽位（机制登记）

| 槽位 | 说明 | 纪律 |
|---|---|---|
| animate 目标值（如 x） | 声明式目标状态 | 与 17 号动效规矩人格卡对表 |
| spring stiffness/damping/mass | 弹簧物理 | 同品牌页一套弹簧家族，Premium 高阻尼无过冲 |
| layout | 布局变化自动补间 | 图片先定尺寸防 CLS，列表重排/卡片展开适用 |
| gestures drag/tap/hover | 手势 | 抽奖/转盘结果预定、动画演过程，不用自由物理定结果 |
| scroll-linked | 滚动联动 | 长页菜单/活动页用，reduced-motion 必降级 |
| timeline | 时间线编排 | 复杂编排与逐帧 seek 出视频仍归 GSAP（16 号） |

失败返工：导入路径未迁（framer-motion 残留）→全局替换后验行为；布局抖动→锁尺寸；弹簧过冲与品牌人格不符→回 17 号卡调 damping；误用 Motion+ API（Cursor/Ticker 等）→换 MIT 核心实现或报批购买，不留未授权代码。

## 3. 六店落点速查

| 店 | Wan2.2 | Motion |
|---|---|---|
| 苏杭汇/江南公社/海屿季/芝小官 | 菜品图生动态小样（TI2V-5B 评估位，硬件另批） | 菜单/团单 H5、活动页组件动效（MIT 核心） |
| PARTYKING 星悦里/钜潮荟 | 场馆氛围动态登记，不排 A14B | 预约/活动页布局与手势动效（MIT 核心） |

## 4. 未核项与路线

- Wan generate.py/wan/configs 参数默认值（帧数/步数/引导/种子槽位名）：未亲读源码，获批装机时读 argparse+configs 钉死。
- Animate 预处理第三方组件（--use_flux 等）权重与许可：不在本仓 Apache 段内，启用前逐件核。
- Motion LICENSE.md 原文逐字：本轮只核仓库标签+README 句，装机时打开 LICENSE.md 复核版权主体行。
- Motion+ Business 每席年价、Builder's Licence 价格：官方静态页未给，购买前在 motion.dev/plus 交互页或邮件询价核实，不估价。
- Wan 官方效率表（不同 GPU 总时长/峰值显存）为图片表，本轮未逐格转录，选硬件时回 README 原图核。

## 积木来源

- Wan-Video/Wan2.2（Apache-2.0）：2026-12-31 亲读根目录、README 全文、LICENSE.txt 全文，摘档位/槽位/许可重写，未下载权重、未运行。
- motiondivision/motion（MIT）+ motion.dev/plus：2026-12-31 亲读 README 全文与官方价格页全文，摘许可/价格/槽位重写，未安装、未购买。
