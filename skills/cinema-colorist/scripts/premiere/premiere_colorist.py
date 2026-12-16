"""Instala o painel CinemaColorist no Premiere Pro (CEP).

  instalar [--assinar] [--debug-mode]
      copia o painel para %APPDATA%/Adobe/CEP/extensions/CinemaColorist.
      --assinar   assina com certificado próprio (ZXPSignCmd oficial da Adobe em <skill>/tools/).
                  NECESSÁRIO no Premiere 2026 (26.0.2): ele ignora o PlayerDebugMode e recusa painel não
                  assinado ("Signature verification failed" em %TEMP%\\CEP12-PPRO.log).
                  Só baixe o ZXPSignCmd com o OK da pessoa (github.com/Adobe-CEP/CEP-Resources,
                  ZXPSignCMD/4.1.103/win64/ZXPSignCmd.exe). Sem -tsa: o servidor de timestamp derruba a ferramenta.
      --debug-mode grava PlayerDebugMode=1 (HKCU, CSXS 9-12) — versões antigas. Só com o OK da pessoa.
  remover                   remove o painel
No Windows, rode FORA do sandbox (a pasta nova em AppData pode ficar invisível para o Premiere).
Depois: reinicie o Premiere > Janela > Extensões > CinemaColorist.
"""
from __future__ import annotations

import argparse
import os
import secrets
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent.parent
TOOLS = SKILL / "tools"
DEST = Path(os.environ.get("APPDATA", Path.home())) / "Adobe" / "CEP" / "extensions" / "CinemaColorist"


def stage() -> Path:
    st = TOOLS / "stage_cinemacolorist"
    if st.exists():
        shutil.rmtree(st)
    (st / "CSXS").mkdir(parents=True)
    shutil.copy2(HERE / "cep" / "CSXS" / "manifest.xml", st / "CSXS" / "manifest.xml")
    shutil.copy2(HERE / "cep" / "index.html", st / "index.html")
    shutil.copy2(HERE / "cinema_colorist.jsx", st / "cinema_colorist.jsx")
    return st


def sign(st: Path) -> Path:
    exe = TOOLS / "ZXPSignCmd.exe"
    if not exe.exists():
        sys.exit(f"ZXPSignCmd não encontrado em {exe} (baixe com o OK da pessoa — ver docstring)")
    pw_file, cert = TOOLS / "cert_senha.txt", TOOLS / "cinemacolorist_cert.p12"
    if not pw_file.exists():
        pw_file.write_text(secrets.token_urlsafe(18), encoding="ascii")
    pw = pw_file.read_text(encoding="ascii").strip()
    if not cert.exists():
        subprocess.run([str(exe), "-selfSignedCert", "BR", "SP", "CinemaColorist", "CinemaColorist", pw, str(cert),
                        "-validityDays", "3650"], check=True)
    zxp = TOOLS / "CinemaColorist.zxp"
    if zxp.exists():
        zxp.unlink()
    subprocess.run([str(exe), "-sign", str(st), str(zxp), str(cert), pw], check=True)
    r = subprocess.run([str(exe), "-verify", str(zxp)], capture_output=True, text=True)
    if "verified successfully" not in (r.stdout or ""):
        sys.exit("assinatura não verificou: " + (r.stdout or "") + (r.stderr or ""))
    return zxp


def cmd_instalar(a):
    if DEST.exists():
        shutil.rmtree(DEST)
    st = stage()
    if a.assinar:
        zxp = sign(st)
        with zipfile.ZipFile(zxp) as z:
            z.extractall(DEST)
        print(f"Painel ASSINADO instalado em {DEST}")
    else:
        shutil.copytree(st, DEST)
        print(f"Painel (sem assinatura) copiado para {DEST}")
    if a.debug_mode:
        if not sys.platform.startswith("win"):
            print("macOS: rode  defaults write com.adobe.CSXS.12 PlayerDebugMode 1  (e 11, 10, 9)")
        else:
            for v in (9, 10, 11, 12):
                subprocess.run(["reg", "add", f"HKCU\\Software\\Adobe\\CSXS.{v}", "/v", "PlayerDebugMode", "/t", "REG_SZ",
                                "/d", "1", "/f"], capture_output=True)
            print("PlayerDebugMode=1 gravado (CSXS 9-12).")
    print("Reinicie o Premiere e abra Janela > Extensões > CinemaColorist.")


ACOES = ("exportar", "aplicar", "diagnostico", "salvar", "info", "reabrir", "recarregar", "estudo", "abrir_cor", "verificar")


def premiere_exec(work: Path, acao: str, timeout: float = 120.0) -> str:
    """Pede ao painel (modo automático) uma das AÇÕES fixas acima: grava o nome em <work>/_cc_cmd.txt e espera
    <work>/_cc_out.txt. O painel não executa código arbitrário. Precisa estar aberto com essa pasta no campo."""
    import time
    if acao not in ACOES:
        raise SystemExit(f"ação inválida: {acao} (válidas: {', '.join(ACOES)})")
    cmd, out = work / "_cc_cmd.txt", work / "_cc_out.txt"
    if out.exists():
        out.unlink()
    tmp = work / "_cc_cmd.tmp"
    tmp.write_text(acao, encoding="ascii")
    os.replace(tmp, cmd)
    t0 = time.time()
    while time.time() - t0 < timeout:
        if out.exists() and not cmd.exists():
            time.sleep(0.2)
            return out.read_text(encoding="utf-8", errors="replace")
        time.sleep(0.3)
    if cmd.exists():
        cmd.unlink()
    raise SystemExit("o painel não respondeu (Premiere aberto? painel CinemaColorist aberto com a pasta certa?)")


def cmd_acao(a):
    print(premiere_exec(Path(a.work), a.acao, a.timeout))


def cmd_remover(_a):
    if DEST.exists():
        shutil.rmtree(DEST)
    print("Painel removido.")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("instalar")
    p.add_argument("--assinar", action="store_true")
    p.add_argument("--debug-mode", action="store_true")
    p.set_defaults(fn=cmd_instalar)
    sub.add_parser("remover").set_defaults(fn=cmd_remover)
    p = sub.add_parser("acao", help="pede ao painel uma ação fixa (modo automático, sem clique no Premiere)")
    p.add_argument("acao", choices=ACOES)
    p.add_argument("--work", required=True)
    p.add_argument("--timeout", type=float, default=120.0)
    p.set_defaults(fn=cmd_acao)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
