# 迁移打包盘点 B：workflow-node-audit + media-production-runtime

- 盘点时间：2026-12-17（Asia/Shanghai）
- 范围：`~/workspace/workflow-node-audit-20261216/`、`~/workspace/media-production-runtime/`
- 性质：**只盘点，不打包、不删除、不移动。**
- 口径：体积为 `du -sb` 表观字节（GiB/MiB 换算，表中简写 G/M）；`du -sh` 磁盘占用分别为 8.6G / 2.3G（块取整略大）。符号链接不计目标体积。

## 结论先行

| 目录 | 实测总量 | 文件数 | 必排除（可重建） | 可选排除（克隆/scratch） | 精简保留 |
|---|---:|---:|---:|---:|---:|
| workflow-node-audit-20261216 | 8.15G（8,751,815,276 B） | 152,843 | 7.41G | 334.8M | **422.9M** |
| media-production-runtime | 2.23G（2,389,360,964 B） | 25,896 | 2.15G | — | **78.5M** |
| 合计 | 10.38G | 178,739 | 9.56G | 334.8M | **501.3M** |

即：两目录 96% 是 venv / node_modules / 模型权重 / 缓存 / 克隆仓，全部可重装或重下；真正要带走的报告、脚本、流水线成品、发行包、验收证据合计约 **0.5G**。若只做必排除、保留克隆仓，保留量为 836.1M。

---

## 一、workflow-node-audit-20261216（8.15G）

### 1.1 一级子目录体积（降序，大项）

| 子目录 | 体积 | 性质 | 处置 |
|---|---:|---|---|
| lastmile-wave1/ | 4.29G | venv+工具链+各技能 smoke 证据 | 拆分（见 1.2） |
| lastmile-wave2/ | 2.78G | ASR/TTS/抠图/渲染环境+权重+证据 | 拆分（见 1.2） |
| candidates-read-waveA/ | 505.5M | 候选精读 tsv/md + scratch venv/克隆 | 报告保留，scratch 排除 |
| parts-waveB/ | 292.9M | readB-*.tsv/md 报告 + stage-g4 克隆仓 | 报告保留，克隆排除 |
| polish2-acceptance/ | 126.5M | 6 条流水线成品 final1–6 + sample | **保留（成品）** |
| smoke-bL/ | 57.8M | smoke 证据媒体 | 保留（可选再瘦，见三） |
| smoke-batch3/ | 31.4M | 同上 | 保留 |
| smoke-b/ | 22.0M | 同上 | 保留 |
| smoke-batch2/ | 20.7M | 同上 | 保留 |
| smoke-batch10/ | 16.2M | 同上 | 保留 |
| smoke-batch6/ | 9.4M | 同上 | 保留 |
| selfbuild/ | 6.3M | imgpipe 等自建脚本+test-output 5.3M | 保留 |
| smoke/ + polish-samples/ | 3.8M + 3.5M | 证据/样本 | 保留 |
| parts/ + lastmile-wave3/ + parts-B/ | 2.6M + 2.0M + 1.5M | 分片报告/证据 | 保留 |
| smoke-batch5/7/4/8/9、wave4/、pipelines/ 等 | 各 <1.1M | 报告/脚本（pipelines 473K） | 保留 |
| 根目录 103 个文件 | 5.1M | MASTER-v3/v4、candidates-*.tsv/md、smoke-*.md/tsv、polish2-*.md、script-repair-*、scan_runnability.py、registry_writeback.py 等 | **保留（报告/脚本核心）** |

根目录最大文件：candidates-A.tsv 920.7K、candidates-B.tsv 596.3K、candidates-C.tsv 422.5K，其余均 <400K——报告层本身极小。

### 1.2 大项拆解（排除对象都在这里）

**lastmile-wave1/（4.29G）**

| 项 | 体积 | 处置 |
|---|---:|---|
| venv/ | 1.75G | 排除：可重建 |
| _toolchain/node_modules/ | 1.16G（含 webpack .cache pack 约 423M） | 排除：npm 重装；保留同级 package.json/package-lock.json（356K） |
| venv-causal/ | 706.6M | 排除：可重建 |
| _toolchain/venv/ | 471.5M | 排除：可重建 |
| tmp/ | 179.2M（pip-unpack-* 解包残留，单项 176.7M） | 排除：纯缓存 |
| 其余约 90 个技能证据目录 | 合计约 48M（explainer-video 11.9M 最大） | 保留 |

**lastmile-wave2/（2.78G）**

