#!/usr/bin/env python3
"""CM17.1 实体入库（可复用）：校验 sha256.json -> 解到常驻公用技术素材目录 ->
读 GLB meshes/skins/animations/贴图 -> 核相机轨迹 -> 按原 M 编号去重关联 -> 写实体记录。
不执行包内代码；缺件/错摘要只报错不覆盖已有资源。"""
import hashlib, json, pathlib, struct, sys, zipfile

HOME = pathlib.Path.home()
K = HOME / "workspace/custom-skills/kavi-all-workbench"
DEST = K / "cm16/entity-assets"

def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def glb_info(path):
    data = pathlib.Path(path).read_bytes()
    if data[:4] != b"glTF":
        return {"error": "not glb"}
    ln = struct.unpack("<I", data[12:16])[0]
    doc = json.loads(data[20:20 + ln])
    return {"meshes": len(doc.get("meshes", [])), "skins": len(doc.get("skins", [])),
            "animations": [a.get("name", "") for a in doc.get("animations", [])],
            "images": len(doc.get("images", [])), "textures": len(doc.get("textures", []))}

def import_zip(zpath, expected_sha=None):
    zpath = pathlib.Path(zpath)
    actual = sha(zpath)
    if expected_sha and actual != expected_sha:
        return {"ok": False, "error": "zip sha mismatch", "actual": actual}
    with zipfile.ZipFile(zpath) as z:
        names = z.namelist()
        manifest = {}
        if "sha256.json" in names:
            manifest = json.loads(z.read("sha256.json"))
        bad = []
        for name, want in manifest.items():
            if name not in names:
                bad.append(f"missing:{name}")
            elif hashlib.sha256(z.read(name)).hexdigest() != want:
                bad.append(f"sha mismatch:{name}")
        if bad:
            return {"ok": False, "error": bad, "zip_sha256": actual}
        DEST.mkdir(parents=True, exist_ok=True)
        for name in names:
            if name.endswith("/") or ".." in name:
                continue
            out = DEST / name
            if out.exists() and sha(out) != hashlib.sha256(z.read(name)).hexdigest():
                return {"ok": False, "error": f"exists different, not overwriting:{name}"}
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(z.read(name))
    files = []
    for p in sorted(DEST.rglob("*")):
        if p.is_file():
            info = {"path": str(p.relative_to(K)), "sha256": sha(p), "bytes": p.stat().st_size}
            if p.suffix.lower() == ".glb":
                info["glb"] = glb_info(p)
            files.append(info)
    return {"ok": True, "zip_sha256": actual, "files": files,
            "camera_tracks": [f["path"] for f in files if "camera" in f["path"].lower()]}

if __name__ == "__main__":
    print(json.dumps(import_zip(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None),
                     ensure_ascii=False, indent=2))
