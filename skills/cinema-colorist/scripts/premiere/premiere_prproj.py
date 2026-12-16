"""Grava a cor direto no projeto do Premiere (.prproj = XML gzip), sem etapa manual.

Por que assim: no Premiere 2026 a API ExtendScript/QE não adiciona efeitos (addVideoEffect -> false) e não
aponta LUT. O .prproj é XML: a skill clona um Lumetri da biblioteca de predefinições do próprio Premiere
("Lumetri Presets.prfpset", preset com só Input LUT), esvazia o Blob interno (o Premiere o reconstrói dos
parâmetros — as predefinições neutras já vêm com Blob vazio), aponta o Input LUT para o nosso .cube e nomeia
cada instância pela função. Resultado por clipe (como os nós do Resolve):
    CC 1 CORRECAO  (Log->709 + exposição + balanço do plano: LUT NORM)
    CC 2 CONTRASTE | CC 3 SOMBRAS-MEIOS-ALTAS | CC 4 SATURACAO | CC 5 HSL | CC 6 LOOK (curva)
Sliders ficam zerados para ajuste fino. Sempre grava numa CÓPIA do projeto.

  aplicar --projeto ORIGEM.prproj --plan plan.json --out COPIA.prproj [--modo modular|simples]
"""
from __future__ import annotations

import argparse
import base64
import gzip
import json
import re
import sys
from pathlib import Path

TEMPLATE_INDEX = 319  # posição do molde no Premiere 2026; nas outras versões o molde é achado pelo conteúdo
P_BLOB, P_INLUT_PATH, P_INLUT_SEL, P_LOOK_SEL = 0, 4, 6, 30


def find_presets() -> Path:
    """Biblioteca 'Lumetri Presets.prfpset' do Premiere instalado (versão mais nova; Windows ou macOS)."""
    import glob
    pats = [r"C:\Program Files\Adobe\Adobe Premiere Pro*\LocalizedPresets\*\Effect Presets\Lumetri Presets.prfpset",
            "/Applications/Adobe Premiere Pro*/Adobe Premiere Pro*.app/Contents/LocalizedPresets/*/Effect Presets/Lumetri Presets.prfpset",
            "/Applications/Adobe Premiere Pro*/Adobe Premiere Pro*.app/Contents/Settings/LocalizedPresets/*/Effect Presets/Lumetri Presets.prfpset"]
    found = [p for pat in pats for p in glob.glob(pat)]
    if not found:
        raise SystemExit("Não achei 'Lumetri Presets.prfpset' do Premiere (passe --presets com o caminho).")
    en = [p for p in found if "en_US" in p] or found
    return Path(sorted(en)[-1])

MODULAR = [("NORM", "CC 1 CORRECAO"), ("CONTRASTE", "CC 2 CONTRASTE"), ("SMH", "CC 3 SOMBRAS-MEIOS-ALTAS"),
           ("SATURACAO", "CC 4 SATURACAO"), ("HSL", "CC 5 HSL"), ("CURVA", "CC 6 LOOK")]
SIMPLES = [("NORM", "CC 1 CORRECAO"), ("FULL", "CC 2 LOOK")]


def obj_block(xml: str, oid: str) -> tuple[int, int]:
    m = re.search(r'\n\t<(\w+) ObjectID="%s"[ >]' % re.escape(oid), xml)
    if not m:
        raise KeyError(oid)
    tag = m.group(1)
    end = xml.index("\n\t</%s>" % tag, m.start()) + len("\n\t</%s>" % tag)
    return m.start() + 1, end


def _load_comp(presets_xml: str, oid: str):
    a, b = obj_block(presets_xml, oid)
    comp = presets_xml[a:b]
    params = re.findall(r'<Param Index="(\d+)" ObjectRef="(\d+)"/>', comp)
    blocks = {}
    for idx, ref in params:
        pa, pb = obj_block(presets_xml, ref)
        blocks[int(idx)] = (ref, presets_xml[pa:pb])
    return comp, blocks


def _kf(block: str) -> str:
    m = re.search(r"<StartKeyframe>([^<]*)</StartKeyframe>", block)
    return m.group(1).split(",")[1] if m else ""


def _is_template(comp: str, blocks: dict) -> bool:
    """Molde = Lumetri com só Input LUT personalizado (seletor 1), sem look criativo."""
    return ("<MatchName>AE.ADBE Lumetri</MatchName>" in comp and P_INLUT_SEL in blocks and P_LOOK_SEL in blocks
            and _kf(blocks[P_INLUT_SEL][1]) == "1" and _kf(blocks[P_LOOK_SEL][1]) == "0")


def lumetri_template(presets_xml: str, index: int = TEMPLATE_INDEX):
    comps = [m.group(1) for m in re.finditer(r'\n\t<VideoFilterComponent ObjectID="(\d+)"', presets_xml)]
    order = ([comps[index]] if index < len(comps) else []) + comps
    for oid in order:
        comp, blocks = _load_comp(presets_xml, oid)
        if _is_template(comp, blocks):
            return oid, comp, blocks
    raise SystemExit("Não achei um Lumetri-molde (só Input LUT) na biblioteca de predefinições do Premiere.")


def utf16_path(p: str) -> str:
    return base64.b64encode(p.encode("utf-16-le") + b"\x00\x00").decode("ascii")


def set_skv(block: str, b64: str) -> str:
    return re.sub(r"(<StartKeyframeValue[^>]*>)[^<]*(</StartKeyframeValue>)", lambda m: m.group(1) + b64 + m.group(2),
                  block, count=1)


