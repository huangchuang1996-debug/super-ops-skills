# NOTICE — media-sensitive

- 许可证：MIT（见随附 LICENSE 原文，取自插件目录 `plugins/media-sensitive/LICENSE`）。
- 来源：romualdoag/romualdoag-public-skills（GitHub），插件目录 `plugins/media-sensitive/` 下 `skills/media-sensitive/` 全部文件，2026-12-11 经 GitHub 连接器逐文件拉取安装，未克隆仓库，原样不改。
- 脚本已审（安装时未运行任何脚本）：`scripts/` 内脚本无网络请求（模型下载除外，见下）、无凭据读取、无 API Key；`os.environ` 仅用于工具路径；`rmtree` 仅作用于临时目录；`check_prereqs.sh` 中的 curl 只出现在打印的手动安装步骤字符串中，脚本自身不执行网络操作。
- 模型下载是可选步骤：`scripts/fetch_models.py` 仅在用户确认后才下载模型；下载走 https only、SHA-256 钉死、校验不匹配即删除。安装时未下载任何模型、未运行任何脚本。
- 许可证注意：其中 NudeNet 320n 权重许可证为 AGPL-3.0 衍生（上游元数据标注 MIT 与其自带 LICENSE 的 AGPL-3.0 不一致，技能自带披露）。该权重仅限本地个人使用，不得再分发或作为服务提供；相关法律确认归用户。
