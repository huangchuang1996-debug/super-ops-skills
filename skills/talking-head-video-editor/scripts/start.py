#!/usr/bin/env python3
"""Create an offline talking-head edit and open its local interface."""
import argparse
import json
import os
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDITOR = ROOT / "components" / "editor"
ASR = ROOT / "components" / "asr"


def run(command, env):
    subprocess.run(command, check=True, env=env)


def main():
    parser = argparse.ArgumentParser(description="原片到本机口播精修界面")
    parser.add_argument("command", choices=("doctor", "start", "serve"))
    parser.add_argument("--source", type=Path)
    parser.add_argument("--reference-video", type=Path, help="可选已有剪辑视频，供页面对照")
    parser.add_argument("--project", type=Path)
    parser.add_argument("--title", default="口播精修")
    parser.add_argument("--draft", type=Path, help="可选草稿；只用于辅助识别")
    parser.add_argument("--transcript", type=Path, help="已有带原片时间的逐字稿；跳过本机识别")
    parser.add_argument("--ffmpeg")
    parser.add_argument("--ffprobe")
    parser.add_argument("--whisper-cli")
    parser.add_argument("--model")
    parser.add_argument("--library-dir")
    parser.add_argument("--port", type=int, default=0)
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--no-serve", action="store_true", help="只建项目，供自动验收")
    args = parser.parse_args()
    env = os.environ.copy()
    for key, value in (("VIDEO_EDITOR_FFMPEG", args.ffmpeg), ("VIDEO_EDITOR_FFPROBE", args.ffprobe),
                       ("WHISPER_CLI", args.whisper_cli), ("WHISPER_MODEL", args.model),
                       ("VIDEO_EDITOR_LIBRARY_DIR", args.library_dir)):
        if value:
            env[key] = value
    if args.command == "doctor":
        media = subprocess.run([sys.executable, str(EDITOR / "editor_cli.py"), "doctor"], env=env)
        whisper = env.get("WHISPER_CLI") or shutil.which("whisper-cli")
        model = env.get("WHISPER_MODEL")
        print(f"Whisper CLI: {'可用' if whisper and Path(whisper).is_file() else '未配置'}")
        print(f"Whisper 模型: {'可用' if model and Path(model).is_file() else '未配置'}")
        if media.returncode or not (whisper and Path(whisper).is_file() and model and Path(model).is_file()):
            print("安装指引：FFmpeg/FFprobe https://ffmpeg.org/download.html")
            print("安装指引：whisper.cpp 与模型 https://github.com/ggml-org/whisper.cpp")
            print("下载到本机后，用 --ffmpeg、--ffprobe、--whisper-cli、--model 指向相应文件；已有逐字稿可跳过 Whisper。")
        if media.returncode:
            raise SystemExit(media.returncode)
        return
    if not args.project:
        parser.error("start/serve 需要 --project")
    project = args.project.expanduser().resolve()
    editor_project = project / "editor"
    if args.command == "start":
        if not args.source:
            parser.error("start 需要 --source")
        source = args.source.expanduser().resolve(strict=True)
        if not source.is_file() or not project.parent.is_dir() or project.exists():
            parser.error("原片必须存在；项目父目录必须存在，且项目目录不能已存在")
        if args.draft and not args.draft.expanduser().is_file():
            parser.error("找不到草稿")
        if args.transcript and not args.transcript.expanduser().is_file():
            parser.error("找不到逐字稿")
        if args.reference_video and not args.reference_video.expanduser().is_file():
            parser.error("找不到参考剪辑视频")
        with tempfile.TemporaryDirectory(prefix="talking-head-editor-", dir=project.parent) as temporary:
            work = Path(temporary)
            transcript = args.transcript.expanduser().resolve() if args.transcript else work / "asr" / "candidate_transcript.json"
            if not args.transcript:
                command = [sys.executable, str(ASR / "transcribe.py"), "--source", str(source),
                           "--output", str(work / "asr")]
                if args.draft:
                    command += ["--draft", str(args.draft.expanduser().resolve())]
                run(command, env)
            run([sys.executable, str(EDITOR / "editor_cli.py"), "new", "--source", str(source),
                 "--transcript", str(transcript), "--project", str(work / "editor"), "--title", args.title], env)
            if args.reference_video:
                project_file = work / "editor" / "project.json"
                data = json.loads(project_file.read_text(encoding="utf-8"))
                data["reference_video"] = str(args.reference_video.expanduser().resolve())
                project_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            work.rename(project)
        print(f"项目已生成：{project}", flush=True)
        if args.no_serve:
            return
    if not (editor_project / "project.json").is_file():
        parser.error("找不到精修项目 project.json")
    port = args.port
    if port == 0:
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
    token = secrets.token_urlsafe(32)
    url = f"http://127.0.0.1:{port}/?token={token}"
    print(f"精修界面：{url}", flush=True)
    if not args.no_browser:
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    server_env = env.copy()
    server_env["VIDEO_EDITOR_ACCESS_TOKEN"] = token
    run([sys.executable, str(EDITOR / "app" / "server.py"), "--project", str(editor_project), "--port", str(port)], server_env)


if __name__ == "__main__":
    main()
