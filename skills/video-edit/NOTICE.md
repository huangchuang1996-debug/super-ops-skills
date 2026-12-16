# NOTICE — video-edit

- 来源仓：YildizDikme/claude-video-edit（分支 main，2026-12-11 读取）
- 许可：MIT（LICENSE 原文随附）
- 安装内容：SKILL.md 原文 + LICENSE 原文。脚本未随装。
- 脚本审查：已抽查 `scripts/transcribe.py`（本地 faster-whisper/whisperkit 后端，离线 tokenizer 可避免联网；无 API 密钥、无凭证读取）与脚本清单（cuts/build/render/loudness 等均为本地 ffmpeg/Chrome 处理）。其余脚本使用前复核。
- 配套文件缺失说明：SKILL.md 引用的 `reference/audio.md`、`reference/style.md`、`shorts/SHORTS.md` 未随装，使用时从上游仓库取用。
- 定位：Talking-head/教程/讲解类口播视频剪辑方法（按词精准剪切、去重拍与停顿、字幕锁定动效卡片、响度处理、帧精确渲染），区别于已装 editing-montage（通用蒙太奇剪辑）与 focus-explainer-video（讲解动画）。
## 使用限制（大脑统一纪律）
- 参数须用户给真实数：涉及价格、时长、数量、效果等数字一律以用户提供的真实数为准，禁止编造、禁止引用外部数字。
- 外部数字禁用：不得把网上案例的 GMV/播放量/转化率当作本店数据或承诺。
- 不代登、不自动发布：不代用户登录任何账号，不自动向任何平台发布内容；发布动作一律由用户本人执行。
- 素材合规：只用自有或已获授权的素材；引用他人素材须附出处与授权声明。
