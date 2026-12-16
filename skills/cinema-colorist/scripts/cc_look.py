"""Extrai a assinatura cromática de um frame de referência e a transforma em um look
modular (parâmetros por nó) + LUTs .cube."""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from cc_analyze import stats
from cc_core import (BANDS, apply_look, build_lut, log_to_rec709, neutral_look, r4,
                     validate_lut, write_cube)

PIVOT = 0.435


def curve_points(spec) -> list:
    """Aceita lista de pontos [[x,y],...] ou dict {"black","white","s","gamma"} (curva fílmica):
    black = piso (fade), white = teto (roll-off), s > 0 curva em S / < 0 S invertida,
    gamma < 1 clareia os meios / > 1 escurece."""
    if isinstance(spec, list):
        return spec
    black = float(spec.get("black", 0.0))
    white = float(spec.get("white", 1.0))
    s = float(spec.get("s", 0.0))
    gamma = float(spec.get("gamma", 1.0))
    xs = np.linspace(0, 1, 17)
    sx = np.clip(xs - s * np.sin(2 * np.pi * xs) / (2 * np.pi), 0, 1) ** gamma
    ys = black + (white - black) * sx
    return [[round(float(a), 4), round(float(b), 4)] for a, b in zip(xs, ys)]


def normalize_look(look: dict) -> dict:
    base = neutral_look(look.get("name", "look"))
    for k, v in look.items():
        base[k] = v
    base["curve"] = curve_points(base.get("curve", [[0, 0], [1, 1]]))
    return base


ZONES = ("shadows", "midtones", "highlights")
LUMA_W = np.array([0.2126, 0.7152, 0.0722])


def _solve_tint(levels, targets):
    """Resolve f(u) = g*(u+o)^p (nós 06 offset, 07 power, 08 slope) para 3 níveis, num canal.
    Regularizado: entre as soluções que passam perto dos 3 pontos, prefere a mais perto do neutro."""
    u = np.asarray(levels, dtype=np.float64)
    t = np.asarray(targets, dtype=np.float64)
    th0 = np.array([0.0, 1.0, 1.0])
    th = th0.copy()
    lo, hi = np.array([-0.08, 0.75, 0.8]), np.array([0.08, 1.33, 1.25])
    reg = 0.05 / np.array([0.03, 0.15, 0.15])
    for _ in range(80):
        o, p, g = th
        b = np.maximum(u + o, 1e-4)
        f = g * b ** p
        r = np.concatenate([f - t, reg * (th - th0)])
        J = np.vstack([np.stack([g * p * b ** (p - 1), f * np.log(b), b ** p], axis=1), np.diag(reg)])
        step = np.linalg.solve(J.T @ J + 1e-6 * np.eye(3), J.T @ r)
        th = np.clip(th - step, lo, hi)
        if np.abs(step).max() < 1e-7:
            break
    return th


def neutral_masks(rgb) -> dict:
    """Pixels neutros de cada zona (os 40% menos saturados da zona) — o 'cartão cinza' da imagem."""
    from cc_analyze import zone_weights
    from cc_core import ycbcr
    y, cb, cr = ycbcr(rgb.reshape(-1, 3))
    chroma = np.hypot(cb, cr)
    out = {}
    for z, w in zone_weights(y).items():
        sel = w > 0.5
        out[z] = sel & (chroma <= np.percentile(chroma[sel], 40)) if sel.sum() >= 50 else sel
    return out


def _masked_casts(rgb, masks) -> dict:
    from cc_core import luma
    flat = rgb.reshape(-1, 3)
    y = luma(flat)
    z = {}
    for k in ZONES:
        m = masks[k]
        if m.sum() < 50:
            z[k] = {"abs": [0.0, 0.0, 0.0], "peso": 0.0}
        else:
            z[k] = {"abs": (flat[m].mean(0) - y[m].mean()).tolist(), "peso": float(m.mean())}
    return z


def signature(rgb, masks=None) -> dict:
    """Assinatura do look medida numa imagem — o que o colorista compara entre referência e resultado:
    piso de preto, teto das altas, meio-tom, croma, croma da pele e cast dos neutros por zona.
    `masks` fixa os pixels neutros (os da imagem original) para acompanhar o que o look faz com eles."""
    from cc_analyze import zone_casts
    from cc_core import skin_weight, ycbcr
    flat = rgb.reshape(-1, 3)
    y, cb, cr = ycbcr(flat)
    chroma = np.hypot(cb, cr)
    mid = (y > 0.15) & (y < 0.85)
    sk = skin_weight(flat) > 0.5
    z = zone_casts(rgb) if masks is None else _masked_casts(rgb, masks)
    q25, q75 = np.percentile(y, [25, 75])
    return {"preto": float(np.percentile(y, 0.5)), "teto": float(np.percentile(y, 99.5)),
            "meio": float(np.percentile(y, 50)), "iqr": float(q75 - q25),
            "croma": float(np.median(chroma[mid])) if mid.any() else 0.0,
            # pele só conta se for plausível (0,5% a 25% do quadro): areia, madeira e parede bege caem na
            # mesma faixa de matiz e cobrem metade da imagem — aí não é pele
            "croma_pele": float(np.median(chroma[sk])) if sk.sum() > 200 and 0.005 < sk.mean() < 0.25 else None,
            "zonas": {k: np.asarray(z[k]["abs"], dtype=float) for k in ZONES},
            "peso": {k: float(z[k]["peso"]) for k in ZONES}}


