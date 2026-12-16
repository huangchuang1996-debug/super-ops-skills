"""Núcleo de ciência de cor da skill CinemaColorist.

Tudo trabalha em RGB "display-referred" Rec.709 (valores 0-1 codificados com gama),
que é o espaço em que o colorista enxerga e em que LUTs criativos .cube operam.

O modelo de look é uma cadeia de operações que espelha a árvore de nós do Resolve:
    03 Exposição (CDL)  -> 04 Balanço (ganhos RGB)          [por plano — normalização]
    05 Contraste (slope/offset em torno do pivô)
    06 Sombras (offset RGB)  07 Meio-tons (power RGB)  08 Altas luzes (slope RGB)
    09 Saturação (CDL sat, luma Rec.709)
    11 HSL por matiz (8 faixas, as mesmas do CapCut)
    12 Curva/LUT de look (curva tonal residual monotônica)
    + proteção de pele (puxa a pele de volta para a skin tone line)
"""
from __future__ import annotations

import json
import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

LUMA = np.array([0.2126, 0.7152, 0.0722], dtype=np.float64)
SKIN_LINE_DEG = 123.0  # linha de pele no vetorscópio (ângulo em Cb/Cr)
BANDS = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta"]
BANDS_PT = {"red": "vermelho", "orange": "laranja", "yellow": "amarelo", "green": "verde",
            "cyan": "ciano", "blue": "azul", "purple": "roxo", "magenta": "magenta"}
BAND_CENTERS = np.array([0, 30, 60, 120, 180, 210, 270, 300], dtype=np.float64)  # matiz HSV

# Estatística de uma imagem Rec.709 "neutra e bem exposta" — base quando não há frame de origem.
NEUTRAL_BASELINE = {
    "pcts": [0.5, 2, 5, 10, 25, 50, 75, 90, 95, 98, 99.5],
    "luma_q": [0.02, 0.04, 0.07, 0.11, 0.22, 0.40, 0.58, 0.74, 0.83, 0.90, 0.95],
    "chroma_median": 0.055,
    "zone_cast": {"shadows": [0, 0, 0], "midtones": [0, 0, 0], "highlights": [0, 0, 0]},
}
PCTS = NEUTRAL_BASELINE["pcts"]


# --------------------------------------------------------------------------- imagem

def _ffmpeg() -> str | None:
    return shutil.which("ffmpeg")


def load_image(path: str | os.PathLike, max_w: int = 960) -> np.ndarray:
    """Carrega imagem como float64 RGB 0-1 (reduz para max_w de largura)."""
    path = str(path)
    try:
        im = Image.open(path)
        if im.mode in ("I;16", "I;16B", "I;16L", "I"):
            arr = np.asarray(im, dtype=np.float64) / 65535.0
            arr = np.repeat(arr[..., None], 3, axis=2)
            im = Image.fromarray((arr * 255).astype(np.uint8))
        im = im.convert("RGB")
    except Exception:
        ff = _ffmpeg()
        if not ff:
            raise
        tmp = Path(tempfile.mkdtemp()) / "conv.png"
        subprocess.run([ff, "-v", "error", "-y", "-i", path, "-frames:v", "1", "-pix_fmt", "rgb24", str(tmp)], check=True)
        im = Image.open(tmp).convert("RGB")
    if max_w and im.width > max_w:
        h = max(1, round(im.height * max_w / im.width))
        im = im.resize((max_w, h), Image.LANCZOS)
    return np.asarray(im, dtype=np.float64) / 255.0


def crop_black_borders(rgb: np.ndarray, thr: float = 0.02, min_keep: float = 0.4) -> np.ndarray:
    """Remove barras pretas (letterbox/pillarbox, ex.: Open Gate numa timeline 16:9) antes de analisar —
    senão o 'preto' medido vira 0 IRE falso e o meio-tom fica distorcido."""
    m = rgb.max(axis=-1)
    rows = np.where(m.max(axis=1) > thr)[0]
    cols = np.where(m.max(axis=0) > thr)[0]
    if rows.size == 0 or cols.size == 0:
        return rgb
    r0, r1, c0, c1 = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
    if (r1 - r0) < min_keep * rgb.shape[0] or (c1 - c0) < min_keep * rgb.shape[1]:
        return rgb
    return rgb[r0:r1, c0:c1]


