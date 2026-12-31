# FFmpeg 滤镜编码深度库（super-video-assemble references）

> 来源：github.com/FFmpeg/FFmpeg 及官方滤镜/编码文档（filters、loudnorm、concat、xfade 等条目）、FFmpeg Wiki 编码口径，2026-12-31 读原件提炼；本地旧技能 ffmpeg、ffmpeg-skill 两份 SKILL.md 全文亲读并入（原子清单见文末）。版本口径：上一轮核稳定版 9.1、本机实测 9.1（ffmpeg-skill 本机补记 2026-12-21）；许可证 LGPL-2.1+，GPL 组件须 `--enable-gpl`，只登记。**构建能力以本机探针为准**：滤镜/编码器是否编入随构建而变，先探后用，不假设。

## 1. 定位与选型判据

- FFmpeg 是确定性媒体管线：转码、重构图、滤镜链、响度、拼接、抽帧、导出规格都归它；它不做创意决策（切哪、留哪、好不好看归人/上游技能），只把已定参数执行成可验证产物。
- 无损优先：能 `-c copy` 完成（同编码拼接、换容器、抽流）就不重编码；必须改画面/声音（缩放、字幕烧录、响度、转场）才重编码，且只重编码一次到位，避免代际损失。
- 与剪辑软件分工：批量、规格化、可复现的变换走 FFmpeg；多轨精剪、关键帧动画走剪辑/Remotion/HyperFrames，成片母版再回 FFmpeg 做平台导出与质检。
- 与生成式视频分工：生成侧产画面素材，FFmpeg 负责把素材 conform 到统一规格（分辨率/帧率/色彩/响度）、拼接、烧字幕、导出；生成素材的帧率/色彩标签常不可靠，进管线先探针再规范化。

## 2. 环境门槛与构建探针（动手前先探）

```bash
ffmpeg -version                 # 版本与构建配置（--enable-gpl/libx264/libass 等）
ffmpeg -hide_banner -filters    # 滤镜清单：subtitles/ass/loudnorm/xfade/zscale/tonemap 是否在
ffmpeg -hide_banner -encoders   # 编码器：libx264/libx265/libsvtav1/libvpx-vp9/aac/libopus
ffmpeg -hide_banner -hwaccels   # 硬件加速可用项（nvenc/qsv/vaapi 等，随机器而定）
ffprobe -v error -show_format -show_streams in.mp4   # 素材真实参数，计划用真实数字
```

| 能力 | 依赖构建项 | 缺失时退路 |
|---|---|---|
| subtitles/ass 烧字幕 | libass | 改 drawtext 定时文字（需 libfreetype），或外挂字幕不烧录 |
| drawtext | libfreetype（+harfbuzz） | 预渲染透明 PNG/视频再 overlay |
| libx264/libx265 | --enable-gpl + 对应库 | 退原生编码器画质/体积变差，先报批换构建 |
| libsvtav1 / libvpx-vp9 | 对应库编入 | AV1/VP9 导出不可用，退 H.264 |
| zscale/tonemap（HDR→SDR） | libzimg | 退 colorspace 滤镜（只转矩阵不做真色调映射，HDR 会发灰）或 libplacebo（需 Vulkan） |
| loudnorm/silencedetect/scene | 原生滤镜，一般都在 | 无则响度/静音检测改人工+其他工具 |

- ffmpeg-skill 旧技能口径：需 FFmpeg 6.1+、Python 3.10+、纯标准库无云端；其脚本未审（见文末登记），本库命令骨架为原生 ffmpeg，不依赖该脚本集。
- 探针纪律：每台新机器/新构建先跑上表五条并留档；「文档里有」不等于「本机构建有」。

## 3. 滤镜链总原则