def _band_hues(rgb):
    """Matiz médio (HSV, circular) e parcela de cada faixa, só em pixels saturados."""
    from cc_core import _band_weights, hsv_hue_sat, luma
    flat = rgb.reshape(-1, 3)
    h, s = hsv_hue_sat(flat)
    y = luma(flat)
    ok = (s > 0.15) & (y > 0.06) & (y < 0.96)
    w = _band_weights(h)
    out = {}
    for i, b in enumerate(BANDS):
        sel = ok & (w[:, i] > 0.5)
        if sel.sum() < 300:
            continue
        ang = np.radians(h[sel])
        out[b] = {"hue": float(np.degrees(np.arctan2(np.sin(ang).mean(), np.cos(ang).mean())) % 360),
                  "parcela": float(sel.mean())}
    return out


def _small(rgb, w=320):
    if rgb.shape[1] <= w:
        return rgb
    step = int(np.ceil(rgb.shape[1] / w))
    return rgb[::step, ::step]


def _synthetic_source():
    """Origem neutra quando não há frame da pessoa: rampa de cinzas + faixas de cor moderada."""
    g = np.linspace(0.02, 0.95, 256)
    yy = np.repeat(g[:, None], 256, 1)
    hue = np.linspace(0, 2 * np.pi, 256)[None, :].repeat(256, 0)
    amp = 0.08 * (np.arange(256)[None, :] % 64 > 16)
    rgb = np.stack([yy + amp * np.cos(hue), yy + amp * np.cos(hue - 2.09), yy + amp * np.cos(hue + 2.09)], -1)
    return np.clip(rgb, 0, 1)


