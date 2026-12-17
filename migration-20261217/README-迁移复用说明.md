# GPT 迁移包复用说明（2026-12-17）

> 依据同目录盘点：`inventory-brain.md`、`inventory-audit-media.md`、`dependencies.md`（2026-12-17 实测）。
> **用户决定：超级大脑 `brain/` 整目录排除不带。** 本包不含 brain；下文无 brain 放置与索引重建步骤。技能/脚本若引用 `~/workspace/brain/...`，在新账号为**可选缺失**：跳过该引用、不要报错当故障、不要自行重建或从别处补拷；确需 brain 时另行由用户决定单独迁移。
> 密钥、登录态、聊天原文不在包内（见 §8），新账号须逐项重连。

## 0. 一分钟路线

1. 解压到临时目录，先看顶层实际目录名（可能多套一层），按 §1 映射表逐项放到目标路径；**不要整包解压覆盖 `~/`**。
2. 放置前备份新账号已有的同名根目录 MD 与 `~/memory/`（新账号默认模板会被覆盖，属预期，但先留底）。
3. 跑同目录 `rebuild.sh`（幂等，可重复跑）：建目录 → 按清单装 pip/npm 依赖 → 重建技能索引 → 冒烟验证。危险/需人工步骤（apt、模型下载、登录）脚本只提示、不自动执行。
4. 按 §7 做路由 10 句与流水线入口验证；按 §8 逐项重连账号。
5. 验证通过前不要删解压临时目录与压缩包原件。

```bash
bash ~/workspace/your_files/gpt-migration-20261217/rebuild.sh            # 默认：建目录+装依赖+重建索引+冒烟
bash ~/workspace/your_files/gpt-migration-20261217/rebuild.sh --dry-run  # 只看将做什么
bash ~/workspace/your_files/gpt-migration-20261217/rebuild.sh --skip-install  # 只建目录+索引+冒烟
bash ~/workspace/your_files/gpt-migration-20261217/rebuild.sh --with-lastmile # 额外装 lastmile-tools venv（109 包，含 rembg）
```

## 1. 解压放置路径映射

包内顶层名以实际解压结果为准，下表按源目录名对应；目标路径一律用新账号的 `~`。

| 包内项（源名） | 放到（新账号） | 规模（盘点实测） | 说明 |
|---|---|---|---|
| `custom-skills/` | `~/workspace/custom-skills/` | 1029.4 MiB / 40,952 文件 / 顶层 2,236 条目 | 全部自定义技能；含 `kavi-all-workbench`（全技能入口）、`codex-workbench`。`vendor/` 不要删（多为技能自带运行时资产，约 26.9 MiB）。内含 3 个小 onnx（4.8 MiB）随包走 |
| `custom-connectors/` | `~/workspace/custom-connectors/` | 0.2 MiB / 24 文件 | 自定义连接器文档；连接状态不随迁，见 §8 |
| 根目录 MD（8 个） | `~/`（家目录根） | 合计 36,769 B | `MEMORY.md`、`AGENTS.md`、`SOUL.md`、`USER.md`、`IDENTITY.md`、`TOOLS.md`、`HEARTBEAT.md`、`PROACTIVE_PREFERENCES.md`。覆盖新账号同名模板前先备份 |
| `memory/` | `~/memory/` | 3.7 MiB / 79 文件 | `people/`、`groups/`、`topics/`、日记等。注意与根目录 `MEMORY.md` 是两处，都要放 |
| `workflow-node-audit-20261216/` | `~/workspace/workflow-node-audit-20261216/` | 精简保留 422.9M（原 8.15G） | 审计报告/脚本、polish2 成品、smoke 证据；venv/node_modules/权重/克隆仓已排除（§6），靠 freeze/lock 重建。**12 个技能的 `node_modules` 链接指向其 `lastmile-wave1/_toolchain/node_modules`，此目录位置不能改名** |
| `media-production-runtime/` | `~/workspace/media-production-runtime/` | 精简保留 78.5M（原 2.23G） | CreativeDR 工作台：`releases/DR-1216.1` 与 `releases/DR-1217` **必须成对**（1217 是增量覆盖层，单独不能跑）；新创作入口 `releases/DR-1217/CreativeDR/START_HERE.md`。`runtime/dr1217/` 只剩 config/receipt/pip-freeze，venv 与模型靠 §4/§5 重建 |
| `pipelines/` | `~/workspace/pipelines/` | 去 .venv 后约 299.1 MiB / 184 文件 | 图文 4 线 + 视频 4 线入口（§7.2）；`video/footage-edit/.venv` 已排除，rebuild.sh 重建 |
| `character-library/` | `~/workspace/character-library/` | 180.1 MiB / 93 文件 | model-01/02/03 定妆资产。3 个 zip（89.3 MiB）与目录疑似重复，**校验内容一致前不要删任何一份** |
| `gpt-migration-20261217/`（本说明所在） | `~/workspace/your_files/gpt-migration-20261217/` | — | 盘点三件 + 本 README + `rebuild.sh`，留作复核依据 |
| ~~`brain/`~~ | **不带** | 原 40G，核心子集亦 1,062MB | 用户决定整目录排除。引用 brain 路径的技能在新账号为可选缺失，跳过即可（见文首） |

