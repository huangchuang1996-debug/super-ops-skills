# V6 长久记忆、偏好与迭代

## 每次任务的最短接入

使用八团共享的持久目录。优先读取工作区 `creative_workspace.json` 的 `memory_root`；也可显式传 `--root` 或 `CREATIVE_MEMORY_ROOT`。路径未知时检查当前项目配置，不随意在各团/各临时任务创建新库。程序不读取其他对话、不联网、不训练模型。

1. 开始任务，用当前 team、workflow、brand、project、task 的真实 ID 执行 `recall`，将生效偏好和出处写进 brief 的 memory_context。写文案时另外用 `--team copy-strategy` 检索；支持团读取同一库，不再单独复制用户画像。
2. 明确用户反馈在授权范围内直接 `remember`。记录原话/出处、范围、slot 和 prefer/avoid/lock。既有明确授权无需再确认。单个项目选定的标题只保存为该项目 lock。
3. 修改已有偏好用同范围、同 slot 的 `--supersedes <id>`。撤销用 `retract --id ... --reason ...`。事件历史保留，撤销新偏好不会悄悄恢复被替换的旧偏好；要恢复时记录新的明确事件。
4. 实测产物、真实数据或用户反馈进入 `outcome`。模型推测只记 inferred，不能假称用户确认；单次点赞高不写成算法规律。用真实制作回执形成 workflow recipe，保留证据、适用范围和局限。
5. 阶段交付后完整 `export` 到新路径，随项目备份。迁移使用 `import`，相同 ID 内容不同会中止；不覆盖现库。V5 用 `migrate-v5`，不明范围/状态进入 quarantine 报告，旧目录完整保留。

```bash
python scripts/creative_memory_v6.py --root /实际共享目录 recall --team copy-strategy --project 小满桌-虚构文案练习
python scripts/creative_memory_v6.py --root /实际共享目录 remember --scope project --target 当前项目ID --slot copy.headline --polarity lock --statement '用户选定的原文' --source '本轮用户原话与日期'
python scripts/creative_memory_v6.py --root /实际共享目录 export --output /新文件路径/memory-export.json
```

命令中的示例路径由 Codex 依据真实工作区替换，用户不需要逐条执行。

## 优先级与边界

当前用户本轮明确指令优先。库内先看 explicit，再按 task > project > brand > workflow > team > global 的范围，最后看时间；同 slot 的其他候选也返回，便于发现冲突。未提供 project/brand ID 时，不读取所有项目偏好。过期热点退出 active，保留审计历史。置信度是记录属性，不是审美概率，也不是“更懂用户”的分数。

“重新定义自在办公”只锁定小满桌虚构练习的标题。文案团长期记住的是用户偏好品牌主张、广告表达和概念高度。不能因此让所有品牌都使用同一句标题，也不能全局禁用幽默。不要把“高级、克制”机械化成大色块和空白；材质、图像叙事、光线、信息层次和品牌资产都要实际核验。

## 可审查的迭代循环

| 环节 | 保存什么 | 如何改变下轮制作 |
|---|---|---|
| 偏好 | 原话、slot、范围、出处、有效期 | brief 自动带入适用约束 |
| 正反例 | 获准案例与拒绝案例的文件、具体原因 | 参考检索优先相近成功条件，避开已拒绝的具体错误 |
| 制作配方 | 模型/版本、参考资产、实际工具参数、裁切/字排、验收结果 | 重用已经证明有效的组合，不盲目整图重抽 |
| 实验 | 假设、控制变量、样本/时间窗、观测值、限制 | 决定保留/修订/证据不足；不把相关性当因果 |
| 知识更新 | 来源链接、读到的版本、失效证据 | 更新工具路由；不自动安装全索引 |

`outcome` 输入示例结构：`experiment_id, scope, target, observations, evidence[], decision(keep/revise/inconclusive), limitation`。记录结果不会自动改写偏好。制作方法的可逆调整可由已授权团队执行并记下原因；把推断扩大为用户长期身份/跨品牌偏好需要新的明确证据。

V6 实现为本地 SQLite 事务事件库，支持多团写入；导出包含项目锁、撤销、实验事件。它没有后台定时执行器，也不会跨设备自动同步。保持同一个持久目录并备份，才会延续到下一次 Codex 工作。不要把 DB、原始评论用户信息或登录状态公开推送到代码仓库。


## V7 索引与原始反馈

使用[V7读取与反馈](memory-context-v7.md)按需先读短索引、再展开原始事件；显式约束不因关键词或预算静默遗漏。仍用本文件规定的同一个共享数据库。检索频次、用户未反馈和内部自评不提升为用户认可；无自动后台任务。
