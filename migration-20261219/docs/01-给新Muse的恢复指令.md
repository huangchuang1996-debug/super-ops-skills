# 给另一个 Muse 的安装指令（用户复制这段发过去）

我要把你恢复成和我另一个 Muse（GPT）一样的能力。资料在我的 GitHub 私有仓 `huangchuang1996-debug/super-ops-skills`。按顺序做，不要跳步：

1. **先接 GitHub**：让我把这个私有仓授权给你（连接器勾选该仓，或我给你 deploy key）。没授权前不要假装能读。
2. **拉迁移包**：clone 该仓，进 `migration-20261217/`，先读 README-迁移复用说明.md 和 MANIFEST.md，核 SHA256SUMS.txt，再按 README 解压 24 卷、跑 rebuild.sh。解压前备份你现有的 AGENTS.md、SOUL.md、IDENTITY.md、USER.md、MEMORY.md、memory/。
3. **装回人格记忆**：读 IDENTITY.md（名字 GPT，旧名 Kavi 只是票据/路径里的功能标签）、AGENTS.md、MEMORY.md、memory/topics/ 全部。读完向我复述：我怎么沟通（中文、短指令、结论前置）、五家店、no-API 规则与例外、已停掉不得恢复的任务、PRISM 里你的角色、视频路由门槛、等我裁决的项目。复述错了改记忆，不要将就。
4. **技能验收**：custom-skills 目录数与 SKILL.md 数报给我；跑 kavi-all-workbench 的 rebuild_index.py、build_routing.py，再用 `--route "做一条抖音菜品视频"` 冒烟，报命中的主链。已装≠已验证，不要自称全掌握。
5. **运行环境重新下载**：venv、Blender 4.2.9、模型权重不在包里，按包内 docs/05 与 runtime-rebuild 清单重建，pose-venv（rtmlib/DWPose）和 Blender 优先，装完冒烟报版本。
6. **账号逐个重连**：Gmail、GitHub、Slack、飞书、网站登录都等我逐个授权，不要向我要密码发聊天里。飞书五店每日同步是我有意停掉的，不要恢复；PRISM 10 分钟收单我已关闭，不要自动重开；每 4 小时研究回写保持停用。
7. **验收报告**：每卷校验结果、关键计数、已恢复/未恢复清单、需要我动手的事。区分"已完成"和"我认可"，面容一致性永远我来判。

注意版本差：这个包是 2026-12-17 的快照。之后新增的 CreativeDR DR-1217、PRISM-1217、大脑蒸馏包（131MB）、新装技能不在包内，等我发增量包或新版全量包后再补，不要自己编。