未在盘点范围内的目录（如 `~/workspace/goals/`、`your_files/` 其余内容、五店数据、项目媒体原件）**不在本包保证范围内**：包里若有，按同名相对路径放回 `~/workspace/` 下对应位置；包里没有就是没带，不要假设已迁。

放置命令示例（在解压目录内执行，逐项核对后再跑；`rsync -a` 不删目标多余文件，可重复执行）：

```bash
mkdir -p ~/workspace
rsync -a custom-skills/       ~/workspace/custom-skills/
rsync -a custom-connectors/   ~/workspace/custom-connectors/
rsync -a workflow-node-audit-20261216/ ~/workspace/workflow-node-audit-20261216/
rsync -a media-production-runtime/     ~/workspace/media-production-runtime/
rsync -a pipelines/           ~/workspace/pipelines/
rsync -a character-library/   ~/workspace/character-library/
rsync -a memory/              ~/memory/
cp -n MEMORY.md AGENTS.md SOUL.md USER.md IDENTITY.md TOOLS.md HEARTBEAT.md PROACTIVE_PREFERENCES.md ~/
# 上一行 -n 表示不覆盖；确认要以旧账号版本为准后，去掉 -n 再跑一次
```

## 2. 系统环境（脚本只检查、只提示，不自动 sudo）

源机：Ubuntu 24.04.5 LTS x86_64、Python 3.12.3、Node v24.22.1、npm 10.9.4、bun 1.4.4、ffmpeg 8.1.2（带 `+hatch4` 定制后缀，新机 apt 版可能不同，滤镜行为需复验）。

新机缺件时人工安装（rebuild.sh 会列出缺失项）：

```bash
sudo apt install -y python3 python3-pip python3-venv nodejs ffmpeg git curl jq \
  build-essential cmake sqlite3 rsync zip unzip \
  fonts-noto-cjk fonts-noto fonts-noto-core fonts-noto-extra fonts-noto-mono \
  fonts-noto-color-emoji fonts-dejavu-core fonts-dejavu-mono fonts-liberation \
  libgl1 libgl1-mesa-dri
```

源机**未装**、不要假设存在：blender、imagemagick、tesseract-ocr、pandoc、sox、espeak-ng、chromium/google-chrome、7z；piper/rembg/uv 不在 PATH（只在各自 venv）。npm 全局包为空，无需迁移；pnpm/yarn 未全局安装。

## 3. 重建索引（rebuild.sh 自动执行，也可手跑）

技能装/卸后都要重建；顺序固定：先 rebuild 后 routing。

```bash
cd ~/workspace/custom-skills/kavi-all-workbench
python3 scripts/rebuild_index.py    # 扫描 custom+系统技能 → catalog/installed.tsv、catalog/stats.json（排除 codex-workbench 与自身）
python3 scripts/build_routing.py    # all-catalog.tsv → catalog/routing-catalog.tsv、catalog/team-dossiers.md（分团/分链/层级）
python3 scripts/search_catalog.py --route "给我做个草莓拿破仑新品海报，要高级感"   # 路由冒烟
```