- 顺序：色彩/HDR 规范化 → 几何（scale/crop/pad/rotate）→ 时间（trim/setpts/fps）→ 合成（overlay/subtitles/drawtext）→ 音频（混音/响度）→ 编码。字幕必须在裁切/缩放之后烧，否则位置错位（ffmpeg-skill 原子）。
- 滤镜图两种写法：单链 `-vf`/`-af` 适合一条流；多输入/分流用 `-filter_complex` + 标签 `[v]`/`[a]` + `-map`，标签写错是最高频报错，先小图验证再扩。
- 时间基统一：拼接/转场前各段 `fps=30,setsar=1,format=yuv420p` + 音频 `aresample=48000` 对齐，否则 concat/xfade 报错或音画漂移。
- VFR 素材（手机/录屏）重编码即变 CFR：先 `fps=` 显式定帧率并登记，不假装保留可变帧率。

## 4. 几何滤镜：scale / crop / pad / overlay

```bash
# 保比缩放加黑边到 1920x1080 / 裁切填满 / 定宽偶数高
ffmpeg -i in.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2" out.mp4
ffmpeg -i in.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080" out.mp4
ffmpeg -i in.mp4 -vf "scale=1280:-2" out.mp4
# 强制偶数尺寸（编码器要求）
ffmpeg -i in.mp4 -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" out.mp4
# 竖屏重构图：横→竖居中裁 / 偏心裁（主体在右）/ pad 保全画面 / 模糊背景填充
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" v.mp4
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:x=(iw-1080)*0.66,setsar=1" v.mp4
ffmpeg -i in.mp4 -vf "scale=1080:-2,pad=1080:1920:0:(1920-ih)/2" v.mp4
ffmpeg -i in.mp4 -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" v.mp4
# overlay：logo 右上 / 画中画 / 定时出现
ffmpeg -i in.mp4 -i logo.png -filter_complex "[1:v]scale=200:-1[lg];[0:v][lg]overlay=W-w-24:24" out.mp4
ffmpeg -i main.mp4 -i cam.mp4 -filter_complex "[1:v]scale=480:-2[pip];[0:v][pip]overlay=W-w-24:H-h-24" out.mp4
ffmpeg -i in.mp4 -i sticker.png -filter_complex "[0:v][1:v]overlay=40:40:enable='between(t,2,5)'" out.mp4
# 旋转/翻转/黑边检测
ffmpeg -i in.mp4 -vf "transpose=1" out.mp4
ffmpeg -i in.mp4 -vf "cropdetect=24:16:0" -f null -   # 只测不写，读日志 crop 值
```

- 判据：16:9→9:16 裁切丢约 70% 宽度，主体不在中央必偏心裁或 pad/模糊填充；裁前先抽帧看主体位置，不盲裁（ffmpeg-skill 原子）。
- scale 算法：默认 bicubic 够用；缩小保细节可用 `flags=lanczos`，放大不创造细节、只选平滑档；像素格式在链尾统一 `format=yuv420p`。
- overlay 坐标系：`W/H` 是底图、`w/h` 是叠图；透明素材需带 alpha 的 PNG/视频，重编码默认丢 alpha，保 alpha 须显式选支持的编码/像素格式。

## 5. 转场与拼接：xfade / concat 三法

```bash
# xfade 交叉淡化（两段须同分辨率/帧率/像素格式；offset=第一段时长-转场时长）
ffmpeg -i a.mp4 -i b.mp4 -filter_complex \
 "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=2.5,format=yuv420p[v];[0:a][1:a]acrossfade=d=0.5[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 20 -c:a aac out.mp4
# fade 淡入淡出（单段）
ffmpeg -i in.mp4 -vf "fade=t=in:st=0:d=0.5,fade=t=out:st=7.5:d=0.5" -af "afade=t=in:st=0:d=0.5,afade=t=out:st=7.5:d=0.5" out.mp4
# concat demuxer：同编码参数无损拼（清单文件每行 file 'x.mp4'）
ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4
# concat filter：异源先规范化再拼（重编码）
ffmpeg -i a.mp4 -i b.mp4 -filter_complex \
 "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v0];\
  [1:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v1];\
  [0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 20 -c:a aac -b:a 192k out.mp4
```

