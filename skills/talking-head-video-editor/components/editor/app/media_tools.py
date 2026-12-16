"""Locate a local FFmpeg installation without depending on a project path."""

import json
import os
import shutil
import subprocess
from pathlib import Path


PACKAGE_DIR = Path(__file__).resolve().parent.parent


def _settings():
    path = PACKAGE_DIR / "config.local.json"
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("config.local.json must contain a JSON object")
    return data


def choose_ffmpeg():
    """Return (binary, environment); explicit configuration fails closed."""
    settings = _settings()
    configured = os.environ.get("VIDEO_EDITOR_FFMPEG") or settings.get("ffmpeg")
    candidates = [configured] if configured else [shutil.which("ffmpeg")]
    for candidate in candidates:
        if not candidate:
            continue
        binary = Path(candidate).expanduser().resolve()
        if not binary.is_file():
            continue
        env = os.environ.copy()
        library_dir = os.environ.get("VIDEO_EDITOR_LIBRARY_DIR") or settings.get("library_dir")
        if library_dir:
            env["DYLD_LIBRARY_PATH"] = os.pathsep.join(str(Path(item).expanduser().resolve()) for item in library_dir.split(os.pathsep))
        try:
            check = subprocess.run([str(binary), "-version"], capture_output=True, env=env, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            continue
        if check.returncode == 0:
            return str(binary), env
    return None, os.environ.copy()


def choose_ffprobe(ffmpeg, env):
    settings = _settings()
    configured = os.environ.get("VIDEO_EDITOR_FFPROBE") or settings.get("ffprobe")
    candidates = [configured] if configured else ([str(Path(ffmpeg).with_name("ffprobe"))] if ffmpeg else []) + [shutil.which("ffprobe")]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            binary = str(Path(candidate).expanduser().resolve())
            try:
                check = subprocess.run([binary, "-version"], capture_output=True, env=env, timeout=10)
            except (OSError, subprocess.TimeoutExpired):
                continue
            if check.returncode == 0:
                return binary
    return None


def media_duration(source, ffprobe, env):
    if not ffprobe:
        raise RuntimeError("找不到本机 FFprobe，请配置 ffprobe 路径")
    result = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(source)],
        capture_output=True, text=True, env=env, timeout=30,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip()[-500:] or "无法读取视频时长")
    duration = float(result.stdout.strip())
    if duration <= 0:
        raise ValueError("视频时长无效")
    return duration


def supports_ass(ffmpeg, env):
    if not ffmpeg:
        return False
    result = subprocess.run([ffmpeg, "-hide_banner", "-h", "filter=ass"], capture_output=True, text=True, env=env, timeout=10)
    return result.returncode == 0 and "Unknown filter" not in result.stdout + result.stderr and "ass AVOptions" in result.stdout + result.stderr
