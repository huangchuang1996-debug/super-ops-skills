# NOTICE — giveaway-random-draw

- 来源：Crowd9/giveaway-skills（skills/giveaway-random-draw），MIT License，LICENSE 随装。
- 窄增量：直播福袋/弹幕抽奖可验证公平开奖——开奖前先公布名单+规则承诺哈希、种子取自开奖后才产生的公开信标（drand/NIST）、哈希排序人人可复算、设候补中奖者、留审计记录；库内此前无抽奖件。
- 脚本已审未运行：scripts/draw.py（纯 Python 标准库；联网仅读公开信标 api.drand.sh 与 beacon.nist.gov，无 key、无账号；只写用户指定的审计/中奖名单输出路径，自测只写临时目录）、scripts/style_check.py（纯标准库；subprocess 仅在自测内跑自身校验临时文件）。安装不等于运行。
- 外部数字禁用：源文件“typical figures/典型活动”类表述一律不得当作证据引用；奖项数、层级、权重、日期全部由用户自定。
- 未装面：RANDOM.ORG 签名 API 与 Gleam 平台路径仅为源文件提及的第三方选项，未安装、不走 API；同仓 giveaway-winner-structure / winner-communications / results-review 未装，SKILL.md 内引用到这些件的步骤跳过。
- 真实抽奖须用户逐项批准：规则、奖品、名单、中奖者公布方式；中奖者身份信息只放私有审计文件，不得公开；开奖前须用户自行核对平台规则与当地法规，本件不作法律意见。
- 抽奖名单含个人信息（邮箱/账号），按敏感数据处理：只用用户提供的导出文件，不采集、不外传。
