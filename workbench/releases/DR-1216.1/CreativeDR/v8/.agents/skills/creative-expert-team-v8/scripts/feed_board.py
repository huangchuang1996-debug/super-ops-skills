#!/usr/bin/env python3
"""信息流对比板：把候选和真实参考按缩略图尺寸混排，供首席批评家盲审。

用法示例：
  python3 feed_board.py --candidates a.png b.png c.png --references refs/*.png \
      --titles titles.json --blind --out reviews/v1/board.png --key private/v1.json

--blind 会打乱顺序并只显示编号，编号对照表写进 --key 文件（盲审必须指定评审目录以外的新文件），
审稿人看完对比板、写下判断后再打开对照表。需要 Pillow。
默认有输入无法读取或解码时失败，本次不写对比板和对照表。
"""
import argparse
import json
import random
import hashlib
import io
import os
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    print("错误：需要 Pillow。可用 python3.12 运行，或 uv run --with pillow python3 feed_board.py …",
          file=sys.stderr)
    sys.exit(2)

FONT_CANDIDATES = [
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "C:/Windows/Fonts/msyh.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]
RATIOS = {"3:4": (3, 4), "9:16": (9, 16), "1:1": (1, 1), "4:3": (4, 3), "16:9": (16, 9)}


def load_font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    print("提示：没有找到中文字体，标题可能显示为方块。", file=sys.stderr)
    return ImageFont.load_default()


def fit(img, ratio, width):
    img = ImageOps.exif_transpose(img).convert("RGB")
    if ratio is None:
        h = round(img.height * width / img.width)
        return img.resize((width, h), Image.LANCZOS)
    rw, rh = ratio
    height = round(width * rh / rw)
    return ImageOps.fit(img, (width, height), Image.LANCZOS, centering=(0.5, 0.5))


def wrap(draw, text, font, max_width, max_lines):
    lines, line = [], ""
    for ch in text:
        trial = line + ch
        if draw.textlength(trial, font=font) <= max_width:
            line = trial
            continue
        lines.append(line)
        line = ch
        if len(lines) == max_lines:
            break
    if len(lines) < max_lines and line:
        lines.append(line)
    consumed = sum(len(x) for x in lines)
    if consumed < len(text) and lines:
        last = lines[-1]
        while last and draw.textlength(last + "…", font=font) > max_width:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines


def load_titles(path):
    if not path:
        return {}
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {str(k): str(v) for k, v in data.items()}


def title_for(titles, path):
    p = Path(path)
    for key in (str(p), p.name, p.stem):
        if key in titles:
            return titles[key]
    return ""


def main():
    ap = argparse.ArgumentParser(description="信息流对比板（盲审用）")
    ap.add_argument("--candidates", nargs="+", required=True, help="候选图")
    ap.add_argument("--references", nargs="*", default=[], help="真实平台参考截图")
    ap.add_argument("--titles", help="JSON：文件名或路径 → 信息流里显示的标题")
    ap.add_argument("--ratio", default="3:4", help="3:4 / 9:16 / 1:1 / 4:3 / 16:9 / none")
    ap.add_argument("--width", type=int, default=240, help="每张缩略图宽度（像素），默认 240")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--gap", type=int, default=12)
    ap.add_argument("--blind", action="store_true", help="打乱顺序，只显示编号")
    ap.add_argument("--allow-missing", action="store_true",
                    help="诊断时允许跳过部分不可用图片并生成临时对比板")
    ap.add_argument("--seed", type=int, help="打乱用的随机种子，便于复现")
    ap.add_argument("--out", required=True)
    ap.add_argument("--key", help="盲审必填，另置于评审目录外。普通对比默认 <out>.key.json")
    a = ap.parse_args()

    out = Path(a.out)
    key_path = Path(a.key) if a.key else out.with_suffix(".key.json")
    if key_path.resolve() == out.resolve():
        ap.error("对照表与板不能同名")
    if a.blind:
        if not a.key or out.parent.resolve() in key_path.resolve().parents:
            ap.error("盲审请用 --key 指向评审目录之外的私有文件")
        if out.is_symlink() or key_path.is_symlink() or out.exists() or key_path.exists():
            ap.error("请为每版指定新的板与对照表，禁止覆盖")
        if out.parent.exists() and any(out.parent.iterdir()):
            ap.error("请为盲审板指定独立的空目录")
    ratio = None if a.ratio == "none" else RATIOS.get(a.ratio)
    if a.ratio != "none" and ratio is None:
        print(f"错误：不支持的比例 {a.ratio}", file=sys.stderr)
        sys.exit(2)
    titles = load_titles(a.titles)

    items = [(p, "candidate") for p in a.candidates] + [(p, "reference") for p in a.references]
    if a.blind:
        (random.SystemRandom() if a.seed is None else random.Random(a.seed)).shuffle(items)

    tiles, key, skipped = [], {}, []
    font = load_font(max(12, round(a.width * 0.058)))
    label_font = load_font(max(11, round(a.width * 0.05)))
    cand_n = ref_n = 0
    for i, (path, kind) in enumerate(items, 1):
        try:
            raw = Path(path).read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            with Image.open(io.BytesIO(raw)) as img:
                thumb = fit(img, ratio, a.width)
        except Exception as exc:  # noqa: BLE001
            skipped.append(f"{path}（{exc}）")
            continue
        if a.blind:
            label = f"#{i}"
        elif kind == "candidate":
            cand_n += 1
            label = f"候选{chr(64 + cand_n)}"
        else:
            ref_n += 1
            label = f"参考{ref_n}"
        key[label] = {"path": str(Path(path).resolve()), "kind": kind, "sha256": digest}
        caption = title_for(titles, path)
        if a.blind and caption and (Path(path).name in caption or any(x in caption.casefold()
                for x in ("candidate", "reference", "候选图", "参考图", "/users/", "/home/"))):
            ap.error("盲审标题含来源标记，请先移除标记")
        tiles.append((thumb, caption, label))

    for problem in skipped:
        print(f"跳过：{problem}", file=sys.stderr)
    if not tiles:
        print(f"错误：入板 0/{len(items)} 张，没有可用的图片。", file=sys.stderr)
        sys.exit(2)
    if skipped and not a.allow_missing:
        print(f"错误：入板 {len(tiles)}/{len(items)} 张，本次未写入对比板或对照表。"
              "请修正输入后重跑。", file=sys.stderr)
        sys.exit(1)

    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    line_h = round(font.size * 1.35)
    text_block = line_h * 2 + round(label_font.size * 1.6) + 12
    tile_h = max(t[0].height for t in tiles) + text_block
    cols = max(1, min(a.cols, len(tiles)))
    rows = (len(tiles) + cols - 1) // cols
    W = cols * a.width + (cols + 1) * a.gap
    H = rows * tile_h + (rows + 1) * a.gap
    board = Image.new("RGB", (W, H), (246, 246, 246))
    draw = ImageDraw.Draw(board)

    for idx, (thumb, title, label) in enumerate(tiles):
        r, c = divmod(idx, cols)
        x = a.gap + c * (a.width + a.gap)
        y = a.gap + r * (tile_h + a.gap)
        draw.rectangle([x, y, x + a.width, y + tile_h], fill=(255, 255, 255))
        board.paste(thumb, (x, y))
        ty = y + thumb.height + 6
        for line in wrap(probe, title, font, a.width - 12, 2):
            draw.text((x + 6, ty), line, fill=(34, 34, 34), font=font)
            ty += line_h
        draw.text((x + 6, y + tile_h - round(label_font.size * 1.5)), label,
                  fill=(150, 150, 150), font=label_font)

    out.parent.mkdir(parents=True, exist_ok=True)
    key_path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    payload = {"blind": a.blind, "seed": a.seed, "width": a.width,
               "ratio": a.ratio, "tiles": key, "incomplete": bool(skipped or a.allow_missing)}
    if a.blind:
        data = io.BytesIO()
        board.save(data, format=Image.registered_extensions()[out.suffix.lower()])
        image_bytes = data.getvalue()
        payload["board_sha256"] = hashlib.sha256(image_bytes).hexdigest()
        # The private file is exclusive. A failed board write must not replace an older version.
        fd = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=1)
            with out.open("xb") as f:
                f.write(image_bytes)
        except BaseException:
            key_path.unlink(missing_ok=True)
            raise
        print(f"匿名板已生成，入板 {len(tiles)}/{len(items)} 张。仅分享板，先锁定排名再揭盲。")
        return
    board.save(out)
    key_path.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    n_cand = sum(1 for v in key.values() if v["kind"] == "candidate")
    print(f"对比板：{out}（入板 {len(tiles)}/{len(items)} 张，其中候选 {n_cand} 张，缩略图宽 {a.width}px）")
    print(f"编号对照表：{key_path}")


if __name__ == "__main__":
    main()
