"""Ponte DaVinci Resolve (scripting externo — Resolve STUDIO aberto, Preferences > System > General >
External scripting using = Local). No Resolve gratuito use os scripts Lua do menu
Workspace > Scripts > CC_0/CC_1/CC_2 na página Color (instalados por `instalar-menu`).

Comandos:
  status                                   produto, projeto, timeline, planos, nós do clipe atual
  capturar-modelo --out X.drx              salva a árvore de nós do clipe atual como modelo (.drx)
  exportar --out DIR [--template X.drx] [--tracks 1,2] [--sem-versao]
                                           aplica o modelo (em versão nova "CinemaColorist"), exporta 1 frame
                                           por plano e escreve DIR/shots.json (cenas pelos marcadores da timeline)
  aplicar --plan plan.json [--template X.drx]
                                           grava CDL por nó, LUTs (nós 11/12), grupos de cor por cena e cor de clipe
  instalar-menu                            copia os scripts Lua para o menu do Resolve e grava a config
Só biblioteca padrão — roda com qualquer Python 3.8+ (uv run --project <SKILL> python ...).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent.parent
DEFAULT_TEMPLATE = SKILL / "assets" / "templates" / "cinema_colorist_14nos.drx"
EXPECTED_LABELS = ["01 DENOISE", "02 CST ENTRADA", "03 EXPOSICAO", "04 BALANCO BRANCO", "05 CONTRASTE", "06 SOMBRAS",
                   "07 MEIO-TONS", "08 ALTAS LUZES", "09 SATURACAO", "10 PELE", "11 HSL", "12 LOOK LUT", "13 POLISH",
                   "14 CST SAIDA"]
VERSION_NAME = "CinemaColorist"


def _lut_root() -> Path:
    if sys.platform.startswith("win"):
        return Path(os.environ.get("PROGRAMDATA", r"C:\ProgramData")) / "Blackmagic Design" / "DaVinci Resolve" / "Support" / "LUT"
    if sys.platform == "darwin":
        return Path("/Library/Application Support/Blackmagic Design/DaVinci Resolve/LUT")
    return Path("/opt/resolve/LUT")


def get_resolve():
    if sys.platform.startswith("win"):
        api = Path(os.environ.get("PROGRAMDATA", r"C:\ProgramData")) / "Blackmagic Design" / "DaVinci Resolve" / "Support" / "Developer" / "Scripting"
        os.environ.setdefault("RESOLVE_SCRIPT_API", str(api))
        os.environ.setdefault("RESOLVE_SCRIPT_LIB", r"C:\Program Files\Blackmagic Design\DaVinci Resolve\fusionscript.dll")
    elif sys.platform == "darwin":
        os.environ.setdefault("RESOLVE_SCRIPT_API", "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting")
        os.environ.setdefault("RESOLVE_SCRIPT_LIB", "/Applications/DaVinci Resolve/DaVinci Resolve.app/Contents/Libraries/Fusion/fusionscript.so")
    sys.path.append(str(Path(os.environ["RESOLVE_SCRIPT_API"]) / "Modules"))
    import DaVinciResolveScript as dvr  # noqa
    r = dvr.scriptapp("Resolve")
    if r is None:
        sys.exit("ERRO: não conectou ao Resolve. Ele está aberto? Scripting externo só existe no Resolve STUDIO "
                 "(Preferences > System > General > External scripting using: Local). No Resolve gratuito use o menu "
                 "Workspace > Scripts > CC_* na página Color (comando `instalar-menu`).")
    return r


def ctx():
    r = get_resolve()
    pm = r.GetProjectManager()
    proj = pm.GetCurrentProject()
    if not proj:
        sys.exit("ERRO: nenhum projeto aberto no Resolve")
    tl = proj.GetCurrentTimeline()
    if not tl:
        sys.exit("ERRO: nenhuma timeline ativa")
    return r, proj, tl


def video_items(tl, tracks=None):
    out = []
    n = tl.GetTrackCount("video")
    for t in range(1, n + 1):
        if tracks and t not in tracks:
            continue
        for it in tl.GetItemListInTrack("video", t) or []:
            out.append((t, it))
    out.sort(key=lambda x: (x[1].GetStart(), x[0]))
    return out


def frame_to_tc(frame: int, fps: float) -> str:
    f = int(round(fps))
    h, rem = divmod(int(frame), 3600 * f)
    m, rem = divmod(rem, 60 * f)
    s, fr = divmod(rem, f)
    return f"{h:02d}:{m:02d}:{s:02d}:{fr:02d}"


LABEL_NAMES = [("DENOIS", "01"), ("RUIDO", "01"), ("EXPOS", "03"), ("BALAN", "04"), ("WB", "04"),
               ("CONTRAST", "05"), ("SOMBRA", "06"), ("MEIO", "07"), ("ALTA", "08"), ("SATURA", "09"),
               ("PELE", "10"), ("SKIN", "10"), ("HSL", "11"), ("LOOK", "12"), ("LUT", "12"), ("POLISH", "13")]


def label_key(lab: str):
    """Número do nó pelo rótulo: '05 CONTRASTE', 'CONTRASTE' ou 'CST ENTRADA'/'CST SAIDA'."""
    u = (lab or "").strip().upper()
    mm = re.match(r"^(\d{1,2})", u)
    if mm:
        return f"{int(mm.group(1)):02d}"
    if "CST" in u:
        if "ENTR" in u or "IN" in u:
            return "02"
        if "SA" in u or "OUT" in u:
            return "14"
    for k, v in LABEL_NAMES:
        if k in u:
            return v
    return None


def node_map(graph) -> dict:
    m = {}
    n = graph.GetNumNodes() or 0
    for i in range(1, n + 1):
        k = label_key(graph.GetNodeLabel(i) or "")
        if k and k not in m:
            m[k] = i
    if len(m) < 10 and n == 14:  # sem rótulos reconhecíveis: ordem do modelo
        m = {f"{i:02d}": i for i in range(1, 15)}
    return m


def ensure_version(item):
    try:
        names = item.GetVersionNameList(0) or []
        if VERSION_NAME not in names:
            item.AddVersion(VERSION_NAME, 0)
        item.LoadVersionByName(VERSION_NAME, 0)
    except Exception as e:  # noqa
        print(f"  aviso: não criou versão local ({e})")


def scene_markers(tl):
    start = tl.GetStartFrame()
    marks = []
    for off, info in sorted((tl.GetMarkers() or {}).items()):
        marks.append((start + int(off), info.get("name") or info.get("note") or f"Cena {len(marks) + 1}"))
    return marks


# --------------------------------------------------------------------------- comandos

def cmd_status(a):
    r, proj, tl = ctx()
    print(f"{r.GetProductName()} {r.GetVersionString()} | projeto: {proj.GetName()} | timeline: {tl.GetName()}")
    print(f"fps {tl.GetSetting('timelineFrameRate')} | colorScience {proj.GetSetting('colorScienceMode')} | trilhas de vídeo {tl.GetTrackCount('video')}")
    items = video_items(tl)
    print(f"{len(items)} planos de vídeo; marcadores (cenas): {[n for _, n in scene_markers(tl)]}")
    cur = tl.GetCurrentVideoItem()
    if cur:
        g = cur.GetNodeGraph()
        labs = [g.GetNodeLabel(i) for i in range(1, g.GetNumNodes() + 1)]
        print(f"clipe atual '{cur.GetName()}': {g.GetNumNodes()} nós -> {labs}")
    print(f"modelo .drx: {'OK ' + str(DEFAULT_TEMPLATE) if DEFAULT_TEMPLATE.exists() else 'ainda não capturado'}")


def cmd_capturar(a):
    r, proj, tl = ctx()
    r.OpenPage("color")
    cur = tl.GetCurrentVideoItem()
    g = cur.GetNodeGraph()
    labs = [(g.GetNodeLabel(i) or "") for i in range(1, g.GetNumNodes() + 1)]
    m = node_map(g)
    missing = [l for l in EXPECTED_LABELS if l[:2] not in m]
    if missing:
        print(f"aviso: faltam nós rotulados: {missing}")
    still = tl.GrabStill()
    if not still:
        sys.exit("ERRO: GrabStill falhou (abra a página Color com um clipe selecionado)")
    album = proj.GetGallery().GetCurrentStillAlbum()
    out = Path(a.out or DEFAULT_TEMPLATE)
    out.parent.mkdir(parents=True, exist_ok=True)
    before = set(out.parent.glob("*.drx"))
    ok = album.ExportStills([still], str(out.parent), "cc_template", "drx")
    time.sleep(0.5)
    new = sorted(set(out.parent.glob("*.drx")) - before, key=lambda p: p.stat().st_mtime)
    if not ok or not new:
        sys.exit("ERRO: exportação do still .drx falhou")
    if out.exists():
        out.unlink()
    new[-1].rename(out)
    print(f"Modelo salvo: {out}  ({len(labs)} nós: {labs})")


def cmd_exportar(a):
    r, proj, tl = ctx()
    r.OpenPage("color")
    out = Path(a.out).resolve()
    (out / "frames").mkdir(parents=True, exist_ok=True)
    tracks = [int(t) for t in a.tracks.split(",")] if a.tracks else None
    template = Path(a.template).resolve() if a.template else (DEFAULT_TEMPLATE if DEFAULT_TEMPLATE.exists() else None)
    fps = float(tl.GetSetting("timelineFrameRate") or 24)
    marks = scene_markers(tl)
    shots = []
    for idx, (t, it) in enumerate(video_items(tl, tracks), start=1):
        sid = f"P{idx:03d}"
        if template:
            if not a.sem_versao:
                ensure_version(it)
            g = it.GetNodeGraph()
            if not g.ApplyGradeFromDRX(str(template), 0):
                print(f"  aviso: modelo não aplicado em {it.GetName()}")
        mid = (it.GetStart() + it.GetEnd()) // 2
        tl.SetCurrentTimecode(frame_to_tc(mid, fps))
        time.sleep(0.35)
        fpath = out / "frames" / f"{sid}.png"
        okf = proj.ExportCurrentFrameAsStill(str(fpath))
        scene = None
        for mf, name in marks:
            if mf <= it.GetStart() + 1:
                scene = name
        shots.append({"id": sid, "uid": it.GetUniqueId(), "name": it.GetName(), "index": idx, "track": t,
                      "start": it.GetStart(), "end": it.GetEnd(), "frame": f"frames/{sid}.png" if okf else None,
                      "marker_scene": scene})
        print(f"  {sid} V{t} {it.GetName()} [{it.GetStart()}-{it.GetEnd()}] frame={'ok' if okf else 'FALHOU'}")
    # marcadores viram números de cena na ordem
    names = []
    for s in shots:
        if s["marker_scene"] and s["marker_scene"] not in names:
            names.append(s["marker_scene"])
    for s in shots:
        s["scene"] = str(names.index(s["marker_scene"]) + 1) if s["marker_scene"] else None
    doc = {"source": "resolve", "project": proj.GetName(), "timeline": tl.GetName(), "fps": fps,
           "template": str(template) if template else None, "scene_names": names, "shots": shots}
    with open(out / "shots.json", "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
    print(f"{len(shots)} planos -> {out / 'shots.json'}")


def install_luts(plan) -> dict:
    proj_name = re.sub(r"[^\w\- ]", "_", plan.get("projeto", "projeto"))[:40]
    dst = _lut_root() / "CinemaColorist" / proj_name
    dst.mkdir(parents=True, exist_ok=True)
    mapping = {}
    for p in {v for sh in plan["shots"] for v in sh["resolve"]["luts"].values()}:
        q = dst / Path(p).name
        shutil.copy2(p, q)
        mapping[p] = str(q)
    return mapping


def cmd_aplicar(a):
    plan = json.load(open(a.plan, encoding="utf-8"))
    r, proj, tl = ctx()
    r.OpenPage("color")
    lut_map = install_luts(plan)
    proj.RefreshLUTList()
    template = Path(a.template).resolve() if a.template else (DEFAULT_TEMPLATE if DEFAULT_TEMPLATE.exists() else None)
    by_uid = {it.GetUniqueId(): it for _, it in video_items(tl)}
    scenes = {s["id"]: s for s in plan["scenes"]}
    groups = {g.GetName(): g for g in (proj.GetColorGroupsList() or [])}
    errors = 0
    for sh in plan["shots"]:
        it = by_uid.get(sh.get("uid"))
        if not it:
            print(f"  {sh['id']}: clipe não encontrado na timeline (uid {sh.get('uid')})")
            errors += 1
            continue
        g = it.GetNodeGraph()
        m = node_map(g)
        if len(m) < 10 and template:
            ensure_version(it)
            g.ApplyGradeFromDRX(str(template), 0)
            g = it.GetNodeGraph()
            m = node_map(g)
        if len(m) < 10:
            print(f"  {sh['id']}: árvore de nós sem rótulos (tem {g.GetNumNodes()} nós). Rode `capturar-modelo` primeiro.")
            errors += 1
            continue
        fails = []
        for key, c in sh["resolve"]["nodes"].items():
            idx = m.get(key)
            if not idx:
                fails.append(key)
                continue
            if not it.SetCDL({"NodeIndex": str(idx), **c}):
                fails.append(f"{key}:cdl")
        for key, p in sh["resolve"]["luts"].items():
            idx = m.get(key)
            lp = lut_map.get(p, p)
            if not idx or not g.SetLUT(idx, lp):
                rel = str(Path(lp).relative_to(_lut_root())) if str(lp).startswith(str(_lut_root())) else lp
                if not idx or not g.SetLUT(idx, rel):
                    fails.append(f"{key}:lut")
        sc = scenes[sh["cena"]]
        gname = f"CENA {int(sc['id']):02d} - {sc['nome']}" if sc["id"].isdigit() else f"CENA {sc['id']} - {sc['nome']}"
        if gname not in groups:
            grp = proj.AddColorGroup(gname)
            if grp:
                groups[gname] = grp
        if gname in groups:
            it.AssignToColorGroup(groups[gname])
        it.SetClipColor(sc.get("cor_clip_resolve", "Orange"))
        print(f"  {sh['id']} {sh['nome']}: {'OK' if not fails else 'falhas ' + str(fails)}")
        errors += bool(fails)
    print(f"Concluído: {len(plan['shots']) - errors}/{len(plan['shots'])} planos aplicados. LUTs em {_lut_root() / 'CinemaColorist'}")


def cmd_instalar_menu(a):
    appdata = Path(os.environ.get("APPDATA", Path.home()))
    if sys.platform.startswith("win"):
        dst = appdata / "Blackmagic Design" / "DaVinci Resolve" / "Support" / "Fusion" / "Scripts" / "Color"
    elif sys.platform == "darwin":
        dst = Path.home() / "Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Scripts/Color"
    else:
        dst = Path.home() / ".local/share/DaVinciResolve/Fusion/Scripts/Color"
    dst.mkdir(parents=True, exist_ok=True)
    # nomes sem espaço, direto em Scripts/Color: o Resolve gratuito 20.3 no Windows não executou os scripts
    # instalados em subpasta com espaço no nome; a versão antiga é removida
    old = dst / "CinemaColorist"
    if old.is_dir():
        shutil.rmtree(old, ignore_errors=True)
    work = Path(a.work).resolve() if a.work else Path.cwd()
    work.mkdir(parents=True, exist_ok=True)
    # O Lua do Resolve (gratuito 20.3, Windows) não enxergou %APPDATA%\CinemaColorist, mas lê e grava na pasta
    # de trabalho. Por isso: configuração embutida no próprio script, e modelo/log/plano na pasta de trabalho.
    tpl = Path(a.template).resolve() if a.template else work / "_modelo" / DEFAULT_TEMPLATE.name
    tpl.parent.mkdir(parents=True, exist_ok=True)
    if not tpl.exists() and DEFAULT_TEMPLATE.exists():
        shutil.copy2(DEFAULT_TEMPLATE, tpl)  # modelo já capturado antes: reaproveita

    def lua_str(s):  # ASCII puro: o Fusion no Windows não lê .lua com UTF-8 cru (acento quebra o script)
        out = []
        for byte in str(s).encode("utf-8"):
            ch = chr(byte)
            out.append("\\\\" if ch == "\\" else '\\"' if ch == '"' else ch if 32 <= byte < 127 else f"\\{byte:03d}")
        return '"' + "".join(out) + '"'
    cfg = (f"local CFG = {{ workdir = {lua_str(work)}, template = {lua_str(tpl)}, "
           f"lutroot = {lua_str(_lut_root())}, tracks = {lua_str(a.tracks or '')} }}")
    for f in HERE.glob("CC_*.lua"):
        src = f.read_text(encoding="ascii")
        marker = next((l for l in src.splitlines() if "@@CFG@@" in l), None)
        if marker is None:
            sys.exit(f"{f.name} sem o marcador @@CFG@@")
        (dst / f.name).write_text(src.replace(marker, cfg + "  -- gravado pelo instalar-menu"), encoding="ascii",
                                  newline="\n")
    print(f"Menu instalado em {dst}\nPasta de trabalho: {work}\nModelo de nós: {tpl} "
          f"({'já existe' if tpl.exists() else 'ainda não capturado'})\n"
          "No Resolve (página Color): Workspace > Scripts > CC_0 / CC_1 / CC_2 (reinicie o Resolve se não aparecer)")


def cmd_guardar_modelo(a):
    """Copia o modelo capturado na pasta de trabalho para a skill (reaproveitado em todos os projetos)."""
    src = Path(a.work).resolve() / "_modelo" / DEFAULT_TEMPLATE.name
    if not src.exists():
        sys.exit(f"modelo não encontrado em {src}")
    DEFAULT_TEMPLATE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, DEFAULT_TEMPLATE)
    print(f"Modelo guardado na skill: {DEFAULT_TEMPLATE} ({src.stat().st_size} bytes)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    p = sub.add_parser("capturar-modelo")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_capturar)
    p = sub.add_parser("exportar")
    p.add_argument("--out", required=True)
    p.add_argument("--template")
    p.add_argument("--tracks")
    p.add_argument("--sem-versao", action="store_true")
    p.set_defaults(fn=cmd_exportar)
    p = sub.add_parser("aplicar")
    p.add_argument("--plan", required=True)
    p.add_argument("--template")
    p.set_defaults(fn=cmd_aplicar)
    p = sub.add_parser("guardar-modelo")
    p.add_argument("--work", required=True)
    p.set_defaults(fn=cmd_guardar_modelo)
    p = sub.add_parser("instalar-menu")
    p.add_argument("--work")
    p.add_argument("--template")
    p.add_argument("--tracks")
    p.set_defaults(fn=cmd_instalar_menu)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
