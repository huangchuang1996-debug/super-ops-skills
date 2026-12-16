# Changelog — 版本变更日志

当前版本 **0.36.7（2026-09-30）**，与 `SKILL.md` 一致。本文件只记现行状态、仍有效的规则与版本索引；每版的动机、改动清单、验证记录与迁移细节保存在文末的三个归档文件中。实质改动随 commit 更新本文件的现行状态与版本索引、同步 `SKILL.md` 版本号，完整条目（格式 `## [X.Y.Z] — YYYY-MM-DD`，含新增/修改/删除、影响分析、迁移指南）写入对应归档文件。

## 现行形态

- **定位**：AI 视频前期策划引擎，产出 Creative Package（剧本 + 分镜 + 美术 + 提示词）供下游工具制作；不做实际渲染。通用 Agent Skills 定位（适配任何 AI Agent，Hermes 仅示例）。MIT © 2026 Jiang Yong Luo（`LICENSE`，0.36.2）。
- **管线**：default 为 8 阶段 + 1 预留——需求沟通 → 内容梳理 → 视觉开发 →（3.5 条件性风格定样）→ 脚本 → 声音方向 → 分镜 → 组装调优 → 7.5 模型编译 → 8 下游工具引导（预留未建，仅引导不执行）。fast-track 合并阶段 2+3+4 一稿过、跳过多轮审核，且不含 Phase 7.5。每阶段角色产出后 Director 审核，修改 ≤2 轮；审核分 CRITICAL / SUGGESTION / NITPICK，NITPICK 不消耗 loop 配额，CRITICAL 两轮未修 REJECT，SUGGESTION 两轮未修 APPROVE with conditions（0.29.0）。
- **确认门禁**：Phase 7 的 HTML storyboard 是唯一最终确认关卡（确认/就地修改/定向重生成/完整回退 + 30s 默认通过）；导出（分镜技术表 Excel / 文学剧本 HTML / 视频封面）在门禁通过后才显式询问格式，门禁中已生成的 storyboard HTML 不重复导出（0.30.1、0.30.2）。封面在门禁后由用户显式选择生成，数据取 `project.*` / `visual_dev.*` / `storyboard[]`，不依赖 `model_compilation`，零费用，建议发布前生成（0.30.3）。
- **阶段门禁脚本**：`metadata/phase_gates.yaml` 声明 Phase 2–7 的审批链、必填与软提醒；`python scripts/validate_state.py --input <project-state.json> --phase <2-7>` 纯读检查，输出 BLOCKERS / WARNINGS / INFO，退出码 0=PASS、1=BLOCKED（0.9.0）。Phase 7 另有两项非阻塞软检查：资产登记（枚举/前缀/canonical 唯一，0.33.0）与字幕绑定（panel_id 悬挂、未绑定计数，0.36.1）；Phase 3 对 weight≥0.8 却未被 characters 引用的角色参考图发 WARNING（0.31.0）。
- **角色与场景**：6 个角色文档（director / writer / dp / art-director / vfx / sound-designer）+ Model Compiler；4 个场景文档（studio-ad / product-demo / sci-fi / logo-animation）+ custom 通用流程。场景参数（灯光/情绪曲线/音效密度/视觉策略 7 维）自包含在场景文档，角色文档只引用；新增场景 = 建 `references/scenes/<type>.md` + 在 `SKILL.md` 路由树加一行，`SCENE_TYPES` 以路由树为唯一权威源由 `build_index.py` 解析（0.26.0、0.26.1）。Agent Prompt 只声明 WHAT（读什么、参考哪节），HOW 细节下沉到各角色技法子节；字段改动先从 `metadata/fields.yaml` 声明消费者（0.26.3）。
- **SKILL.md 无字符上限**：≤3,000 字符的路由器限额已于 2026-09-28 按用户指示取消，效果优先（0.31.0）。

## 数据模型（Project State）

`assets/schemas/project-state.json` 是所有角色的唯一共享接口，`metadata/fields.yaml` 登记字段的消费者与阶段。现行要点：

