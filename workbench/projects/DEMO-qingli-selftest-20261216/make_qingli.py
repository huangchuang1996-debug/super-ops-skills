#!/usr/bin/env python3
"""Offline original illustration for DEMO qingli self-test. PIL only, no text."""
import math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
BG = (247, 243, 232)
SS = 4

def pear_points(cx, cy, w, h, n=360):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        s, c = math.sin(t), math.cos(t)
        v = (1 - c) / 2  # 0 top, 1 bottom
        width_factor = 0.50 + 0.50 * v ** 0.75
        x = cx + (w / 2) * s * width_factor
        y = cy - (h / 2) * c
        pts.append((x, y))
    return pts

def draw_pear(img, cx, cy, w, h):
    d = ImageDraw.Draw(img, "RGBA")
    # soft shadow
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([cx - w*0.42, cy + h*0.40, cx + w*0.42, cy + h*0.54], fill=(90, 80, 55, 70))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(w*0.03)))
    d = ImageDraw.Draw(img, "RGBA")
    pts = pear_points(cx, cy, w, h)
    # body base
    d.polygon(pts, fill=(168, 198, 96, 255))
    # shading: clipped overlay
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    shade = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd2 = ImageDraw.Draw(shade)
    sd2.ellipse([cx - w*0.62, cy - h*0.58, cx + w*0.05, cy + h*0.42], fill=(205, 226, 140, 150))
    sd2.ellipse([cx + w*0.08, cy - h*0.10, cx + w*0.62, cy + h*0.58], fill=(116, 158, 66, 110))
    shade = shade.filter(ImageFilter.GaussianBlur(w*0.05))
    img.paste(Image.alpha_composite(img.convert("RGBA"), shade), (0, 0), mask)
    d = ImageDraw.Draw(img, "RGBA")
    # speckles inside body (deterministic)
    rng = random.Random(1216)
    for _ in range(900):
        x = rng.uniform(cx - w/2, cx + w/2); y = rng.uniform(cy - h/2, cy + h/2)
        if mask.getpixel((int(x), int(y))) > 0:
            r = rng.uniform(w*0.0015, w*0.004)
            col = (235, 240, 190, rng.randint(50, 130)) if rng.random() < 0.6 else (110, 145, 62, rng.randint(40, 100))
            d.ellipse([x-r, y-r, x+r, y+r], fill=col)
    # highlight
    hl = Image.new("RGBA", img.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.ellipse([cx - w*0.30, cy - h*0.28, cx - w*0.10, cy + h*0.18], fill=(255, 255, 235, 95))
    hl = hl.filter(ImageFilter.GaussianBlur(w*0.035))
    img.paste(Image.alpha_composite(img.convert("RGBA"), hl), (0, 0), mask)
    d = ImageDraw.Draw(img, "RGBA")
    # stem
    top_y = cy - h/2
    d.line([(cx, top_y + h*0.02), (cx + w*0.03, top_y - h*0.07),
            (cx + w*0.09, top_y - h*0.13)], fill=(101, 72, 42, 255), width=max(3, int(w*0.022)))
    # leaf
    lx, ly = cx + w*0.09, top_y - h*0.13
    leaf = []
    for i in range(121):
        t = math.pi * i / 120
        x = lx + w*0.34 * (i/120)
        y = ly - h*0.10 * math.sin(t) - h*0.015*(i/120)
        leaf.append((x, y))
    for i in range(120, -1, -1):
        t = math.pi * i / 120
        x = lx + w*0.34 * (i/120)
        y = ly + h*0.045 * math.sin(t) - h*0.015*(i/120)
        leaf.append((x, y))
    d.polygon(leaf, fill=(84, 143, 70, 255))
    d.line([(lx, ly), (lx + w*0.33, ly - h*0.015)], fill=(58, 105, 48, 255), width=max(2, int(w*0.008)))
    return img

def cover():
    W, H = 720*SS, 960*SS
    img = Image.new("RGBA", (W, H), BG + (255,))
    draw_pear(img, W*0.47, H*0.54, W*0.62, H*0.58)
    img.convert("RGB").resize((720, 960), Image.LANCZOS).save(HERE/"cover.png")

def frame_whole():
    W, H = 360*SS, 640*SS
    img = Image.new("RGBA", (W, H), BG + (255,))
    draw_pear(img, W*0.47, H*0.54, W*0.60, H*0.58)
    img.convert("RGB").resize((360, 640), Image.LANCZOS).save(HERE/"frame_whole.png")

def frame_peel():
    W, H = 360*SS, 640*SS
    img = Image.new("RGB", (W, H), (158, 190, 88))
    # vertical-ish soft gradient bands (uniform scale, no stretch of a source)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.ellipse([-W*0.55, -H*0.25, W*0.45, H*0.85], fill=(210, 230, 145, 150))
    od.ellipse([W*0.45, H*0.25, W*1.55, H*1.25], fill=(105, 150, 60, 130))
    img = Image.alpha_composite(img.convert("RGBA"), overlay.filter(ImageFilter.GaussianBlur(W*0.06)))
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(216)
    for _ in range(5200):
        x = rng.uniform(0, W); y = rng.uniform(0, H)
        r = rng.uniform(1.2, 4.2)
        col = (238, 243, 195, rng.randint(45, 125)) if rng.random() < 0.62 else (104, 142, 58, rng.randint(40, 105))
        d.ellipse([x-r, y-r*0.75, x+r, y+r*0.75], fill=col)
    # gentle curved sheen
    sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sheen).ellipse([W*0.08, -H*0.18, W*0.52, H*0.72], fill=(255, 255, 238, 70))
    img = Image.alpha_composite(img, sheen.filter(ImageFilter.GaussianBlur(W*0.05)))
    img.convert("RGB").resize((360, 640), Image.LANCZOS).save(HERE/"frame_peel.png")

if __name__ == "__main__":
    cover(); frame_whole(); frame_peel()
    print("cover.png frame_whole.png frame_peel.png")
