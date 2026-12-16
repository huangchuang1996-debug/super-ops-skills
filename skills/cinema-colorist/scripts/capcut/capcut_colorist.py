"""Ponte CapCut (PC) — edita o rascunho do projeto (draft_content.json) com o CapCut FECHADO.

  listar                                         projetos do CapCut (pasta, nome, data)
  exportar --projeto P --out DIR                 planos da timeline -> DIR/shots.json + frames (ffmpeg)
  dividir  --projeto P [--clipe N] [--cortes 9.88,17.2,...]
           divide um clipe que tem vários planos dentro (montagem, reel de câmera) nos cortes — detecta
           sozinho se não passar --cortes. Imagem/áudio não mudam; com backup.
  aplicar  --projeto P --plan plan.json [--modo modular|simples] [--force]
           por plano: LUT de normalização (exposição+balanço) no próprio clipe
           camadas de AJUSTE nomeadas por função, UMA POR PLANO (padrão; --camadas cena = uma por cena):
             modular -> CC 1 CONTRASTE | CC 2 SOMBRAS-MEIOS-ALTAS | CC 3 SATURACAO | CC 4 HSL (nativo) | CC 5 LOOK CURVA
             simples -> CC LOOK (LUT completo)
           cada LUT entra com intensidade 100% e pode ser dosado no próprio CapCut.
  restaurar --projeto P [--ultimo]               volta o rascunho de ANTES da primeira aplicação (ou o último backup)
Reaplicar é seguro: tudo o que tem prefixo CC é removido e recriado.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

LOCAL = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
CAPCUT = LOCAL / "CapCut"
DRAFTS = CAPCUT / "User Data" / "Projects" / "com.lveditor.draft"
LUT_HOME = CAPCUT / "User Data" / "Resources" / "Lut" / "CinemaColorist"
ADJUST_EFFECT_ID = "7501974767453474064"
ADJ_TYPES = {"brightness", "contrast", "saturation", "temperature", "highlight", "shadow", "white", "black",
             "light_sensation", "lut", "tone", "sharpen", "vignetting", "fade"}
HSL_ORDER = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta"]
HSL_COLORS = ["#FFE64444", "#FFE69444", "#FFF2F224", "#FF45E644", "#FF45E6E6", "#FF4595E6", "#FF9545E6", "#FFE644E6"]
MODULAR = [("CONTRASTE", "CC 1 CONTRASTE"), ("SMH", "CC 2 SOMBRAS-MEIOS-ALTAS"), ("SATURACAO", "CC 3 SATURACAO"),
           ("HSL", "CC 4 HSL"), ("CURVA", "CC 5 LOOK CURVA")]


def uid():
    return str(uuid.uuid4()).upper()


def find_project(p: str) -> Path:
    cand = Path(p)
    if cand.is_dir() and (cand / "draft_content.json").exists():
        return cand
    cand = DRAFTS / p
    if (cand / "draft_content.json").exists():
        return cand
    for d in DRAFTS.iterdir():
        meta = d / "draft_meta_info.json"
        if meta.exists():
            try:
                if json.load(open(meta, encoding="utf-8")).get("draft_name") == p:
                    return d
            except Exception:
                pass
    sys.exit(f"Projeto CapCut não encontrado: {p} (veja `listar`)")


def capcut_running() -> bool:
    if not sys.platform.startswith("win"):
        return False
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq CapCut.exe"], capture_output=True)
    return b"CapCut.exe" in (r.stdout or b"")  # saída na codificação do console (não UTF-8)


def load(p: Path):
    return json.load(open(p, encoding="utf-8"))


def save(doc, p: Path):
    tmp = p.with_suffix(p.suffix + ".cc_tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, p)


def draft_copies(proj: Path):
    """Todas as cópias do rascunho que o CapCut 9.x mantém em sincronia."""
    out = [proj / "draft_content.json"]
    for name in ("template-2.tmp",):
        if (proj / name).exists():
            out.append(proj / name)
    tl = proj / "Timelines"
    if tl.is_dir():
        for d in tl.iterdir():
            for name in ("draft_content.json", "template-2.tmp"):
                if (d / name).exists():
                    out.append(d / name)
    return out


# --------------------------------------------------------------------------- comandos

def cmd_listar(a):
    rows = []
    for d in DRAFTS.iterdir():
        if not (d / "draft_content.json").exists():
            continue
        name = d.name
        meta = d / "draft_meta_info.json"
        if meta.exists():
            try:
                name = json.load(open(meta, encoding="utf-8")).get("draft_name", name)
            except Exception:
                pass
        rows.append((d.stat().st_mtime, d.name, name))
    for mt, folder, name in sorted(rows, reverse=True)[: a.n]:
        print(f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(mt))}  {folder:28s} {name}")


def video_segments(doc):
    mats = {m["id"]: m for m in doc["materials"].get("videos", [])}
    out = []
    vt = 0
    for t in doc["tracks"]:
        if t.get("type") != "video":
            continue
        vt += 1
        for s in t.get("segments", []):
            m = mats.get(s.get("material_id"))
            if not m or m.get("type") not in ("video", "photo"):
                continue
            out.append((vt, s, m))
    out.sort(key=lambda x: (x[1]["target_timerange"]["start"], x[0]))
    return out


def cmd_exportar(a):
    from cc_core import extract_frame, probe_transfer
    proj = find_project(a.projeto)
    doc = load(proj / "draft_content.json")
    out = Path(a.out).resolve()
    (out / "frames").mkdir(parents=True, exist_ok=True)
    shots = []
    for i, (vt, s, m) in enumerate(video_segments(doc), start=1):
        sid = f"P{i:03d}"
        src = s.get("source_timerange") or {"start": 0, "duration": s["target_timerange"]["duration"]}
        mid = (src["start"] + src["duration"] / 2) / 1e6 if m.get("type") == "video" else 0.0
        fpath = out / "frames" / f"{sid}.png"
        hdr = probe_transfer(m["path"]) if m.get("type") == "video" else ""
        okf = extract_frame(m["path"], mid, str(fpath), hdr=hdr)
        tr = s["target_timerange"]
        shots.append({"id": sid, "segment_id": s["id"], "name": Path(m["path"]).name, "index": i, "track": vt,
                      "start": tr["start"] / 1e6, "end": (tr["start"] + tr["duration"]) / 1e6,
                      "media": m["path"], "source_seconds": mid, "frame": f"frames/{sid}.png" if okf else None,
                      "hdr": hdr or None, "scene": None})
        print(f"  {sid} V{vt} {Path(m['path']).name} {tr['start']/1e6:.2f}s-{(tr['start']+tr['duration'])/1e6:.2f}s "
              f"{'[' + hdr + '->SDR] ' if hdr else ''}frame={'ok' if okf else 'FALHOU'}")
    meta = {}
    try:
        meta = load(proj / "draft_meta_info.json")
    except Exception:
        pass
    doc_out = {"source": "capcut", "project": meta.get("draft_name", proj.name), "capcut_dir": str(proj),
               "fps": doc.get("fps", 30), "shots": shots}
    with open(out / "shots.json", "w", encoding="utf-8") as fh:
        json.dump(doc_out, fh, ensure_ascii=False, indent=2)
    print(f"{len(shots)} planos -> {out / 'shots.json'}")


def _bundle_info(doc):
    for e in doc["materials"].get("effects", []):
        if e.get("type") in ADJ_TYPES and e.get("path"):
            bundle = e["path"].split(";")[-1]
            return bundle, e.get("lumi_hub_path") or bundle + "/lumi_hub_path", e.get("resource_id") or ADJUST_EFFECT_ID
    apps = sorted((CAPCUT / "Apps").glob("*/Resources/DefaultAdjustBundle/merge_all_adjust_color"))
    bundle = str(apps[-1]).replace("\\", "/") if apps else ""
    return bundle, bundle + "/lumi_hub_path", ADJUST_EFFECT_ID


EFFECT_TEMPLATE = {
    "id": "", "effect_id": "", "resource_id": "", "third_resource_id": "", "name": "", "report_name": "",
    "type": "lut", "sub_type": "none", "path": "", "value": 1.0, "visible": True, "item_effect_type": 0,
    "category_id": "", "category_name": "", "category_key": "", "sub_category_id": "", "sub_category_name": "",
    "platform": "all", "apply_target_type": 0, "source_platform": 0, "version": "", "adjust_params": [],
    "time_range": None, "formula_id": "", "enable_skin_tone_correction": False, "algorithm_artifact_path": "",
    "intensity_key": "", "face_adjust_params": [], "exclusion_group": [], "panel_id": "", "bloom_params": None,
    "request_id": "", "color_match_info": {"target_feature_path": "", "source_feature_path": "", "target_image_path": ""},
    "multi_language_current": "", "lumi_hub_path": "", "covering_relation_change": 0, "beauty_face_auto_preset_id": "",
    "beauty_body_auto_preset_id": "", "beauty_face_auto_retouch_info": {"face_id": [], "beauty_face_auto_retouch_id": ""},
    "smart_color_mode": 0, "is_from_intelligent_quality": False,
}

ADJUST_SEGMENT_TEMPLATE = {
    "id": "", "source_timerange": None, "target_timerange": {"start": 0, "duration": 0},
    "render_timerange": {"start": 0, "duration": 0}, "desc": "", "state": 0, "speed": 1.0, "is_loop": False,
    "is_tone_modify": False, "reverse": False, "intensifies_audio": False, "cartoon": False, "volume": 1.0,
    "last_nonzero_volume": 1.0, "clip": None, "uniform_scale": None, "material_id": "", "extra_material_refs": [],
    "render_index": 0, "keyframe_refs": [], "enable_lut": True, "enable_adjust": True, "enable_hsl": True,
    "visible": True, "group_id": "", "enable_color_curves": True, "enable_hsl_curves": True, "track_render_index": 1,
    "hdr_settings": None, "hdr_vivid_settings": None, "enable_color_wheels": True, "track_attribute": 0,
    "is_placeholder": False, "template_id": "", "enable_smart_color_adjust": False, "template_scene": "default",
    "common_keyframes": [], "caption_info": None,
    "responsive_layout": {"enable": False, "target_follow": "", "size_layout": 0, "horizontal_pos_layout": 0, "vertical_pos_layout": 0},
    "enable_color_match_adjust": False, "enable_color_correct_adjust": False, "enable_adjust_mask": True,
    "raw_segment_id": "", "lyric_keyframes": None, "enable_video_mask": True, "digital_human_template_group_id": "",
    "color_correct_alg_result": "", "source": "segmentsourcenormal", "enable_mask_stroke": False,
    "enable_mask_shadow": False, "enable_color_adjust_pro": False, "segment_color_tag": "",
}


def strip_cc(doc):
    """Remove tudo o que um `aplicar` anterior criou (prefixo CC)."""
    mats = doc["materials"]
    cc_eff = {e["id"] for e in mats.get("effects", []) if str(e.get("name", "")).startswith("CC_")}
    kill = set(cc_eff)
    keep_tracks = []
    for t in doc["tracks"]:
        if t.get("type") == "adjust" and str(t.get("name", "")).startswith("CC "):
            for s in t.get("segments", []):
                kill.add(s.get("material_id"))
                kill.update(s.get("extra_material_refs", []))
            continue
        keep_tracks.append(t)
    doc["tracks"] = keep_tracks
    for t in doc["tracks"]:
        for s in t.get("segments", []):
            if s.get("extra_material_refs"):
                s["extra_material_refs"] = [r for r in s["extra_material_refs"] if r not in kill]
    for k in ("effects", "hsl", "placeholders"):
        if k in mats:
            mats[k] = [m for m in mats[k] if m.get("id") not in kill]
    return len(kill)


def lut_effect(name, cube, bundle, hub, res_id, value=1.0):
    e = copy.deepcopy(EFFECT_TEMPLATE)
    e.update({"id": uid(), "name": name, "path": f"{cube};{bundle}", "value": float(value), "resource_id": res_id,
              "lumi_hub_path": hub})
    return e


def hsl_materials(values: dict, bundle, hub, res_id):
    out = []
    for i, band in enumerate(HSL_ORDER):
        v = values.get(band, {})
        h, s, l = int(v.get("hue", 0)), int(v.get("saturation", 0)), int(v.get("lightness", 0))
        out.append({"id": uid(), "constant_material_id": uid(), "hsl_color_type": i + 1, "hue": h, "saturation": s,
                    "lightness": l, "interacting": bool(h or s or l), "version": "1", "path": bundle, "type": "hsl",
                    "lumi_hub_path": hub, "custom_color": HSL_COLORS[i], "resource_id": res_id, "source_platform": 1})
    return out


def transform(doc, plan, mode, lut_paths, camadas="plano"):
    strip_cc(doc)
    mats = doc["materials"]
    mats.setdefault("effects", [])
    mats.setdefault("hsl", [])
    mats.setdefault("placeholders", [])
    bundle, hub, res_id = _bundle_info(doc)
    segs = {}
    for t in doc["tracks"]:
        for s in t.get("segments", []):
            segs[s["id"]] = s
    applied, missing = 0, []
    for sh in plan["shots"]:
        s = segs.get(sh.get("segment_id"))
        if not s:
            missing.append(sh["id"])
            continue
        cube = lut_paths[sh["luts"]["NORM"]]
        e = lut_effect(f"CC_NORM_{sh['id']}.cube", cube, bundle, hub, res_id)
        mats["effects"].append(e)
        s.setdefault("extra_material_refs", []).append(e["id"])
        s["enable_lut"] = True
        applied += 1
    tri = max([s.get("track_render_index", 0) for t in doc["tracks"] for s in t.get("segments", [])] + [0]) + 1
    funcs = MODULAR if mode == "modular" else [("FULL", "CC LOOK")]
    by_seg = {sh["id"]: segs.get(sh.get("segment_id")) for sh in plan["shots"]}
    scenes = {sc["id"]: sc for sc in plan["scenes"]}
    # blocos de camada de ajuste: um POR PLANO (padrão — no CapCut uma camada longa afeta todos os planos e
    # qualquer retoque vaza para a cena inteira) ou um por cena (camadas="cena")
    blocos = []
    if camadas == "cena":
        for sc in plan["scenes"]:
            ss = [by_seg[i] for i in sc["shots"] if by_seg.get(i)]
            if ss:
                st = min(x["target_timerange"]["start"] for x in ss)
                en = max(x["target_timerange"]["start"] + x["target_timerange"]["duration"] for x in ss)
                blocos.append((f"C{sc['id']}", st, en, sc))
    else:
        for sh in plan["shots"]:
            s = by_seg.get(sh["id"])
            if s:
                tr = s["target_timerange"]
                blocos.append((sh["id"], tr["start"], tr["start"] + tr["duration"], scenes[sh["cena"]]))
    blocos.sort(key=lambda b: b[1])
    for tag, tname in funcs:
        tracks = []  # planos sobrepostos (ex.: trilhas de vídeo empilhadas) vão para trilhas extras da mesma função
        for rotulo, start, end, sc in blocos:
            alvo = next((t for t in tracks if t["_fim"] <= start), None)
            if alvo is None:
                alvo = {"id": uid(), "type": "adjust", "flag": 0, "attribute": 0,
                        "name": tname if not tracks else f"{tname} ({len(tracks) + 1})", "is_default_name": False,
                        "segments": [], "_fim": 0, "_tri": tri}
                tri += 1
                tracks.append(alvo)
            ph = {"id": uid(), "name": f"{rotulo} {tag}", "type": "adjust", "material_resource_id": ""}
            mats["placeholders"].append(ph)
            seg = copy.deepcopy(ADJUST_SEGMENT_TEMPLATE)
            seg.update({"id": uid(), "material_id": ph["id"],
                        "target_timerange": {"start": int(start), "duration": int(end - start)},
                        "track_render_index": alvo["_tri"]})
            if tag == "HSL":  # materiais próprios por bloco: mexer num plano não altera os outros
                hs = hsl_materials(sc.get("capcut_hsl", {}), bundle, hub, res_id)
                mats["hsl"].extend(hs)
                seg["extra_material_refs"] = [h["id"] for h in hs]
            else:
                cube = lut_paths[sc["luts"][tag]]
                e = lut_effect(f"CC_{rotulo}_{tag}.cube", cube, bundle, hub, res_id)
                mats["effects"].append(e)
                seg["extra_material_refs"] = [e["id"]]
            alvo["segments"].append(seg)
            alvo["_fim"] = end
        for t in tracks:
            t.pop("_fim")
            t.pop("_tri")
            doc["tracks"].append(t)
    return applied, missing


def install_luts(plan, proj_name):
    dst = LUT_HOME / "".join(c if c.isalnum() or c in " -_" else "_" for c in proj_name)[:40]
    dst.mkdir(parents=True, exist_ok=True)
    mapping = {}
    paths = {sh["luts"]["NORM"] for sh in plan["shots"]}
    for sc in plan["scenes"]:
        paths.update(sc["luts"].values())
    import hashlib
    for p in paths:
        # nome pelo CONTEÚDO: um LUT novo nunca reaproveita o nome de um antigo (o editor pode guardar LUT em
        # cache pelo caminho e mostrar o look anterior); reaplicar o mesmo LUT reaproveita o mesmo arquivo
        h = hashlib.md5(Path(p).read_bytes()).hexdigest()[:8]
        q = dst / f"{Path(p).stem}_{h}{Path(p).suffix}"
        if not q.exists():
            shutil.copy2(p, q)
        mapping[p] = str(q).replace("\\", "/")
    return mapping


def _edit_drafts(proj: Path, fn):
    """Backup (o 1º vira 'original') + aplica fn(doc) no rascunho principal e em todas as cópias."""
    broot = proj / "_cinema_colorist_backup"
    bdir = broot / ("original" if not (broot / "original").exists() else time.strftime("%Y%m%d-%H%M%S"))
    copies = draft_copies(proj)
    for c in copies:
        rel = c.relative_to(proj)
        (bdir / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(c, bdir / rel)
    main_raw = copies[0].read_bytes()
    main = json.loads(main_raw)
    result = fn(main)
    save(main, copies[0])
    new_raw = copies[0].read_bytes()
    for c in copies[1:]:
        if c.read_bytes() == main_raw:
            c.write_bytes(new_raw)
        else:
            d = load(c)
            fn(d)
            save(d, c)
    return result, bdir


# --------------------------------------------------------------------------- dividir clipe em planos

def media_fps(path: str) -> float:
    fp = shutil.which("ffprobe")
    r = subprocess.run([fp, "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                        "-of", "csv=p=0", path], capture_output=True)
    lines = [l.strip().strip(",") for l in (r.stdout or b"").decode("ascii", "ignore").splitlines() if l.strip()]
    try:
        n, d = lines[0].split(",")[0].split("/")
        return float(n) / float(d)
    except Exception:
        return 30.0


def detect_cuts(path: str, threshold=0.1, min_len=1.0) -> list:
    """Cortes de cena dentro de um arquivo (segundos de mídia). Limiar baixo funciona também em Log."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-vf",
                        f"scale=320:-2,select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"],
                       capture_output=True)
    import re
    ts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", (r.stderr or b"").decode("utf-8", "ignore"))]
    out = []
    for t in ts:
        if t > min_len and (not out or t - out[-1] >= min_len):
            out.append(t)
    return out