- **角色身份层**：`script.character_bible[]`（identity + voice）由 Writer 在 Phase 2 产出，为权威源；Art Director 将其翻译为视觉，Writer Phase 4 与 Sound Phase 5 读 bible，不再从 visual_profile 逆推。identity 泛化时 Director 不得 approve Phase 2（0.27.0、0.27.1）。`director_notes.has_characters` 三态（bool/null）由管线 Phase 1 提取，不进 Director Prompt。
- **场景搭建**：`visual_dev.scene_composition[]` 为 Phase 3 通用产出（前/中/远景、核心道具、视觉重心、深度策略）；`world_building` 是其上的 sci-fi 叠加层（0.26.1）。
- **反主观化**：色调方案带 `visual_cause`，把情绪标签翻译为光的方向/色温/强度/大气效果等视觉参数；`visual_cause` 是附加字段，不替代 mood（0.29.0）。
- **参考图与资产**：顶层 `file_registry` 是全管线参考图注册表，参考图经 file_id 全链引用、不转述内容。条目可带 `asset` 三键——`asset_type`（character / product / key_shot / prop 预留）、`asset_id`（`char_` / `prod_` / `shot_` / `prop_` 前缀）、`is_canonical`（每资产至多 1，用户原照优先于生成图）；Phase 3.5 有资产生成门禁，先出候选清单由用户决定是否生成及范围（0.31.0、0.33.0）。权威规则在 `references/reference-image-over-text.md`。
- **生图路由**：顶层 `image_gen` 记录用户先选的生图模型（自由字符串，不设 enum，不锁厂商）；`storyboard[].refs_used` 记录 panel 生成输入溯源，`model_compilation.shots[].panel_id` 是 first_frame_ref 解析键。适配中枢 `references/image-gen-routing.md`：Seedream 已实测钉定，ComfyUI 为归纳稿未实测，未适配模型读其官方文档（0.32.0）。
- **字幕**：顶层 `subtitles[]` 与分镜解耦，panel 为主挂载、scene 兼容；属性最小集 serif/sans、bottom/top/center、zh/en/bilingual；文案默认由 dialogue 派生。编译产出 `model_compilation.subtitles[]` 烧录 spec；**字幕不进 video prompt**；SRT 导出为后续可选（0.34.0）。
- **音频**：顶层 `audio_gen` 记录路线（R1 native / R2 external / R3 none / R4 mixed，Phase 5 末尾询问）与 music/voice/sfx brief；`sound.narration` 为 8 参数对象；`asset_type` 含 `audio`。执行边界是只编译指令、编译后询问引导，不代执行；含商用授权提示。适配见 `references/audio-gen-routing.md`（0.35.0、0.35.1）。
- **枚举与命名**：`storyboard[].layout` 含 extreme-wide / extreme-close-up / medium-close-up（生成门禁只依赖 wide / establishing，0.36.0）；`vfx.transitions[].to_scene` 可为 null（收官转场）；现行命名为 `structure`（非 narrative_structure）、`scene_title` / `location`、`palette` / `style_refs` / `characters`、`key_props`（非 core_props），`wardrobe.color_palette` 子字段保留（0.30.4、0.32.1）。

## 模型编译与外部适配

- **Phase 7.5 Model Compiler**（`references/model-compiler.md`）：把 Creative Package 编译为模型调用指令——六段式 prompt、双层术语翻译、character/product/graphic 三套 5 槽分配、稀疏输入处理、Narrative Anchor 保留、GOOD/DEGRADED/INSUFFICIENT 质量标记（INSUFFICIENT 暂停等用户确认）、干跑清单；已适配 Seedance 2.0。编译器只读，不改上游数据、不发网络请求；模型在 Phase 7 子步骤 6.5 先选，编译后导出编译预览 HTML 供用户二次确认；`prompt_trace` 存主 JSON（0.30.0、0.31.0）。
- **Seedream / arkcli 实测钉定（2026-09-29，Windows，arkcli v1.0.1）**：参考图通道用 `--input 'ref:file://D:/<正斜杠路径>'`（两斜杠 + 盘符，单/双参考均通）；`@路径` 全系报错（invalid port，未修复）、三斜杠 `file:///` 与 `data:` 均不通。Seedream 4.5 `--size` 下限约 3.69M px，多参考可用，输出固定名 `ark-gen.jpeg` 须改名，「AI生成」水印不可去。dry-run 的 `validated: true` 不代表真能跑，以真实运行为准；`arkcli docs *` 需配置 ARK_DOCS_MCP_URL。视频侧本地通道未实测（0.32.0、0.32.1）。
- **音频适配未实测**（参数按官方文档回填，专项试跑后才升级）：MiniMax Music 3.0 端点 `POST https://api.minimax.cn/v1/music_generation`；注意 2026-08-20 起其付费接口不对新用户开放、免费接口停止，替代为 MiniMax Audio 产品或开源 `MiniMax-Music3`。配音为火山 DoubaoVoice `seed-audio-1.0`，端点 `POST https://openspeech.bytedance.com/api/v3/tts/create`，`X-Api-Key` 鉴权，单次 ≤120s，支持词级时间戳字幕（0.35.1）。
- **免版权图源**（`references/free-image-sources.md`）：Wikimedia Commons 免 key → Unsplash/Pexels/Pixabay 会话级 key → 兜底请用户补充；须标注来源并下载本地化（0.31.0）。
- **下游与工具矩阵**：`references/downstream-integration.md`（合成/视频/图片/音频/封面五类 + 选择指南）、`references/media/tool-matrix.md`、`references/media/image-gen-guide.md`、`references/media/character-consistency.md`（6 种一致性策略 + 诚实能力边界）、`references/meta/verification-checklist.md`（三级交付验证）。

