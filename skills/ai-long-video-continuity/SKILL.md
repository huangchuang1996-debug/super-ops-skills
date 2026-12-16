---
name: ai-long-video-continuity
description: AI 超长视频连贯性缺口包：长片场记台账（人物/服装/道具/场景状态机）、分段接缝质检（末帧首帧 PSNR 与色差）、漂移审计（canon 对照拼图与评分表）。与 character-anchor、character-consistency、character-continuity、video-prompt-director 串成 ai-short-drama 链时使用；多段拼接、同一角色多镜头、超 10 秒长片必用。本地脚本，无 API。
---

# AI 长片连贯性缺口包

Muse 原生视频单段约 10 秒、720p、24fps，长片只能分段生成再拼接。本包补三件模型补不了的事：状态不乱、接缝可测、漂移可见。

## 流程

1. **建台账**：开拍前 `scripts/ledger.py init <项目目录> --title 片名`，生成 `production-bible.md`（制作圣经）、`shot-ledger.json`（逐镜台账）、`character-state.json`（人物状态机）。人物黄金参考先走 `character-anchor` 建库、`character-consistency` 出三联设定图，canon 帧路径写进台账。
2. **逐镜登记**：每生成一段，`ledger.py add-shot` 登记镜号、时长、人物、服装、道具、场景、机位、提示词版本、文件路径；服装道具变化用 `ledger.py set-state` 改状态并写明剧情原因。没有登记的段不许拼进成片。
3. **状态冲突检查**：拼片前 `ledger.py check`，查服装/道具/场景无原因跳变、人物左右位置互换、镜号缺失、时长合计与目标不符。冲突不解决不拼。
4. **接缝质检**：每处拼接跑 `scripts/seam_qc.py 前段.mp4 后段.mp4`，抽前段末帧与后段首帧，算 PSNR 与平均色差，出判定：同场景连续动作要求 PSNR 高、色差小；换场切镜只查色调跳变与人物位置。数值只是筛子，身份与动作仍须抽帧肉眼核。
5. **漂移审计**：每 6–10 镜跑 `scripts/drift_audit.py --canon canon.png --shots 段1.mp4 段2.mp4 ... --out 审计图.jpg`，拼 canon 对照图并生成评分表模板；逐镜按脸型、五官、发型、服装、体型五项 0–2 分打分，任一项 0 分或总分低于 6 的镜重抽，不带病拼接。审计图与评分表回读后再交付。
6. **验收**：成片回读时长、分辨率、帧率、接缝清单、审计结论；瑕疵先说。先一条样本后批量。

## 硬规矩

- 无锁脸保证：台账与审计只降低漂移率并抓住漂移，不承诺逐帧同脸。
- 真人素材先确认自有或已授权；不做人脸识别模板，审计是视觉对照不是生物识别。
- 不接 Seedance、Kling、Veo、LibTV、Muse4AI 等外部付费视频 API；生成走 Muse 自身能力。
- 标题字幕后期加，不指望模型渲染文字。
- 脚本只用本地 ffmpeg 与 Pillow，无网络调用；运行前先审。

## 文件

- `templates/production-bible.md` 制作圣经模板
- `templates/drift-rubric.md` 漂移评分标准
- `scripts/ledger.py` 场记台账与状态冲突检查
- `scripts/seam_qc.py` 接缝质检
- `scripts/drift_audit.py` 漂移审计拼图与评分表