def split_segment(doc, seg_id: str, cuts_us: list) -> int:
    mats = {}
    for k, v in doc["materials"].items():
        if isinstance(v, list):
            for m in v:
                if isinstance(m, dict) and "id" in m:
                    mats[m["id"]] = (k, m)
    for t in doc["tracks"]:
        for i, s in enumerate(t.get("segments", [])):
            if s["id"] != seg_id:
                continue
            src = s["source_timerange"]
            a0, b0 = src["start"], src["start"] + src["duration"]
            cuts = sorted(c for c in cuts_us if a0 < c < b0)
            if not cuts:
                return 1
            speed = float(s.get("speed") or 1.0)
            bounds = [a0] + cuts + [b0]
            tgt0 = s["target_timerange"]["start"]
            pieces = []
            for j in range(len(bounds) - 1):
                a, b = bounds[j], bounds[j + 1]
                ns = s if j == 0 else copy.deepcopy(s)
                if j > 0:
                    ns["id"] = uid()
                    refs = []
                    for r in s.get("extra_material_refs", []):
                        if r in mats:
                            k, m = mats[r]
                            mc = copy.deepcopy(m)
                            mc["id"] = uid()
                            doc["materials"][k].append(mc)
                            refs.append(mc["id"])
                        else:
                            refs.append(r)
                    ns["extra_material_refs"] = refs
                ts = tgt0 + round((a - a0) / speed)
                te = tgt0 + round((b - a0) / speed)
                ns["source_timerange"] = {"start": int(a), "duration": int(b - a)}
                ns["target_timerange"] = {"start": int(ts), "duration": int(te - ts)}
                pieces.append(ns)
            t["segments"][i:i + 1] = pieces
            return len(pieces)
    raise SystemExit(f"segmento {seg_id} não encontrado")


