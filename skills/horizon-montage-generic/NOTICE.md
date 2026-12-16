# NOTICE — horizon-montage-generic

- 来源仓：y-wi/horizon-montage-generic（分支 main，2026-12-11 读取）
- 许可：MIT（LICENSE 原文随附）
- 安装内容：SKILL.md 原文 + LICENSE 原文。模板与脚本未随装。
- 脚本审查：已抽查 `template/scripts/analyze_reference.py`、`build_timeline.py`、`gen_shots.py`、`score.py`、`qa_sheet.py`、`register_horizons.py`，均为本地 JSON/ffmpeg/numpy/Pillow 处理；`gen_shots.py` 明确声明 provider-agnostic、自身不调用任何图片 API。图片生成由用户自选任意模型/工具完成，本技能不代调、不代登。
- 配套文件缺失说明：SKILL.md 引用的 `examples/every-word-becomes-a-world/` 示例与 Remotion 模板未随装，使用时从上游仓库取用。
- 定位：共享地平线 match-cut 蒙太奇方法（20–25 秒、30–40 静帧、地平线配准硬切+三段式文案+切点同步配乐+QA 表），区别于已装 editing-montage（通用剪辑）与 ugc-montage（UGC 蒙太奇）。
## 使用限制（大脑统一纪律）
- 参数须用户给真实数：涉及价格、时长、数量、效果等数字一律以用户提供的真实数为准，禁止编造、禁止引用外部数字。
- 外部数字禁用：不得把网上案例的 GMV/播放量/转化率当作本店数据或承诺。
- 不代登、不自动发布：不代用户登录任何账号，不自动向任何平台发布内容；发布动作一律由用户本人执行。
- 素材合规：只用自有或已获授权的素材；引用他人素材须附出处与授权声明。
