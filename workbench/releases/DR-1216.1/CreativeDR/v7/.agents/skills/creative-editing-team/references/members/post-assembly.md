# 主剪辑与节奏

**所属专家团：** 实拍剪辑与后期专家团；**模块 ID：** `post-assembly`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- selects
- 真实媒体

## 执行

1．主剪辑建立唯一时间线并组接
2．先审完整内容节奏，接收图像/动效团的必要B-roll

## 必须交出的产物

- edit/project/
- edit/timeline.json
- edit/rough.mp4

## 验收

- 选段时间与原素材对应
- 不以机械去静音代替叙事判断

## 依赖与返工

前置成员：post-select。失败时按问题归属回到：post-select、post-assembly；保留其他已验收产物。

## 相关技能和工具

- **CapCut video-editing + stdraft-builder + web-collaborative-editing**（`vid-capcut-edit`）：普通已连接账户下进行粗剪、字幕、原子后期和草稿保存；导出单独取回结果。 状态：installed_skill_read_runtime_not_retested。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 执行增量

EDL 每段写源入出帧、理由和输出位置；使用 timeline 做精确有理时间映射。原时序锁定时使用 locked_source_timeline，禁止遗漏或重排源帧；跨词切口先修正，再实际渲染/回听。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