def save_image(rgb: np.ndarray, path: str | os.PathLike, quality: int = 90) -> None:
    arr = (np.clip(rgb, 0, 1) * 255 + 0.5).astype(np.uint8)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr).save(str(path), quality=quality)


HDR_TRANSFERS = {"arib-std-b67": "HLG", "smpte2084": "PQ"}
# HDR -> SDR como o CapCut faz na timeline SDR (conferido contra a miniatura renderizada pelo CapCut 9.6:
# hable com pico nominal de 203 nits ficou a ~2 IRE do que o CapCut mostra).
HDR_TO_SDR = ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
              "zscale=t=bt709:m=bt709:r=tv,format=rgb24")


def probe_transfer(media: str) -> str:
    """Retorna 'HLG', 'PQ' ou '' (SDR) lendo a característica de transferência do vídeo."""
    fp = shutil.which("ffprobe")
    if not fp:
        return ""
    r = subprocess.run([fp, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer",
                        "-of", "csv=p=0", media], capture_output=True)
    raw = (r.stdout or b"").decode("ascii", "ignore").strip().splitlines()
    return HDR_TRANSFERS.get(raw[0].strip().strip(",") if raw else "", "")


def extract_frame(media: str, seconds: float, out: str, max_w: int = 1280, hdr: str | None = None) -> bool:
    """Extrai um frame de um arquivo de vídeo com ffmpeg (usado por Premiere/CapCut).
    Vídeo HDR (HLG/PQ — ex.: iPhone) é convertido para SDR Rec.709, que é o que o programa mostra
    numa timeline SDR e o que os ajustes/LUTs recebem."""
    ff = _ffmpeg()
    if not ff:
        raise RuntimeError("ffmpeg não encontrado no PATH")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    hdr = probe_transfer(media) if hdr is None else hdr
    vf = f"scale='min({max_w},iw)':-2"
    if hdr:
        vf = HDR_TO_SDR + "," + vf
    cmd = [ff, "-v", "error", "-y", "-ss", f"{max(0.0, seconds):.3f}", "-i", media, "-frames:v", "1",
           "-vf", vf, str(out)]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0 and hdr:  # ffmpeg sem zscale: extrai cru e avisa
        cmd[cmd.index("-vf") + 1] = f"scale='min({max_w},iw)':-2"
        r = subprocess.run(cmd, capture_output=True)
        print(f"  AVISO: {Path(media).name} é {hdr} e o ffmpeg não converteu para SDR — análise ficará lavada")
    return r.returncode == 0 and Path(out).exists()


# --------------------------------------------------------------------------- conversões

def luma(rgb: np.ndarray) -> np.ndarray:
    return rgb @ LUMA


def ycbcr(rgb: np.ndarray):
    y = luma(rgb)
    cb = (rgb[..., 2] - y) / 1.8556
    cr = (rgb[..., 0] - y) / 1.5748
    return y, cb, cr


def from_ycbcr(y, cb, cr) -> np.ndarray:
    r = y + 1.5748 * cr
    b = y + 1.8556 * cb
    g = (y - LUMA[0] * r - LUMA[2] * b) / LUMA[1]
    return np.stack([r, g, b], axis=-1)


def hsv_hue_sat(rgb: np.ndarray):
    mx = rgb.max(axis=-1)
    mn = rgb.min(axis=-1)
    d = mx - mn
    sat = np.where(mx > 1e-6, d / np.maximum(mx, 1e-6), 0.0)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    dd = np.maximum(d, 1e-9)
    h = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60.0
    h = np.where(d < 1e-6, 0.0, h)
    return h % 360.0, sat


def vectorscope_angle(cb, cr):
    return np.degrees(np.arctan2(cr, cb)) % 360.0


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


# ---- curvas Log de câmera (decodificação aproximada para análise e LUT com conversão embutida)

def _slog3(x):
    x = np.asarray(x)
    return np.where(x >= 171.2102946929 / 1023.0,
                    (10.0 ** ((x * 1023.0 - 420.0) / 261.5)) * 0.19 - 0.01,
                    (x * 1023.0 - 95.0) * 0.01125 / (171.2102946929 - 95.0))


def _vlog(x):
    return np.where(x < 0.181, (x - 0.125) / 5.6, 10.0 ** ((x - 0.598206) / 0.241514) - 0.00873)


