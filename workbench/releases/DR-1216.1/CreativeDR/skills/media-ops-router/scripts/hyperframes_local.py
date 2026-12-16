#!/usr/bin/env python3
"""Run the pinned HyperFrames CLI for local production, without account or feedback calls."""
import os
from pathlib import Path
import subprocess
import sys
from common import binary as find_binary

ALLOWED={'render','lint','check','snapshot','info','timeline','compositions','keyframes','compare','doctor','docs','catalog','add'}

def build_command(args):
    if not args or args[0] not in ALLOWED:
        raise ValueError('仅支持本地制作命令：'+', '.join(sorted(ALLOWED))+'。云端、账号、feedback、capture与publish不属于此入口。')
    root=Path(os.environ.get('CODEX_HOME') or Path.home()/'.codex')
    binary=root/'runtimes/media-ops-node/node_modules/hyperframes/bin/hyperframes.mjs'
    if not binary.is_file():raise ValueError('固定HyperFrames运行时缺失，先核安装记录；不自动改用npx最新版。')
    return [find_binary('node'),str(binary),*args]

def main():
    if sys.argv[1:]==['--help']:
        print(__doc__+'\n命令：'+', '.join(sorted(ALLOWED)));return 0
    try:cmd=build_command(sys.argv[1:])
    except ValueError as e:print(str(e),file=sys.stderr);return 2
    env=os.environ.copy();env['HYPERFRAMES_NO_TELEMETRY']='1'
    env['HYPERFRAMES_RENDER_DETACHED']='0'
    # Reuse a browser executable, never the user's login profile. Avoid an implicit download.
    system_chrome=Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    if sys.platform=='win32':
        candidates=[Path(os.environ.get(key,''))/'Google/Chrome/Application/chrome.exe' for key in ('PROGRAMFILES','PROGRAMFILES(X86)','LOCALAPPDATA')]
        candidates += [Path(os.environ.get('PROGRAMFILES(X86)',''))/'Microsoft/Edge/Application/msedge.exe']
        system_chrome=next((p for p in candidates if p.is_file()),Path('chrome-not-found'))
    if not env.get('HYPERFRAMES_BROWSER_PATH') and not env.get('PRODUCER_HEADLESS_SHELL_PATH') and system_chrome.is_file():
        env['HYPERFRAMES_BROWSER_PATH']=str(system_chrome)
    return subprocess.run(cmd,env=env).returncode

if __name__=='__main__':raise SystemExit(main())