| 拼接法 | 层级 | 重编码 | 适用 |
|---|---|---|---|
| concat protocol `concat:a\|b` | 字节 | 否 | 仅 TS 类流式格式，MP4 不可用 |
| concat demuxer `-f concat` | 包 | 否（-c copy） | 同相机同参数分段、无损快拼 |
| concat filter | 解码帧 | 是 | 异分辨率/帧率/编码/无音轨混拼 |

- xfade 转场类型 fade/dissolve/wipe/slide 等数十种，门店短视频以硬切为主、叠化为辅，转场时长 0.3–0.5s 起步试；offset 算错是 xfade 第一坑，先 ffprobe 拿准第一段时长。
- J/L 切靠音频提前/延后实现（拼接时错开音画切点），不是转场滤镜；需要时在剪辑层定点，FFmpeg 只执行。

## 6. 字幕烧录与文字：subtitles / ass / drawtext

```bash
# 烧 SRT（force_style 覆样式）/ 烧 ASS（保花字样式）/ 软字幕封装（可开关）
ffmpeg -i in.mp4 -vf "subtitles=caps.srt:force_style='FontSize=22,PrimaryColour=&H00FFFFFF&,Outline=2'" -c:a copy out.mp4
ffmpeg -i in.mp4 -vf "ass=caps.ass" -c:a copy out.mp4
ffmpeg -i in.mp4 -i caps.srt -c copy -c:s mov_text -metadata:s:s:0 language=zho out.mp4
# drawtext 标题（无 libass 时的退路；中文字体须指定 fontfile）
ffmpeg -i in.mp4 -vf "drawtext=fontfile=/path/font.ttf:text='标题':x=(w-tw)/2:y=h-160:fontsize=56:fontcolor=white:box=1:boxcolor=black@0.5:boxborderw=12:enable='between(t,0,4)'" out.mp4
```

- 路径转义是 subtitles 滤镜经典坑：文件名含冒号/空格/中文路径易解析失败，工作目录内用相对短名、必要时转义；字体缺失时 libass 静默换字体，烧前确认字体在位并抽帧验。
- 顺序红线：几何变换完成后再烧字幕；竖屏安全区（平台 UI 遮挡底部与右侧）按目标平台当期口径复核，字幕不贴底边。
- 花字/逐词高亮走 ASS（由 WhisperX JSON 派生），FFmpeg 只负责烧录执行，样式与触发点在字幕支定。

## 7. 音频：loudnorm / silencedetect / 混音

```bash
# loudnorm 两遍法（文件交付标准）：先测
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
# 再把测得 input_i/input_tp/input_lra/input_thresh/target_offset 填回 measured_* 与 offset
ffmpeg -i in.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<i>:measured_TP=<tp>:measured_LRA=<lra>:measured_thresh=<th>:offset=<off>:linear=true:print_format=summary,aresample=48000" -c:a aac -b:a 192k out.mp4
# 静音检测（切气口/粗剪定位；阈值与最短时长按素材试）
ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.4 -f null -
# 场景切点检测（抽关键帧/切条定位）
ffmpeg -i in.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null -
# 音乐垫底闪避（sidechain 压缩）/ 简单混音 / 音量与淡化
ffmpeg -i talk.mp4 -i bed.mp3 -filter_complex "[1:a]volume=0.25[bg];[0:a][bg]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy out.mp4
ffmpeg -i in.mp3 -af "volume=1.5" out.mp3
# 变速保音调（atempo 单级 0.5–2.0，超限串联）
ffmpeg -i in.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" out.mp4
```

