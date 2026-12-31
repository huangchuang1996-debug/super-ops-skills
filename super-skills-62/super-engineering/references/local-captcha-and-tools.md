# 本地验证码与工具登记

## 本地验证码识别（核心模块，纪律见 SKILL.md）
- 类型与主路：数字/字母/中文图形码 OCR（ddddocr）；文字点选定位；滑块缺口单图 YOLO 检测（captcha-recognizer，输出 box/center/confidence，合成样本 11/12 中心误差 ≤4.3px）；cv2 双路交叉校验（alpha 掩膜模板匹配+Canny 边缘，两路 6px 内一致才平均）。
- 止损：每会话最多 3 次（同图最多提交 3 次、同会话最多换 3 张图，换图计入预算）；低置信、双路不一致、图损坏不提交；到限转机主本人。
- 边界：token 型（reCAPTCHA/hCaptcha/Turnstile/行为评分）本地无解，走正常浏览器或人工；不找付费打码、不绕过逻辑、不重放接口、不伪造 token、只用于自有账号正常登录；手机号/邮箱验证码、实名、绑卡须机主本人。
- 旋转验证码仅方法登记，未本地实现；真遇到再自建，不克隆运行上游代码。禁商用组件只登记。
- 脚本：scripts/captcha_local.py 与 tests/synthetic_test.py，依赖 ddddocr/captcha-recognizer/OpenCV，输入图片路径输出坐标/文本；本轮未运行复核，运行前先读脚本与 SKILL.md 纪律。

## 工具登记（未审不推荐运行）
- 系统截图：多平台捕获与权限预检，脚本含 PowerShell/Swift 辅助；属自动化工具，登记不融合。
- 主机资源盘点：CPU/内存/磁盘/cgroup/加速器限额的脱敏 JSON 快照与保守规划；脚本 5 个未审。
- Chrome DevTools MCP：浏览器调试/性能/网络检查登记件，未安装；方法并入 super-web 质量审计。

## 来源技能索引（1，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `captcha-solver-local`（核心融合）