## 参考视频拆解与案例库

- **拆解管线**（default.md Phase 1 步骤 2.5）：用户给参考视频（本地文件或可下载 URL）时逐镜头拆为拉片表 → 用户校准 → 聚合技法摘要写入 Project State；6 个条件性聚合维度 narrative / cinematography / color+scene / character / sound / vfx，与拉片表字段 1:1。下载失败告警并问替代方案，不降级、不猜测。校准顺序固定：先拉片表、用户确认、再批量抽帧、vision 逐张验证（0.28.0）。
- **自动拆解不可靠**：LJZ-COFFEE 拉片中 vision 纠正 video_analyze 6 处误识，PUDONG-CAT 纠正 9/28（32%，含 3 处地标完全误认）；纠正项以 ★ 标注入拉片表单元格（明细见归档 0.28.0）。另：video_analyze 对 H.264 可用，av1 编码导致 400/413；YouTube 下载可用 android client 绕过 bot 检测；1 分钟内配对短片可合并为一个案例提取共性公式（0.19.0）。
- **案例库 38 个**，每案 YAML frontmatter 为数据源，`scripts/build_index.py` 自动生成 `references/cases/INDEX.md` 全部交叉引用表（`--check` / `--write` / `--diff`，含命名不一致、重复 ID、缺字段与场景类型硬校验）；**禁止手动编辑 INDEX.md**。新增案例按 `_TEMPLATE.md` 写 frontmatter 后跑 `--check && --write`（0.25.0、0.25.1）。文件清单用 `scripts/inventory.py`、死链用 `build_index.py --check --deps`（0.26.0）。技法相似警告约 180 条维持现状，多为跨角色通用词误报。
- **案例清单**：BR2049、APPLE-WH、NIKE-YCS、APPLE-DB、COSMOS-L、WKW-ML、WANDERING-E、PACIFIC-RIM、OLDSPICE-MAN、JOHNLEWIS-PENGUIN、SONY-BALLS、VOLVO-SPLIT、HONDA-COG、GUINNESS-SURFER、APPLE-1984、IKEA-LAMP、OKGO-TOM、PIPER、KOYAANISQATSI、LOUVRE-MAP、LJZ-COFFEE、VOLCENGINE-FL、BJIFF-SWIFT、PUDONG-CAT、IPHONE17PRO、MACBOOK-NEO、IPHONE-AIR、IPAD-AIR-M4、APPLE-FLASH、APPLE-EDUCATION、APPLE-EVENT-HIGHLIGHTS、MACHINE-HALLUCINATION、ACHROMA、NIO-10TH-LOGO、CHANEL-NO5-FILM、COCA-COLA-HAPPINESS-FACTORY、APPLE-EVENT-LOGO、PIXAR-LOGO。其中 LJZ-COFFEE（14 镜）与 PUDONG-CAT（28 镜）带逐镜头拉片附录，分镜帧在 `references/cases/assets/`。各案技法细节以案例文件与 INDEX 为准，不在此重复。

## 脚本、示例与质量门

