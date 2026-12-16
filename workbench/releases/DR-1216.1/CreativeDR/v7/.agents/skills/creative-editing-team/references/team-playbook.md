# 实拍剪辑与后期专家团｜执行编排

## 成员与交接

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [素材摄取与代理](members/post-ingest.md) | 简报 | media/index.csv；media/probe.json；必要代理和时码映射 |
| [转写与字词对齐](members/post-transcribe.md) | post-ingest | transcript/segments.json；transcript/subtitles.srt；专名疑点表 |
| [语义选段与纸面剪辑](members/post-select.md) | post-transcribe | edit/selects.csv；edit/paper_edit.md |
| [主剪辑与节奏](members/post-assembly.md) | post-select | edit/project/；edit/timeline.json；edit/rough.mp4 |
| [画面精修与辅画面](members/post-picture-finish.md) | post-assembly | 画面轨修订；必要B-roll/图形引用 |
| [声音与混音](members/post-sound.md) | post-assembly | edit/audio/；edit/mix.wav；声音来源表 |
| [字幕与屏幕文字](members/post-captions.md) | post-assembly、post-transcribe | edit/captions.srt；可编辑字幕轨或Caption JSON |
| [导出与视听验收](members/post-delivery-qc.md) | post-picture-finish、post-sound、post-captions | exports/master.mp4；按需平台/无字幕版本；reviews/qc.json；delivery_manifest.json |

## 轻量模式

- **use_when**：单素材短口播或已成片局部编辑
- **retain**：["原件/时间码", "真实话语", "局部修改", "实际导出QC"]
- **routing**：仅字幕或BGM修改直接进入对应模块，不重新粗剪


## 完整模式

- **use_when**：多机位、长访谈、复杂混合素材、品牌包装
- **add**：["完整索引与代理映射", "独立纸面剪辑", "声音/画面/字幕分轨", "多平台变体"]


## 并行与顺序

- **allowed**：["媒体探测与合法声音候选", "粗剪稳定后的画面/声音/字幕按轨工作"]
- **sequential**：["实际音轨到转写", "选段到粗剪", "内容定稿到精混精排"]
- **single_owner**：一位主剪辑合并所有轨道


## 默认预算与停止条件

- **rough_cut**：先1版内容粗剪
- **revision**：1轮有据内容修订后精修；用户修改优先
- **long_source**：按主题分块转写/检索，复用时间码；不重复全片转录


## 跨团交接

- {"from": "ai-film", "purpose": "接收生成镜头", "contract": "真实媒体、已选take、时长、来源与连续性约束"}
- {"to": "motion-design", "purpose": "必要标题/解释片段", "contract": "画幅、入出时刻、精确文案、透明/实底要求与版本"}
- {"to": "xiaohongshu-content", "purpose": "平台封面及文案", "contract": "实际成片卖点与已验收帧，不编造未出现内容"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。