def cmd_dividir(a):
    proj = find_project(a.projeto)
    if capcut_running() and not a.force:
        sys.exit("Feche o CapCut antes (ele sobrescreve o rascunho aberto).")
    doc = load(proj / "draft_content.json")
    segs = video_segments(doc)
    idx = (a.clipe or 1) - 1
    vt, seg, mat = segs[idx]
    fps = media_fps(mat["path"])
    if a.cortes:
        cuts = [float(x) for x in a.cortes.replace(";", ",").split(",") if x.strip()]
    else:
        cuts = detect_cuts(mat["path"], a.limiar)
        print(f"cortes detectados (limiar {a.limiar}): {cuts}")
    cuts_us = [int(round(round(c * fps) / fps * 1e6)) for c in cuts]  # encaixa no frame da mídia
    n, bdir = _edit_drafts(proj, lambda d: split_segment(d, seg["id"], cuts_us))
    print(f"Clipe {Path(mat['path']).name} dividido em {n} planos (fps da mídia {fps:.3f}). backup: {bdir}")


def cmd_aplicar(a):
    proj = find_project(a.projeto)
    if capcut_running() and not a.force:
        sys.exit("Feche o CapCut antes (ele sobrescreve o rascunho aberto). Use --force só se o projeto não estiver aberto.")
    plan = json.load(open(a.plan, encoding="utf-8"))
    need = ["CONTRASTE", "SMH", "SATURACAO", "CURVA"] if a.modo == "modular" else ["FULL"]
    for sc in plan["scenes"]:
        miss = [t for t in need if t not in sc["luts"]]
        if miss:
            sys.exit(f"Plano sem LUTs {miss} na cena {sc['id']} — gere o plano com nle=capcut.")
    lut_paths = install_luts(plan, plan.get("projeto", proj.name))
    (applied, missing), bdir = _edit_drafts(proj, lambda d: transform(d, plan, a.modo, lut_paths, a.camadas))
    print(f"CapCut: {applied} planos com LUT de normalização; camadas de ajuste por {a.camadas} ({a.modo}) criadas.")
    if missing:
        print(f"  planos não encontrados no rascunho: {missing}")
    print(f"  backup: {bdir}\n  LUTs: {LUT_HOME}\nAbra o projeto no CapCut para conferir.")