def fit_look(ref_rgb, src_rgb=None, strength=0.8, tone=None, color=None, sat=None, skin_protect=0.6, name="look",
             iters=16):
    """Ajusta um look ao material pela ASSINATURA da referência (não pelo histograma inteiro, que mistura
    conteúdo com look: rochas escuras numa referência não podem escurecer uma praia clara).
    1) mede a assinatura da referência e do frame de origem;
    2) alvo = origem + força x (referência - origem); o meio-tom anda só 35% (é o que mais depende do conteúdo);
    3) aplica o look no frame de origem, mede de novo e corrige (iterativo) até bater com o alvo.
    Retorna (look, stats_ref, stats_src); o look traz "verificacao" com referência / origem / alvo / resultado."""
    tone = strength if tone is None else tone
    color = strength if color is None else color
    sat = strength if sat is None else sat
    rs = stats(ref_rgb)
    ss = stats(src_rgb) if src_rgb is not None else None
    R = signature(_small(ref_rgb))
    src = _small(src_rgb) if src_rgb is not None else _synthetic_source()
    MASKS = neutral_masks(src)  # os neutros da origem são o "cartão cinza" acompanhado em todas as medições
    S = signature(src, MASKS)

    # ---------- semelhança de conteúdo (distribuição de matizes): mesmo conteúdo -> pode casar o histograma
    # inteiro (meio-tom e contraste interquartil); conteúdo diferente -> só a assinatura (piso, teto, croma, casts)
    if ss is not None:
        a = np.array([rs["faixas_matiz"][b]["parcela"] for b in BANDS])
        b_ = np.array([ss["faixas_matiz"][b]["parcela"] for b in BANDS])
        dist = 0.5 * float(np.abs(a / max(a.sum(), 1e-6) - b_ / max(b_.sum(), 1e-6)).sum())
        dist = max(dist, abs(math.log(max(R["meio"], 0.02) / max(S["meio"], 0.02))) * 0.5)
        w_sim = float(np.clip(1 - dist / 0.45, 0, 1))
    else:
        dist, w_sim = 1.0, 0.0

    # ---------- alvos
    T = {"preto": S["preto"] + tone * (R["preto"] - S["preto"]),
         "teto": S["teto"] + tone * (R["teto"] - S["teto"]),
         "meio": S["meio"] + (0.35 + 0.65 * w_sim) * tone * (R["meio"] - S["meio"]),
         "iqr": S["iqr"] + w_sim * tone * (R["iqr"] - S["iqr"])}
    if R["croma_pele"] and S["croma_pele"]:  # pele: a medida de croma mais estável entre conteúdos
        ratio = (R["croma"] / max(S["croma"], 1e-4)) ** 0.5 * (R["croma_pele"] / S["croma_pele"]) ** 0.5
    else:
        ratio = R["croma"] / max(S["croma"], 1e-4)
    T["croma"] = S["croma"] * float(np.clip(ratio, 0.5, 1.8)) ** sat
    if not (R["croma_pele"] and S["croma_pele"]):  # sem pele confiável: alvo sempre entre origem e referência
        T["croma"] = float(np.clip(T["croma"], min(R["croma"], S["croma"]), max(R["croma"], S["croma"])))
    T["zonas"] = {}
    for z in ZONES:
        conf = float(np.clip(min(R["peso"][z], S["peso"][z]) / 0.08, 0, 1))  # zona com poucos pixels pesa menos
        d = (R["zonas"][z] - S["zonas"][z]) * color * conf
        T["zonas"][z] = S["zonas"][z] + np.clip(d - d @ LUMA_W, -0.05, 0.05)

    # ---------- HSL (nó 11): saturação relativa e deslocamento de matiz das faixas presentes nos dois
    hsl = {}
    if ss is not None:
        hr, hs_ = _band_hues(_small(ref_rgb)), _band_hues(src)
        gr = rs["croma_mediana"] / max(ss["croma_mediana"], 1e-4)
        for b in BANDS:
            rb, sb = rs["faixas_matiz"][b], ss["faixas_matiz"][b]
            f, dh = 1.0, 0.0
            if rb["croma_mediana"] and sb["croma_mediana"] and rb["parcela"] > 0.02 and sb["parcela"] > 0.02:
                f = ((rb["croma_mediana"] / sb["croma_mediana"]) / max(gr, 1e-3)) ** (0.6 * color)
                f = float(np.clip(f, *((0.92, 1.1) if b in ("orange", "red") else (0.6, 1.35))))
            if b in hr and b in hs_ and hr[b]["parcela"] > 0.03 and hs_[b]["parcela"] > 0.03:
                dh = ((hr[b]["hue"] - hs_[b]["hue"] + 180) % 360 - 180) * 0.6 * color
                dh = float(np.clip(dh, *((-4, 4) if b in ("orange", "red") else (-18, 18))))
            if abs(f - 1) > 0.03 or abs(dh) > 2:
                hsl[b] = [round(dh, 1), round(f, 3), 0]

    # ---------- chute inicial e refinamento iterativo
    k = float(np.clip(((T["teto"] - T["preto"]) / max(S["teto"] - S["preto"], 0.05)) ** 0.5, 0.88, 1.12))
    look = neutral_look(name)
    look.update({"contrast": {"amount": round(k, 4), "pivot": PIVOT}, "hsl": hsl, "skin_protect": skin_protect})
    cs = {"black": T["preto"] - S["preto"] * 0.5, "white": min(T["teto"] + 0.01, 1.0), "s": 0.0, "gamma": 1.0}
    off, pw, sl = np.zeros(3), np.ones(3), np.ones(3)
    D = np.zeros((3, 3))  # desvio de cor acumulado por zona (linhas) e canal (colunas), nos níveis canônicos
    levels = [0.12, 0.42, 0.78]
    satv = 1.0
    hist = []

    def _set():
        look.update({"shadows": {"offset": r4(off)}, "midtones": {"power": r4(pw)}, "highlights": {"slope": r4(sl)},
                     "saturation": round(satv, 4), "curve": curve_points(cs)})

    for it in range(iters):
        _set()
        O = signature(apply_look(src, look), MASKS)
        err = (abs(O["preto"] - T["preto"]) + abs(O["teto"] - T["teto"]) + abs(O["meio"] - T["meio"])
               + abs(O["iqr"] - T["iqr"]) + abs(O["croma"] - T["croma"]) * 3)
        hist.append(round(err, 4))
        if it == iters - 1 or err < 0.006:
            break
        cs["black"] = float(np.clip(cs["black"] + 0.9 * (T["preto"] - O["preto"]), -0.12, 0.15))  # < 0 adensa preto lavado
        cs["white"] = float(np.clip(cs["white"] + 0.9 * (T["teto"] - O["teto"]), 0.75, 1.15))  # > 1 expande as altas (o topo é cortado no fim, como gain)
        span = max(cs["white"] - cs["black"], 0.3)
        nt = np.clip((T["meio"] - cs["black"]) / span, 0.05, 0.95)
        no = np.clip((O["meio"] - cs["black"]) / span, 0.05, 0.95)
        cs["gamma"] = float(np.clip(cs["gamma"] * np.clip(np.log(nt) / np.log(no), 0.8, 1.25), 0.5, 2.2))  # curso maior: quadro dominado por céu claro precisa de gama alto
        # forma da curva (S / S invertida) pelo contraste interquartil
        cs["s"] = float(np.clip(cs["s"] + np.clip(2.5 * (T["iqr"] - O["iqr"]), -0.1, 0.1), -0.3, 0.45))
        satv = float(np.clip(satv * np.clip((T["croma"] / max(O["croma"], 1e-4)) ** 0.7, 0.88, 1.14), 0.55, 1.45))
        # cor: acumula o erro de cada zona e resolve offset/power/slope JUNTOS por canal (sem um desfazer o outro)
        for i, z in enumerate(ZONES):
            e = T["zonas"][z] - O["zonas"][z]
            D[i] = np.clip(D[i] + 0.6 * (e - e @ LUMA_W), -0.06, 0.06)
        for c in range(3):
            off[c], pw[c], sl[c] = _solve_tint(levels, [levels[i] + D[i, c] for i in range(3)])
    _set()
    O = signature(apply_look(src, look), MASKS)

    def _v(sig):
        out = {"preto_IRE": round(sig["preto"] * 100, 1), "teto_IRE": round(sig["teto"] * 100, 1),
               "meio_IRE": round(sig["meio"] * 100, 1), "contraste_iqr": round(sig["iqr"], 3), "croma": round(sig["croma"], 4)}
        if "zonas" in sig:
            out["cast_sombras"] = r4(sig["zonas"]["shadows"])
            out["cast_altas"] = r4(sig["zonas"]["highlights"])
        return out
    look["curva_parametros"] = {k2: round(v, 4) for k2, v in cs.items()}
    look["verificacao"] = {"referencia": _v(R), "origem": _v(S), "alvo": _v(T), "resultado": _v(O),
                           "erro_por_iteracao": hist, "semelhanca_conteudo": round(w_sim, 2),
                           "nota": "meio-tom e contraste interquartil seguem a referência na proporção da semelhança de conteúdo; piso, teto, croma e casts seguem sempre"}
    look["origem"] = {"referencia": True, "frame_de_origem": src_rgb is not None, "forca": strength}
    return look, rs, ss