口径提醒：`installed_total`（catalog）为权威计数，不要用 `ls | wc -l` 数目录；已装 ≠ 已验证（盘点时约 2,290 登记、1,172 样本验证），D 级条目启用前须亲读原文。CM16/CM17 轻量索引脚本在同目录 `scripts/cm16_build_index.py` 等，rebuild.sh 存在即跑、失败只警告不阻断。

## 4. 依赖安装（rebuild.sh 按清单执行）

原则：**各 venv 分别装、勿混装**（系统 numpy 1.26.4 与 venv 版 2.5.5 并存是源机现状）。系统 pip 48 包多为 apt 自带，不单独重装。版本为 2026-12 盘点锁定值；个别包在新机源上若拉不到，脚本记录失败并继续，其余照装，事后按失败清单人工处理，不要整表降版。

| 环境 | 位置 | 清单来源 | 包数 |
|---|---|---|---:|
| DR-1217 离线运行时 | `~/workspace/media-production-runtime/runtime/dr1217/venv` | 同目录 `pip-freeze.txt`（随包保留） | 27 |
| 实拍剪辑线 | `~/workspace/pipelines/video/footage-edit/.venv` | `dependencies.md` §4.2 全量 freeze（脚本内嵌；目录内 `requirements.txt` 存在时优先用它） | 35 |
| lastmile-tools（含 rembg 2.0.93） | `~/workspace/lastmile-tools/venv` | `dependencies.md` §4.4 全量 freeze（脚本内嵌，`--with-lastmile` 才装） | 109 |
| Node toolchain | `~/workspace/workflow-node-audit-20261216/lastmile-wave1/_toolchain/` | 同目录 `package.json` + `package-lock.json`（356K，随包保留）→ `npm ci`（无 lock 时 `npm install`） | 31 个 dependencies |
| Node 其余两处 | `.../lastmile-wave2/C/runtime/`、`~/workspace/media-production-runtime/v1/tools/hyperframes/` | 各自 package.json/lock，存在即 `npm ci` | — |

关键包（核对用）：faster-whisper 1.2.1、ctranslate2 4.9.3、onnxruntime 1.32.0、opencv-python-headless 5.1.0.95、piper-tts 1.9.2、edge-tts 7.4.2、numpy 2.5.5、pillow 13.0.0；Node 侧 remotion 4.0.550、playwright 1.66.0、sharp 0.35.6、three 0.187.0、gsap 3.15.1、hyperframes 0.10.46 等（全表见 `dependencies.md` §5）。

**断链修复（最易漏）**：custom-skills 内 12 处 `node_modules` 符号链接指向 toolchain（guizang-ppt-skill、moodreel、huashu-design、take-one、bang-motion、design-taste、blog-illustration、raster-to-svg、video-analyze、every-frame-is-code/render、editable-design/font-kit、editable-design/scripts）。toolchain `npm ci` 完成后 rebuild.sh 自动重挂缺失/断裂的链接（不覆盖真实目录）。另有 1 处相对链接 `video-shotcraft/workbench/demosrc -> ../demos`，解压时确认未被展开成副本。Playwright 浏览器缓存已排除，需要时 `npx playwright install`（约 296 MiB）。

## 5. 模型下载清单（脚本只提示，不自动下载）

权重全部未随包（或仅小 onnx 随技能走）。下载后放回原路径，并按 `media-production-runtime/runtime/dr1217/runtime-receipt.json` 的字节数/sha256 校验；`runtime/dr1217/config.json` 里 asr/piper/isnet/u2net 是**绝对路径**，新账号家目录不同必须改写指向新位置，否则 DR-1217 离线转写/配音/抠图不可用。

