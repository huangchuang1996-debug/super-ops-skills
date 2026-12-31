# 数字人接段体系、声音锁定与beat拆解表

> 来源与状态：B路亲读 feicaiclub/ai-avatar-skill、towardsyoung/muse-digital-human（无许可证字段，只登记机制）、builder2ai/builder2-digital-human、beatra-ai/viral-video-remake-skill、yanhua1010/self-media-content-workflow。付费生成另批；AI探店/数字人必打标识，不冒充真人顾客达人；肖像素材不入库只索引交付物。

## 接段体系
- 同图锚定+首尾帧同图闭环：多段生成共用锚图，段末帧=下段首帧，接缝逐帧查脸/手/背景漂移。
- 少段数优先：分段表先定段数与每段台词，生成前7项确认（锚图/台词/声音/时长/标识/额度/验收帧）+额度预算（来源例≤4段留2段修复，按批准额度定）。
- picture-lock定剪：画面锁定后再配音/换声，换轨后验画面码流逐帧不漂移。
- 先表演后换声：先拍/生成表演轨，再按口型配音；剪点用原帧接动作，台词重叠留几字剪辑余量。
- 区域Lab 3D LUT接缝调色：接缝两侧同LUT校正，抽帧对比肤色与背景。

## 声音与台词校验
- 7维实测声音锁定：音色/语速/停顿/重音/情绪/口音/响度逐维登记基准样本，换段复测；细则见 super-audio 对应文件。
- 逐字台词硬校验：生成后转录与台词逐字对，错字用拼音定向修复重生成该段；数字读法预确认（如43念四三还是四十三、单位读法）写进台词表。
- 本地开源链（Qwen-Image-Edit-2511+Qwen3-TTS+InfiniteTalk/Wan2.1等）只登记选型卡与模型许可证逐件表，硬件门槛高，未批准不部署不运行外部代码；量脸/声纹/咬字过关阈值待本队实测校准。

## Beat拆解（复刻只拆结构）
- beat table带时间码+六维评分+shot list画面/旁白分离；beat frames分Hook/Demo/Benefits/CTA；快切长片改分段素材+timecoded edit list。
- 模型规格表（Seedance/Wan/MiniMax H3等）作时效卡登记，交付前复核当期上限；渲染付费credits另批。
- 8视觉风格预设路由登记：风格先选档再写提示词，逐店固定不逐条漂移。
