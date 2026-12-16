# 转写与字词对齐

**所属专家团：** 实拍剪辑与后期专家团；**模块 ID：** `post-transcribe`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- 真实音轨
- 素材索引

## 执行

1．复用已有本地Whisper或StoryToolkitAI转录
2．回听关键专名及低置信区间，保留原始时间码

## 必须交出的产物

- transcript/segments.json
- transcript/subtitles.srt
- 专名疑点表

## 验收

- 无音轨不编台词
- 字幕与实际说话内容匹配

## 依赖与返工

前置成员：post-ingest。失败时按问题归属回到：post-transcribe；保留其他已验收产物。

## 相关技能和工具

- **Whisper 本地转写**（`vid-whisper`）：本地已有模型推理，输出真实时间码。 状态：reported_verified_on_user_desktop。
- **StoryToolkitAI 本地转录与选段**（`vid-storytoolkit`）：本地转录/索引、Story Editor 与 EDL/XML 交接；可由宿主完成文本推理。 状态：author_docs_verified_not_installed。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 执行增量

保存词级 words 与来源，按实际音轨偏移统一到首视频帧时刻。用 video_evidence.py timeline 生成 packed transcript 与最终 EDL 字幕；打包只是索引，低置信内容仍需回听。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
