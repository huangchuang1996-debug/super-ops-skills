"""Plano de cor cena a cena: normalização por plano (matching com a âncora da cena),
look por cena, LUTs por função e tradução para cada programa (Resolve / Premiere / CapCut)."""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from cc_analyze import stats
from cc_core import (LUMA, apply_look, apply_norm, crop_black_borders, jdump, jload, load_image, log_to_rec709, r4,
                     side_by_side)
from cc_look import LUT_PARTS, export_luts, fit_look, norm_lut, normalize_look

PIVOT = 0.435
RESOLVE_CLIP_COLORS = ["Orange", "Apricot", "Yellow", "Lime", "Olive", "Green", "Teal", "Navy", "Blue",
                       "Purple", "Violet", "Pink", "Tan", "Beige", "Brown", "Chocolate"]
INTENTS = {
    # limites para p2 (pretos), p50 (meio-tom do quadro), p98 (altas) e IRE da pele (âncora de exposição)
    "normal": {"lo": (0.025, 0.06), "mid": (0.22, 0.68), "hi": (0.80, 0.93), "skin": (0.45, 0.70)},
    "low-key": {"lo": (0.008, 0.04), "mid": (0.08, 0.35), "hi": (0.45, 0.90), "skin": (0.28, 0.50)},
    "high-key": {"lo": (0.04, 0.10), "mid": (0.40, 0.75), "hi": (0.85, 0.94), "skin": (0.55, 0.75)},
}


# --------------------------------------------------------------------------- normalização

def _fit_exposure(lo_s, mid_s, hi_s, lo_t, mid_t, hi_t):
    """CDL uniforme (slope, offset, power) que leva (lo, mid, hi) de origem aos alvos."""
    p = 1.0
    a, b = 1.0, 0.0
    for _ in range(6):
        lt, ht = max(lo_t, 1e-4) ** (1 / p), max(hi_t, 1e-4) ** (1 / p)
        a = float(np.clip((ht - lt) / max(hi_s - lo_s, 1e-3), 0.75, 1.35))
        b = float(np.clip(lt - a * lo_s, -0.06, 0.06))
        if a * hi_s + b > max(ht, 0.95):  # nunca empurra as altas para o clip
            a = float(max((max(ht, 0.95) - b) / max(hi_s, 1e-3), 0.75))
        m = max(a * mid_s + b, 1e-3)
        p = float(np.clip(math.log(max(mid_t, 1e-3)) / math.log(m), 0.8, 1.25)) if 0 < m < 1 else 1.0
    return {"slope": round(a, 4), "offset": round(b, 4), "power": round(p, 4)}


def _wb_gains(cast_rel_mid, cast_rel_hi, target_mid=(0, 0, 0), target_hi=(0, 0, 0), strength=0.8):
    cm, ch = np.asarray(cast_rel_mid), np.asarray(cast_rel_hi)
    tm, th = np.asarray(target_mid), np.asarray(target_hi)
    g = 0.6 * (1 + tm) / (1 + cm) + 0.4 * (1 + th) / (1 + ch)
    # cast forte e igual nas meias-luzes e nas altas = luz motivada (golden hour, pôr do sol, tungstênio de
    # cena), não erro de câmera: neutraliza bem menos. Cast pequeno = correção de câmera, neutraliza normal.
    d_mid, d_hi = cm - tm, ch - th
    mag = float(np.abs(d_mid).max())
    coerente = float(np.dot(d_mid, d_hi) / (np.linalg.norm(d_mid) * np.linalg.norm(d_hi) + 1e-9))
    if coerente > 0.5:
        fator = float(np.clip(1 - (mag - 0.04) / 0.08, 0.25, 1.0))
    elif coerente < 0:  # meias-luzes e altas discordam (ex.: grama ao sol x céu nublado): sem neutro confiável
        fator = 0.35
    else:
        fator = 1.0
    g = 1 + (g - 1) * strength * fator
    g = g / (g @ LUMA)
    return r4(np.clip(g, 0.9, 1.12))


