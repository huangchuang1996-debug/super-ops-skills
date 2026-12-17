# 迁移打包盘点 A：`~/workspace/brain/`

- 盘点时间：2026-12-17 15:50 CST（实测 `du -sh` + Python 逐文件 apparent size 汇总）
- 范围：只盘点，不打包、不删除、不移动。原目录未动。
- 口径：`du` 为磁盘占用（4K 块对齐）；下文分类 MB 为 apparent size（文件字节数/10⁶），两口径差约 2–5%，打包体积以 apparent 为准、压缩后未实测。

## 结论先行

**brain 全量 40G（du）/ 42.12GB apparent、64,093 个文件；其中 89.7% 是逐轮 `.bak` 全量备份副本。推荐打包核心子集仅 1,062MB（40,532 文件），加审计证据（日志/快照）1,369MB，再加可重建的 `brain.db` 即开即查版 2,479MB。** 无 venv、无模型权重、无大媒体——膨胀纯粹来自备份副本链。

## 一、各子目录体积（`du -sh brain/*` 排序）

| 子目录 | du | apparent | 文件数 | 性质 |
|---|---|---|---|---|
| `ledger/` | 34G | 36,319MB | 43,062 | 逐轮构建台账：脚本/增量行/覆盖率/日志 + 1,117 个 .bak 副本 |
| `index/` | 4.0G | 4,256MB | 29 | brain.db 全文索引 + 3 份 db 备份 + 知识图谱 + 隔离清单 |
| `assets/` | 621M | 646MB | 1,831 | PRISM 交接分卷 zip 占 615MB，其余为训练/拆解资产 |
| `kb/` | 480M | 454MB | 18,876 | 知识库正文（canonical 素材层） |
| `corpus/` | 424M | 443MB | 295 | 卡片总表 playbook_candidates.jsonl + 其 .bak 链 |
| **合计** | **40G** | **42,119MB** | **64,093** | |

## 二、canonical（必带）构成

核心子集 1,061.7MB / 40,532 文件，按目录：

| 部分 | 大小 | 内容与理由 |
|---|---|---|
| `ledger/`（去 bak/bin/log/快照后） | 486.4MB / 20,579f | 逐轮构建脚本 .py（约 12.5k 个）、增量行 .jsonl、覆盖率/复核 .json、`source-ledger.md`（8.2MB 来源总账）、staging 非 db 部分 39.4MB。是卡片的**出处与可复现链**，删了无法追溯每张卡怎么来的 |
| `kb/` 全量 | 453.0MB / 18,855f | 素材正文层：lit 131.3MB、prompts 129.6MB、github 63.2MB、tools 47.0MB、media-templates 39.3MB（含字体 ttf 25.3MB、gif/png/svg）、web 20.0MB、courses 9.2MB、**disciplines 7.3MB（19 学科轮次正文）**、feishu 5.9MB、social 0.1MB。brain.db 只索引这一层，是索引的唯一数据源 |
| `corpus/`（去 bak 后） | 75.4MB / 259f | **`playbooks/playbook_candidates.jsonl` 70.6MB = 卡片 canonical 总表**（2026-12-14 03:34 最后写入）；core-cards/industry/seeds/validate_cards.py 等 |
| `assets/`（去交接分卷后） | 31.1MB / 827f | viral-deconstruction 10.6MB、training-corpus 10.6MB、creative-training 3.5MB、brain-research-round1 2.7MB、persona-skeleton 1.5MB、inventory 清单、prism-1212 顶层文件 0.1MB |
| `index/`（去 db 与 bak 后） | 15.8MB / 12f | `knowledge-graph.jsonl` 11.7MB + `.md` 3.3MB、**`isolation-2026-12-11.json` + `.last-valid`（纠偏隔离清单，必带，query_brain.py 缺它拒绝运行）**、build_index.py / build_knowledge_graph.py / query_brain.py、feishu-kb-index.md、检索质量报告 |

## 三、排除清单及理由（确定排除 39,025MB，占全量 92.7%）

| 排除项 | 大小 / 数量 | 理由 |
|---|---|---|
| `**/*.bak*` + `*prebak*` 全部备份副本 | **37,774.9MB / 1,166f** | 逐轮追加前对总表的全量快照：ledger 内 34,275.6MB/1,117f（单份约 65–70MB 的 `playbook_candidates.jsonl.<轮次>.bak` 链）、index 内 3,130.4MB/12f（3 份 brain.db 旧版 1,083+1,068+935MB + 图谱旧版）、corpus 内 367.9MB/17f、kb/assets 1.0MB。canonical 现行版都在核心子集内；旧版只用于回滚纠偏，迁移不需要。若想留一条回滚线，最多保留最新 1 份 ledger bak（`playbook_candidates.jsonl.litmkt140.bak` 70.5MB）——但它早于现行总表（12-14），价值低，不推荐 |
| `ledger/*-sm-input*.bin`、`*-sm-test.bin` | 993.0MB / 19f | litcom63–79 去重轮次的输入快照（单份 48–74MB），是当时总表的二进制拷贝，内容已被现行总表覆盖 |
| `ledger/staging/brain-slim.db` | 251.3MB / 1f | staging 派生瘦身库，可由总表重建；staging 其余 39.4MB 脚本/记录已进核心 |
| `__pycache__/`、`.pyc`、`.lock`、`.pid`、`.done`、`.out`、`.err` | 6.0MB / 391f | 运行态/缓存，新机自动再生；lock/pid 带过去反而可能误判占用 |