- loudnorm 机理：EBU R128 响度归一；单遍是动态骑增益（直播式），文件交付用两遍——第一遍只测，第二遍带 measured 值走 linear 单增益，保动态。linear 不是写了就生效：增益后真峰超 TP 或 LRA 超标会自动回退 dynamic，读第二遍日志 `Normalization Type` 确认。
- loudnorm 内部升采样到 192kHz 测真峰，动态模式采样率会漏到输出：链尾必加 `aresample=48000` 或输出 `-ar 48000`；与 `-c:a copy` 互斥（滤镜必重编码音频）。
- 目标值口径：I=-14 LUFS / TP=-1.5 dBTP / LRA=11 是社媒交付常用生产档（非平台官方承诺），广播档 I=-23；目标平台当期要求复核后再定，归一后用 ebur128 独立复测，不信滤镜自报。
- silencedetect 只报时段不自动切：切点两侧留 0.2–0.5s 呼吸余量防吞字；scene 阈值 0.3–0.5 试，镜头运动大时误报多，检测结果是候选不是结论。

## 8. 编码参数：libx264 / libx265 / AV1、CRF 与 preset

| 编码器 | 定位 | CRF 参考档 | preset 口径 | 注意 |
|---|---|---|---|---|
| libx264 | 兼容性之王，平台交付默认 | 18 母版 / 20–22 生产 / 23 默认 / 28 预览 | medium 平衡、slow 母版、fast 预览 | profile high、yuv420p、faststart |
| libx265 | 同画质体积更小、10bit/HDR | 18–22（与 x264 CRF 不可比） | slow 收益递减 | MP4 须 `-tag:v hvc1` 否则部分播放器拒播；main10 配 yuv420p10le |
| libsvtav1 | AV1，体积最小、编码最慢 | 20 默认档 / 24 省空间 | 数字 preset 4 质量优先、6+ 换速度 | 平台支持度先核，不作默认交付 |
| libvpx-vp9 | WebM/透明 alpha 场景 | 30 档 + `-b:v 0` | deadline good | Safari 不支持 VP9 alpha |
| aac（原生） | 音频交付默认 | 128k 通用 / 192k 生产 | — | 采样率 48kHz |
| libopus | WebM 音频 | 128k | — | 与 MP4 容器不搭 |

```bash
# 生产交付档（竖屏通用）
ffmpeg -i master.mp4 -c:v libx264 -preset medium -crf 20 -profile:v high \
  -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
# 母版档 / 预览档 / 限体积（码率反推：目标MB×8/秒数≈Mbps）
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 18 -c:a aac -b:a 192k -movflags +faststart master.mp4
ffmpeg -i in.mp4 -c:v libx264 -preset fast -crf 28 -c:a aac -b:a 96k preview.mp4
ffmpeg -i in.mp4 -c:v libx264 -b:v 1300k -maxrate 1300k -bufsize 2600k -c:a aac -b:a 128k sized.mp4
# HEVC 10bit / AV1 / WebM
ffmpeg -i in.mp4 -c:v libx265 -preset medium -crf 20 -pix_fmt yuv420p10le -tag:v hvc1 -c:a aac out.mp4
ffmpeg -i in.mp4 -c:v libsvtav1 -preset 6 -crf 24 -pix_fmt yuv420p10le -c:a libopus -b:a 128k out.webm
ffmpeg -i in.mp4 -c:v libvpx-vp9 -crf 30 -b:v 0 -deadline good -c:a libopus -b:a 128k out.webm
# GIF 高质量（palette 两段）
ffmpeg -i in.mp4 -t 5 -vf "fps=15,scale=480:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" out.gif
```

- CRF 是恒定质量不是恒定体积：同 CRF 不同素材体积差数倍；限体积交付改码率模式（可两遍编码精修，短视频一般一遍 CRF+maxrate 封顶够用）。
- preset 只换编码时间与同 CRF 下的体积效率，不改 CRF 画质目标；批量赶工降 preset 不升 CRF，保画质底线。
- 关键帧间隔 `-g`：平台/切片场景 2s 一组（如 30fps `-g 60`）利于拖动与切条；母版不设小 GOP。
- faststart 把 moov 前置利流式播放，MP4 交付默认带；`-pix_fmt yuv420p` 保播放器兼容，10bit 只在 HEVC/AV1 档用。

## 9. 色彩空间与 HDR

