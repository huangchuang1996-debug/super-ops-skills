# 声音节拍与字幕

**所属专家团：** 动效与产品演示专家团；**模块 ID：** `motion-sound-captions`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 实际旁白/音乐
- 时间线
- 精确文案

## 执行

1．用实际声音时长核时间；需要强节拍表达时校准转场
2．实现字幕与音效对位，保留声音与授权来源

## 必须交出的产物

- edit/audio/
- edit/captions.json
- edit/captions.srt
- beat_map

## 验收

- 旁白不被音乐遮盖
- 仅有文字计划时不声称已有配音
- 同步以实际导出结果复核

## 依赖与返工

前置成员：motion-build。失败时按问题归属回到：motion-shot-plan、motion-sound-captions；保留其他已验收产物。

## 相关技能和工具

- **Video Shotcraft：镜头、声音、剪映交接子集**（`vid-shotcraft`）：本地 Remotion，真实页面采集与镜头配方；按需使用无需 Key 的素材搜索。 状态：author_skill_read_not_installed。
- **Remotion Captions**（`vid-remotion-captions`）：使用已有/本地转写字幕，按 Caption JSON 处理与显示。 状态：installed_skill_read_runtime_not_retested。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。
