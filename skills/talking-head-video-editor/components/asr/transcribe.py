#!/usr/bin/env python3
"""Offline, draft-guided ASR candidate for the talking-head video editor."""

import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path


VERSION = "1.1.0"
PROMPT_LIMIT = 160


def local_config():
    path = Path(__file__).with_name("config.local.json")
    if not path.is_file():
        return {}
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("config.local.json 必须是 JSON 对象")
    return value


def resolve_file(value, label):
    if not value:
        raise ValueError(f"缺少{label}；请传入参数或配置对应环境变量")
    found = shutil.which(value) if os.sep not in str(value) else str(Path(value).expanduser())
    if not found or not Path(found).is_file():
        raise ValueError(f"找不到{label}：{value}")
    return str(Path(found).resolve())


def make_prompt(draft):
    """Sample across the outline; do not treat draft text as a transcript."""
    pieces = [re.sub(r"\s+", "", part) for part in re.split(r"[。！？!?\n]+", draft)]
    pieces = [part for part in pieces if part]
    if not pieces:
        raise ValueError("口播框架没有可用文字")
    # Include the opening of each point so later parts of the outline are not lost.
    hints = []
    for part in pieces:
        phrase = part[:32]
        if phrase not in hints:
            hints.append(phrase)
    result = "。".join(hints)
    return result[:PROMPT_LIMIT].rstrip("，。； ")


def run(command, env, label):
    result = subprocess.run(command, capture_output=True, text=True, env=env, timeout=3600)
    if result.returncode:
        raise RuntimeError(f"{label}失败：{(result.stderr or result.stdout)[-900:]}")
    return result.stdout + result.stderr


def to_tokens(whisper_data, duration):
    tokens = []
    dropped = 0
    for segment in whisper_data.get("transcription", []):
        for item in segment.get("tokens", []):
            value = item.get("text", "")
            offsets = item.get("offsets", {})
            if not isinstance(value, str) or not value.strip() or value.startswith("[_"):
                continue
            try:
                start = max(0, float(offsets["from"]) / 1000)
                end = min(duration, float(offsets["to"]) / 1000)
            except (KeyError, TypeError, ValueError):
                dropped += 1
                continue
            if end - start < 0.001:
                dropped += 1
                continue
            tokens.append({"id": f"w{len(tokens) + 1:05d}", "start": round(start, 3),
                           "end": round(end, 3), "text": value})
    if not tokens:
        raise ValueError("本机识别没有生成带时间的可用词条")
    return tokens, dropped


def comparison(base, guided):
    """Find candidate differences with approximate source timestamps."""
    a = "".join(token["text"] for token in base)
    b = "".join(token["text"] for token in guided)
    char_times = [(token["start"], token["end"]) for token in guided for _ in token["text"]]
    items = []
    for tag, i, j, k, m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        span = char_times[k:m] or char_times[max(0, k - 1):k + 1]
        items.append({"baseline": a[i:j], "guided": b[k:m],
                      "approx_start": round(min(x[0] for x in span), 2) if span else None,
                      "approx_end": round(max(x[1] for x in span), 2) if span else None})
    return items


