---
name: media-audio-source-track
description: 用于保留原配乐或从原片抽取指定音轨，做精确复制和比对。
---


# 用于保留原配乐或从原片抽取指定音轨，做精确复制和比对


检查源片实际音频流、语言、起始时间和时长。兼容输出时用 FFmpeg 音频流复制，选择正确 `-map`，保持第一帧对齐；剪裁、重采样和变速在需求允许时做，并记录处理。原声直复制可用同一音频流的 `ffmpeg -v error -i INPUT -map 0:a:0 -c copy -f streamhash -hash sha256 -` 分别核源文件和成片。补查 start time 和音轨时长，音轨哈希一致不能单独证明画面卡点。

# 参考来源

- https://ffmpeg.org/ffmpeg.html

- https://ffmpeg.org/ffmpeg-formats.html
