"""Dispatch installed scripts with a scoped runtime PATH; never perform browser automation."""
import argparse,sys
from pathlib import Path
from common import home,environment,run

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('tool',choices=('ffmpeg','guoshen','markdown','draft'));p.add_argument('arguments',nargs=argparse.REMAINDER);a=p.parse_args()
    if a.tool=='draft':
        py=home()/'runtimes/media-ops-python'/('Scripts/python.exe' if sys.platform=='win32' else 'bin/python')
        command=[str(py),str(Path(__file__).with_name('jianying_draft.py')),*a.arguments]
    elif a.tool in ('ffmpeg','guoshen'):
        if not a.arguments:raise SystemExit('需要脚本名称和参数')
        name=a.arguments[0]
        if Path(name).name!=name or not name.endswith('.py'):raise SystemExit('只接受已安装脚本basename.py')
        path=home()/'skills'/('ffmpeg-skill' if a.tool=='ffmpeg' else 'guoshen')/'scripts'/name
        if not path.is_file():raise SystemExit('脚本不存在：'+str(path))
        python=home()/'runtimes/media-ops-python'/('Scripts/python.exe' if sys.platform=='win32' else 'bin/python')
        command=[str(python) if python.is_file() else sys.executable,str(path),*a.arguments[1:]]
    else:
        from common import binary
        command=[binary('bun'),str(home()/'skills/baoyu-markdown-to-html/scripts/main.ts'),*a.arguments]
        if '--no-mermaid' not in command:command+=['--no-mermaid']
    try:run(command,timeout=7200)
    except Exception as e:raise SystemExit(str(e))
if __name__=='__main__':main()
