"""Windows OCR via installed WinRT recognizers; optional local ZXing barcode decode."""
import argparse,json,os,subprocess,sys
from pathlib import Path

CODE=r'''
$ErrorActionPreference='Stop'
[Console]::OutputEncoding=New-Object System.Text.UTF8Encoding
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Storage.FileAccessMode,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Storage.Streams.IRandomAccessStream,Windows.Storage.Streams,ContentType=WindowsRuntime]
$null=[Windows.Graphics.Imaging.BitmapDecoder,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
$null=[Windows.Graphics.Imaging.SoftwareBitmap,Windows.Graphics.Imaging,ContentType=WindowsRuntime]
$null=[Windows.Media.Ocr.OcrEngine,Windows.Foundation,ContentType=WindowsRuntime]
$null=[Windows.Media.Ocr.OcrResult,Windows.Foundation,ContentType=WindowsRuntime]
$null=[Windows.Globalization.Language,Windows.Globalization,ContentType=WindowsRuntime]
$asTask=([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {$_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1})[0]
function Await($Operation,$ResultType) {
 $t=$asTask.MakeGenericMethod($ResultType).Invoke($null,@($Operation));$t.Wait();$t.Result
}
$engine=[Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if($env:MEDIA_OPS_OCR_LANGUAGE) {
 $language=New-Object Windows.Globalization.Language($env:MEDIA_OPS_OCR_LANGUAGE)
 $engine=[Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage($language)
}
if($null -eq $engine) {throw 'No installed Windows OCR recognizer; install the required Windows language OCR capability.'}
$frames=[IO.File]::ReadAllText($env:MEDIA_OPS_FRAMES,[Text.Encoding]::UTF8)|ConvertFrom-Json
foreach($frame in $frames) {
 try {
  $f=Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($frame.path)) ([Windows.Storage.StorageFile])
  $stream=Await ($f.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream])
  try {
   $decoder=Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder])
   $bitmap=Await ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
   $result=Await ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult])
   $lines=@($result.Lines | ForEach-Object {@{text=$_.Text;confidence=$null;box=$null}})
   @{time=$frame.time;path=$frame.path;lines=$lines;codes=@();language=$engine.RecognizerLanguage.LanguageTag;box_origin='not_emitted'}|ConvertTo-Json -Compress -Depth 8
  } finally {$stream.Dispose()}
 } catch {@{time=$frame.time;path=$frame.path;error=$_.Exception.Message}|ConvertTo-Json -Compress}
}
'''
def main():
    p=argparse.ArgumentParser();p.add_argument('frames');p.add_argument('--language',default='auto');a=p.parse_args()
    env=os.environ.copy();env['MEDIA_OPS_FRAMES']=str(Path(a.frames).resolve())
    if a.language!='auto':env['MEDIA_OPS_OCR_LANGUAGE']={'zh':'zh-Hans-CN','en':'en-US'}.get(a.language,a.language)
    result=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',CODE],env=env,capture_output=True,text=True,encoding='utf-8',timeout=7200)
    if result.returncode:raise RuntimeError(result.stderr[-1500:])
    try:
        import zxingcpp
        from PIL import Image
    except ImportError:zxingcpp=None
    for line in result.stdout.splitlines():
        if not line.strip():continue
        row=json.loads(line)
        if zxingcpp and not row.get('error'):
            try:
                with Image.open(row['path']) as img:
                    row['codes']=[{'payload':b.text,'box':None} for b in zxingcpp.read_barcodes(img)]
                row['barcode_coverage']='decoded'
            except Exception as e:row['barcode_coverage']='failed: '+str(e)
        elif not zxingcpp:row['barcode_coverage']='not_checked_zxing_dependency_missing'
        print(json.dumps(row,ensure_ascii=False),flush=True)
if __name__=='__main__':main()