| 模型 | 放回位置 | 大小 | 来源标识 | 许可 |
|---|---|---:|---|---|
| faster-whisper-small（CTranslate2，model.bin 483,546,902 B） | `~/workspace/media-production-runtime/runtime/dr1217/models/faster-whisper-small/` | 464 MiB | Hugging Face `Systran/faster-whisper-small`；或首次运行 faster-whisper 时按模型名自动拉取 | MIT |
| Piper 音色 zh_CN-huayan-medium.onnx（+ .onnx.json 4,822 B，包内可能只剩 json） | `~/workspace/media-production-runtime/runtime/dr1217/models/piper/` | 61 MiB | Piper voices 仓库 `zh_CN/huayan/medium` | piper-tts 代码 GPL-3.0-or-later；**音色模型许可待核**，商用前查该音色条目 |
| ISNet isnet-general-use.onnx | `~/workspace/workflow-node-audit-20261216/lastmile-wave2/B/models/`（或改 config 指向新位置） | 171 MiB | rembg 模型发布（danielgatis/rembg） | Apache-2.0（LICENSE 文件随包保留） |
| U2Net u2net.onnx（human_seg 是否在用未核，按需） | 同上 B/models | 168 MiB（+168） | 同上 | Apache-2.0 |
| RealESRGAN generalv3_nchw_256x256_fp32.onnx | 同上 B/models | 4.7 MiB | RealESRGAN 发布 | BSD-3-Clause |
| u2netp.onnx / face_detection_yunet_2023mar.onnx ×2 | 已在 custom-skills 内随包 | 4.8 MiB | — | U2Net Apache-2.0。注意既有口径：rembg 默认模型商用受限，现行用 isnet/u2net，迁移后保持 |
| 按需重下（缓存类，默认不装） | `~/.cache/...` | — | whisper.cpp ggml-base-q5_1（57 MiB）、HF faster-whisper tiny/base（75/142 MiB）、sherpa-onnx parakeet（1.1G，许可待核）、rtmlib 姿态权重（668 MiB，许可待核，DWPose 用） | 见 dependencies.md §3 |

Remotion 许可既有结论待查（商用条件），迁移不改变该状态。

## 6. 排除项说明（包里没有是正常的，不要当丢件）

| 排除项 | 规模 | 理由 / 恢复方式 |
|---|---|---|
| **`brain/` 整目录** | 原 40G | **用户决定不带**。引用 brain 的技能为可选缺失；隔离清单、卡片总表、kb 正文均不在包内 |
| 各 venv（footage-edit 413.2 MiB、dr1217 628M、python-media 891.8M、audit 多处合计约 4G、lastmile 1.4G） | 约 6G+ | 按 §4 freeze 重建；audit 各 venv 无独立 freeze，靠报告/技能声明重装，版本可能漂移，报告结论不受影响 |
| node_modules（toolchain 1.16G、C/runtime 676M、hyperframes 107.4M） | 约 1.9G | 按 package-lock `npm ci`；12 处技能链接随后重挂（§4） |
| 模型权重（whisper/piper/isnet/u2net 等，双份只留一份逻辑） | 约 1.5G | 按 §5 重下并校验 sha256、改 config 路径 |
| `__pycache__` / .pyc / .lock / .pid | 约 16 MiB+ | 运行时自动再生；lock/pid 带过去反而误判占用 |
| 克隆仓（parts-waveB/stage-g4 292.4M、candidates scratch 约 42M、whisper-cpp src 49.1M） | 334.8M+ | 判定结论已落报告，重克隆即可 |
| `~/.cache`（pip 1.4G、uv 675M、playwright 296M、模型缓存等） | 4650 MiB | 纯缓存排除；模型类缓存排除=重下（§5） |
| 密钥/登录态/聊天原文/定时任务定义 | — | 不进包，见 §8 |

保留但易误判的：polish2-acceptance 成品 126.5M、smoke 证据约 164M、acceptance 多版 outputs 26.9M 都是验收实物，默认保留；再瘦身只能由用户决定。

## 7. 验证

### 7.1 路由 10 句（口语 → 期望主链）