| 项 | 体积 | 处置 |
|---|---:|---|
| A/venv/ | 489.3M | 排除 |
| A/hf-cache/ | 463.7M（faster-whisper-small model.bin 461.1M，符号链接多入口只计一份） | 排除：权重重下 |
| A/whisper.cpp-cache/ | 271.0M（ggml-small-q5_1.bin 181.3M 等） | 排除：权重/缓存 |
| A/piper-voices/ | 120.6M（zh_CN-huayan + en_US-amy 各约 60M onnx） | 排除：权重重下 |
| A/skills/ + A/sample/ + A/shim/ | 12.4M + 4.0M + 0.4M | 保留 |
| B/models/ | 510.7M（isnet-general-use 170.4M、u2net 167.8M、u2net_human_seg 167.8M、generalv3 4.6M） | 排除权重；**保留其中 4 个 LICENSE-*.txt（约 25K）** |
| B/cutout/ + B/upscale/ + B/samples/ + run_*.py | 5.8M + 4.2M + 1.4M | 保留（证据+脚本） |
| C/runtime/node_modules/ | 676.0M（含 .cache 251.8M、@remotion 136.2M、@rspack 115.0M） | 排除；保留 C/runtime/package.json + package-lock.json |
| C/venv/ | 252.4M | 排除 |
| C/evidence/ + C/remotion-project/ + inventory.json + run-*.py | 7.3M + 0.3M | 保留 |
| C/bin/{chrome,chromium,google-chrome} | 符号链接 → `~/.agent-reach/cloak-binaries/...`，本目录计 216B | 不打包（外部目标，迁移后重指） |
| D/（9.4M）E/（12.0M）F/（3.1M） | 图文/人脸/本地渲染证据与脚本 | 保留 |

**candidates-read-waveA/（505.5M）**：g11-scratch/venv 461.0M 排除；.g10-tmp/ 22.7M、g2-scratch/ 19.0M 为候选仓克隆（可选排除）；.g5-scratch/ 652.7K 同类；其余 g*.tsv/md、queue-*.tsv、install_g9.py 合计约 2M 保留。

**parts-waveB/（292.9M）**：stage-g4/ 292.4M 为 19 个候选仓克隆（其中 .git 合计 111.2M；最大 ch040602_mdpr-skill 106.7M、ConardLi_garden-skills 59.3M），可选排除——重克隆即可，判定结论已在 readB-*.tsv/md（合计约 0.5M，保留）。

**polish2-acceptance/（126.5M，成品保留）**：final4-short-drama 41.1M、final2-dish-ad 38.6M、final1-replica 19.6M、final3-poster-set 17.5M、sample2-dish-ad 6.0M、sample3-poster-set 2.4M、final5-groupbuy 0.6M、其余 <0.5M。

### 1.3 精简排除清单（audit）

必排除（7.41G，可重建/重下）：

```
lastmile-wave1/venv/                      1.75G
lastmile-wave1/_toolchain/node_modules/   1.16G
lastmile-wave1/venv-causal/               706.6M
lastmile-wave1/_toolchain/venv/           471.5M
lastmile-wave1/tmp/                       179.2M
lastmile-wave2/A/venv/                    489.3M
lastmile-wave2/A/hf-cache/                463.7M
lastmile-wave2/A/whisper.cpp-cache/       271.0M
lastmile-wave2/A/piper-voices/            120.6M
lastmile-wave2/A/tmp/                       3.5M
lastmile-wave2/B/models/*.onnx            510.7M（LICENSE-*.txt 保留）
lastmile-wave2/C/runtime/node_modules/    676.0M
lastmile-wave2/C/venv/                    252.4M
candidates-read-waveA/g11-scratch/venv/   461.0M
```

可选排除（334.8M，克隆仓，结论已落报告）：

```
parts-waveB/stage-g4/                     292.4M
candidates-read-waveA/.g10-tmp/            22.7M
candidates-read-waveA/g2-scratch/          19.0M
candidates-read-waveA/.g5-scratch/          0.7M
```

保留（422.9M）：根目录全部报告/脚本 5.1M；polish2-acceptance 成品 126.5M；smoke* 证据约 164M；lastmile-wave1/2 非环境证据与脚本约 83M；candidates/parts 的 tsv/md 约 3M；selfbuild、pipelines、wave4、lastmile-wave3 等其余全部。

---

## 二、media-production-runtime（2.23G）

### 2.1 一级子目录

| 子目录 | 体积 | 性质 | 处置 |
|---|---:|---|---|
| runtime/（=runtime/dr1217/） | 1.13G | DR-1217 离线环境 venv+权重 | 拆分（见 2.2） |
| v1/ | 1.03G | v1 工具链（tools/ 1.03G）+ receipts/backups/extract/qa | 拆分（见 2.2） |
| releases/ | 42.1M | DR-1216.1 发行包 41.8M + DR-1217 增量包 345.7K | **保留（发行包本体）** |
| acceptance/ | 26.9M | DR-1217 验收 outputs + 验收备忘 | 保留 |
| projects/ | 2.7M | DEMO-qingli-selftest 2.6M + audit 项目 62K | 保留 |
| AGENTS.md 等 3 文件 | 约 1.4K | 入口登记 | 保留 |

### 2.2 大项拆解

**runtime/dr1217/（1.13G）**

| 项 | 体积 | 处置 |
|---|---:|---|
| venv/ | 628.0M | 排除；保留 pip-freeze.txt（469B，26 个锁定版本）重建 |
| models/faster-whisper-small/ | 463.7M（model.bin 461.1M） | 排除权重；保留 config/tokenizer/vocab 小文件可选 |
| models/piper/ | 60.3M（zh_CN-huayan-medium.onnx） | 排除权重；保留 .onnx.json（4.7K） |
| config.json + runtime-receipt.json + pip-freeze.txt | 约 2.3K | **保留（重建依据，含权重 sha256）** |