def _logc3(x):
    cut = 5.367655 * 0.010591 + 0.092809
    return np.where(x > cut, (10.0 ** ((x - 0.385537) / 0.247190) - 0.052272) / 5.555556, (x - 0.092809) / 5.367655)


def _clog3(x):
    return np.where(x < 0.097465473, -(10.0 ** ((0.12783901 - x) / 0.36726845) - 1) / 14.98325,
                    np.where(x <= 0.15277891, (x - 0.12512219) / 1.9754798,
                             (10.0 ** ((x - 0.12240537) / 0.36726845) - 1) / 14.98325))


def _applelog(x):
    r0, rt, c, b, g, d = -0.05641088, 0.01, 47.28711236, 0.00964052, 0.08550479, 0.69336945
    pt = c * (rt - r0) ** 2
    return np.where(x >= pt, 2.0 ** ((x - d) / g) - b, np.where(x >= 0, np.sqrt(np.maximum(x, 0) / c) + r0, r0))


def _bmdfilm5(x):
    a, b, c, d, e = 0.08692876065491224, 0.005494072432257808, 0.5300133392291939, 8.283605932402494, 0.09246575342465753
    cut = d * 0.005 + e
    return np.where(x < cut, (x - e) / d, np.exp((x - c) / a) - b)


LOG_CURVES = {"slog3": _slog3, "vlog": _vlog, "logc3": _logc3, "clog3": _clog3,
              "applelog": _applelog, "bmdfilm5": _bmdfilm5}
LOG_NAMES = {"slog3": "Sony S-Log3", "vlog": "Panasonic V-Log", "logc3": "ARRI LogC3",
             "clog3": "Canon C-Log3", "applelog": "Apple Log", "bmdfilm5": "Blackmagic Film Gen5"}


# Primárias (xy CIE 1931) dos gamuts de câmera; branco D65 em todos.
GAMUT_PRIMARIES = {
    "rec709": [(0.640, 0.330), (0.300, 0.600), (0.150, 0.060)],
    "sgamut3cine": [(0.766, 0.275), (0.225, 0.800), (0.089, -0.087)],   # Sony (padrão FX3/FX6/A7S III)
    "sgamut3": [(0.730, 0.280), (0.140, 0.855), (0.100, -0.050)],
    "vgamut": [(0.730, 0.280), (0.165, 0.840), (0.100, -0.030)],          # Panasonic
    "awg3": [(0.684, 0.313), (0.221, 0.848), (0.0861, -0.102)],           # ARRI Wide Gamut 3
    "cinemagamut": [(0.740, 0.270), (0.170, 1.140), (0.080, -0.100)],     # Canon
    "rec2020": [(0.708, 0.292), (0.170, 0.797), (0.131, 0.046)],          # Apple Log
    "bmdwg5": [(0.7177, 0.3171), (0.2280, 0.8616), (0.1006, -0.0820)],    # Blackmagic Wide Gamut Gen5
}
LOG_DEFAULT_GAMUT = {"slog3": "sgamut3cine", "vlog": "vgamut", "logc3": "awg3", "clog3": "cinemagamut",
                     "applelog": "rec2020", "bmdfilm5": "bmdwg5"}


def _rgb_to_xyz(prim, white=(0.3127, 0.3290)):
    P = np.array([[x / y, 1.0, (1 - x - y) / y] for x, y in prim]).T
    W = np.array([white[0] / white[1], 1.0, (1 - white[0] - white[1]) / white[1]])
    return P * np.linalg.solve(P, W)


def gamut_matrix(src: str, dst: str = "rec709") -> np.ndarray:
    return np.linalg.inv(_rgb_to_xyz(GAMUT_PRIMARIES[dst])) @ _rgb_to_xyz(GAMUT_PRIMARIES[src])


def log_to_rec709(rgb: np.ndarray, curve: str, gamut: str | None = None) -> np.ndarray:
    """Conversão técnica Log -> Rec.709: curva oficial do fabricante -> linear de cena -> matriz de gamut
    da câmera para Rec.709 -> tone map fílmico -> gama 2.4. Fiel o bastante para análise e para o LUT de
    normalização em programas sem CST (CapCut). Para entrega crítica, CST do Resolve / LUT do fabricante."""
    if not curve or curve == "none":
        return rgb
    lin = np.maximum(LOG_CURVES[curve](rgb), 0.0)
    g = gamut or LOG_DEFAULT_GAMUT.get(curve)
    if g and g != "rec709":
        lin = np.maximum(lin @ gamut_matrix(g).T, 0.0)
    lin = lin * 0.6
    disp = (lin * (2.51 * lin + 0.03)) / (lin * (2.43 * lin + 0.59) + 0.14)  # tone map fílmico
    return np.clip(np.clip(disp, 0, 1) ** (1 / 2.4), 0, 1)