逐句跑 `python3 ~/workspace/custom-skills/kavi-all-workbench/scripts/search_catalog.py --route "<原句>"`，看主链是否命中、命中的 1–3 项正文是否被读并改变一个决定（只列名不算通过）。rebuild.sh 冒烟会自动跑这 10 句并打印结果，人工核对主链。

| # | 口语句 | 期望主链 |
|---|---|---|
| 1 | 给我做个草莓拿破仑新品海报，要高级感，套图多尺寸 | poster-image |
| 2 | 做一篇小红书，推草莓拿破仑，要能收藏的那种 | xhs-carousel |
| 3 | 照着原片复刻双人舞，指定两位真人，动作音乐别变 | media-replica |
| 4 | 做一条 30 秒 AI 短剧，女主在江南餐厅重逢前任，要反转 | ai-short-drama |
| 5 | 实拍视频去气口、加字幕、响度统一，剪成能发的 | footage-edit |
| 6 | 五家店最近生意咋样，哪家有问题，说人话 | store-data-qa / store-dashboard |
| 7 | 做一份门店季度汇报 PPT，要有大纲和数据页 | ppt-plan |
| 8 | 给云间创拓做个官网首页，图片为主、要正式 | website-design |
| 9 | 这段文案 AI 味太重，改口语一点但别改事实 | copy-deai |
| 10 | 这个接口重复提交会不会重复下单，帮我核幂等 | engineering |

负例也要测：金额/日期不能匹配到 ID（如「预算 1217 元」不应命中编号 1217 的条目）；多对象要全命名（如同时提海报+小红书不能只回一条链）。短问直答不查库，属正常。

### 7.2 流水线入口（12 + 6）

前 12 条（图文 4 + 视频 4 + 运营数据 4，2026-12-17 跑通至成品，审美/业务终判归用户）：

| 线 | 入口 | 备注 |
|---|---|---|
| poster 海报套图 | `~/workspace/pipelines/image-copy/scripts/poster_pipeline.py` | 4 线总跑：`scripts/run_all.py`；单线可传口语参数；报告 `image-copy/REPORT.md` |
| xhs 小红书图文 | `~/workspace/pipelines/image-copy/scripts/xhs_pipeline.py` | 同上 |
| wechat 公众号长图文 | `~/workspace/pipelines/image-copy/scripts/wechat_pipeline.py` | 同上 |
| product 商品图套图 | `~/workspace/pipelines/image-copy/scripts/product_pipeline.py` | 同上 |
| dish-ad 菜品广告片 | `~/workspace/pipelines/video/dish-ad/run.py`（`--input <菜品图> --dish <菜名>`） | 真实素材抠图合成，多版择优 |
| replica 参考复刻 | `~/workspace/pipelines/video/replica/pipeline.py`（`--quick` / `--refresh`） | 复刻先保留原片可用部分 |
| short-drama 短剧 | `~/workspace/pipelines/video/short-drama/build.py` | 剧本→分镜→定妆→配音→双版择优 |
| footage-edit 实拍剪辑 | `~/workspace/pipelines/video/footage-edit/.venv/bin/python pipeline.py <输入.mp4> --title "标题"` | 依赖 §4 venv + §5 whisper 模型 |
| 运营数据 4 线 | 入口在技能链侧：`search_catalog.py --route "五家店最近生意咋样"` 选主链后按命中技能正文执行；成品/证据在 `workflow-node-audit-20261216/` 报告与 polish2-acceptance | 五店数据为冻结口径（632,360 条，截至 2026-12-12/11），数据仅参考、结论带口径说明；飞书同步已删、不恢复 |

后 6 条（polish2 极致版成品线，成品与入口同目录）：

| 线 | 入口目录（`~/workspace/workflow-node-audit-20261216/polish2-acceptance/` 下） |
|---|---|
| final1 视频复刻 | `final1-replica/run_pipeline.py` |
| final2 菜品广告片 | `final2-dish-ad/pipeline.py` |
| final3 海报套图 | `final3-poster-set/build_final.py` |
| final4 短剧 | `final4-short-drama/build.py` |
| final5 团购活动 | `final5-groupbuy/00-README-入口与步骤.md`（方案/测算/主图成品） |
| final6 五店诊断 | `final6-store-diagnosis/`（见目录内 README/步骤记录） |