```bash
# 先探色彩标签
ffprobe -v error -select_streams v:0 -show_entries stream=color_space,color_primaries,color_transfer,pix_fmt in.mov
# HDR10(PQ/BT.2020)→SDR(BT.709) 色调映射（需 libzimg 的 zscale+tonemap）
ffmpeg -i hdr.mov -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" \
  -c:v libx264 -crf 19 -preset medium -c:a copy -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv out.mp4
# 仅标签错误纠正（不改像素，只改标记；确认素材真实色彩后才用）
ffmpeg -i in.mp4 -c copy -color_primaries bt709 -color_trc bt709 -colorspace bt709 out.mp4
```

- 判读：color_transfer=smpte2084(PQ) 或 arib-std-b67(HLG) + primaries=bt2020 即 HDR；iPhone HDR/杜比视界素材直进 SDR 链会发灰发白，必须先 tonemap 再剪（ffmpeg-skill 原子）。
- colorspace 滤镜只做矩阵/原色/传递函数转换，不做真色调映射，PQ→SDR 用它仍发灰；tonemap 算子 hable 默认稳妥、mobius 保高光、reinhard 偏平。
- Log 素材标签常是 SDR 且画面发灰：先套对应 LUT（`lut3d=*.cube`）或色彩规范化，不当普通 SDR 直出。
- SDR 交付统一打 bt709 三标签 + tv range；标签与像素不一致是「电脑正常手机发灰」类问题第一嫌疑，导出后 ffprobe 回读。

## 10. 抽帧、拼图与质检探针

```bash
# 定点抽帧 / 等间隔抽帧 / 接触表拼图（看全片结构）
ffmpeg -y -ss 12.5 -i in.mp4 -frames:v 1 -q:v 3 frame.jpg
ffmpeg -i in.mp4 -vf "fps=1,scale=320:-2" frames/%04d.jpg
ffmpeg -i in.mp4 -vf "fps=2,scale=480:-1,tile=6x5" contact.png
# 代表帧（thumbnail 选最具代表性一帧）/ 场景帧
ffmpeg -i in.mp4 -vf "thumbnail=300,scale=640:-2" -frames:v 1 thumb.jpg
ffmpeg -i in.mp4 -vf "select='gt(scene,0.4)',scale=320:-2,tile=5x4" scenes.png
# 完整解码校验（查坏帧/截断）与响度复测
ffmpeg -v error -i out.mp4 -f null - && echo OK
ffmpeg -hide_banner -nostats -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -20
# 抽音频给转写（与 WhisperX 深度库共用时基）
ffmpeg -y -i in.mp4 -vn -ac 1 -ar 16000 audio.wav
ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 out.mp3
```

- 抽帧拼图是成片质检的眼睛：交付前 tile 一张看字幕位置、黑边、主体裁切、贴纸遮挡；没看像素就不报「已检查画面」。
- `-ss` 放在 `-i` 前快但关键帧对齐、放后面准但慢；质检抽帧用准的，切片定位先快后准复核。

## 11. 平台规格导出（生产口径，平台规则当期复核）

| 交付形 | 画布 | 编码档 | 响度档 | 备注 |
|---|---|---|---|---|
| 竖屏短视频（抖音/小红书/视频号/Reels/Shorts 类） | 1080×1920 | x264 CRF20 medium + AAC192k | I=-14/TP=-1.5 两遍 | 安全区避底部与右侧 UI；时长/体积上限按平台当期 |
| 横屏长视频（B站/YouTube 类） | 1920×1080 | x264 CRF18–20 slow + AAC192k | I=-14 至 -16 | 平台会再转码，上传给足画质 |
| 方形信息流 | 1080×1080 | x264 CRF20 | 同竖屏 | 主体居中裁 |
| 网页嵌入 | 1280×720 | x264 CRF26 或 VP9 WebM | I=-16 | faststart 必带 |
| 预览/审片 | 720p 级 | CRF28 fast | 不归一或单遍 | 文件名标 preview 防误发 |

