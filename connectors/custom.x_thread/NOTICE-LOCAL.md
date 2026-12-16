# 本地安装说明（2026-12-12）

来源 nyanshiba/muse-tan commit 63a8ecb9f27744f6505d9bd49edf796dcf0e9e50，MIT，LICENSE 随装。
脚本已审：x_thread.py / directnet.py 纯标准库；默认走环境代理访问 cdn.syndication.twimg.com 与 x.com 公开页面，不带账号/cookie/Key。`--direct-network` 会绕过代理直连并用 zone.hosts 钉 IP + DoH 解析，默认禁用、仅用户明确选择时用。
用法与限制见 CONNECTOR.md 与技能 x_post_fetch 的 NOTICE-LOCAL.md。
