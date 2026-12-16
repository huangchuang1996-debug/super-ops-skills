"""CinemaColorist — linha de comando.

  analisar  <imagens...> [--log slog3] [--out DIR]          leitura técnica + imagem de scopes
  lut       --ref REF [--source MEU] [--strength 0.8]       LUT .cube a partir de frame de referência
            [--preset NOME | --look look.json] [--log X]
            [--preview FRAME] [--size 33] [--name N] --out DIR
  presets                                                   lista os looks prontos
  frames    --shots shots.json                              extrai frames (Premiere/CapCut) com ffmpeg
  plano     --shots shots.json --config grade.json --out DIR  plano cena a cena + LUTs + prévias

Rodar sempre com:  uv run --project <SKILL> python <SKILL>/scripts/colorist.py ...
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SKILL = HERE.parent
LOOKS = SKILL / "assets" / "looks"

from cc_analyze import report_text, scopes_image, stats  # noqa: E402
from cc_core import (apply_look, extract_frame, jdump, jload, load_image, log_to_rec709, save_image,  # noqa: E402
                     side_by_side)
from cc_look import export_luts, fit_look, normalize_look  # noqa: E402


def cmd_analisar(a):
    out = Path(a.out) if a.out else None
    allst = {}
    for p in a.imagens:
        rgb = load_image(p, max_w=960)
        if a.log != "none":
            rgb = log_to_rec709(rgb, a.log)
        st = stats(rgb)
        allst[p] = st
        print(report_text(st, Path(p).name))
        if out:
            stem = Path(p).stem
            scopes_image(rgb, out / f"{stem}_scopes.jpg")
            print(f"  scopes: {out / (stem + '_scopes.jpg')}")
        print()
    if out:
        jdump(allst, out / "analise.json")
        print(f"JSON completo: {out / 'analise.json'}")


def _resolve_look_arg(name):
    p = Path(name)
    if p.exists():
        return jload(p)
    cand = LOOKS / f"{name}.json"
    if cand.exists():
        return jload(cand)
    raise SystemExit(f"look/preset não encontrado: {name} (veja: colorist.py presets)")


def cmd_lut(a):
    out = Path(a.out)
    src = load_image(a.source, max_w=640) if a.source else None
    if src is not None and a.log != "none":
        src = log_to_rec709(src, a.log)
    if a.preset or a.look:
        look = normalize_look(_resolve_look_arg(a.preset or a.look))
        if a.name:
            look["name"] = a.name
        ref_st = None
    else:
        if not a.ref:
            raise SystemExit("informe --ref (frame de referência) ou --preset/--look")
        ref = load_image(a.ref, max_w=640)
        look, ref_st, _ = fit_look(ref, src, strength=a.strength, skin_protect=a.skin, name=a.name or Path(a.ref).stem)
        print(report_text(ref_st, f"Referência {Path(a.ref).name}"))
    base = a.base or (a.name or (Path(a.ref).stem if a.ref else "look")).replace(" ", "_")
    res = export_luts(look, out, base, size=a.size, input_log=a.log if a.log != "none" else None,
                      tags=("FULL", "CONTRASTE", "SMH", "SATURACAO", "HSL", "CURVA"))
    jdump(look, out / f"{base}_look.json")
    print("\nParâmetros do look (por nó):")
    print(json.dumps({k: look[k] for k in ("contrast", "shadows", "midtones", "highlights", "saturation", "hsl")},
                     ensure_ascii=False))
    if "verificacao" in look:
        v = look["verificacao"]
        print(f"\nVerificação (semelhança de conteúdo {v['semelhanca_conteudo']}: 1 = mesmo conteúdo, 0 = diferente)")
        print(f"  {'':12s}{'preto':>7s}{'teto':>7s}{'meio':>7s}{'iqr':>7s}{'croma':>8s}   cast altas (R-Y,G-Y,B-Y)")
        for k in ("referencia", "origem", "alvo", "resultado"):
            r = v[k]
            print(f"  {k:12s}{r['preto_IRE']:7.1f}{r['teto_IRE']:7.1f}{r['meio_IRE']:7.1f}{r['contraste_iqr']:7.3f}"
                  f"{r['croma']:8.4f}   {r.get('cast_altas')}")
    print("\nLUTs gerados:")
    for k, v in res.items():
        ok = "OK" if v["validacao"]["ok"] else "PROBLEMA " + "; ".join(v["validacao"]["problemas"])
        print(f"  {k:10s} {v['path']}  [{ok}]")
    for pv in (a.preview or []):
        img = load_image(pv, max_w=900)
        if a.log != "none":
            img = log_to_rec709(img, a.log)
        after = apply_look(img, look)
        sb = side_by_side(img, after)
        dst = out / f"{base}_preview_{Path(pv).stem}.jpg"
        save_image(sb, dst)
        print(f"  prévia: {dst}")
    if a.ref:
        save_image(load_image(a.ref, max_w=900), out / f"{base}_referencia.jpg")


def cmd_presets(_a):
    for p in sorted(LOOKS.glob("*.json")):
        d = jload(p)
        print(f"{p.stem:28s} {d.get('descricao', '')}")


def cmd_frames(a):
    doc = jload(a.shots)
    base = Path(a.shots).resolve().parent
    fdir = base / "frames"
    n = 0
    for s in doc["shots"]:
        if s.get("frame") and (base / s["frame"]).exists() and not a.force:
            continue
        t = s.get("source_seconds")
        if t is None or not s.get("media"):
            print(f"  sem mídia/tempo: {s['id']}")
            continue
        dst = fdir / f"{s['id']}.png"
        if extract_frame(s["media"], float(t), str(dst)):
            s["frame"] = str(dst.relative_to(base)).replace("\\", "/")
            n += 1
        else:
            print(f"  falhou: {s['id']} ({s['media']} @ {t:.2f}s)")
    jdump(doc, a.shots)
    print(f"{n} frames extraídos em {fdir}")


def cmd_plano(a):
    from cc_plan import build_plan
    doc = jload(a.shots)
    doc["_base_dir"] = str(Path(a.shots).resolve().parent)
    cfg = jload(a.config) if a.config else {}
    plan = build_plan(doc, cfg, a.out)
    print(f"Plano: {Path(a.out) / 'plan.json'}  ({len(plan['scenes'])} cenas, {len(plan['shots'])} planos)")
    for sc in plan["scenes"]:
        print(f"  CENA {sc['id']} {sc['nome']}: {len(sc['shots'])} planos, âncora {sc['anchor']}, look '{sc['look']['name']}'")
        bad = [k for k, v in sc["validacao_luts"].items() if not v["ok"]]
        if bad:
            print(f"    ATENÇÃO LUTs com problema: {bad}")
    print(f"Prévia (antes/depois de todos os planos): {plan['previews']['contact_sheet']}")


def main():
    ap = argparse.ArgumentParser(description="CinemaColorist")
    sub = ap.add_subparsers(dest="cmd", required=True)
    logs = ["none", "slog3", "vlog", "logc3", "clog3", "applelog", "bmdfilm5"]
    p = sub.add_parser("analisar")
    p.add_argument("imagens", nargs="+")
    p.add_argument("--log", default="none", choices=logs)
    p.add_argument("--out")
    p.set_defaults(fn=cmd_analisar)
    p = sub.add_parser("lut")
    p.add_argument("--ref")
    p.add_argument("--source")
    p.add_argument("--preset")
    p.add_argument("--look")
    p.add_argument("--strength", type=float, default=0.8)
    p.add_argument("--skin", type=float, default=0.6)
    p.add_argument("--size", type=int, default=33, choices=[17, 33, 65])
    p.add_argument("--log", default="none", choices=logs)
    p.add_argument("--name")
    p.add_argument("--base")
    p.add_argument("--preview", nargs="*")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_lut)
    p = sub.add_parser("presets")
    p.set_defaults(fn=cmd_presets)
    p = sub.add_parser("frames")
    p.add_argument("--shots", required=True)
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_frames)
    p = sub.add_parser("plano")
    p.add_argument("--shots", required=True)
    p.add_argument("--config")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_plano)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