- 海外平台预设（reels/shorts/youtube 的尺寸与上限）是旧技能海外口径，抖音/小红书/视频号规格与安全区按目标平台当期要求复核，不直接套（ffmpeg-skill 本机纠正原子）。
- 一母版多导出：母版 CRF18 留档，各平台从母版派生，不从已压缩版再转。

## 12. 常见坑排查

| 症状 | 根因 | 处理 |
|---|---|---|
| height not divisible by 2 | 奇数尺寸 | scale 偶数化或 `-2` 自适应 |
| 浏览器/手机播不了 | 编码/profile/像素格式 | libx264 high + yuv420p + faststart；HEVC 补 hvc1 |
| `-c copy` 切点错帧/丢画面 | 切点不在关键帧 | 重编码切，或先设小 GOP 再 copy |
| xfade 报错/黑帧 | 两段规格不一致、offset 算错 | 先规范化 fps/尺寸/format，offset=段长-转场长 |
| concat 后音画漂移 | 各段帧率/采样率不一 | concat filter 前统一 fps+aresample |
| 字幕位置错/字体被换 | 烧在裁切前、字体缺失、路径转义 | 几何后烧、确认字体、短相对路径 |
| loudnorm 后采样率变 96/192k | 内部升采样漏出 | 链尾 aresample=48000 |
| 归一后仍爆音 | linear 回退 dynamic、TP 余量不足 | 读日志确认类型，降 I 或 TP 留 -1.5 |
| HDR 素材发灰 | 未 tonemap 直进 SDR | §9 色调映射链 |
| 变速后音画不同步 | 只改 setpts 未配 atempo | 音视频同倍率，atempo 超限串联 |
| 输出 0 字节/静默失败 | 参数错误被吞 | 去掉 -v error 看全日志，ffprobe 验产物 |
| alpha 丢失 | 重编码像素格式不支持 | 选 VP9/ProRes4444 类并显式保 alpha |

## 13. 质检清单（交付前）

- [ ] ffprobe 回读：分辨率/帧率/编码/像素格式/色彩标签/时长与目标一致。
- [ ] 完整解码 `-f null` 无报错；文件体积与时长合理（非 0、非截断）。
- [ ] loudnorm 两遍日志为 Linear（或已登记 Dynamic 原因），ebur128 复测 I/TP 达标。
- [ ] tile 拼图看过：字幕在安全区、主体未误裁、无黑边异常、贴纸不遮关键信息。
- [ ] 首尾帧与切点抽帧核对；转场处无黑帧/冻帧。
- [ ] 音画同步抽查 ≥3 处；变速段音调正常。
- [ ] 母版与平台版分开命名留档，预览版不误作交付。

## 14. 五品牌六店配方（事实不编造）

> 六店：苏杭汇、江南公社、海屿季、芝小官（太仓华发广场）、PARTYKING 星悦里、PARTYKING 钜潮荟。只定管线参数，内容/价格/活动以各店事实表为准。

| 场景 | 配方 |
|---|---|
| 探店口播成片（全六店） | 素材探针→竖屏重构图（主体偏心裁/pad 二选一）→WhisperX/faster-whisper 字幕烧录→loudnorm 两遍 I=-14→x264 CRF20 导出 1080×1920 |
| 直播切片 | silencedetect+scene 定位候选→词边界切点重编码切→统一 fps/采样率→响度两遍→竖屏规格导出；切片时长与条数按当期排期，不预设 |
| 团购视频导出 | 母版 CRF18 留档→平台版 CRF20 派生；价格贴纸/字幕在几何后烧；导出前 tile 验价格信息不被 UI 遮挡 |
| 菜品特写横转竖 | crop 偏心保主体或模糊背景 pad；色彩先规范化（HDR 素材 tonemap）再裁，避免发灰 |
| 门店环境/延时素材 | fps 规范化+setpts 变速（atempo 配平或去音轨垫音乐 amix 闪避）→concat filter 拼段→统一响度 |
| PARTYKING 现场素材 | 灯光闪烁段 scene 误报多，阈值上调人工复核切点；音乐响度与口播段分开测再统一归一 |