# --------------------------------------------------------------------------- curvas monotônicas

def monotone_curve(xs, ys):
    """Interpolação cúbica monotônica (Fritsch-Carlson). Retorna função f(x)."""
    xs = np.asarray(xs, dtype=np.float64)
    ys = np.asarray(ys, dtype=np.float64)
    order = np.argsort(xs)
    xs, ys = xs[order], np.maximum.accumulate(ys[order])
    n = len(xs)
    h = np.diff(xs)
    delta = np.diff(ys) / np.maximum(h, 1e-9)
    m = np.zeros(n)
    m[0], m[-1] = delta[0], delta[-1]
    for i in range(1, n - 1):
        if delta[i - 1] * delta[i] <= 0:
            m[i] = 0
        else:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / delta[i - 1] + w2 / delta[i])

    def f(x):
        x = np.asarray(x, dtype=np.float64)
        xc = np.clip(x, xs[0], xs[-1])
        k = np.clip(np.searchsorted(xs, xc) - 1, 0, n - 2)
        t = (xc - xs[k]) / np.maximum(h[k], 1e-9)
        t2, t3 = t * t, t * t * t
        y = ((2 * t3 - 3 * t2 + 1) * ys[k] + (t3 - 2 * t2 + t) * h[k] * m[k]
             + (-2 * t3 + 3 * t2) * ys[k + 1] + (t3 - t2) * h[k] * m[k + 1])
        # extrapolação linear fora do domínio
        y = np.where(x < xs[0], ys[0] + (x - xs[0]) * m[0], y)
        y = np.where(x > xs[-1], ys[-1] + (x - xs[-1]) * m[-1], y)
        return y
    return f


# --------------------------------------------------------------------------- operações de cor

def cdl(rgb, slope=(1, 1, 1), offset=(0, 0, 0), power=(1, 1, 1), sat=1.0):
    """ASC CDL: out = clamp(in*slope + offset)^power, depois saturação (luma Rec.709)."""
    out = rgb * np.asarray(slope, dtype=np.float64) + np.asarray(offset, dtype=np.float64)
    out = np.maximum(out, 0.0) ** np.asarray(power, dtype=np.float64)
    if sat != 1.0:
        y = luma(out)[..., None]
        out = y + (out - y) * sat
    return out


def _band_weights(h):
    """Pesos (partição da unidade) das 8 faixas de matiz para cada pixel."""
    c = BAND_CENTERS
    w = np.zeros(h.shape + (len(c),))
    for i in range(len(c)):
        a, b = c[i], c[(i + 1) % len(c)]
        span = (b - a) % 360 or 360
        t = ((h - a) % 360) / span
        inside = t <= 1.0
        w[..., i] += np.where(inside, 1 - t, 0)
        w[..., (i + 1) % len(c)] += np.where(inside, t, 0)
    return w / np.maximum(w.sum(-1, keepdims=True), 1e-9)


def apply_hsl(rgb, hsl: dict):
    """hsl = {"green": [hue_deg, sat_factor, lum(-1..1)], ...}"""
    if not hsl:
        return rgb
    hue_s = np.array([hsl.get(b, [0, 1, 0])[0] for b in BANDS], dtype=np.float64)
    sat_f = np.array([hsl.get(b, [0, 1, 0])[1] for b in BANDS], dtype=np.float64)
    lum_s = np.array([hsl.get(b, [0, 1, 0])[2] for b in BANDS], dtype=np.float64)
    h, s = hsv_hue_sat(np.clip(rgb, 0, 1))
    w = _band_weights(h)
    gate = smoothstep(0.04, 0.22, s)
    dh = (w @ hue_s) * gate
    ds = 1 + ((w @ sat_f) - 1) * gate
    dl = (w @ lum_s) * gate * 0.15
    y, cb, cr = ycbcr(rgb)
    ang = np.radians(dh)
    ca, sa = np.cos(ang), np.sin(ang)
    cb2 = (cb * ca - cr * sa) * ds
    cr2 = (cb * sa + cr * ca) * ds
    return from_ycbcr(y + dl, cb2, cr2)


