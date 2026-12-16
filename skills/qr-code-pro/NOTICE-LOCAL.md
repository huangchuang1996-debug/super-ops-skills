# 本地安装说明（2026-12-12）

来源：aicodedecode/awesome-muse-skills 原创层 skills/qr-code-pro/，commit 0101241a67839a482b38435fa5eb420551de5859，MIT（LICENSE 随装）。2026-12-12 awesome 批次安装，纯文档、无脚本。
本地适配：只用 static 静态码，不用依赖第三方跳转的 dynamic code；WiFi/支付等含凭据 payload 须用户明确要求才编码，默认不把密码写进二维码。实测本机未装 qrcode/segno 库、亦无 qrencode 命令，生成时需用已有工具或经用户同意装本地库；文中扫码可靠性为方法原则，未在本机验证。另修正上游一处密度表述错误（短 payload 应为更不密集）与列表格式故障。
