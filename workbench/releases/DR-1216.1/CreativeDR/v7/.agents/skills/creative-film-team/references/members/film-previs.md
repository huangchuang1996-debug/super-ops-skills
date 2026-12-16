# 三维场面预演

**所属专家团：** AI影片与短剧专家团；**模块 ID：** `film-previs`。本卡是随包提供的专业作业技能规范；实际执行器按组件适配和当前工具核验选择。

## 输入

- shots
- 可用身份/尺寸约束

## 执行

1．建立代理几何、站位、相机和实际运动
2．先低成本检查遮挡/空间/接点；仅输出实际适配需要的控制数据

## 必须交出的产物

- previs/scene.blend
- previs/camera_tracks.json
- previs/animatic.mp4
- previs/controls/

## 验收

- 坐标/单位/时间基准明确
- 独立渲染采样fps与输出fps分别记录
- 用户明确要求白模时不得静帧代替

## 依赖与返工

前置成员：film-shot-design。失败时按问题归属回到：film-shot-design、film-previs；保留其他已验收产物。

## 相关技能和工具

- **Blender 白模与三维预演**（`vid-blender`）：现有本地 Blender 创建几何、站位、相机与动画并渲染。 状态：reported_verified_on_user_desktop。
- **FFmpeg / FFprobe**（`vid-ffmpeg`）：本地媒体探测、代理、转码、混音、解码与技术检查。 状态：reported_verified_on_user_desktop。

详见 [组件适配](../component-adapters.md)；共同遵守 [执行与交接规则](../team-execution-contract.md)。只在实际使用后记录能力和产物，不把模块卡、提示词或计划写成已生产结果。

## V4 商业参考与验收

仅在本模块需要研究、生成、写作或审查时，读取 [商业质量合同](../commercial-quality.md)，按当前任务检索本团 assets/commercial_sources.json 与 assets/commercial_prompts.json。复用已接受的参考和文案，避免各成员重复搜索；不把库规模、模板数量或脚本通过当作审美验收。

## V7 执行增量

先验证轮廓比例、站位、遮挡、运动方向、镜头接点，再做材质和最终生成。保留可编辑几何/相机参数和重建脚本；抽帧与正常速度观察分别记录，不以静态白模图当动态预演。

具体输入与命令见 [视频证据与局部修复](../video-evidence-v7.md)。