def skin_weight(rgb):
    y, cb, cr = ycbcr(np.clip(rgb, 0, 1))
    chroma = np.hypot(cb, cr)
    ang = vectorscope_angle(cb, cr)
    d = (ang - SKIN_LINE_DEG + 180) % 360 - 180
    return (np.exp(-(d / 20.0) ** 2) * smoothstep(0.015, 0.05, chroma)
            * (1 - smoothstep(0.22, 0.32, chroma)) * smoothstep(0.08, 0.2, y) * (1 - smoothstep(0.9, 0.98, y)))


def protect_skin(src, out, strength):
    """Devolve o ângulo de matiz da pele à origem e limita a mudança de croma."""
    if strength <= 0:
        return out
    w = skin_weight(src) * strength
    _, cb0, cr0 = ycbcr(src)
    y1, cb1, cr1 = ycbcr(out)
    a0, a1 = np.arctan2(cr0, cb0), np.arctan2(cr1, cb1)
    da = (a0 - a1 + np.pi) % (2 * np.pi) - np.pi
    c0, c1 = np.hypot(cb0, cr0), np.hypot(cb1, cr1)
    c_lim = np.clip(c1, c0 * 0.85, c0 * 1.15)
    a = a1 + da * w
    c = c1 + (c_lim - c1) * w
    return from_ycbcr(y1, c * np.cos(a), c * np.sin(a))


# --------------------------------------------------------------------------- modelo de look

def neutral_look(name="neutro"):
    return {"name": name,
            "contrast": {"amount": 1.0, "pivot": 0.435},
            "shadows": {"offset": [0.0, 0.0, 0.0]},
            "midtones": {"power": [1.0, 1.0, 1.0]},
            "highlights": {"slope": [1.0, 1.0, 1.0]},
            "saturation": 1.0,
            "hsl": {},
            "curve": [[0.0, 0.0], [1.0, 1.0]],
            "skin_protect": 0.6}


def apply_norm(rgb, norm: dict | None):
    """Normalização por plano: nó 03 (CDL exposição) + nó 04 (ganhos de balanço)."""
    if not norm:
        return rgb
    e = norm.get("exposure", {})
    out = cdl(rgb, [e.get("slope", 1)] * 3, [e.get("offset", 0)] * 3, [e.get("power", 1)] * 3)
    g = norm.get("wb", {}).get("gain", [1, 1, 1])
    return out * np.asarray(g)


def apply_look(rgb, look: dict, parts=("contrast", "shadows", "midtones", "highlights", "saturation", "hsl", "curve"),
               skin=True):
    src = rgb
    out = rgb
    if "contrast" in parts:
        k = look.get("contrast", {}).get("amount", 1.0)
        p = look.get("contrast", {}).get("pivot", 0.435)
        out = out * k + p * (1 - k)
    if "shadows" in parts:
        out = out + np.asarray(look.get("shadows", {}).get("offset", [0, 0, 0]))
    if "midtones" in parts:
        out = np.maximum(out, 0) ** np.asarray(look.get("midtones", {}).get("power", [1, 1, 1]))
    if "highlights" in parts:
        out = out * np.asarray(look.get("highlights", {}).get("slope", [1, 1, 1]))
    if "saturation" in parts and look.get("saturation", 1.0) != 1.0:
        y = luma(out)[..., None]
        out = y + (out - y) * look["saturation"]
    if "hsl" in parts:
        out = apply_hsl(out, look.get("hsl", {}))
    if "curve" in parts:
        pts = look.get("curve") or [[0, 0], [1, 1]]
        f = monotone_curve([p[0] for p in pts], [p[1] for p in pts])
        out = f(np.clip(out, 0, 1))
    if skin:
        out = protect_skin(np.clip(src, 0, 1), out, look.get("skin_protect", 0.6))
    return np.clip(out, 0, 1)


# --------------------------------------------------------------------------- LUT .cube

def lut_grid(size=33):
    v = np.linspace(0, 1, size)
    b, g, r = np.meshgrid(v, v, v, indexing="ij")  # R varia mais rápido ao achatar
    return np.stack([r, g, b], axis=-1).reshape(-1, 3)