CreativeDR 新创作另走 `~/workspace/media-production-runtime/releases/DR-1217/CreativeDR/START_HERE.md`，与上表流水线并行不冲突；创作止于审片交件，不自行发布。

### 7.3 冒烟清单（rebuild.sh 自动 + 人工确认）

- [ ] `catalog/stats.json` 的 `installed_total` 与旧机量级一致（约 2,290），路由 10 句主链命中。
- [ ] `ffmpeg -version`、`node -v`、`python3 -V` 正常；dr1217/footage venv 内 `import faster_whisper, onnxruntime` 成功。
- [ ] 12 处 node_modules 链接无断链（脚本逐个检查并报告）。
- [ ] 模型按 §5 就位且 sha256 对上 receipt；config.json 路径已改新家目录。
- [ ] 根目录 MD 与 `~/memory/` 已生效（新开对话能引用 MEMORY.md 口径，如中文结论前置、五店冻结口径）。
- [ ] 引用 brain 的技能被触发时能跳过缺失、不中断主线。

## 8. 密钥与登录：全部需重连（包内无任何凭据）

以下都不随文件迁移，**不要把旧机 .env/cookie/token 拷进新账号**；逐项在新账号走官方连接/登录流程，脚本不自动登录、不代填：

- Muse 连接器：Gmail、Google Calendar/Docs/Drive、GitHub、Slack、Meta/Facebook/Instagram/Threads、Spotify 等——在新账号重新授权连接；custom-connectors 只是文档，连接状态不迁。
- 飞书/Lark：lark-cli token 源机已于 2026-12-15 过期，恢复可能需设备重新授权；五店每日同步已按用户决定删除，**不要借迁移恢复**。
- 平台账号：抖音来客（≠社媒抖音）、美团经营宝、思迅商云（用户本人扫码登录）、小红书/微博/推特/YouTube 等社媒技能——技能可装，登录/密钥/cookie/付费/账号操作仍需用户本人。
- 生成工具 CLI：即梦 dreamina、LibTV 源机未登录或仅查询授权；新机登录与生成额度、积分消耗需用户明确放行后才动。
- 浏览器登录态、1Password、钱包（Shop Pay/Stripe Link/PayPal）：新账号重新登录/连接，付款类逐笔确认。
- Siri 模型模块等自带 key 的例外项：key 在用户设备侧配置，不进包、不代填。
- 聊天原文：文件包不含对话历史，需官方导出/导入另行处理；定时任务（cron/hook）、目标与跟踪项是账号侧状态，不在文件包内，新账号按 MEMORY.md 口径人工重建（已停止的任务保持停止，不要顺手恢复）。
- Mac 侧交接目录、用户设备配对：不在本包内，按新账号流程重新配对。

## 9. 常见故障

| 现象 | 处理 |
|---|---|
| 路由查不到技能 / 计数明显偏小 | 确认 custom-skills 放在 `~/workspace/custom-skills/`（不是多套一层），重跑 §3 两条命令 |
| 某技能报缺 node_modules | toolchain 未 `npm ci` 或 audit 目录被改名；按 §4 修复后重跑 rebuild.sh 重挂链接 |
| DR-1217 转写/配音/抠图报路径不存在 | 模型未下（§5）或 config.json 仍指旧家目录/旧 audit 路径，改写后重试 |
| pip 某锁定版本拉不到 | 看脚本失败清单，单独处理该包；不要整表降版或混装系统 pip |
| 技能引用 `~/workspace/brain/...` 找不到 | 预期内：brain 未带（用户决定），跳过该引用；不要自行重建 |
| 角色图对不上/zip 与目录不一致 | character-library 两份先校验再二选一，校验前不删 |
| ffmpeg 滤镜行为与旧机不同 | 源机为定制构建（+hatch4），以新机实测为准并记录差异 |
