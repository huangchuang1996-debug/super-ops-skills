"""Apply explicitly supplied translations to timed subtitles; fit provided local voice clips."""
import argparse,json,re,sys
from pathlib import Path
from common import read,write,run,probe,binary,fresh

def seconds(s):
    h,m,s=s.replace(',','.').split(':');return int(h)*3600+int(m)*60+float(s)
def stamp(t,sep=','):
    ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
    return f'{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}'
def parse(path):
    text=Path(path).read_text(encoding='utf-8-sig');rows=[]
    for block in re.split(r'\r?\n\s*\r?\n',text.strip()):
        lines=block.splitlines()
        for i,line in enumerate(lines):
            m=re.match(r'(\d+:\d+:\d+[,.]\d+)\s*-->\s*(\d+:\d+:\d+[,.]\d+)',line)
            if m:
                a,b=map(seconds,m.groups())
                if b<=a or a<0:raise ValueError('字幕时间范围无效')
                rows.append({'id':str(len(rows)+1),'start':a,'end':b,'text':'\n'.join(lines[i+1:])});break
    if not rows:raise ValueError('没有可解析字幕')
    for a,b in zip(rows,rows[1:]):
        if b['start']<a['end']:raise ValueError('字幕重叠，先核对时间轴')
    return rows
def translate(source,translations,out,width=24):
    rows=parse(source);mapping=read(translations)
    if set(mapping)!=set(r['id'] for r in rows):raise ValueError('翻译ID必须完整且一一对应；不自动漏句')
    out=fresh(out);srt=[];vtt=['WEBVTT\n'];ass=['[Script Info]','ScriptType: v4.00+','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: Default,Arial,28,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,0,2,30,30,30,1','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    for r in rows:
        if not isinstance(mapping[r['id']],str):raise ValueError('翻译值必须是文字')
        text=mapping[r['id']].strip()
        if not text:raise ValueError('翻译文字为空')
        # Prefer explicit translator line breaks; only wrap CJK-heavy unbroken lines.
        if '\n' not in text and len(re.findall(r'[\u4e00-\u9fff]',text))>len(text)/3:text='\n'.join(text[i:i+width] for i in range(0,len(text),width))
        r['translated_text']=text
        srt.append(f"{r['id']}\n{stamp(r['start'])} --> {stamp(r['end'])}\n{text}\n")
        vtt.append(f"{stamp(r['start'],'.')} --> {stamp(r['end'],'.')}\n{text}\n")
        def ass_time(t):
            cs=round(t*100);h,cs=divmod(cs,360000);m,cs=divmod(cs,6000);s,cs=divmod(cs,100)
            return f'{h}:{m:02d}:{s:02d}.{cs:02d}'
        safe=text.replace('\\','\\\\').replace('{','\\{').replace('}','\\}').replace('\n',r'\N')
        ass.append(f"Dialogue: 0,{ass_time(r['start'])},{ass_time(r['end'])},Default,,0,0,0,,{safe}")
    for ext,content in [('srt','\n'.join(srt)),('vtt','\n'.join(vtt)),('ass','\n'.join(ass))]:(out/('subtitles.'+ext)).write_text(content,encoding='utf-8')
    write(out/'segments.json',rows);return rows
def dub(manifest,out):
    spec=read(manifest);duration=float(spec['duration']);segments=spec['segments'];out=fresh(out)
    if not 0<duration<=86400 or not segments:raise ValueError('无效时长或空配音清单')
    args=[binary('ffmpeg'),'-v','error','-nostdin'];filters=[];previous=0
    for i,segment in enumerate(segments):
        a,b=float(segment['start']),float(segment['end']);p=Path(segment['audio']).resolve()
        if not previous<=a<b<=duration:raise ValueError('配音片段须按序、无重叠并在总时长内')
        previous=b;d=float(probe(p)['format']['duration']);ratio=d/(b-a)
        if ratio>float(spec.get('max_speed',1.35)):raise ValueError('配音超出允许加速，需缩短译文或重新配音')
        ratio=max(1.,ratio);args+=['-i',str(p)]
        filters.append(f'[{i}:a]aresample=48000,atempo={ratio:.8f},apad,atrim=0:{b-a:.6f},adelay={round(a*1000)}:all=1[a{i}]')
    joined=''.join(f'[a{i}]' for i in range(len(segments)))
    filters.append(f'{joined}amix=inputs={len(segments)}:normalize=0,apad,atrim=0:{duration:.6f}[mix]')
    args+=['-filter_complex',';'.join(filters),'-map','[mix]','-t',str(duration),'-ac','2','-c:a','pcm_s16le',str(out/'dub.wav')]
    run(args,timeout=1800)
    if spec.get('video'):
        run([binary('ffmpeg'),'-v','error','-nostdin','-i',spec['video'],'-i',out/'dub.wav','-map','0:v:0','-map','1:a:0','-t',str(duration),'-c:v','copy','-c:a','aac',out/'dubbed.mp4'],timeout=1800)
    write(out/'receipt.json',{'duration':duration,'segments':len(segments),'source_manifest':str(Path(manifest).resolve()),'status':'local-media-created-awaiting-language-audio-review','cloud_uploads':[]})
    return str(out/'dub.wav')
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
    a=s.add_parser('subtitles');a.add_argument('input');a.add_argument('--translations',required=True);a.add_argument('--out',required=True)
    a=s.add_parser('dub');a.add_argument('manifest');a.add_argument('--out',required=True)
    a=p.parse_args()
    try:r=translate(a.input,a.translations,a.out) if a.cmd=='subtitles' else dub(a.manifest,a.out)
    except Exception as e:p.exit(2,str(e)+'\n')
    print(json.dumps(r,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
