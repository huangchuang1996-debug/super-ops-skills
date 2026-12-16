# NOTICE — footage-to-vlog

- 来源仓：https://github.com/xiaopu-ai/footage-to-vlog（作者 xiaopu-ai）
- 许可证：MIT（LICENSE 原文随附）
- 安装内容：SKILL.md、LICENSE、references/（12 个方法文档，含 styles/ 四种风格手册 testimonial / launch / hype / manifesto）、assets/（PLAN 模板、配乐计划、LUT 来源说明）、scripts/（30 个，本地）、review/（本地审核台）、template/（Remotion 项目模板，含 OFL 字体及 LICENSES.md）。原文照搬，未改写。
- 剔除内容（须注明）：
  - `scripts/music_gen.py`、`scripts/sfx_gen.py`、`scripts/transcribe.py` 未装：三者均调用 ElevenLabs API（作曲 / 音效 / Scribe 转写），须 ELEVENLABS_API_KEY，属 API + 付费面。
  - `scripts/fetch_luts.sh` 未装：用 curl 从 Sony / 大疆官方地址下载 LUT，属下载类脚本。LUT 须用户自行提供或日后按 SOURCES.md 自行下载。
  - 因此本技能装后：配乐 / 音效 / 转写三路须用用户提供的文件或宿主自带生成工具；缺 ElevenLabs key 不是停工理由（skill 原文亦如此要求）。
- 脚本审查结论：其余 30 个脚本本地无害（ffmpeg、numpy、Pillow、jieba、opencv；review/serve_local.py 为本地 127.0.0.1 审核页）；capabilities.py 与 doctor.sh 只检查 ELEVENLABS_API_KEY 是否存在，绝不打印其值、不读 .env 内容；无自动发布、无代登录。
- 限制：
  - 六个审核节点必须停下来等用户拍板，不得一口气做到整片。
  - 品牌层级、Logo、口号、产品参数一律用用户提供的真实材料；画面不说谎，字卡不挡脸；参数对官方表，不得编造数字、价格、功效。
  - 不自动发布任何内容；成片只交付文件，由用户自行发布。
- 目录名：footage-to-vlog