**v1/tools/（1.03G）**

| 项 | 体积 | 处置 |
|---|---:|---|
| python-media/venv/ | 891.8M | 排除；保留 freeze.txt + receipt.md + tests/（约 0.2M） |
| hyperframes/node_modules/ | 107.4M | 排除；保留 package.json（hyperframes ^0.10.10）+ package-lock.json + receipt.md + test-2s/ 6.2M |
| whisper-cpp-v196/src/ | 49.1M（whisper.cpp 源码克隆，含 .git 8.4M） | 排除（可重克隆）；保留 receipt.md + test.wav/mp3（约 0.14M） |
| remotion/ | 6.9K | 保留 |
| v1 其余（backups/extract/receipts/qa/zip） | 约 0.2M | 保留 |

**releases/（42.1M，保留）**：DR-1216.1/CreativeDR/ 内 studio/ 20.5M（offline-3d GLB 资产 18.6M、203 个 .glb）、v7/.agents/skills 12.2M、skills/ 8.7M、MANIFEST.json 244.3K、desk.py、START_HERE.md；DR-1217/CreativeDR/ 345.7K（skills 267K、tests 26K、desk.py 12.8K、__pycache__ 21.2K 可排除无影响）。注：DR-1217 是增量覆盖层，**必须与 DR-1216.1 一起带走**才能回滚/运行。

**acceptance/（26.9M，保留）**：DR-1217-repair-20261217/ 15.9M（outputs/outputs-v2/outputs-v3 各约 5M + hair-reseed-final + backup-pre-repair.zip 91.2K + 验收备忘.md）、DR-1217-20261217/ 10.9M（outputs 四版各约 2.5M + smoke 811.9K）、DR-1216.1-20261216/ 2.4K。多版 outputs 是验收对照证据，如需再瘦可只留 outputs-v3/final，但默认保留。

### 2.3 精简排除清单（media）

必排除（2.15G）：

```
runtime/dr1217/venv/                      628.0M
runtime/dr1217/models/                    524.0M（*.onnx.json 等小文件可留）
v1/tools/python-media/venv/               891.8M
v1/tools/hyperframes/node_modules/        107.4M
v1/tools/whisper-cpp-v196/src/             49.1M
releases/DR-1217/CreativeDR/__pycache__/    21.2K（可有可无）
```

保留（78.5M）：releases/ 42.1M、acceptance/ 26.9M、projects/ 2.7M、v1 非 venv 部分约 6.6M（含 hyperframes/test-2s 6.2M）、runtime 配置/收据/freeze 约 2.3K、AGENTS.md。

---

## 三、跨目录重复与重建注意事项

1. **权重双份**：faster-whisper-small model.bin（461.1M，sha256 `3e305921…d671`）同时在 audit `lastmile-wave2/A/hf-cache/` 与 media `runtime/dr1217/models/`；piper zh_CN-huayan（60.3M）同样双份。两处都排除、迁移后重下一份即可。
2. **isnet/u2net 只在 audit**：`lastmile-wave2/B/models/isnet-general-use.onnx`、`u2net.onnx` 被 media `runtime/dr1217/config.json` 以绝对路径引用（asr/piper 路径也指向 audit）。排除权重后，恢复时须重下并**改写 config.json 路径**，否则 DR-1217 离线转写/配音/抠图不可用。runtime-receipt.json 已记录 whisper/piper 的字节数与 sha256，可校验重下结果。
3. **venv 重建依据齐全**：media 两处有 pip-freeze.txt / freeze.txt；audit 各 venv 无独立 freeze 文件，如需原样复现 lastmile 环境，靠对应报告（lastmile-wave*.md）与技能脚本的依赖声明重装，版本可能漂移——这是排除 audit venv 的主要代价，报告结论不受影响。
4. **node 重建依据**：audit `_toolchain/`、`lastmile-wave2/C/runtime/`、media `hyperframes/` 均保留 package.json + package-lock.json。
5. **证据媒体构成**（audit 保留部分内）：mp4 179.0M/261 个、png 96.2M/974 个、wav 60.1M、jpg 24.6M（已剔除环境目录统计）。其中 polish2-acceptance 126.2M 是流水线成品，建议必留；smoke* 约 140M 是「跑通」证据，如包体积仍需压缩，可作第三档可选排除（只留各 smoke 的 md/tsv/json 结论），audit 保留量可再降至约 283M——但会失去可复核的实物证据，默认不建议。
6. media 保留部分内媒体：glb 18.6M（releases 3D 资产）、png 15.4M、wav 12.0M、mp4 2.0M（acceptance/projects 为主），均为发行/验收资产，保留。

## 四、建议打包口径（一句话）

两目录按上列「必排除 + 可选排除（克隆仓）」过滤后打包，约 **501M**；报告、脚本、流水线成品、DR-1216.1+DR-1217 发行包、验收证据全保留，venv/node_modules/权重/缓存/克隆仓迁移后按 freeze/lock/receipt 重建。
