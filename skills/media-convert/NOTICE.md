# NOTICE — media-convert

- 许可证：MIT（见随附 LICENSE 原文，取自插件目录 `plugins/media-convert/LICENSE`）。
- 来源：romualdoag/romualdoag-public-skills（GitHub），插件目录 `plugins/media-convert/` 下 `skills/media-convert/` 全部文件，2026-12-11 经 GitHub 连接器逐文件拉取安装，未克隆仓库，原样不改。
- 脚本已审（安装时未运行任何脚本）：`scripts/` 内脚本无网络请求、无凭据读取、无 API Key；`os.environ` 仅用于工具路径覆盖（`MEDIA_CONVERT_FFMPEG` / `MEDIA_CONVERT_FFPROBE`）；`rmtree` 仅作用于临时工作目录；`check_prereqs.sh` 中的 curl 只出现在打印的手动安装步骤字符串中，脚本自身不执行网络操作。