def cmd_restaurar(a):
    proj = find_project(a.projeto)
    if capcut_running() and not a.force:
        sys.exit("Feche o CapCut antes de restaurar.")
    broot = proj / "_cinema_colorist_backup"
    bk = sorted(p for p in broot.glob("*") if p.name != "original")
    src = (bk[-1] if a.ultimo and bk else broot / "original")
    if not src.exists():
        sys.exit("Nenhum backup encontrado.")
    for f in src.rglob("*"):
        if f.is_file():
            dst = proj / f.relative_to(src)
            shutil.copy2(f, dst)
    print(f"Restaurado de {src}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("listar")
    p.add_argument("-n", type=int, default=15)
    p.set_defaults(fn=cmd_listar)
    p = sub.add_parser("exportar")
    p.add_argument("--projeto", required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_exportar)
    p = sub.add_parser("dividir")
    p.add_argument("--projeto", required=True)
    p.add_argument("--clipe", type=int, help="nº do clipe na ordem da timeline (padrão 1)")
    p.add_argument("--cortes", help="tempos de corte em segundos da MÍDIA, ex. 9.88,17.2 (sem isso, detecta)")
    p.add_argument("--limiar", type=float, default=0.1)
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_dividir)
    p = sub.add_parser("aplicar")
    p.add_argument("--projeto", required=True)
    p.add_argument("--plan", required=True)
    p.add_argument("--modo", choices=["modular", "simples"], default="modular")
    p.add_argument("--camadas", choices=["plano", "cena"], default="plano",
                   help="camadas de ajuste por plano (padrão) ou uma por cena")
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_aplicar)
    p = sub.add_parser("restaurar")
    p.add_argument("--projeto", required=True)
    p.add_argument("--ultimo", action="store_true", help="volta o backup mais recente em vez do original")
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_restaurar)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