- **脚本**（`scripts/`）：`format_script.py`、`storyboard_grid.py`（≤6 面板 2×3、≤9 面板 3×3）、`prompt_assembler.py`（Project State → Creative Pack JSON + Markdown 及下游工具配置）、`export_html.py`（`--literary` / `--storyboard` / `--compilation`）、`export_xlsx.py`（分镜技术表，依赖 openpyxl，仅导出 Excel 时需要）、`moodboard_compare.py`、`validate_state.py`、`build_index.py`、`inventory.py`、`migrate_to_frontmatter.py`（一次性迁移，已完成使命）。
- **示例项目**：`assets/examples/studio-ad-full/`（「光影之间」，5 场景 7 分镜）与 `assets/examples/sci-fi-short/`（「最后的记忆贩」，8 场景 8 分镜 1 角色），全部 `_meta.director_approved=true`，可按各自 README 的命令再生全部产出。
- **CI**：`.github/workflows/quality-gate.yml`（Python 3.11）在 push/PR 时跑全脚本语法检查、`build_index --check --deps` 死链门禁、示例 × schema 契约校验（Draft 2020-12 含 meta-schema 自检）（0.36.3）。
- **展示站**：中英双 README（实测成片在项目实测之前，先看结果，0.36.7）；`docs/` 为 GitHub Pages 自包含预览——guangdong-slipper《把广东省拖拍成奢侈品大片》90s 全链路实测的 6 图单列画廊、拉片表完整页（`shotlist_v1.html` + 80 帧）、3 段渲染镜头 MP4 + GIF 预览（项目共渲染 13 镜）；`.nojekyll` 静态直出，`.gitignore` 对 docs 图片与 MP4 有白名单例外（0.36.4–0.36.6）。

## 兼容规则

- 历版变更均为 additive / 缺陷修复类，**无破坏性变更，旧项目零迁移**；新字段全 optional，缺失时按空处理或仅软警告。
- 双轨读取保留：`model_compilation.file_registry`（旧路径）、无 `asset` 键的登记条目按旧命名约定解析、旧字段名 deprecated 双轨、`visual_cause` 双写、`characters[].visual_profile` 单角色 object 与群体 array 双形态、`palette[]` swatch 与场景级双风格、声音旧文档名（sfx_map / silence_strategy / reference_tracks）废止但测试项目旧数据不迁移。
- 已删除且不应恢复：`metadata/registry.yaml`、`metadata/dependencies.yaml`、`references/seedance-model-compiler.md`（并入 model-compiler.md）、`pull-sheet-layer-design.md` 与 `pull-sheet-implementation.md`（并入 `_TEMPLATE.md`）、稀疏镜头索引 `shot_index[]`、`batch-index-update.md`（并入 case-study-workflow.md）。

## 未决事项

- `build_index.py` G5 升级未获批准，维持现状（0.32.1）；`animation` 是否加入 SCENE_TYPES 未定，PIXAR-LOGO 的 secondary_scene 暂记 studio-ad（0.25.1）。
- 版本号无 0.17.0；0.25.1 条目在归档中排在 0.25.0 之后。

## 版本索引