def main():
    try:
        settings = local_config()
    except (OSError, ValueError) as error:
        raise SystemExit(f"本机配置无效：{error}")
    parser = argparse.ArgumentParser(description="本机口播：草稿引导转写候选，不修改剪辑项目")
    parser.add_argument("--source", required=True, type=Path, help="原始视频或音频")
    parser.add_argument("--draft", type=Path, help="可选的口播框架／草稿 UTF-8 文本")
    parser.add_argument("--output", required=True, type=Path, help="新的结果目录，不覆盖已有目录")
    parser.add_argument("--whisper-cli", default=os.getenv("WHISPER_CLI") or settings.get("whisper_cli") or "whisper-cli")
    parser.add_argument("--model", default=os.getenv("WHISPER_MODEL") or settings.get("model"))
    parser.add_argument("--ffmpeg", default=os.getenv("VIDEO_EDITOR_FFMPEG") or settings.get("ffmpeg") or "ffmpeg")
    parser.add_argument("--library-dir", default=os.getenv("VIDEO_EDITOR_LIBRARY_DIR") or os.pathsep.join(settings.get("library_dirs", [])),
                        help="动态库目录；多目录用系统路径分隔符连接")
    parser.add_argument("--limit-seconds", type=float, help="只识别开头若干秒，用于小样验证")
    args = parser.parse_args()
    try:
        source = args.source.expanduser().resolve(strict=True)
        draft_path = args.draft.expanduser().resolve(strict=True) if args.draft else None
        output = args.output.expanduser().resolve()
        if output.exists():
            raise ValueError(f"结果目录已存在，为避免覆盖已停止：{output}")
        if not output.parent.is_dir():
            raise ValueError(f"请先创建结果目录的父目录：{output.parent}")
        if args.limit_seconds is not None and args.limit_seconds <= 0:
            raise ValueError("--limit-seconds 必须大于 0")
        draft = draft_path.read_text(encoding="utf-8").strip() if draft_path else ""
        prompt = make_prompt(draft) if draft_path else ""
        ffmpeg = resolve_file(args.ffmpeg, "FFmpeg")
        whisper = resolve_file(args.whisper_cli, "Whisper CLI")
        model = resolve_file(args.model, "本机 Whisper 模型")
        env = os.environ.copy()
        if args.library_dir:
            libraries = [Path(value).expanduser().resolve(strict=True) for value in args.library_dir.split(os.pathsep)]
            if any(not value.is_dir() for value in libraries):
                raise ValueError("动态库路径必须是目录")
            env["DYLD_LIBRARY_PATH"] = os.pathsep.join(str(value) for value in libraries)
        run([ffmpeg, "-version"], env, "FFmpeg 检查")
        run([whisper, "--version"], env, "Whisper CLI 检查")
        with tempfile.TemporaryDirectory(prefix="draft_asr_", dir=output.parent) as temporary:
            work = Path(temporary)
            wav = work / "source16k.wav"
            extraction = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
                          "-map", "0:a:0", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le"]
            if args.limit_seconds:
                extraction += ["-t", str(args.limit_seconds)]
            run(extraction + [str(wav)], env, "音轨提取")
            with wave.open(str(wav), "rb") as audio:
                duration = audio.getnframes() / audio.getframerate()
            if duration <= 0:
                raise ValueError("原片没有可识别的音轨")
            common = [whisper, "-m", model, "-f", str(wav), "-l", "zh", "-ojf", "-sow", "-np"]
            runs = (("baseline", []), ("guided", ["--prompt", prompt, "--carry-initial-prompt"])) if draft_path else (("baseline", []),)
            for name, extra in runs:
                log = run(common + extra + ["-of", str(work / name)], env, f"{name} 转写")
                (work / f"{name}.log").write_text(log, encoding="utf-8")
            baseline = json.loads((work / "baseline.json").read_text(encoding="utf-8"))
            guided = json.loads((work / "guided.json").read_text(encoding="utf-8")) if draft_path else baseline
            base_tokens, base_dropped = to_tokens(baseline, duration)
            guided_tokens, guided_dropped = to_tokens(guided, duration)
            differences = comparison(base_tokens, guided_tokens)
            candidate = {"transcript": guided_tokens}
            review = {"schema_version": 1, "version": VERSION, "source": str(source),
                      "draft": str(draft_path) if draft_path else None, "prompt": prompt, "duration": round(duration, 3),
                      "timing_note": "词时间仅为候选；波形和试听决定实际切点。草稿不能替代音频。",
                      "baseline_dropped_tokens": base_dropped, "guided_dropped_tokens": guided_dropped,
                      "differences": differences}
            (work / "candidate_transcript.json").write_text(json.dumps(candidate, ensure_ascii=False, indent=2), encoding="utf-8")
            (work / "review.json").write_text(json.dumps(review, ensure_ascii=False, indent=2), encoding="utf-8")
            lines = ["# 草稿引导识别核对", "", f"版本：{VERSION}", "",
                     "草稿用于帮助辨词；以下差异均需回听原音确认。两版识别都不是最终字幕。", "",
                     f"本机提示词：{prompt}", "", f"差异：{len(differences)} 处", ""]
            for item in differences:
                at = "?" if item["approx_start"] is None else f'{item["approx_start"]:.2f}'
                lines.append(f'- 约 {at} 秒：原识别「{item["baseline"]}」→ 草稿引导「{item["guided"]}」')
            (work / "review.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
            if draft_path:
                (work / "draft_reference.txt").write_text(draft + "\n", encoding="utf-8")
            work.rename(output)
        print(f"已生成：{output}")
        print(f"候选逐字词条：{len(guided_tokens)}；待试听差异：{len(differences)}")
        print(f"导入剪辑器：{output / 'candidate_transcript.json'}")
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"错误：{error}\n")


if __name__ == "__main__":
    main()
