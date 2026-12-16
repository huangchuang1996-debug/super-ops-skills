---
name: map-motion-spec
description: 地图动效视频的镜头表 spec 方法：14 种镜头（地球俯冲、定位、落点、路线描线、飞线、行政区高亮、地块轮廓、辐射、多站旅程、照片墙、标题卡、机位揭秘、猜地点、全景收束）×14 种样式，写 JSON 镜头表再出片。用于旅行路线、门店分布、徒步骑行轨迹、城市介绍等地图动画时使用。
---

# 地图动效视频：镜头表 spec 方法

来源：SpaceZephyr/map-motion（MIT）之 SKILL.md 与 `references/spec.md` 方法层蒸馏。**渲染引擎与高德 API key 未装**（原仓库需 Chromium + ffmpeg + `AMAP_KEY` + OSM/高程服务）；本件只保留镜头表 spec 的写法与质检规则，出片用 Muse 自带视频/图像能力按 spec 执行，地名用公开地图核对，不调任何地图 API。

## 工作流

1. **定内容**：问清地点/路线/日期/照片、发哪个平台（定 `size`）、要什么感觉（定 `style`）。不确定样式时，同一份 spec 换 `style` 各出一帧给用户挑（至少三种）。
2. **写 spec**：从 `references/spec.md` 的例子里挑最近的一份复制改。镜头类型与全部参数见 spec。
3. **核对地点**：每个地名逐行核对——同名地点会解析错（实测「香格里拉」曾被解析成某家酒店）。不对就换更具体的名字，或直接写坐标。
4. **抽静帧**：每个镜头中段和结尾各抽一帧看构图；自动质检（出画、文字互压、文字压照片、黑块），有问题再改 spec。
5. **出片**：按 spec 出成片；长片先出小段验效果。
6. **交付**：说清时长、用了哪些真实数据（路线公里数等）、哪些是示意。

## 镜头一览

| type | 效果 | 典型用途 |
|---|---|---|
| `globe` | 地球自转 → 俯冲到地点，落点弹标签 | 片头、地点引入 |
| `locate` | 地球俯冲 → 瞄准镜锁定 → 坐标卡（地名、经纬度滚动、海拔、日期） | Vlog 片头「我在这里」 |
| `pins` | 多个地点依次落针＋涟漪 | 打卡点、门店 |
| `route` | 真实路线描线，车/人沿线走，可镜头跟车、里程表、海拔剖面、终点插旗 | 自驾、徒步登山、骑行、跑步 |
| `flight` | 大圆航线向上拱起，飞机沿线飞 | 出差、旅行、跨城 |
| `region` | 行政区描边 → 填色 → 写名 | 城市群、区域介绍 |
| `area` | 公园/景区/校园轮廓描边填色，可让小人绕一圈 | 介绍一个地点、游园路线 |
| `radiate` | 一个中心向多点放射飞线 | 总部/仓库辐射、业务覆盖 |
| `trip` | 多站旅程：逐段路线＋累计里程＋到站邮戳＋照片＋原路返程；加 `avatar` 进入 vlog 模式 | 假期出行复盘、旅行 vlog |
| `wall` | 片尾照片墙：全程照片依次落下 +「N 个机位 · 共走 X km」+ 形象摇摆 | vlog 收尾 |
| `overview` | 镜头框住至今所有地点 | 片尾收束 |
| `title` | 画面中央标题卡 | 开场、章节 |
| `snap` | 地球俯冲 → 机位＋被摄地 → 取景扇形 → 对焦 → 快门 → 照片翻折立起 | 「这张照片在哪拍的」、机位揭秘 |
| `guess` | 整屏照片＋「这张照片在哪拍的？」＋提示＋倒数，闪白露出地球，接 `locate` 揭晓 | 猜地点系列、悬念片头 |

镜头之间自动「飞过去」（远距离先拉远再推近），不需要手写转场。

### 3D 地形模式（`"mode": "3d"`）

整片固定一套：卫星地球俯冲 → 整条轨迹 3D 鸟瞰 → 压低贴到起点 → 跟着人走（里程、海拔、累计爬升、小地图、底部海拔剖面；到照片点停下弹照片）→ 拉回全景、出总数据。坐标一律 WGS-84；国内高德坐标写 `"gcj": true`。

## 样式（14 种）

瓦片（可到街道级）：`amap` 标准、`amap-dark` 夜景科技、`amap-gray` 去色红线、`amap-sepia` 棕褐怀旧、`amap-journal` 手账、`satellite` 卫星、`satellite-world` 境外卫星。
矢量（最远到 8 级，约地级市范围）：`dark` 深底发光、`light` 极简白、`journal` 纸纹水彩、`vintage` 复古牛皮纸、`neon` 赛博霓虹、`ink` 国风水墨、`blueprint` 工程蓝图。

## 顶层字段与地点写法

```json
{"size": "portrait", "fps": 30, "style": "amap", "tail": 0.6, "attribution": true, "shots": [ ... ]}
```

- `size`：`portrait` 1080×1920（抖音/视频号/小红书）、`landscape` 1920×1080（B 站）、`square` 1080×1080，或 `[w, h]`。
- 地点写字符串（`"大理古城"`）或坐标；解析不准时直接写坐标；GPS/照片 EXIF/GPX 是 WGS-84，写 `"wgs84": true` 转换（否则偏 300–600 米）。
- 通用字段：`title`（本镜大标题）、`caption`（左上角说明卡）、`fly`（从上一镜飞过来的秒数）、`clear`（本镜开始时淡出之前的路线/落点/区域；从大区域推到街道级前一定要清）、`dur`（本镜动画时长，不含 fly）。
- 时间算法：一镜 = 飞行（fly）＋ 动画（dur）；总时长 = 最后一镜结束 + tail。想卡音乐节拍：先定每镜 dur，再把 `fly` 写死。

## 署名与合规

- 用地图瓦片样式时右下角保留「© 高德地图」署名；对外商业投放需地图授权或改矢量样式。
- 国界、南海九段线照内置数据画，不要删改。

## 常见组合

| 想做的视频 | 镜头序列 | 样式 |
|---|---|---|
| Vlog 片头「我在哪」 | locate（或 globe）| satellite / amap-dark |
| 登山徒步 | globe → route（walking，follow，elevation，pin_to flag）→ overview | satellite |
| 长途骑行 | globe → trip（bicycling，elevation，stay 短）→ overview | satellite / amap |
| 自驾/骑行复盘 | title → trip（return）→ overview | journal / vintage / amap |
| 两城出差/飞行 | pins → flight → pins | satellite / dark |
| 门店/仓库分布 | radiate 或 pins（多点）| dark / light |
| 区域介绍（城市群、行政区）| region → region（clear）| light / amap |
| 城市通勤/跑步路线 | route（walking/bicycling 或 track 导入 GPX，follow）| amap / amap-dark |
| 介绍一个公园/景点 | globe → area，或 region → pins（clear）→ route walking → area trace | satellite / amap |

## 按需参考

全部镜头参数、3D 模式字段、光线推演：读 `references/spec.md`。旅行 vlog 子格式（卡通小人沿路线走、到站拍照）：见 `travel-vlog-format`。
