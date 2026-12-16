"""Análise técnica de frame (o que um colorista lê nos scopes) + imagem de scopes."""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw

from cc_core import (BANDS, BANDS_PT, LUMA, PCTS, SKIN_LINE_DEG, _band_weights, hsv_hue_sat, luma, r4,
                     skin_weight, smoothstep, vectorscope_angle, ycbcr)


def zone_weights(y):
    sh = 1 - smoothstep(0.12, 0.35, y)
    hi = smoothstep(0.55, 0.82, y)
    mid = np.clip(1 - sh - hi, 0, 1)
    return {"shadows": sh, "midtones": mid, "highlights": hi}


def _wpct(values, weights, q):
    if values.size == 0 or weights.sum() <= 0:
        return float("nan")
    o = np.argsort(values)
    v, w = values[o], weights[o]
    c = np.cumsum(w)
    return float(np.interp(q / 100 * c[-1], c, v))


def zone_casts(rgb):
    """Cast de cor por zona, lido nos pixels mais neutros da zona (como o colorista lê
    pretos, cinzas e brancos). Retorna desvio absoluto (c - Y) e relativo (c/Y - 1)."""
    flat = rgb.reshape(-1, 3)
    y = luma(flat)
    _, cb, cr = ycbcr(flat)
    chroma = np.hypot(cb, cr)
    out = {}
    for z, w in zone_weights(y).items():
        sel = w > 0.5
        if sel.sum() < 50:
            out[z] = {"abs": [0, 0, 0], "rel": [0, 0, 0], "luma": float("nan"), "peso": 0.0}
            continue
        thr = np.percentile(chroma[sel], 40)
        m = sel & (chroma <= thr)
        px = flat[m]
        my = float(y[m].mean())
        ab = px.mean(0) - my
        rel = px.mean(0) / max(my, 1e-4) - 1
        out[z] = {"abs": r4(ab), "rel": r4(rel), "luma": round(my, 4), "peso": round(float(sel.mean()), 3)}
    return out


def describe_cast(v):
    r, g, b = v
    warm = r - b
    tint = g - (r + b) / 2
    parts = []
    if abs(warm) > 0.012:
        parts.append("quente/âmbar" if warm > 0 else "frio/azul-ciano")
    if abs(tint) > 0.01:
        parts.append("esverdeado" if tint > 0 else "magenta")
    return " + ".join(parts) if parts else "neutro"


