"""Use installed OS voices. No cloud service, voice cloning, or UI controller."""
import argparse,json,os,platform,subprocess,sys
from pathlib import Path
from common import fresh,run,binary,write

WINDOWS_CODE=r'''
$ErrorActionPreference='Stop'
[Console]::OutputEncoding=New-Object System.Text.UTF8Encoding
Add-Type -AssemblyName System.Speech
$s=New-Object System.Speech.Synthesis.SpeechSynthesizer
try {
 if($env:MEDIA_OPS_LIST -eq '1') {
   @($s.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo.Name }) | ConvertTo-Json -Compress
 } else {
   if($env:MEDIA_OPS_VOICE) {$s.SelectVoice($env:MEDIA_OPS_VOICE)}
   $s.Rate=[int]$env:MEDIA_OPS_RATE
   $s.SetOutputToWaveFile($env:MEDIA_OPS_WAV)
   $s.Speak([IO.File]::ReadAllText($env:MEDIA_OPS_TEXT,[Text.Encoding]::UTF8))
 }
} finally {$s.Dispose()}
'''
def synthesize(text,out,voice=None,rate=0):
    if not -10<=rate<=10:raise ValueError('rate须在-10..10')
    text=Path(text).resolve()
    if not text.is_file() or not text.read_text(encoding='utf-8-sig').strip():raise ValueError('缺少非空配音文字文件')
    out=fresh(out)
    if platform.system()=='Windows':
        env=os.environ.copy();env.update(MEDIA_OPS_TEXT=str(text),MEDIA_OPS_WAV=str(out/'voice.wav'),MEDIA_OPS_VOICE=voice or '',MEDIA_OPS_RATE=str(rate))
        subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',WINDOWS_CODE],env=env,capture_output=True,text=True,encoding='utf-8',check=True,timeout=600)
    elif platform.system()=='Darwin':
        command=['say','-r',str(max(60,160+rate*10)),'-o',str(out/'voice.aiff'),'-f',str(text)]
        if voice:command[1:1]=['-v',voice]
        run(command);run([binary('ffmpeg'),'-v','error','-nostdin','-i',out/'voice.aiff','-c:a','pcm_s16le',out/'voice.wav'])
    else:raise ValueError('当前本地TTS适配Windows System.Speech与macOS say；Linux请选择明确授权的本地引擎')
    write(out/'receipt.json',{'engine':'installed-os-voice','voice':voice or 'system-default','text':str(text),'audio':str(out/'voice.wav'),'cloud_uploads':[],'review':'未证明语言/发音/听感已验收'})
    return str(out/'voice.wav')
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('text');p.add_argument('--out',required=True);p.add_argument('--voice');p.add_argument('--rate',type=int,default=0);a=p.parse_args()
    try:print(synthesize(a.text,a.out,a.voice,a.rate))
    except Exception as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
