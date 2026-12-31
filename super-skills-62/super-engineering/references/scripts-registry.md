# 脚本登记（super-engineering，共 80 个）

全部未运行复核（未审），不推荐直接运行；运行前逐个读源码，核依赖、输入输出、网络与付费/凭据风险。推广/云上传类一律不用。

| 来源技能 | 路径（custom-skills 内） | 依赖（静态抽取） | IO（静态推断） | 处置 |
|---|---|---|---|---|
| agentic-readiness-assessment | agentic-readiness-assessment/scripts/validate_report.py | argparse | 命令行参数 | 未审不推荐运行 |
| agentic-readiness-assessment | agentic-readiness-assessment/tests/test_validate_report.py | tempfile,unittest,validate_report | 网络请求 | 未审不推荐运行 |
| apollo-kotlin | apollo-kotlin/scripts/list-apollo-kotlin-normalized-cache-versions.sh | 标准库/未明 | 未明 | 未审不推荐运行 |
| apollo-kotlin | apollo-kotlin/scripts/list-apollo-kotlin-versions.sh | 标准库/未明 | 未明 | 未审不推荐运行 |
| captcha-solver-local | captcha-solver-local/scripts/captcha_local.py | argparse | 命令行参数/文件读写 | 未审不推荐运行 |
| captcha-solver-local | captcha-solver-local/tests/synthetic_test.py | io,random,string,subprocess | 文件读写/子进程 | 未审不推荐运行 |
| constraint-driven-development | constraint-driven-development/scripts/quality-gate.mjs | node:fs | 命令行参数/文件读写 | 未审不推荐运行 |
| electron-drive-skill | electron-drive-skill/scripts/daemon.mjs | http,node:child_process,node:crypto,node:fs | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| electron-drive-skill | electron-drive-skill/scripts/drive.mjs | http,node:child_process,node:fs,node:http | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| electron-drive-skill | electron-drive-skill/scripts/lib.mjs | node:crypto,node:fs,node:os,node:path | 文件读写 | 未审不推荐运行 |
| electron-drive-skill | electron-drive-skill/scripts/lib.test.mjs | assert,node:assert,node:fs,node:os | 文件读写 | 未审不推荐运行 |
| get-available-resources | get-available-resources/scripts/_common.py | argparse,math,stat | 命令行参数/文件读写 | 未审不推荐运行 |
| get-available-resources | get-available-resources/scripts/accelerator_diagnostics.py | argparse,_common,snapshot_tools | 命令行参数 | 未审不推荐运行 |
| get-available-resources | get-available-resources/scripts/detect_resources.py | argparse,csv,datetime,importlib | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| get-available-resources | get-available-resources/scripts/plan_workload.py | argparse,math,_common,snapshot_tools | 命令行参数 | 未审不推荐运行 |
| get-available-resources | get-available-resources/scripts/snapshot_tools.py | argparse,copy,datetime,_common | 命令行参数 | 未审不推荐运行 |
| git-guardrails-claude-code | git-guardrails-claude-code/scripts/block-dangerous-git.sh | 标准库/未明 | 未明 | 未审不推荐运行 |
| incident-commander | incident-commander/scripts/incident_classifier.py | argparse,datetime | 命令行参数 | 未审不推荐运行 |
| incident-commander | incident-commander/scripts/pir_generator.py | argparse,datetime,collections | 命令行参数 | 未审不推荐运行 |
| incident-commander | incident-commander/scripts/timeline_reconstructor.py | argparse,datetime,collections | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/accessibility_audit.py | argparse,subprocess,dataclasses,common | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/app_launcher.py | argparse,contextlib,subprocess,time | 命令行参数/网络请求/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/app_state_capture.py | argparse,subprocess,datetime,common | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/appearance.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/build_and_test.py | argparse,time,app_launcher,common | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/clipboard.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/__init__.py |  | 未明 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/cache_utils.py | contextlib,time,datetime,common | 文件读写 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/device_utils.py | subprocess | 子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/duo_backend.py | hashlib,math,platform,subprocess | 子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/env_config.py | 标准库/未明 | 未明 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/hang_pipeline.py | hashlib,itertools,math,collections | 子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/hang_sessions.py | contextlib,secrets,signal,time | 文件读写 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/idb_utils.py | functools,subprocess, | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/common/screenshot_utils.py | base64,subprocess,tempfile,datetime | 文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/container.py | argparse,contextlib,plistlib,shutil | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/duo.py | argparse,math,time,common | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/gesture.py | argparse,time,common | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/hang_watcher.py | argparse,contextlib,select,signal | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/keyboard.py | argparse,time,common | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/localization_audit.py | argparse,plistlib,dataclasses | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/location.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/log_monitor.py | argparse,signal,subprocess,datetime | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/media.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/model_inspector.py | argparse,plistlib,xml | 命令行参数/文件读写 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/navigator.py | argparse,time,dataclasses,common | 命令行参数 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/privacy_manager.py | argparse,subprocess,datetime,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/push_notification.py | argparse,subprocess,tempfile,common | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/screen_mapper.py | argparse,subprocess,collections,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/sim_health_check.sh | 标准库/未明 | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/sim_list.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/simctl_boot.py | argparse,subprocess,time,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/simctl_create.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/simctl_delete.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/simctl_erase.py | argparse,subprocess,time,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/simctl_shutdown.py | argparse,subprocess,time,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/simulator_selector.py | argparse,subprocess,datetime | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/status_bar.py | argparse,subprocess,common | 命令行参数/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/test_recorder.py | argparse,subprocess,time,datetime | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/visual_diff.py | argparse | 命令行参数/文件读写 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/xcode/__init__.py |  | 未明 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/xcode/builder.py | subprocess,common, | 子进程 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/xcode/cache.py | shutil,datetime | 未明 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/xcode/config.py | datetime | 文件读写 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/xcode/reporter.py | common | 未明 | 未审不推荐运行 |
| ios-simulator-skill | ios-simulator-skill/scripts/xcode/xcresult.py | subprocess | 子进程 | 未审不推荐运行 |
| mastery-runbook | mastery-runbook/scripts/runbook_server.py | argparse,mimetypes,threading,time | 命令行参数/网络请求 | 未审不推荐运行 |
| plugin-forge | plugin-forge/scripts/bump_version.py | argparse | 命令行参数/文件读写 | 未审不推荐运行 |
| plugin-forge | plugin-forge/scripts/create_plugin.py | argparse | 命令行参数/文件读写 | 未审不推荐运行 |
| pydantic-models-py | pydantic-models-py/assets/template.py | datetime,pydantic | 未明 | 未审不推荐运行 |
| screenshot | screenshot/scripts/ensure_macos_permissions.sh | 标准库/未明 | 命令行参数 | 未审不推荐运行 |
| screenshot | screenshot/scripts/take_screenshot.ps1 | 标准库/未明 | 未明 | 未审不推荐运行 |
| screenshot | screenshot/scripts/take_screenshot.py | argparse,datetime,platform,shutil | 命令行参数/子进程 | 未审不推荐运行 |
| selenium-skill | selenium-skill/scripts/scaffold-project.sh | 标准库/未明 | 网络请求 | 未审不推荐运行 |
| supply-chain-guard | supply-chain-guard/scripts/scan-all.sh | 标准库/未明 | 命令行参数 | 未审不推荐运行 |
| supply-chain-guard | supply-chain-guard/scripts/scan-ci.sh | 标准库/未明 | 命令行参数 | 未审不推荐运行 |
| supply-chain-guard | supply-chain-guard/scripts/scan-npm.sh | 标准库/未明 | 命令行参数/子进程 | 未审不推荐运行 |
| supply-chain-guard | supply-chain-guard/scripts/scan-python.sh | 标准库/未明 | 命令行参数/子进程 | 未审不推荐运行 |
| wizard | wizard/template.sh | 标准库/未明 | 命令行参数/网络请求 | 未审不推荐运行 |
| wp-performance | wp-performance/scripts/perf_inspect.mjs | node:fs,node:path,node:child_process | 命令行参数/文件读写/子进程 | 未审不推荐运行 |