def kmeans_palette(rgb, k=5, n=4000, seed=7):
    flat = rgb.reshape(-1, 3)
    rng = np.random.default_rng(seed)
    pts = flat[rng.choice(len(flat), size=min(n, len(flat)), replace=False)]
    order = np.argsort(luma(pts))
    cent = pts[order[np.linspace(0, len(pts) - 1, k).astype(int)]].copy()
    for _ in range(12):
        d = ((pts[:, None, :] - cent[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        for i in range(k):
            if (lab == i).any():
                cent[i] = pts[lab == i].mean(0)
    share = np.bincount(lab, minlength=k) / len(lab)
    o = np.argsort(-share)
    return [{"hex": "#%02X%02X%02X" % tuple((cent[i] * 255).round().astype(int)), "parcela": round(float(share[i]), 3)}
            for i in o]


def grain_estimate(y):
    pad = np.pad(y, 1, mode="edge")
    blur = sum(pad[i:i + y.shape[0], j:j + y.shape[1]] for i in range(3) for j in range(3)) / 9
    hp = y - blur
    gx = np.abs(np.diff(blur, axis=1, append=blur[:, -1:]))
    gy = np.abs(np.diff(blur, axis=0, append=blur[-1:, :]))
    flat = (gx + gy) < np.percentile(gx + gy, 30)
    return float(hp[flat].std() * 100) if flat.any() else 0.0


def vignette_ratio(y):
    h, w = y.shape
    ch, cw = max(2, h // 10), max(2, w // 10)
    corners = np.concatenate([y[:ch, :cw].ravel(), y[:ch, -cw:].ravel(), y[-ch:, :cw].ravel(), y[-ch:, -cw:].ravel()])
    center = y[h // 2 - h // 10:h // 2 + h // 10, w // 2 - w // 10:w // 2 + w // 10]
    return float(corners.mean() / max(center.mean(), 1e-4))


def stats(rgb: np.ndarray) -> dict:
    flat = rgb.reshape(-1, 3)
    y2 = luma(rgb)
    y = y2.ravel()
    _, cb, cr = ycbcr(flat)
    chroma = np.hypot(cb, cr)
    q = np.percentile(y, PCTS)
    mid = (y > 0.15) & (y < 0.85)
    h, s = hsv_hue_sat(flat)
    satmask = (s > 0.15) & (y > 0.06) & (y < 0.96)
    bw = _band_weights(h)
    bands = {}
    for i, b in enumerate(BANDS):
        wi = bw[:, i] * satmask
        share = float(wi.sum() / max(satmask.sum(), 1))
        sel = (bw[:, i] > 0.5) & satmask
        bands[b] = {"parcela": round(share, 3),
                    "croma_mediana": round(float(np.median(chroma[sel])), 4) if sel.sum() > 30 else None}
    sk = skin_weight(flat)
    skin_sel = sk > 0.5
    skin = {"fracao": round(float(skin_sel.mean()), 3)}
    if skin_sel.sum() > 200:
        ang = vectorscope_angle(cb[skin_sel], cr[skin_sel])
        mean_ang = float(np.degrees(np.angle(np.exp(1j * np.radians(ang)).mean())) % 360)
        skin.update({"angulo_medio": round(mean_ang, 1), "desvio_da_linha": round(mean_ang - SKIN_LINE_DEG, 1),
                     "luma_mediana_IRE": round(float(np.median(y[skin_sel])) * 100, 1),
                     "croma_mediana": round(float(np.median(chroma[skin_sel])), 4)})
    spread = float(q[8] - q[2])
    st = {
        "dimensoes": [int(rgb.shape[1]), int(rgb.shape[0])],
        "luma_pcts": PCTS,
        "luma_q": r4(q),
        "IRE": {"sombras_p5": round(q[2] * 100, 1), "meio_tom_p50": round(q[5] * 100, 1),
                "altas_p95": round(q[8] * 100, 1), "preto_p0.5": round(q[0] * 100, 1), "pico_p99.5": round(q[10] * 100, 1)},
        "clip_pct": round(float((flat.max(1) >= 0.995).mean() * 100), 2),
        "crush_pct": round(float((y <= 0.005).mean() * 100), 2),
        "contraste_p5_p95": round(spread, 3),
        "croma_mediana": round(float(np.median(chroma[mid])) if mid.any() else 0.0, 4),
        "colorfulness": round(float(np.hypot((flat[:, 0] - flat[:, 1]).std(), (0.5 * (flat[:, 0] + flat[:, 1]) - flat[:, 2]).std())
                                    + 0.3 * np.hypot((flat[:, 0] - flat[:, 1]).mean(), (0.5 * (flat[:, 0] + flat[:, 1]) - flat[:, 2]).mean())), 4),
        "zonas": zone_casts(rgb),
        "faixas_matiz": bands,
        "pele": skin,
        "paleta": kmeans_palette(rgb),
        "grao": round(grain_estimate(y2), 3),
        "vinheta_canto_centro": round(vignette_ratio(y2), 3),
        "media_rgb": r4(flat.mean(0)),
    }
    st["leitura"] = readout(st)
    return st


def readout(st) -> dict:
    q = st["luma_q"]
    sp = st["contraste_p5_p95"]
    curva = "S acentuada (alto contraste)" if sp > 0.78 else "contraste médio" if sp > 0.58 else "baixo contraste (suave/lavado)"
    pretos = ("pretos elevados/lavados (fade)" if q[0] > 0.06 else "pretos densos e puros" if q[0] < 0.015
              else "pretos levemente elevados")
    altas = ("altas luzes clipadas" if st["clip_pct"] > 1.5 else "altas luzes contidas, roll-off suave" if q[10] < 0.88
             else "altas luzes cheias, perto do limite")
    sat = st["croma_mediana"]
    satd = "dessaturado" if sat < 0.035 else "saturação moderada" if sat < 0.075 else "saturado"
    z = st["zonas"]
    dom = sorted(st["faixas_matiz"].items(), key=lambda kv: -kv[1]["parcela"])[:3]
    pele = st["pele"]
    pele_txt = "sem pele detectada"
    if "desvio_da_linha" in pele:
        d = pele["desvio_da_linha"]
        pele_txt = ("pele na skin tone line" if abs(d) < 6 else
                    f"pele deslocada {abs(d):.0f}° para {'o amarelo/verde' if d > 0 else 'o vermelho/magenta'}")
    return {
        "curva": curva, "pretos": pretos, "altas_luzes": altas, "saturacao": satd,
        "cast_sombras": describe_cast(z["shadows"]["abs"]),
        "cast_meio_tons": describe_cast(z["midtones"]["abs"]),
        "cast_altas": describe_cast(z["highlights"]["abs"]),
        "matizes_dominantes": [f"{BANDS_PT[b]} {v['parcela']*100:.0f}%" for b, v in dom],
        "pele": pele_txt,
        "grao": "grão/ruído visível" if st["grao"] > 1.6 else "imagem limpa",
        "vinheta": "vinheta perceptível" if st["vinheta_canto_centro"] < 0.7 else "sem vinheta forte",
    }


def report_text(st, title="Frame") -> str:
    r = st["leitura"]
    ire = st["IRE"]
    lines = [f"== {title} ==",
             f"Tons: preto {ire['preto_p0.5']} IRE | sombras {ire['sombras_p5']} | meio-tom {ire['meio_tom_p50']} | altas {ire['altas_p95']} | pico {ire['pico_p99.5']}",
             f"Curva: {r['curva']} | {r['pretos']} | {r['altas_luzes']} (clip {st['clip_pct']}%, crush {st['crush_pct']}%)",
             f"Cor: sombras {r['cast_sombras']} | meios {r['cast_meio_tons']} | altas {r['cast_altas']}",
             f"Saturação: {r['saturacao']} (croma {st['croma_mediana']}) | dominantes: {', '.join(r['matizes_dominantes'])}",
             f"Pele: {r['pele']} | {r['grao']} | {r['vinheta']}",
             "Paleta: " + "  ".join(f"{p['hex']}({p['parcela']*100:.0f}%)" for p in st["paleta"])]
    return "\n".join(lines)


# --------------------------------------------------------------------------- scopes

def _scope_img(hist, color):
    v = np.log1p(hist)
    v = v / max(v.max(), 1e-9)
    img = (v[..., None] * np.asarray(color)[None, None, :] * 255).clip(0, 255).astype(np.uint8)
    return img


def scopes_image(rgb, path):
    y = luma(rgb)
    h, w = y.shape
    cols = np.broadcast_to(np.arange(w)[None, :], y.shape).ravel()
    W, H = 512, 256

    def wf(chan, color, width=W):
        hist, _, _ = np.histogram2d(np.clip(chan.ravel(), 0, 1), cols, bins=[H, width], range=[[0, 1], [0, w]])
        return _scope_img(hist[::-1], color)

    wave = wf(y, (0.55, 1.0, 0.6))
    parade = np.concatenate([wf(rgb[..., i], c, 256) for i, c in enumerate([(1, .3, .3), (.3, 1, .3), (.4, .5, 1)])], axis=1)
    _, cb, cr = ycbcr(rgb.reshape(-1, 3))
    vh, _, _ = np.histogram2d(-cr, cb, bins=[256, 256], range=[[-0.5, 0.5], [-0.5, 0.5]])
    vec = _scope_img(vh, (0.9, 0.9, 0.9))
    canvas = Image.new("RGB", (W + 256 + 30, H * 2 + 50), (18, 18, 18))
    canvas.paste(Image.fromarray(wave), (24, 20))
    canvas.paste(Image.fromarray(vec), (W + 30, 20))
    canvas.paste(Image.fromarray(parade), (24, H + 40))
    d = ImageDraw.Draw(canvas)
    for ire in (0, 10, 50, 90, 100):
        yy = 20 + int((1 - ire / 100) * (H - 1))
        d.line([(24, yy), (24 + W, yy)], fill=(70, 70, 70))
        d.text((2, yy - 6), str(ire), fill=(150, 150, 150))
        yy2 = H + 40 + int((1 - ire / 100) * (H - 1))
        d.line([(24, yy2), (24 + 768, yy2)], fill=(60, 60, 60))
    cx, cy = W + 30 + 128, 20 + 128
    a = np.radians(SKIN_LINE_DEG)
    d.line([(cx, cy), (cx + 128 * np.cos(a), cy - 128 * np.sin(a))], fill=(230, 160, 90))
    for name, col in (("R", (0.75, 0, 0)), ("G", (0, 0.75, 0)), ("B", (0, 0, 0.75)), ("Cy", (0, .75, .75)), ("Mg", (.75, 0, .75)), ("Yl", (.75, .75, 0))):
        c = np.asarray(col)
        yy_ = c @ LUMA
        pcb, pcr = (c[2] - yy_) / 1.8556, (c[0] - yy_) / 1.5748
        px, py = cx + pcb * 256, cy - pcr * 256
        d.rectangle([px - 4, py - 4, px + 4, py + 4], outline=(120, 120, 120))
        d.text((px + 6, py - 6), name, fill=(140, 140, 140))
    d.text((24, 4), "WAVEFORM (luma, IRE)", fill=(200, 200, 200))
    d.text((W + 30, 4), "VETORSCOPIO (linha laranja = pele)", fill=(200, 200, 200))
    d.text((24, H + 24), "PARADE RGB", fill=(200, 200, 200))
    from pathlib import Path
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(str(path), quality=90)
    return path