def set_kf_value(block: str, value: str) -> str:
    def rep(m):
        parts = m.group(2).split(",")
        parts[1] = value
        return m.group(1) + ",".join(parts) + m.group(3)
    return re.sub(r"(<StartKeyframe>)([^<]*)(</StartKeyframe>)", rep, block, count=1)


def build_lumetri(tpl, next_id: int, name: str, lut_path: str | None):
    """Devolve (texto dos objetos, id do componente, próximo id livre)."""
    oid, comp, blocks = tpl
    remap = {oid: str(next_id)}
    next_id += 1
    for idx in sorted(blocks):
        remap[blocks[idx][0]] = str(next_id)
        next_id += 1
    out = []
    comp2 = comp.replace('ObjectID="%s"' % oid, 'ObjectID="%s"' % remap[oid])
    comp2 = re.sub(r'(<Param Index="\d+" ObjectRef=")(\d+)("/>)', lambda m: m.group(1) + remap[m.group(2)] + m.group(3), comp2)
    comp2 = re.sub(r"<InstanceName>[^<]*</InstanceName>", "<InstanceName>%s</InstanceName>" % name, comp2, count=1)
    out.append(comp2)
    for idx in sorted(blocks):
        ref, blk = blocks[idx]
        blk = blk.replace('ObjectID="%s"' % ref, 'ObjectID="%s"' % remap[ref], 1)
        if idx == P_BLOB:
            blk = set_skv(blk, "")  # Blob vazio: o Premiere reconstrói a partir dos parâmetros
        elif idx == P_INLUT_PATH:
            blk = set_skv(blk, utf16_path(lut_path) if lut_path else "/v4=")
        elif idx == P_INLUT_SEL:
            blk = set_kf_value(blk, "1" if lut_path else "0")
        out.append(blk)
    return "\n".join(out), remap[oid], next_id


def track_item_chains(xml: str) -> dict:
    """Node ID do clipe na timeline (o nodeId do ExtendScript, em decimal) -> ObjectID da cadeia de efeitos."""
    res = {}
    for m in re.finditer(r'\n\t<VideoClipTrackItem ObjectID="\d+".*?\n\t</VideoClipTrackItem>', xml, re.S):
        blk = m.group(0)
        ch = re.search(r'<Components ObjectRef="(\d+)"/>', blk)
        nid = re.search(r"<ID>(\d+)</ID>", blk)
        if ch and nid:
            res[int(nid.group(1))] = ch.group(1)
    return res


def add_to_chain(xml: str, chain_id: str, comp_ids: list) -> str:
    a, b = obj_block(xml, chain_id)
    blk = xml[a:b]
    if "<VideoComponentChain" not in blk:
        raise SystemExit(f"objeto {chain_id} não é cadeia de vídeo")
    m = re.search(r"<Components Version=\"1\">(.*?)</Components>", blk, re.S)
    if m:
        n = len(re.findall(r"<Component Index=", m.group(1)))
        add = "".join('\n\t\t\t\t<Component Index="%d" ObjectRef="%s"/>' % (n + i, c) for i, c in enumerate(comp_ids))
        blk = blk[:m.end(1)] + add + "\n\t\t\t" + blk[m.end(1):]
    else:
        lines = "".join('\n\t\t\t\t<Component Index="%d" ObjectRef="%s"/>' % (i, c) for i, c in enumerate(comp_ids))
        blk = blk.replace('<ComponentChain Version="3">',
                          '<ComponentChain Version="3">\n\t\t\t<Components Version="1">%s\n\t\t\t</Components>' % lines, 1)
    return xml[:a] + blk + xml[b:]


def aplicar(projeto: Path, plan: dict, out: Path, modo: str = "modular", presets: Path | None = None) -> dict:
    raw = projeto.read_bytes()
    xml = gzip.decompress(raw).decode("utf-8") if raw[:2] == b"\x1f\x8b" else raw.decode("utf-8")
    tpl = lumetri_template((presets or find_presets()).read_text(encoding="utf-8"))
    next_id = max(int(x) for x in re.findall(r'ObjectID="(\d+)"', xml)) + 1
    chains = track_item_chains(xml)
    scenes = {s["id"]: s for s in plan["scenes"]}
    funcs = MODULAR if modo == "modular" else SIMPLES
    novos, rel = [], {"aplicados": [], "nao_encontrados": []}
    for sh in plan["shots"]:
        nid = int(str(sh.get("uid", "0")), 16)
        chain = chains.get(nid)
        if not chain:
            rel["nao_encontrados"].append(sh["id"])
            continue
        sc = scenes[sh["cena"]]
        ids = []
        for tag, nome in funcs:
            lut = sh["luts"]["NORM"] if tag == "NORM" else sc["luts"][tag]
            txt, cid, next_id = build_lumetri(tpl, next_id, nome, str(Path(lut).resolve()))
            novos.append(txt)
            ids.append(cid)
        xml = add_to_chain(xml, chain, ids)
        rel["aplicados"].append(sh["id"])
    fim = xml.rindex("</PremiereData>")
    xml = xml[:fim] + "\n".join(novos) + "\n" + xml[fim:]
    out.write_bytes(gzip.compress(xml.encode("utf-8")))
    rel["arquivo"] = str(out)
    rel["efeitos_por_clipe"] = [n for _, n in funcs]
    return rel


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("aplicar")
    p.add_argument("--projeto", required=True)
    p.add_argument("--plan", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--modo", choices=["modular", "simples"], default="modular")
    p.add_argument("--presets", help="caminho do Lumetri Presets.prfpset (padrão: acha no Premiere instalado)")
    a = ap.parse_args()
    rel = aplicar(Path(a.projeto), json.load(open(a.plan, encoding="utf-8")), Path(a.out), a.modo,
                  Path(a.presets) if a.presets else None)
    print(json.dumps(rel, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
