# 渲染交付与审查

**所属专家团：** 动效与产品演示专家团；**模块 ID：** `motion-render-qc`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 完整工程
- 已合并音频字幕
- 必要画幅规格

## 执行

1．渲染后实际解码/观察，必要多画幅重新排版
2．需要CapCut时按真实能力导入/保存/导出并保留源工程

## 必须交出的产物

- exports/master.mp4
- 源工程
- reviews/qc.json
- delivery_manifest.json

## 验收

- 代码图形不冒充CapCut原生可编辑图层
- 输出与工程版本对应
- 文字/音频/时长/技术参数分别过检

## 依赖与返工

前置成员：motion-sound-captions、motion-polish。失败时按问题归属回到：motion-style、motion-build、motion-sound-captions、motion-render-qc；保留其他已验收产物。

## 相关技能和工具

- **Remotion Render**（`vid-remotion-render`）：本地渲染视频/静帧，复用已有项目。 状态：installed_skill_read_runtime_not_retested。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。
- **CapCut video-editing + stdraft-builder + web-collaborative-editing**（`vid-capcut-edit`）：普通已连接账户下进行粗剪、字幕、原子后期和草稿保存；导出单独取回结果。 状态：installed_skill_read_runtime_not_retested。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 执行增量

从真实输出取同一时刻帧，按事先约定遮罩用 compare 检查锁定区。分开报告工程状态、被检查栅格和全片视听结果；抽样不足不能声称全帧，视频编码容差不能说完全不变。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