def normalize_shot(st, intent="normal", ref=None, wb_mode="neutral", match=0.8, wb_strength=0.8):
    q = st["luma_q"]
    lo_s, mid_s, hi_s = q[1], q[5], q[9]
    if ref is None:  # âncora: alvos técnicos conforme a intenção
        L = INTENTS.get(intent, INTENTS["normal"])
        # pretos/altas andam só parte do caminho: cena enevoada/sem preto verdadeiro não vira "contraste forçado"
        lo_t = float(lo_s + 0.5 * (np.clip(lo_s, *L["lo"]) - lo_s))
        hi_t = float(hi_s + 0.7 * (np.clip(hi_s, *L["hi"]) - hi_s))
        mid_t = float(np.clip(mid_s, *L["mid"]))  # o meio-tom do quadro depende do conteúdo: só corrige extremos
        pele = st["pele"]
        if pele.get("fracao", 0) > 0.01 and "luma_mediana_IRE" in pele:  # com pele, ela manda na exposição
            sk = pele["luma_mediana_IRE"] / 100
            sk_t = float(np.clip(sk, *L["skin"]))
            mid_t = float(np.clip(mid_s * sk_t / max(sk, 1e-3), mid_s * 0.75, mid_s * 1.4))
        if hi_s > 0.97:
            hi_t = max(hi_t, 0.92)
    else:  # plano da cena: casa com a âncora já normalizada
        rq = ref["luma_q"]
        # extremos dependem muito do conteúdo (céu x rocha): acompanham pouco; o meio-tom acompanha mais
        lo_t = lo_s + 0.3 * match * float(np.clip(rq[1] - lo_s, -0.05, 0.03))
        hi_t = hi_s + 0.4 * match * (rq[9] - hi_s)
        mid_t = mid_s + 0.75 * match * (rq[5] - mid_s)
        ps, pr = st["pele"], ref["pele"]
        if ps.get("fracao", 0) > 0.01 and pr.get("fracao", 0) > 0.01 and "luma_mediana_IRE" in ps and "luma_mediana_IRE" in pr:
            sf = pr["luma_mediana_IRE"] / max(ps["luma_mediana_IRE"], 1)
            mid_t = float(np.clip(mid_s * sf, mid_s * 0.7, mid_s * 1.45))  # pele é a âncora de exposição
        if hi_s > 0.97:  # plano clipado: não força o branco para baixo
            hi_t = max(hi_t, 0.9)
    expo = _fit_exposure(lo_s, mid_s, hi_s, lo_t, mid_t, hi_t)
    z = st["zonas"]
    if wb_mode == "keep":
        gains = [1.0, 1.0, 1.0]
    elif ref is None or wb_mode == "neutral-all":
        gains = _wb_gains(z["midtones"]["rel"], z["highlights"]["rel"], strength=wb_strength)
    else:
        gains = _wb_gains(z["midtones"]["rel"], z["highlights"]["rel"], ref["zonas"]["midtones"]["rel"],
                          ref["zonas"]["highlights"]["rel"], strength=wb_strength)
    return {"exposure": expo, "wb": {"gain": gains}}


# --------------------------------------------------------------------------- cenas

def _features(st):
    """Identidade da cena = conteúdo/locação (distribuição de matizes + paleta), pouco sensível
    a diferenças de exposição/balanço entre planos — que é justamente o que o matching corrige."""
    from cc_core import BANDS
    shares = np.array([st["faixas_matiz"][b]["parcela"] for b in BANDS])
    q = st["luma_q"]
    return np.concatenate([shares * 1.5, [0.35 * math.log(max(q[5], 0.02) / 0.4), st["croma_mediana"] * 2]])


def auto_scenes(shots, stats_by_id, threshold=0.45):
    scene, ref = 1, None
    for s in shots:
        f = _features(stats_by_id[s["id"]])
        if ref is not None and np.linalg.norm(f - ref) > threshold:
            scene += 1
            ref = f
        if ref is None:
            ref = f
        s["scene"] = str(scene)
        s["_scene_dist"] = round(float(np.linalg.norm(f - ref)), 3)


