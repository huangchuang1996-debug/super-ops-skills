# 本地语音

统一使用scripts/transcribe_local.py，运行时从当前主目录media-ops/config.json读取。模型为官方模型库固定small-q5_1多语量化模型，源版本和SHA-256见安装包manifests/runtimes.json及安装后的media-ops/runtime-receipt.json。

输出TXT/SRT/VTT/JSON与源哈希/日志。多音轨显式选流，不自动混音；纯全零PCM跳过模型并标记；其他无输出仍不能证明没人讲话。--word-timestamps提供实验性token DTW，不作逐字精确、说话人识别或任意稿件强制对齐承诺。

语音识别保留原文，已知控制样例“和”可能识别为“核”；原始识别与人工修订分开。视频风险预审用guoshen统一抽取，避免重复识别。所有识别本地完成；明确选择云端处理时才按当前授权调用相应后端。