| 版本 | 日期 | 一句话 |
|---|---|---|
| 0.36.7 | 2026-09-30 | README 实测成片前置于项目实测 |
| 0.36.6 | 2026-09-30 | 实测成片上架：3 段 MP4 + GIF 预览 |
| 0.36.5 | 2026-09-30 | 拉片表完整页在线预览，画廊 06 可点击 |
| 0.36.4 | 2026-09-30 | 项目实测画廊 + GitHub Pages 预览包 |
| 0.36.3 | 2026-09-29 | GitHub Actions 质量门 CI |
| 0.36.2 | 2026-09-29 | README 中英双语重写 + MIT LICENSE |
| 0.36.1 | 2026-09-29 | validate_state 字幕绑定软检查 |
| 0.36.0 | 2026-09-29 | layout 枚举 additive 扩展 3 值 |
| 0.35.1 | 2026-09-29 | 音频适配参数按官方文档回填（未实测） |
| 0.35.0 | 2026-09-29 | 配乐与配音可选路线 + 解耦（需求 C） |
| 0.34.0 | 2026-09-29 | 字幕文案解耦层 + 故事板联动（需求 B） |
| 0.33.0 | 2026-09-29 | 参考图/生图产物资产化（需求 A） |
| 0.32.1 | 2026-09-29 | schema script 段补缺 + 文档一致性 |
| 0.32.0 | 2026-09-29 | 生图模型路由解耦 + 参考图直连生图 |
| 0.31.0 | 2026-09-28 | 参考图引用链 + 免版权图源 + 编译确认 |
| 0.30.4 | 2026-09-28 | schema 还债收尾 + 旧命名统一 |
| 0.30.3 | 2026-06-30 | 封面生成触发时机与交叉引用声明 |
| 0.30.2 | 2026-06-30 | Phase 7 导出移到确认门禁之后 |
| 0.30.1 | 2026-06-29 | Phase 6/7 确认门禁 + Phase 8 预留 |
| 0.30.0 | 2026-06-29 | Phase 7.5 模型编译层 Model Compiler |
| 0.29.0 | 2026-06-29 | visual_cause、Phase 3.5、审核严重度分级 |
| 0.28.0 | 2026-06-18 | 参考视频拆解管线 + 案例拉片层 |
| 0.27.1 | 2026-06-18 | Director 门控角色专项审核 |
| 0.27.0 | 2026-06-18 | character_bible 角色身份层闭环 |
| 0.26.3 | 2026-06-18 | 角色消费 HOW 下沉技法库 |
| 0.26.2 | 2026-06-18 | 场景地点与角色消费链 |
| 0.26.1 | 2026-06-18 | scene_composition 通用场景搭建 |
| 0.26.0 | 2026-06-18 | 场景参数下沉 + 元数据工具化 |
| 0.25.1 | 2026-06-17 | 场景类型硬校验 |
| 0.25.0 | 2026-06-16 | INDEX.md 自动化（build_index.py） |
| 0.24.0 | 2026-06-16 | +4 案例（奢侈品/快消 CGI/LOGO×2）至 38 |
| 0.23.0 | 2026-06-16 | +NIO-10TH-LOGO |
| 0.22.0 | 2026-06-16 | +ACHROMA |
| 0.21.0 | 2026-06-16 | +MACHINE-HALLUCINATION |
| 0.20.0 | 2026-06-16 | +APPLE-EDUCATION、APPLE-EVENT-HIGHLIGHTS |
| 0.19.0 | 2026-06-16 | +APPLE-FLASH |
| 0.18.0 | 2026-06-15 | +IPAD-AIR-M4、IPHONE-AIR |
| 0.16.0 | 2026-06-15 | +MACBOOK-NEO |
| 0.15.0 | 2026-06-15 | +IPHONE17PRO |
| 0.14.0 | 2026-06-15 | +PUDONG-CAT |
| 0.13.0 | 2026-06-15 | +BJIFF-SWIFT |
| 0.12.0 | 2026-06-15 | +VOLCENGINE-FL |
| 0.11.0 | 2026-06-15 | +LJZ-COFFEE |
| 0.10.1 | 2026-06-15 | +LOUVRE-MAP |
| 0.10.0 | 2026-06-15 | +OKGO-TOM、PIPER、KOYAANISQATSI，类型 8/8 |
| 0.9.0 | 2026-06-15 | 阶段门禁验证系统 |
| 0.8.1 | 2026-06-12 | README 场景表 + 生图/工具矩阵扩充 |
| 0.8.0 | 2026-06-12 | +4 国际标杆广告案例至 16 |
| 0.7.0 | 2026-06-12 | +4 国际标杆广告案例至 12 |
| 0.6.0 | 2026-06-12 | +3 硬核电影案例至 8 |
| 0.5.0 | 2026-06-12 | +4 案例至 5 |
| 0.4.0 | 2026-06-12 | 2 个示例项目 |
| 0.3.0 | 2026-06-12 | 脚本 + 模板 + 导出 |
| 0.2.0 | 2026-06-12 | 角色 + 场景 + 管线 + 媒体文档 |
| 0.1.0 | 2026-06-12 | 宪法、路由、schema、案例库与元数据奠基 |

## Detail Files

- `metadata/changelog-archive-0.36-0.30.md` — 0.36.7–0.30.0 完整条目归档（展示站、CI、音频/字幕/资产三需求、生图路由与 arkcli 实测、模型编译层）。查某版改动清单、验证记录或迁移细节时用 `muse.read` 打开。
- `metadata/changelog-archive-0.29-0.25.md` — 0.29.0–0.25.1 完整条目归档（visual_cause、拆解管线与拉片纠正清单、character_bible、场景下沉、INDEX 自动化与 frontmatter 格式示例）。查架构决策出处或拉片纠正项时用 `muse.read` 打开。
- `metadata/changelog-archive-0.24-0.1.md` — 0.24.0–0.1.0 完整条目归档及未来版本模板（案例逐个新增的技法清单、门禁、示例、脚本、奠基设计决策）。查某案例当初的收录理由或早期设计决策时用 `muse.read` 打开；案例现行内容以 `references/cases/` 与 INDEX 为准。
