#!/usr/bin/env python3
"""Small local end-to-end test: source -> project -> edit -> MP4."""

import json
import math
import secrets
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACCESS_TOKEN = secrets.token_urlsafe(32)
sys.path.insert(0, str(ROOT))
from app.media_tools import choose_ffmpeg, choose_ffprobe, media_duration, supports_ass


def request(url, payload=None):
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    headers={"Authorization": f"Bearer {ACCESS_TOKEN}"}
    if body:headers["Content-Type"]="application/json"
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.loads(response.read()), response.status


def wait_for_server(url):
    for _ in range(80):
        try:
            return request(url + "/api/project")[0]
        except (OSError, urllib.error.URLError):
            time.sleep(0.1)
    raise RuntimeError("本机剪辑服务未启动")


def checked_run(command, **kwargs):
    result = subprocess.run(command, capture_output=True, text=True, **kwargs)
    if result.returncode:
        raise RuntimeError(result.stderr[-1200:] or result.stdout[-1200:])
    return result


def main():
    ffmpeg, env = choose_ffmpeg()
    ffprobe = choose_ffprobe(ffmpeg, env)
    assert ffmpeg and ffprobe, "请先配置 FFmpeg/FFprobe"
    with tempfile.TemporaryDirectory(prefix="talking-head-editor-smoke-") as tmp:
        work = Path(tmp)
        source = work / "source.mp4"
        transcript = work / "transcript.json"
        skill_project = work / "skill-project"
        project = skill_project / "editor"
        migrated = work / "migrated"
        def png_chunk(kind, payload):
            return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload) & 0xffffffff)
        frame = work / "frame.png"
        raw = b"".join(b"\x00" + b"\x20\x60\xc0" * 160 for _ in range(120))
        frame.write_bytes(b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", struct.pack(">IIBBBBB", 160, 120, 8, 2, 0, 0, 0)) + png_chunk(b"IDAT", zlib.compress(raw)) + png_chunk(b"IEND", b""))
        audio = work / "audio.pcm"
        audio.write_bytes(b"".join(struct.pack("<h", int(10000 * math.sin(2 * math.pi * 440 * i / 48000))) for i in range(48000 * 3)))
        command = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-loop", "1", "-framerate", "30", "-i", str(frame), "-f", "s16le", "-ar", "48000", "-ac", "1", "-i", str(audio), "-t", "3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(source)]
        subprocess.run(command, check=True, env=env, capture_output=True)
        transcript.write_text(json.dumps({"transcript": [
            {"start": 0.2, "end": 0.7, "text": "第一句。"},
            {"start": 1.6, "end": 2.2, "text": "第二句。"},
        ]}, ensure_ascii=False), encoding="utf-8")
        checked_run([sys.executable, str(ROOT.parent.parent / "scripts" / "start.py"), "start", "--source", str(source), "--transcript", str(transcript), "--project", str(skill_project), "--title", "自检视频", "--no-serve"])
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        server_env = dict(env, VIDEO_EDITOR_ACCESS_TOKEN=ACCESS_TOKEN)
        server = subprocess.Popen([sys.executable, str(ROOT / "app" / "server.py"), "--project", str(project), "--port", str(port)], env=server_env, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        try:
            url = f"http://127.0.0.1:{port}"
            data = wait_for_server(url)
            assert data["revision"] == 0 and len(data["transcript"]) == 2
            wave, _ = request(url + "/api/waveform")
            assert wave["step"] == 0.01 and len(wave["samples"]) > 250
            data["kept_intervals"] = [[0, 1], [1.5, 3]]
            data["silence_cuts"] = [[0.8, 0.95]]
            saved, status = request(url + "/api/project", data)
            assert status == 200 and saved["revision"] == 1
            try:
                request(url + "/api/project", data)
            except urllib.error.HTTPError as exc:
                assert exc.code == 400, "旧页面写入应被拒绝"
            else:
                raise AssertionError("旧页面错误地覆盖了新修订")
            request(url + "/api/export", {"burn_captions": False})
            for _ in range(180):
                state, _ = request(url + "/api/export-status")
                if state["state"] != "running":
                    break
                time.sleep(0.2)
            assert state["state"] == "done", state
            output = Path(state["file"])
            assert output.is_file() and output.stat().st_size > 1000
            assert 2.2 < media_duration(output, ffprobe, env) < 2.5
            try:
                request(url + "/api/project", {**saved, "subtitle_alignment_verified": True})
            except urllib.error.HTTPError as exc:
                assert exc.code == 400, "普通保存请求不得核准字幕"
            else:
                raise AssertionError("普通保存请求错误地核准了字幕")
            review, _ = request(url + "/api/subtitle-review", {"revision": saved["revision"], "confirmed": True})
            assert review["revision"] == 1
            request(url + "/api/export", {"burn_captions": True})
            for _ in range(180):
                state, _ = request(url + "/api/export-status")
                if state["state"] != "running":
                    break
                time.sleep(0.2)
            if supports_ass(ffmpeg, env):
                assert state["state"] == "done", state
                assert Path(state["file"]).name == "字幕版.mp4"
            else:
                assert state["state"] == "error", state
            checked_run([sys.executable, str(ROOT / "editor_cli.py"), "migrate", "--from-project", str(project), "--project", str(migrated)])
            copied = json.loads((migrated / "project.json").read_text(encoding="utf-8"))
            assert copied["revision"] == 1 and copied["silence_cuts"] == [[0.8, 0.95]]
            print("SMOKE_OK new project, waveform, save guard, MP4, caption capability check, migrate")
        finally:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()


if __name__ == "__main__":
    main()