## 15. 并入的本地旧技能原子清单

### ffmpeg（SKILL.md 全文）
- GIF→MP4：faststart+yuv420p+偶数 scale 三件套及各自理由；Remotion 兼容口径。
- resize 两法（保比 pad / 裁切填满）、定宽 `-2`；压缩三档 CRF23/28/码率反推限体积。
- 抽音频 mp3/aac/wav、音频格式互转、volume 调音量；trim 推荐 `-ss`+`-t` 重编码，copy 切警告关键帧丢帧。
- 变速 setpts+atempo 配对、atempo 0.5–2.0 串联超限；concat 清单法同源 copy/异源重编码。
- fade/afade 淡入淡出；ffprobe 时长与全信息探针。
- Remotion 分工表：恒定变速用 playbackRate、极端/变速/音画严同步用 FFmpeg 预处理；playbackRate 不可动态插值；演示录屏/手机录屏规范化档、GIF 批量转。
- 质量分档表（CRF18 slow 母版→28+ veryfast 草稿）；平台导出档（YouTube/Shorts/X/LinkedIn/Web/WebM/GIF palette 法）与批量导出脚本形态——海外口径已按 §11 标注复核。
- 常见错误表：奇数高、浏览器不播、变速不同步、文件过大、无文件/坏数据/编码器缺失/0 字节。

### ffmpeg-skill（SKILL.md 全文）
- 定位：本地 FFmpeg 剪辑执行层，FFmpeg 6.1+/Python 3.10+/标准库无云端；只执行不决策（切点审美、高光意义、封面构图、字幕文案、主体选择归人/上游）。
- 工作流八步：失败才查环境→探针计划→无损优先→dry-run 计划后执行→链序（色彩→切→拼→静音→适配→字幕/叠加→同步→音频→响度→导出）→平台 check→回读验证→保原件→看拼图。
- 问/假设纪律：目的地定规格、时长先定去留法、字幕无文本不编台词、探针能答的不问。
- 工具路由表全量能力面：cut/smart 切（只重编码残缺 GOP）、silence（含 filler 词、句内/句间不同余量）、scenes highlights（响度代理非语义）、speedramp/freeze/reverse/loop、fit/crop/rotate/straighten/sphere/deinterlace/denoise/redact/stabilize/cropdetect、color（HDR→SDR/LUT/校正）、caption（烧录/封装/karaoke）、overlay/graphics 品牌件、sync（置信度<0.3 可疑）、loudness 多版本、audio 全家（闪避/下混/换轨/分轨）、render 模板与工程缓存、export 预设与限体积、proxy、check/compare、report、insert/background/sequence/waveform/pad/broll/metadata/grid/join（J/L 切）/multicam/probe/look/verify。
- 坑清单：HDR 进 SDR 发灰、Log 标签误标、alpha 丢失、copy 切错帧、VFR 变 CFR、sync 低置信、归一仍爆音、字幕先于裁切错位、彩色 emoji 需资产、脚本字体缺失即失败、16:9→9:16 丢 70% 宽、平台 UI 遮挡、高光按响度非意义、CPU 重编码 x264 medium。
- 汇报格式原子：Done 行带时长/尺寸/fps/编码/响度、Steps 链、Check 结果、Look 拼图名、Notes 异常；失败以 Failed 开头引错误信息；部分完成不写 Done(partially)。
- 本机纠正（2026-12-20/21 实测）：本机 ffmpeg 9.1、Python 3.12.3；scripts/ 实有 47 个 .py 与正文「42」不符以目录实存为准；color-grading-skill 本机未装；MCP 形态未验证；Whisper 引擎不在 PATH 不假装可转写；「never run raw ffmpeg」是该技能内部纪律非全机禁令；海外平台预设不套国内平台。
- **登记：ffmpeg-skill 的 47 个脚本未逐个审代码，本库不推荐直接运行**；需要其能力时先审对应脚本或用本库原生命令骨架等效实现。