LUT_PARTS = {
    # tag: (partes do modelo, proteção de pele)
    "FULL": (("contrast", "shadows", "midtones", "highlights", "saturation", "hsl", "curve"), True),
    "CONTRASTE": (("contrast",), False),
    "SMH": (("shadows", "midtones", "highlights"), True),
    "SATURACAO": (("saturation",), False),
    "HSL": (("hsl",), True),
    "CURVA": (("curve",), False),
}


def export_luts(look: dict, outdir, base: str, size=33, input_log: str | None = None,
                tags=("FULL", "HSL", "CURVA")) -> dict:
    """Gera os .cube do look, um por função (mesma lógica dos nós):
    FULL      = look completo (nó único / Premiere modo fiel / CapCut modo simples)
    CONTRASTE = nó 05 | SMH = nós 06-08 (sombras/meios/altas) | SATURACAO = nó 09
    HSL       = nó 11 (matiz/saturação por faixa, com proteção de pele)
    CURVA     = nó 12 (curva tonal do look)
    Se input_log, gera também FULL_LOG (conversão Log->709 aproximada embutida)."""
    outdir = Path(outdir)
    look = normalize_look(look)
    res = {}
    variants = {}
    for tag in tags:
        parts, skin = LUT_PARTS[tag]
        variants[tag] = (lambda x, parts=parts, skin=skin: apply_look(x, look, parts=parts, skin=skin))
    if input_log and input_log != "none":
        variants["FULL_LOG"] = lambda x: apply_look(log_to_rec709(x, input_log), look)
    for tag, fn in variants.items():
        table = build_lut(fn, size)
        rep = validate_lut(table, size)
        p = outdir / f"{base}_{tag}.cube"
        write_cube(p, table, size, f"{look.get('name', base)} {tag}")
        res[tag] = {"path": str(p), "validacao": rep}
    return res


def norm_lut(norm: dict, path, size=33, input_log: str | None = None, title="NORM"):
    from cc_core import apply_norm
    fn = (lambda x: apply_norm(log_to_rec709(x, input_log), norm)) if input_log and input_log != "none" else (lambda x: apply_norm(x, norm))
    table = build_lut(lambda x: np.clip(fn(x), 0, 1), size)
    write_cube(path, table, size, title)
    return validate_lut(table, size)
