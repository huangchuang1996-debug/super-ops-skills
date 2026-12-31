# 脚本登记（super-space-dashboard，共 4 个）

全部未运行复核（未审），不推荐直接运行；运行前逐个读源码，核依赖、输入输出、网络与付费/凭据风险。推广/云上传类一律不用。

| 来源技能 | 路径（custom-skills 内） | 依赖（静态抽取） | IO（静态推断） | 处置 |
|---|---|---|---|---|
| dashboard-reviewer | dashboard-reviewer/scripts/dashboard_kit.py | argparse,sskit_viz,sskit_io | 命令行参数/文件读写 | 未审不推荐运行 |
| dashboard-reviewer | dashboard-reviewer/scripts/sskit_io.py | codecs,csv,zipfile,xml | 文件读写/网络请求 | 未审不推荐运行 |
| dashboard-reviewer | dashboard-reviewer/scripts/sskit_viz.py | html,math,datetime | 未明 | 未审不推荐运行 |
| table-design | table-design/scripts/check_contrast.py | 标准库/未明 | 命令行参数 | 未审不推荐运行 |
