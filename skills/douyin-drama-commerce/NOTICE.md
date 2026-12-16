# NOTICE — douyin-drama-commerce

- 来源：anyhui/douyin-drama-commerce-skill，MIT License，Copyright (c) 2026 douyin-drama-commerce-skill contributors，LICENSE 随附。
- 安装内容：SKILL.md（74 行）+ references 3 件（compliance-safety / current-platform-verification / workflows）+ examples/scaffold.md + scripts/drama_commerce_gen.py（234 行）。
- 脚本审查：drama_commerce_gen.py 仅用 Python 标准库（argparse / json / sys / dataclasses / decimal / pathlib），无网络请求、无凭据、无 API Key、无子进程；离线冒烟通过（`--help` 与示例 JSON 脚手架生成正常）。脚本只生成确定性创意脚手架，不是平台事实、审核结论或业绩预测。
- 未复制：evals / tests / .github CI（与方法使用无关）。
- 安装方式：GitHub raw 拉取，未做克隆；2026-12-11 交叉并行线 1ps（GitHub 技能 21 轮——电商）。
- 使用注意：
  - 证据三态：用户陈述标“输入”、公开来源标“证据”、推断标“假设”、未知标“待核验”；不得虚构价格、资质、销量、效果或账号数据，不得输出“爆款保证”“必过审”“预计销量”。
  - 平台规则、类目准入、费用、阈值、流量机制、广告政策须查带日期的官方资料并记录访问日期与有效期；无法核验则明确阻塞发布。
  - 不代操作账号、不绕过登录/验证码/反爬/风控/审核；发布或开播仍需账号所有者最终确认。
  - 与已装 drama-commerce 分工：本件补证据分级 + 合规核验 + 达人/直播工作流 + 测量复盘工作流，后者管短剧带货制作流（钩子公式库/分镜规范/AI 视频提示词）。
- 外部数字禁用；门店数据只作参考。

- 注册补记（2026-12-11 交叉并行线 1pr 电商二十一轮）：1ps 于 04:24 落盘后未入 catalog；1pr 本轮复核：MIT LICENSE 实读，SKILL.md 74 行，scripts/drama_commerce_gen.py（234 行）py_compile 通过，无联网/凭据/API 面，与 1ps NOTICE 所述一致，予以登记入 catalog，库计数 +1。
