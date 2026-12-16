---
name: douyin-video
description: "抖虫 DouSnap 提取公开抖音参考片和原声。用户要求提取、保存，或授权复刻需取原片的公开抖音分享链接时使用。仅观看、总结、已有本地文件时跳过。"
---

# 抖音无水印视频下载和文案提取

仅处理明确要求且有权下载、保存的素材，按当前授权和平台限制执行。先用原生能力理解可访问原片。逐字稿、时间码优先用 media-localization 做本地转写。普通链接分析不到此步骤。

## 抖虫优先

1. 先比对作品号与项目已有文件。已有可用原片就复用。提取公开抖音视频时只提交本次获准的作品链接。复制口令里的 https\:// 还原为 https://，用原生浏览器核对分享短链的最终作品号和标题，优先提交去掉追踪参数的 https://www.douyin.com/video/作品号 。不上传人物图、本地文件或登录信息。
2. 用 Codex 原生电脑操控打开 [抖虫](https://www.dousnap.com/)，优先 Safari。在“单链接提取”填入网址，回读文本栏核对完整网址，点“提取文案”。即使转写还在进行，视频卡片也可能已经出现。匹配作品描述、画面和时长，选“下载视频”。只在确认未受理时修正输入，勿重复提交。网站要求登录、付费或限制访问时说明实际缺口，不自动付款、不绕过限制、不改投别站。
3. 核对本轮下载的文件与本次作品，保留原始文件，在项目目录另存可辨认的副本。检查首尾、关键动作、实际宽高、时长、帧率、完整解码与音轨。要原声时优先无重编码分离，核对音轨。网页解析、文件下载和音画验收分别记录。提取本身不启动生成、外发或发布。
4. 本入口只在需要时操作网页，不常驻，不需要网站 API 密钥。只看链接不默认转交第三方。已有素材或限制阶段沿用本项目要求。

## 旧脚本（仅明确选用时）

下列是旧脚本的可选功能。先核对实际参数及数据去向，禁止自动安装、取密钥或为分析默认下载和落盘。第三方转写涉及外传、凭据和可能的费用，须逐项具备当次授权，遵守免自管 Key 和免额外额度的约定。

## 功能概述

- **获取下载链接**: 从抖音分享链接解析出无水印视频的直接下载地址 (无需 API 密钥)
- **下载视频**: 将无水印视频下载到本地指定目录
- **提取文案**: 通过语音识别从视频中提取文字内容 (需要硅基流动 API 密钥)
- **自动保存**: 每个视频的文案自动保存到独立文件夹 (视频ID为文件夹名)

## 环境要求

### 依赖安装

```bash
pip install requests ffmpeg-python
```

### 系统要求

- FFmpeg 必须安装在系统中 (用于音视频处理)
- macOS: `brew install ffmpeg`
- Ubuntu: `apt install ffmpeg`

### API 密钥配置 (仅文案提取需要)

文案提取功能使用硅基流动 API, 需要设置环境变量:

```bash
export API_KEY="your-siliconflow-api-key"
```

获取 API 密钥: https://cloud.siliconflow.cn/

## 使用方法

### 方法一：按授权使用脚本

```bash
# 获取视频信息和下载链接 (无需 API 密钥)
python douyin_downloader.py --link "抖音分享链接" --action info

# 下载视频到指定目录
python douyin_downloader.py --link "抖音分享链接" --action download --output ./videos

# 提取视频文案并保存到文件 (需要 API_KEY 环境变量)
python douyin_downloader.py --link "抖音分享链接" --action extract --output ./output

# 提取文案并同时保存视频
python douyin_downloader.py --link "抖音分享链接" --action extract --output ./output --save-video

# 安静模式 (减少输出)
python douyin_downloader.py --link "抖音分享链接" --action extract --output ./output --quiet
```

### 输出目录结构

提取文案后, 每个视频会保存到独立文件夹:

```
output/
├── 7600361826030865707/      # 视频ID为文件夹名
│   └── transcript.md         # Markdown 格式文案文件
├── 7581044356631612699/
│   ├── transcript.md
│   └── 7581044356631612699.mp4  # 使用 --save-video 时保存
└── ...
```

### Markdown 文案格式

```markdown
# 视频标题

| 属性 | 值 |
|------|-----|
| 视频ID | `7600361826030865707` |
| 提取时间 | 2026-01-30 14:19:00 |
| 下载链接 | [点击下载](url) |

---

## 文案内容

(语音识别的文字内容)
```

### 方法二: 在 Python 代码中调用

```python
from douyin_downloader import get_video_info, download_video, extract_text

# 获取视频信息
info = get_video_info("抖音分享链接")
print(f"视频ID: {info['video_id']}")
print(f"标题: {info['title']}")
print(f"下载链接: {info['url']}")

# 下载视频
video_path = download_video("抖音分享链接", output_dir="./videos")

# 提取文案并保存到文件
result = extract_text("抖音分享链接", output_dir="./output")
print(f"文案已保存到: {result['output_path']}")
print(result['text'])
```

## 工作流程

### 获取视频信息

1. 解析抖音分享链接, 提取真实的视频 URL
2. 模拟移动端请求获取页面数据
3. 从页面 JSON 数据中提取无水印视频地址
4. 返回视频 ID, 标题和下载链接

### 提取视频文案

1. 解析分享链接获取视频信息
2. 下载视频到临时目录
3. 使用 FFmpeg 从视频中提取音频 (MP3 格式)
4. 调用硅基流动 SenseVoice API 进行语音识别
5. 清理临时文件, 返回识别的文本

## 常见问题

### 无法解析链接

- 确保链接是有效的抖音分享链接
- 链接格式通常为 `https://v.douyin.com/xxxxx/` 或完整的抖音视频 URL

### 提取文案失败

- 检查 `API_KEY` 环境变量是否已设置
- 确保 API 密钥有效且有足够的配额
- 确保 FFmpeg 已正确安装

### 下载速度慢

- 这取决于网络条件和视频大小
- 脚本会显示下载进度

## 注意事项

- 本工具仅供学习和研究使用
- 使用时需遵守相关法律法规
- 请勿用于任何侵犯版权或违法的目的
