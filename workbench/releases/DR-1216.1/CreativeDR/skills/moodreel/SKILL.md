---
name: moodreel
description: 对两条本地视频做定量逐镜或逐帧核验。用于同一视频两版的节奏、切点早晚或漏镜、动效复刻前后差异、对照小样和有偏移的画面审片。普通单片剪辑、转码、写脚本或只找原片时间码无需加载。
license: MIT
---

# Moodreel 本地逐镜对照

根据本轮请求绑定用户授权使用的本地参考版和比较版，先确认两条文件和版本。仅分析时直接做对照，已经有合格读回结果时据当前问题补差。缺比较版时可以从原片提取时间码及画面，不能把单片分析说成两版比较。用户要制作用已有剪辑或动效工具，有两版导出后再接本技能验收。

使用本技能 `scripts/run.py` 和已有 `python3.12`、NumPy、OpenCV、Pillow、FFmpeg/FFprobe。Mac 上当前 Python 位于 `~/.local/bin/python3.12`。两个子命令各写一个新目录，可并列在本次任务中：

- `python3.12 -B scripts/run.py compare REFERENCE.mp4 REVISION.mp4 --out WORK/compare`。生成 `compare.json`、`COMPARE.txt`、`pairs.jpg`，窗口按差异排序。默认用参考片检测窗，也可用 `--every 1.0` 固定窗口，或 `--shots windows.json` 指定 `[[起秒,止秒,英文标签],...]`。已知两版起点有固定偏移时用 `--offset 秒`，含义为比较版时间等于参考版时间加该值。
- `python3.12 -B scripts/run.py diff REFERENCE.mp4 REVISION.mp4 --out WORK/diff`。生成 `diff.json`、`DIFF.md`、`worst.jpg`，列出匹配切点及帧偏差、缺切、额外切点、片长和异常候选。帧数以参考视频帧率为基准，源帧率不同、变帧率或转场软边界时，应以真实时间戳或定点帧复查。

用户问“哪一镜节奏不对”先看 `compare`，问“早晚几帧或有没有漏切”优先 `diff`，同时问两种再组合。比较前记录文件对应关系和片段区间。相同画幅和用途下结构、亮度、运动数值有较好的可比性。固定时间窗与自动检测的实际镜头分别标明。两种子命令只在各自版本可比较的范围内解释；转码、尺寸变化、故意换主体或画幅会影响数值。人工打开对照图，具体行为核源帧；单个相似度或异常提示不作为主观质感和业务验收。

本机适配固定 [Moodreel 上游提交](https://github.com/gnipbao/moodreel/tree/b2193a560e6abd9ec91cbc318d9213c60aafb133)，使用其逐镜比较和切点分析实现。适配只处理本地素材，媒体解析限定本地文件与管道。向任务目录输出证据，源视频原件只读。

两版已知是同一连续动效、且需要定位变化区间时，直接按动作阶段或固定时间窗对照。