# --------------------------------------------------------------------------- traduções por programa

def _fmt3(v):
    return " ".join(f"{float(x):.4f}" for x in v)


def resolve_nodes(norm, look, mode="modular"):
    e, g = norm["exposure"], norm["wb"]["gain"]
    one, zero = [1, 1, 1], [0, 0, 0]
    nodes = {
        "03": {"Slope": _fmt3([e["slope"]] * 3), "Offset": _fmt3([e["offset"]] * 3), "Power": _fmt3([e["power"]] * 3), "Saturation": "1.0000"},
        "04": {"Slope": _fmt3(g), "Offset": _fmt3(zero), "Power": _fmt3(one), "Saturation": "1.0000"},
    }
    if mode == "modular":
        k = look["contrast"]["amount"]
        p = look["contrast"].get("pivot", PIVOT)
        nodes.update({
            "05": {"Slope": _fmt3([k] * 3), "Offset": _fmt3([p * (1 - k)] * 3), "Power": _fmt3(one), "Saturation": "1.0000"},
            "06": {"Slope": _fmt3(one), "Offset": _fmt3(look["shadows"]["offset"]), "Power": _fmt3(one), "Saturation": "1.0000"},
            "07": {"Slope": _fmt3(one), "Offset": _fmt3(zero), "Power": _fmt3(look["midtones"]["power"]), "Saturation": "1.0000"},
            "08": {"Slope": _fmt3(look["highlights"]["slope"]), "Offset": _fmt3(zero), "Power": _fmt3(one), "Saturation": "1.0000"},
            "09": {"Slope": _fmt3(one), "Offset": _fmt3(zero), "Power": _fmt3(one), "Saturation": f"{look['saturation']:.4f}"},
        })
    else:
        for n in ("05", "06", "07", "08", "09"):
            nodes[n] = {"Slope": _fmt3(one), "Offset": _fmt3(zero), "Power": _fmt3(one), "Saturation": "1.0000"}
    return nodes


def premiere_values(norm, st_before, st_after, look):
    g = np.log(np.asarray(norm["wb"]["gain"]))
    mid_b, mid_a = st_before["luma_q"][5], st_after["luma_q"][5]
    spread_b = st_before["luma_q"][9] - st_before["luma_q"][1]
    spread_a = st_after["luma_q"][9] - st_after["luma_q"][1]
    return {
        "clip_lumetri_basico": {
            "Exposure": round(float(np.clip(2.2 * math.log2(max(mid_a, 1e-3) / max(mid_b, 1e-3)), -3, 3)), 2),
            "Contrast": round(float(np.clip((spread_a / max(spread_b, 1e-3) - 1) * 100, -50, 50)), 1),
            "Temperature": round(float(np.clip(120 * (g[0] - g[2]), -60, 60)), 1),
            "Tint": round(float(np.clip(-120 * (g[1] - (g[0] + g[2]) / 2), -60, 60)), 1),
        },
        "cena": {
            "AL_01_CONTRASTE": {"Contrast": round(float(np.clip((look["contrast"]["amount"] - 1) * 200, -60, 60)), 1)},
            "AL_03_SATURACAO": {"Saturation": round(float(np.clip(look["saturation"] * 100, 0, 200)), 1)},
        },
        "aviso": "valores de slider são aproximações de partida; o resultado exato está nos LUTs (NORM por plano, SMH/HSL/CURVA/FULL por cena)",
    }


def capcut_hsl(look):
    out = {}
    for band, (dh, f, l) in look.get("hsl", {}).items():
        out[band] = {"hue": int(np.clip(round(dh * 2), -100, 100)), "saturation": int(np.clip(round((f - 1) * 100), -100, 100)),
                     "lightness": int(np.clip(round(l * 100), -100, 100))}
    return out


# --------------------------------------------------------------------------- previews

