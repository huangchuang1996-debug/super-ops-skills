# 动效与产品演示专家团｜执行编排

## 成员与交接

| 专业技能模块 | 前置模块 | 主要输出 |
|---|---|---|
| [信息结构与演示脚本](members/motion-story.md) | 简报 | bible/message_map.json；bible/script.md |
| [真实产品采集](members/motion-capture.md) | motion-story | assets/product_captures/；状态说明和资产登记 |
| [设计系统与风格帧](members/motion-style.md) | motion-capture | design/tokens.json；design/styleframes/；design/motion_rules.json |
| [镜头语法与时间预演](members/motion-shot-plan.md) | motion-style | shots/shot_plan.json；edit/beat_map.json；previs/animatic.mp4 |
| [可控动画实现](members/motion-build.md) | motion-shot-plan | app/；renders/preview.mp4 |
| [声音节拍与字幕](members/motion-sound-captions.md) | motion-build | edit/audio/；edit/captions.json；edit/captions.srt；beat_map |
| [定向视觉与动效润色](members/motion-polish.md) | motion-build | 组件/镜头修订；reviews/shot_fixes.json |
| [渲染交付与审查](members/motion-render-qc.md) | motion-sound-captions、motion-polish | exports/master.mp4；源工程；reviews/qc.json；delivery_manifest.json |

## 轻量模式

- **use_when**：明确文案/已有UI状态，少量场景
- **retain**：["真实素材", "继承tokens", "1个关键动态样本", "完整预览与终检"]


## 完整模式

- **use_when**：多功能产品、复杂品牌视觉、知识过程或多画幅
- **add**：["信息映射", "真实页面采集", "镜头卡与准确demo", "声音节拍", "可编辑参数与独立审查"]


## 并行与顺序

- **allowed**：["脚本稳定后的独立UI采集", "按冻结tokens实现不同场景", "稳定时间线后的声音/字幕"]
- **sequential**：["内容到设计", "风格帧到动态样本", "样本通过到扩展", "实际音频到最终节拍"]
- **single_owner**：一个Remotion或HyperFrames主工程；二者择一


## 默认预算与停止条件

- **style**：一次有依据风格帧选择
- **pilot**：1个关键动态样本
- **preview**：1次整片预览后只修缺陷
- **render**：局部参数检查与静帧优先；不反复全片高成本渲染


## 跨团交接

- {"from": "ui-design", "purpose": "产品真实性与视觉规范", "contract": "真实页面状态、设计tokens、精确内容、可展示数据"}
- {"from": "copy-strategy", "purpose": "表达结构", "contract": "事实表、核心信息、旁白/屏幕文案与观看目标"}
- {"to": "footage-post", "purpose": "作为成片内的一个动效片段", "contract": "片段时长、帧率、音频归属、可编辑源和重渲范围"}


轻量模式合并执行者和中间文档；仍保留必要检查。active_members 是分工建议，不自动删除依赖或冒充完成。

各成员可合并由一人顺序执行。实际开了子代理才填写独立代理回执。输出与原生产工作流共用资产 ID；一个最终文件只有一个责任团。

## V4 升级

八团保持独立。原64个模块继续使用；图片团增加6个复刻模块，后期团增加8个视频复刻模块，总计78个。新增image-replica与video-replica两条路线，共12条工作流、90个阶段。按workflow_member_ids选择当前成员，避免普通任务承担无关专项。

商业资源通过各团SKILL入口直接可见，包含原创prompt卡、来源索引、质量合同和锁定复刻合同。模块与素材、模型、账号的状态分别记录；可用来源不代表外部工具已连接。
