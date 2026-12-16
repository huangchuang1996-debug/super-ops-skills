# 运镜、真三维与可编辑时间线

按当前要求只取一段。方案、组队和审片不启动制作。索引及验收图均不能代替观看动画、核对参考或用户验收。

## 运镜

新设计从意图找一条候选轨迹，crew 加 --move 编号，脚本读取选中条目并返回对应检查。仅当制作需要时执行原有 camera_check，记录帧率、实际镜头时长和偏差。复刻原片保留机位、焦段观感、画幅和切点，不因模板改轨迹。先按原片看开头、最大遮挡、方向变化、落点，再连看全段。对照人物身份、动作和视线分别判断。短揭示与甩镜的时间是试拍起点，随片长和原参考调整。夜景招牌优先合成用户提供的字标并核对镜面反射和遮挡。

借鉴 [运镜实测](https://x.com/servasyy_ai/status/2132305782649868656) 的失败模式。作者样本与现有模板分别管理，不引用作者数据作为本地成功率。

## 真三维

明确真三维、空间结构存疑或交付可旋转白模时才用。保留可编辑源文件与独立物体名称。先在可信项目副本用既有 Blender 后台程序执行以下参数，路径均为绝对路径，按场景替换主体名和帧号，目标是尚未创建的目录。

    --background --factory-startup --disable-autoexec -t 3 场景.blend --python-exit-code 1 --python 技能目录/scripts/geometry_proof.py -- 新目录 --main 主体 部件 --frame 25

可加 --target x y z 设旋转中心。只渲染指定时刻的原材质、灰模、三角线框、世界法线、侧面及背面，记录源文件摘要、相机和可见网格。标记共面、缺失或退化主体供复核，有意的布景平面不选入主体。薄壳、重叠板、广告牌材质和假厚度仍需看侧后结构。透明贴图、曲线或实例先在副本转网格再检。对运动检查开合、接触、背面和极限帧。技术预览关闭合成，不能认定最终材质或动画通过。方法参考 [多角度检验](https://x.com/dav338876/status/2132086656794837307)。

## 可编辑时间线

只在制作或局部返修授权内启动。已有剪映草稿沿用剪映。用户指定 FFmpeg 主时间线时，Concat 仅可做独立候选剪辑，不接管原文件。普通转码和字幕烧录沿用现有工具。明确 Concat、独立可回读多轨剪辑或跨进程局部修订时，可用 plan --form short-video --stage produce --editor concat 检查入口。需要窗口协作时先说明本入口只编辑独立项目。

1. 指定独立工作目录，仅放本次获准素材副本和可信项目。禁用符号链接、外部引用和不可信工程。工程引用媒体，转移后需在新位置核对源路径。保留基线，不与打开中的项目并写。
2. 使用已有 Python，在 scripts 目录导入 concat_local.session。一次会话由 with session(工作目录) as call 管理，退出即关。先看 call.version 与 call.schemas 中当前动作的参数。内部固定本地 headless，限定写入根，不连接窗口或网络服务。这是操作约束，不是操作系统隔离。
3. 例如 call('project_create',name='v1',video=dict(width=640,height=360,rateNum=24,rateDen=1))。用 call('media_probe',path='A.mp4') 核素材，再 call('media_import',path='v1',file='A.mp4') 取 createdId。用 clips_add_sequence 编排，captions_add 写时间码字幕。timeline_read 核对片段，preview_frame 返回 image 字节。project_save 后用 export_start 指向全新文件名，再 export_wait 读取结果，最后 project_close。导出未决先查状态及现有文件，不盲目重复。
4. 关闭后复制工程到新版本，另开会话 project_open，按时间、原文、镜头锁定唯一 clipId。字幕修改用 clip_update，保留原文字样式、位置、字号和时间。重开比对未改轨、原文件摘要，解码核对前后音画。编码差异与实际内容变化分开判断。中文须看实帧，配音须试听。失败保留原工程并说明具体差异。

固定 [Concat v0.2.14](https://github.com/jub0t/Concat/releases/tag/v0.2.14) 及 [接口说明](https://github.com/jub0t/Concat/blob/v0.2.14/docs/MCP.md)，不安装上游开发技能，不开启常驻服务。引擎、系统编码器及字体按机器实测。更换引擎版本前重新核来源、权限和独立样片。
