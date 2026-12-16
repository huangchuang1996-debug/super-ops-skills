#!/usr/bin/env python3
"""Create or migrate an offline talking-head editing project."""

import argparse
import io
import json
import math
import struct
import subprocess
import wave
from pathlib import Path

from app.media_tools import choose_ffmpeg, choose_ffprobe, media_duration, supports_ass


def load_tokens(path, duration):
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "transcript" in data:
        rows = data["transcript"]
    elif isinstance(data, dict) and "transcription" in data:
        rows = []
        for segment in data["transcription"]:
            for token in segment.get("tokens", []):
                offsets = token.get("offsets", {})
                if "from" in offsets and "to" in offsets:
                    rows.append({"start": offsets["from"] / 1000, "end": offsets["to"] / 1000, "text": token.get("text", "")})
    else:
        rows = data
    if not isinstance(rows, list) or not rows:
        raise ValueError("逐字稿必须是非空的词条数组")
    tokens = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("逐字稿中存在非对象词条")
        start, end = float(row["start"]), float(row["end"])
        word = row.get("text", "")
        if not (math.isfinite(start) and math.isfinite(end) and 0 <= start < end <= duration and duration - start >= 0.001):
            raise ValueError(f"词条时间无效：{start}–{end}")
        if not isinstance(word, str) or len(word) > 100:
            raise ValueError("词条文字无效")
        if not word.strip() or word.startswith("[_"):
            continue
        tokens.append({"id": f"w{len(tokens)+1:05d}", "start": round(start, 3), "end": round(min(end, duration), 3), "text": word})
    tokens.sort(key=lambda t: (t["start"], t["end"]))
    for index, token in enumerate(tokens, 1):
        token["id"] = f"w{index:05d}"
    if not tokens:
        raise ValueError("逐字稿没有可用词条")
    return tokens


def waveform(source, ffmpeg, env):
    result = subprocess.run(
        [ffmpeg, "-hide_banner", "-loglevel", "error", "-i", str(source), "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", "-f", "wav", "-"],
        capture_output=True, env=env, timeout=3600,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors="replace")[-600:] or "无法从原片提取音轨")
    peaks = []
    with wave.open(io.BytesIO(result.stdout), "rb") as audio:
        if audio.getnchannels() != 1 or audio.getsampwidth() != 2:
            raise ValueError("音轨不是单声道 16 位 PCM")
        raw = audio.readframes(audio.getnframes())
    for offset in range(0, len(raw), 320):
        block = raw[offset:offset + 320]
        if len(block) < 2:
            break
        values = struct.unpack("<" + "h" * (len(block) // 2), block)
        peaks.append(round(max(abs(value) for value in values) / 32768, 4))
    return {"step": 0.01, "samples": peaks}


def write_project(destination, data, peaks):
    destination.mkdir(parents=False, exist_ok=False)
    (destination / "data").mkdir()
    (destination / "exports").mkdir()
    (destination / "project.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    (destination / "data" / "waveform.json").write_text(json.dumps(peaks, separators=(",", ":")), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="本机口播文字剪辑器项目工具")
    sub = parser.add_subparsers(dest="command", required=True)
    doctor = sub.add_parser("doctor", help="检查本机 FFmpeg/FFprobe")
    new = sub.add_parser("new", help="从原片和带时间的逐字稿创建新项目")
    new.add_argument("--source", type=Path, required=True)
    new.add_argument("--transcript", type=Path, required=True)
    new.add_argument("--project", type=Path, required=True)
    new.add_argument("--title", required=True)
    migrate = sub.add_parser("migrate", help="复制已有剪辑决定到独立项目，不改原目录")
    migrate.add_argument("--from-project", type=Path, required=True)
    migrate.add_argument("--project", type=Path, required=True)
    args = parser.parse_args()
    ffmpeg, env = choose_ffmpeg()
    ffprobe = choose_ffprobe(ffmpeg, env)
    if args.command == "doctor":
        print(f"FFmpeg: {ffmpeg or '未找到'}")
        print(f"FFprobe: {ffprobe or '未找到'}")
        print(f"字幕烧录（ass 滤镜）: {'可用' if supports_ass(ffmpeg, env) else '不可用；无字幕剪辑仍可用'}")
        raise SystemExit(0 if ffmpeg and ffprobe else 1)
    if not ffmpeg or not ffprobe:
        raise SystemExit("找不到本机 FFmpeg/FFprobe；请参照 README.md 配置 config.local.json")
    destination = args.project.expanduser().resolve()
    if destination.exists():
        raise SystemExit(f"项目目录已存在，已停止以避免覆盖：{destination}")
    if not destination.parent.is_dir():
        raise SystemExit(f"请先创建项目目录的父文件夹：{destination.parent}")
    if args.command == "new":
        source = args.source.expanduser().resolve()
        if not source.is_file():
            raise SystemExit(f"找不到原片：{source}")
        duration = media_duration(source, ffprobe, env)
        tokens = load_tokens(args.transcript.expanduser().resolve(), duration)
        data = {
            "schema_version": 1,
            "title": args.title,
            "source": str(source),
            "source_duration": round(duration, 3),
            "alignment_note": "识别时间仅是候选，切点与字幕均需试听校准。",
            "transcript": tokens,
            "kept_intervals": [[0, round(duration, 3)]],
            "silence_cuts": [],
            "revision": 0,
        }
        peaks = waveform(source, ffmpeg, env)
    else:
        old_dir = args.from_project.expanduser().resolve()
        old_project = old_dir / "project.json"
        old_wave = old_dir / "data" / "waveform.json"
        if not old_project.is_file() or not old_wave.is_file():
            raise SystemExit("原项目缺少 project.json 或 data/waveform.json")
        data = json.loads(old_project.read_text(encoding="utf-8"))
        if not Path(data["source"]).is_file():
            raise SystemExit(f"找不到原片：{data['source']}")
        peaks = json.loads(old_wave.read_text(encoding="utf-8"))
        if not isinstance(data.get("transcript"), list) or not isinstance(data.get("kept_intervals"), list):
            raise SystemExit("原项目结构不符合当前剪辑器")
    write_project(destination, data, peaks)
    print(f"项目已创建：{destination}")
    print(f"版本：{data['revision']}；逐字词条：{len(data['transcript'])}；原片时长：{data['source_duration']:.2f} 秒")
    print(f"启动：python3 app/server.py --project '{destination}' --port 8767")


if __name__ == "__main__":
    main()
