# NOTICE — mastery-runbook

- 来源：devdeepjs/mastery-runbook（MIT © 2026 Devdeep Shetranjiwala），原版安装。
- 许可：MIT（LICENSE 原文已实读，1078B）。
- 落盘（git blob SHA-1 校验通过）：
  - SKILL.md 5608B
  - references/authoring-guide.md 3892B
  - templates/manifest.json 1187B
  - templates/questions.json 1802B
  - scripts/runbook_server.py 52854B（已逐行读完 1072 行）
- 脚本审计结论：仅用 Python 3 标准库（argparse/json/mimetypes/os/sys/threading/time/urllib.parse/webbrowser/http.server/pathlib）；默认只绑 127.0.0.1；/figures/ 与 /files/ 有路径穿越防护（resolve + relative_to 校验，越界返回 403）；状态只写 runbook 目录下的 state.json（os.replace 原子替换）；无对外网络、无 subprocess、无 eval、无凭据读取。本地无害。
- 使用方式：`python3 scripts/runbook_server.py --dir <runbook> --port 8742 --open`；先 `--init` 脚手架，再 `--validate` 校验；不改权重、不联网、不采集。