## 四、可选层（按迁移目的三选）

| 可选项 | 大小 | 带的理由 / 不带的代价 |
|---|---|---|
| `ledger/**/*.log` | 142.4MB / 20,870f | 逐轮 candidate-check/design 日志，是「每轮验过什么」的审计证据。不带：卡片与出处链完整，只是丢逐轮校验流水 |
| ledger 大快照 8 文件（`sta-round5/6-library-snapshot.jsonl` 53.3MB、`litbr42-front-now.txt` 36.2MB、`litpsy22-lib/bak-head.txt` 51.1MB、`litpsy65-corpus-cache.txt` 23.3MB、hotspot-snapshot 2 个小文件） | 164.0MB / 8f | 中间态全库快照/头部截取/语料缓存，均被现行总表覆盖。不带无功能损失 |
| `ledger/*.sample` | 0.6MB / 102f | 抽样样本，可有可无 |
| `index/brain.db` | 1,110.2MB / 1f | SQLite FTS5 全文索引，**只索引 kb/ 一层**，`index/build_index.py` 可从核心子集的 kb/ 全量重建（脚本已核：`kb/ -> brain.db`，无外部 API）。带：新机即开即查；不带：首次需跑一遍 build_index.py 重建。注意 db 为 2026-12-11 14:53 版，早于总表 12-14——它本来就不含卡片层，不影响卡片完整性 |
| `assets/prism-1212/handoff-volumes/` | 615.0MB / 1,003f | PRISM 交接分卷 zip 45 个（vol07/08 是 kb/prompts、kb/github、kb/tools-media 的打包副本，vol10-xx 是飞书附件分卷，单卷最大 51.8MB）。与核心子集的 kb/ 大面积重复；且按既有规则隔离卷不重发不重打包。**默认不带**；仅当新机要原样保留交接卷存档时才带 |

## 五、建议打包子集（三种口径）

| 方案 | 内容 | apparent 大小 | 文件数 |
|---|---|---|---|
| **A 核心版（推荐）** | 第二节全部 | **1,061.7MB** | 40,532 |
| B 核心+审计证据 | A + log + 大快照 + sample | 1,368.8MB | 61,512 |
| C 即开即查版 | B + `index/brain.db` | 2,479.0MB | 61,513 |
| （D 全可选） | C + prism 交接分卷 | 3,094.0MB | 62,516 |

压缩提示（未实测）：核心子集以 .md/.jsonl/.py/.json 文本为主，tar.gz/zstd 预计显著小于 apparent；kb 内字体/gif/zip 等已压缩部分（约 60MB）基本不缩。实际压缩率需打包时实测，本盘点不预估数字。

## 六、专项核查（任务点名的类别）

- **venv / node_modules / site-packages**：无。brain 内无任何虚拟环境目录（仅 6 处 `__pycache__`，合计约 6MB，已列排除）。
- **模型权重**（.pt/.pth/.safetensors/.onnx/.gguf）：无，0 个。
- **媒体大文件**：无视频/音频大文件（.mp4 仅 6 个共 0.1MB）；图片为 kb/media-templates 与 assets 内的 png/webp/gif/svg，合计约 45MB，属素材正文，随 kb/assets 核心带走。
- **数据库**：共 4 个 .db——`index/brain.db` 1,110.2MB（可选，见上）、`ledger/staging/brain-slim.db` 251.3MB（排除）、assets 内 2 个 reverse-index.db 共 0.2MB（随核心）。
- **缓存**：`litpsy65-corpus-cache.txt` 23.3MB（可选层大快照内）；其余缓存即 __pycache__。
- **隐藏文件**：brain 根无隐藏大文件；corpus/playbooks 内有若干 0 字节 .lock（已列排除）。

## 七、打包时注意事项（供执行者）

1. 排除规则可直接转成 tar/rsync 的 exclude：`*.bak*`、`*prebak*`、`*-sm-input*.bin`、`*-sm-test.bin`、`ledger/staging/brain-slim.db`、`__pycache__/`、`*.pyc`、`*.lock`、`*.pid`；方案 A 再加 `*.log`、`*.sample`、第三节大快照 8 文件、`index/brain.db`、`assets/prism-1212/handoff-volumes/`。
2. 文件数多（核心 4 万、方案 B 6.1 万，多为 ledger 小脚本与日志）：打包/解包耗时主要在文件数不在体积，单 tar 流式打包优于逐文件拷贝。
3. 新机恢复顺序：解包 → 跑 `index/build_index.py --full` 重建 brain.db（方案 C 跳过）→ 用 `index/query_brain.py` 验一条检索（隔离清单随包，缺失会拒绝运行，属预期保护）。
4. 本盘点为 2026-12-17 15:50 CST 快照；若打包前 brain 又有写入（总表/ledger），需复核总表 mtime 与体积再封包。