def build_lut(fn, size=33):
    return np.clip(fn(lut_grid(size)), 0, 1)


def validate_lut(table: np.ndarray, size: int) -> dict:
    rep = {"ok": True, "problemas": []}
    if table.shape != (size ** 3, 3):
        rep["ok"] = False
        rep["problemas"].append(f"forma inválida {table.shape}")
    if not np.all(np.isfinite(table)):
        rep["ok"] = False
        rep["problemas"].append("NaN/Inf")
    if table.min() < 0 or table.max() > 1:
        rep["ok"] = False
        rep["problemas"].append("valores fora de 0-1")
    t = table.reshape(size, size, size, 3)
    gray = np.array([t[i, i, i] for i in range(size)])
    gl = gray @ LUMA
    rep["cinza_monotonico"] = bool(np.all(np.diff(gl) >= -1e-4))
    if not rep["cinza_monotonico"]:
        rep["ok"] = False
        rep["problemas"].append("rampa de cinza não-monotônica (inversão de tons)")
    drift = gray - gl[:, None]
    rep["desvio_max_eixo_neutro"] = round(float(np.abs(drift).max()), 4)
    rep["preto_saida"] = [round(float(x), 4) for x in gray[0]]
    rep["branco_saida"] = [round(float(x), 4) for x in gray[-1]]
    return rep


def write_cube(path, table: np.ndarray, size: int, title: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    safe = title.replace('"', "'")
    with open(path, "w", encoding="ascii", errors="replace", newline="\n") as fh:
        fh.write(f'TITLE "{safe}"\n')
        fh.write("# Gerado por CinemaColorist (Claude) - entrada/saida Rec.709 gama 2.4, 0-1\n")
        fh.write(f"LUT_3D_SIZE {size}\nDOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n")
        for r, g, b in table:
            fh.write(f"{r:.6f} {g:.6f} {b:.6f}\n")


def read_cube(path):
    size, rows, dmin, dmax = None, [], np.zeros(3), np.ones(3)
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("TITLE"):
                continue
            if s.startswith("LUT_3D_SIZE"):
                size = int(s.split()[1])
            elif s.startswith("DOMAIN_MIN"):
                dmin = np.array([float(x) for x in s.split()[1:4]])
            elif s.startswith("DOMAIN_MAX"):
                dmax = np.array([float(x) for x in s.split()[1:4]])
            elif s[0].isdigit() or s[0] in "-.":
                rows.append([float(x) for x in s.split()[:3]])
    if size is None:
        raise ValueError("só LUT 3D (.cube com LUT_3D_SIZE) é suportado")
    return np.array(rows), size, dmin, dmax


def apply_cube(rgb, table, size, dmin=np.zeros(3), dmax=np.ones(3)):
    t = table.reshape(size, size, size, 3)  # [b][g][r]
    x = np.clip((rgb - dmin) / (dmax - dmin), 0, 1) * (size - 1)
    i0 = np.floor(x).astype(int).clip(0, size - 2)
    f = x - i0
    r0, g0, b0 = i0[..., 0], i0[..., 1], i0[..., 2]
    fr, fg, fb = f[..., 0:1], f[..., 1:2], f[..., 2:3]
    out = 0
    for db in (0, 1):
        for dg in (0, 1):
            for dr in (0, 1):
                w = (fr if dr else 1 - fr) * (fg if dg else 1 - fg) * (fb if db else 1 - fb)
                out = out + w * t[b0 + db, g0 + dg, r0 + dr]
    return out


# --------------------------------------------------------------------------- utilidades

def jdump(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)


def jload(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def r4(x):
    if isinstance(x, (list, tuple, np.ndarray)):
        return [r4(v) for v in x]
    return round(float(x), 4)


def side_by_side(before, after, label_a="ANTES", label_b="DEPOIS"):
    h = min(before.shape[0], after.shape[0])
    img = np.concatenate([before[:h], np.ones((h, 6, 3)), after[:h]], axis=1)
    pil = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(pil)
    for x, t in ((8, label_a), (before.shape[1] + 14, label_b)):
        d.rectangle([x - 4, 4, x + 8 * len(t) + 4, 20], fill=(0, 0, 0))
        d.text((x, 6), t, fill=(255, 255, 255))
    return np.asarray(pil, dtype=np.float64) / 255.0
