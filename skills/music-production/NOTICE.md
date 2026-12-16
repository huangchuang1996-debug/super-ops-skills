# NOTICE — music-production（安装说明与使用边界）

- 来源：owoevan-dev/music-skill（MIT，Copyright (c) 2026 music-skill contributors），技能本体 skills/music-production，版本 0.14.0，2026-12-11 装入。
- 许可分层：原创代码与指导为 MIT（LICENSE）；`scripts/surge_host.py`、`scripts/surgefx_host.py`、`scripts/vst3_host.py` 三件为 GPL-3.0-or-later（见 LICENSES/GPL-3.0-or-later.txt），按本库 GPL 件先例只作内部使用、不对外分发。
- 脚本审查（2026-12-11，装入时未运行任何脚本）：脚本内无 API Key、无账号凭据、无数据回传；联网只在 `scripts/bootstrap.py`（从 GitHub/PyPI 拉取已钉死版本的可移植构建，哈希校验）与 `scripts/fetch_soundbanks.py`（从本项目 GitHub release 拉取音色库，逐个钉死 SHA-256）及插件安装（仅用户明确要求时）中出现；其余脚本均为本地音频渲染与校验。
- 安装不等于运行：首次使用前须经用户批准才跑 setup；setup 需 Python 3.10+、NumPy、FluidSynth 2.x、FFmpeg 6+，并一次性下载约 1GB（精简音色库约 3GB、完整约 12GB），云电脑无 GPU 也可用（本技能不需要 GPU 与音频模型），但下载与占用须用户先点头。
- 音色库权利：setup 自带音色库为 CC0 或公共领域（另有 MS Basic 为 MIT），用其渲染的音乐无需署名；用户自行追加的音色库按其自有条款处理；生成前须读 references/sources-and-rights.md。
- 能力边界：只写纯器乐（不唱歌、不写歌词）；每个音符可改可重渲染，不用音频生成模型；插件分数据插件与运行代码插件两类，运行代码的插件只在用户明确要求时才启用（`--code`）。
- 外部数字禁用：SKILL.md 与 references 内的效果、响度与时长数字均为方法与验收口径，不作五店参数。