def contact_sheet(rows, path, thumb_w=360):
    """rows = [(titulo_cena, [(nome, antes, depois), ...]), ...]"""
    tiles = []
    for title, items in rows:
        tiles.append(("H", title))
        for nm, a, b in items:
            sb = side_by_side(a, b)
            im = Image.fromarray((np.clip(sb, 0, 1) * 255).astype(np.uint8))
            im = im.resize((thumb_w * 2, max(1, round(im.height * thumb_w * 2 / im.width))))
            tiles.append(("T", nm, im))
    W = thumb_w * 2 + 20
    H = sum(28 if t[0] == "H" else t[2].height + 24 for t in tiles) + 10
    sheet = Image.new("RGB", (W, H), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    y = 6
    for t in tiles:
        if t[0] == "H":
            d.rectangle([0, y, W, y + 22], fill=(60, 40, 90))
            d.text((10, y + 5), t[1], fill=(255, 255, 255))
            y += 28
        else:
            d.text((10, y + 2), t[1], fill=(200, 200, 200))
            sheet.paste(t[2], (10, y + 18))
            y += t[2].height + 24
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(str(path), quality=88)
    return str(path)


# --------------------------------------------------------------------------- plano

def lua_value(v, ind=0):
    pad = "  " * ind
    if isinstance(v, dict):
        items = []
        for k, x in v.items():
            key = f"[{lua_str(str(k))}]"
            items.append(f"{pad}  {key} = {lua_value(x, ind + 1)}")
        return "{\n" + ",\n".join(items) + f"\n{pad}}}"
    if isinstance(v, list):
        return "{ " + ", ".join(lua_value(x, ind + 1) for x in v) + " }"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(float(v)) if isinstance(v, float) else str(v)
    if v is None:
        return "nil"
    return lua_str(str(v))


def lua_str(s: str) -> str:
    """String Lua em ASCII puro: o Fusion do Resolve no Windows não lê arquivo .lua com UTF-8 cru
    (acento vira '???' e o script nem roda). Bytes não-ASCII viram escapes decimais \\ddd (mesmo texto)."""
    out = []
    for byte in s.encode("utf-8"):
        ch = chr(byte)
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif 32 <= byte < 127:
            out.append(ch)
        else:
            out.append(f"\\{byte:03d}")
    return '"' + "".join(out) + '"'


def build_plan(shots_doc: dict, config: dict, outdir) -> dict:
    outdir = Path(outdir)
    luts_dir = outdir / "luts"
    nle = config.get("nle", shots_doc.get("source", "resolve"))
    src_log = config.get("source_log", "none")
    size = int(config.get("lut_size", 33))
    resolve_mode = config.get("resolve_mode", "modular")
    defaults = config.get("defaults", {})
    shots = shots_doc["shots"]
    base_dir = Path(shots_doc.get("_base_dir", "."))

    # Resolve: "modelo" = o nó 02 do modelo já tem o CST (frame exportado já vem em 709);
    #          "lut"    = a skill gera um LUT de conversão Log->709 e põe no nó 02 (frame exportado vem em Log)
    resolve_cst = config.get("resolve_cst", "modelo")
    log_in_frames = src_log != "none" and (nle != "resolve" or resolve_cst == "lut")
    conv_lut = None
    if nle == "resolve" and resolve_cst == "lut" and src_log != "none":
        from cc_core import build_lut, validate_lut, write_cube
        conv_lut = luts_dir / f"CONV_{src_log}_to_709.cube"
        tbl = build_lut(lambda x: log_to_rec709(x, src_log), size)
        write_cube(conv_lut, tbl, size, f"CinemaColorist {src_log} to Rec709")
        if not validate_lut(tbl, size)["ok"]:
            raise SystemExit("LUT de conversão inválido")

    imgs, st = {}, {}
    for s in shots:
        fp = Path(s["frame"])
        if not fp.is_absolute():
            fp = base_dir / fp
        rgb = crop_black_borders(load_image(fp, max_w=640))
        if log_in_frames:
            rgb = log_to_rec709(rgb, src_log)
        imgs[s["id"]] = rgb
        st[s["id"]] = stats(rgb)

    if not any(s.get("scene") for s in shots):
        auto_scenes(shots, st, float(config.get("scene_threshold", 0.45)))
    order = []
    for s in shots:
        s["scene"] = str(s.get("scene") or "1")
        if s["scene"] not in order:
            order.append(s["scene"])

    scenes_cfg = config.get("scenes", {})
    plan = {"versao": 2, "projeto": config.get("project", shots_doc.get("timeline", "projeto")), "nle": nle,
            "source_log": src_log, "lut_size": size, "resolve_mode": resolve_mode, "luts_dir": str(luts_dir),
            "scenes": [], "shots": []}
    rows = []
    look_cache = {}
    for si, sc in enumerate(order):
        cfg = {**defaults, **scenes_cfg.get(sc, {})}
        members = [s for s in shots if s["scene"] == sc]
        anchor_id = cfg.get("anchor") or max(members, key=lambda s: (s.get("end", 0) - s.get("start", 0), -s.get("index", 0)))["id"]
        if anchor_id not in st:
            anchor_id = members[0]["id"]
        intent = cfg.get("intent", "normal")
        # noite/low-key: o azul costuma ser intenção de fotografia — neutraliza só pela metade
        wb_default = 0.4 if intent == "low-key" else 0.8
        a_norm = normalize_shot(st[anchor_id], intent=intent, wb_mode=cfg.get("wb", "neutral"),
                                wb_strength=float(cfg.get("wb_strength", wb_default)))
        a_img = np.clip(apply_norm(imgs[anchor_id], a_norm), 0, 1)
        a_st = stats(a_img)

        # look da cena: arquivo de look > frame de referência > herda de outra cena > neutro
        if cfg.get("look"):
            look = normalize_look(jload(cfg["look"]) if isinstance(cfg["look"], str) else cfg["look"])
        elif cfg.get("reference"):
            ref_rgb = load_image(cfg["reference"], max_w=640)
            look, _, _ = fit_look(ref_rgb, a_img, strength=float(cfg.get("strength", 0.8)),
                                  skin_protect=float(cfg.get("skin_protect", 0.6)), name=f"CENA {sc}")
        elif cfg.get("same_as") and cfg["same_as"] in look_cache:
            look = dict(look_cache[cfg["same_as"]])
        else:
            look = normalize_look({"name": f"CENA {sc}"})
        for k, v in (cfg.get("adjust") or {}).items():  # ajustes finos do colorista (arco narrativo)
            if k == "saturation":
                look["saturation"] = round(look["saturation"] * v, 4)
            elif k == "contrast":
                look["contrast"]["amount"] = round(look["contrast"]["amount"] * v, 4)
            elif k == "warmth":  # + quente / - frio, via altas luzes e sombras
                look["highlights"]["slope"] = r4(np.asarray(look["highlights"]["slope"]) * np.array([1 + v, 1, 1 - v]))
                look["shadows"]["offset"] = r4(np.asarray(look["shadows"]["offset"]) + np.array([v, 0, -v]) * 0.25)
            elif k == "tint":  # + verde / - magenta
                look["midtones"]["power"] = r4(np.asarray(look["midtones"]["power"]) * np.array([1, 1 - v, 1]))
            elif k == "skin_protect":
                look["skin_protect"] = v
        look["name"] = cfg.get("name") and f"CENA {sc} - {cfg['name']}" or look.get("name", f"CENA {sc}")
        look_cache[sc] = look
        tags = ["FULL", "HSL", "CURVA"] if nle == "resolve" else ["FULL", "CONTRASTE", "SMH", "SATURACAO", "HSL", "CURVA"]
        tag = "".join(ch for ch in str(config.get("versao", "")) if ch.isalnum())[:20]
        base = (f"C{int(sc):02d}" if sc.isdigit() else f"C_{sc}") + (f"_{tag}" if tag else "")  # nome único por versão (o Resolve guarda LUT em cache pelo caminho)
        lut_res = export_luts(look, luts_dir, base, size=size, input_log=None, tags=tuple(tags))
        jdump(look, luts_dir / f"{base}_look.json")
        scene_entry = {"id": sc, "nome": cfg.get("name", f"Cena {sc}"), "anchor": anchor_id, "intent": intent,
                       "shots": [s["id"] for s in members], "look": look,
                       "luts": {k: v["path"] for k, v in lut_res.items()},
                       "validacao_luts": {k: v["validacao"] for k, v in lut_res.items()},
                       "cor_clip_resolve": RESOLVE_CLIP_COLORS[si % len(RESOLVE_CLIP_COLORS)],
                       "premiere_contrast": round(float(np.clip((look["contrast"]["amount"] - 1) * 200, -60, 60)), 1),
                       "premiere_saturation": round(float(np.clip(look["saturation"] * 100, 0, 200)), 1),
                       "capcut_hsl": capcut_hsl(look)}
        plan["scenes"].append(scene_entry)

        items = []
        for s in members:
            if s["id"] == anchor_id:
                norm = a_norm
            else:
                norm = normalize_shot(st[s["id"]], ref=a_st, wb_mode=cfg.get("wb_match", "match"),
                                      match=float(cfg.get("match", 0.8)), wb_strength=float(cfg.get("wb_strength", 0.8)))
            n_img = np.clip(apply_norm(imgs[s["id"]], norm), 0, 1)
            after = apply_look(n_img, look)
            st_after = stats(n_img)
            norm_path = luts_dir / "norm" / f"{base}_{s['id']}_NORM.cube"
            vr = norm_lut(norm, norm_path, size=size, input_log=src_log if nle != "resolve" else None,
                          title=f"NORM {s.get('name', s['id'])}")
            entry = {"id": s["id"], "nome": s.get("name", s["id"]), "cena": sc, "ancora": s["id"] == anchor_id,
                     "norm": norm, "luts": {"NORM": str(norm_path)}, "validacao_norm": vr,
                     "IRE_antes": st[s["id"]]["IRE"], "IRE_normalizado": st_after["IRE"],
                     "leitura_antes": st[s["id"]]["leitura"]}
            entry["resolve"] = {"nodes": resolve_nodes(norm, look, resolve_mode),
                                "luts": {"11": lut_res["HSL"]["path"],
                                         "12": lut_res["CURVA"]["path"] if resolve_mode == "modular" else lut_res["FULL"]["path"]}}
            if conv_lut:
                entry["resolve"]["luts"]["02"] = str(conv_lut)  # conversão Log->709 no nó 02 (CST ENTRADA)
            entry["premiere"] = premiere_values(norm, st[s["id"]], st_after, look)
            for k in ("track", "start", "end", "index", "uid", "segment_id"):
                if k in s:
                    entry[k] = s[k]
            plan["shots"].append(entry)
            items.append((f"{entry['nome']}{'  [ANCORA]' if entry['ancora'] else ''}", imgs[s["id"]], after))
        rows.append((f"CENA {sc} - {scene_entry['nome']}  |  look: {look['name']}", items))

    plan["previews"] = {"contact_sheet": contact_sheet(rows, outdir / "previews" / "contact_sheet.jpg")}
    jdump(plan, outdir / "plan.json")
    lua = {"projeto": plan["projeto"], "template": config.get("resolve_template", ""), "versao": config.get("versao", ""),
           "scenes": [], "shots": []}
    for sc in plan["scenes"]:
        lua["scenes"].append({"id": sc["id"], "nome": sc["nome"], "cor": sc["cor_clip_resolve"]})
    for sh in plan["shots"]:
        lua["shots"].append({"id": sh["id"], "uid": sh.get("uid", ""), "cena": sh["cena"],
                             "nodes": sh["resolve"]["nodes"], "luts": sh["resolve"]["luts"]})
    (outdir / "plan.lua").write_text("return " + lua_value(lua) + "\n", encoding="utf-8")
    return plan
