# Overlay, sync, colour, audio, loudness, export and proxy — full reference

Detail file for `references/scripts.md` — open it when a job needs the full semantics of: overlay/PiP/chroma, sync/drift, color HDR/LUT, audio mix, loudness, export presets, proxy. Shared flags, time grammar and verdict thresholds live in `scripts.md`; `--help` on a script lists all its flags.

### overlay.py — logo, image, title, video picture-in-picture, chroma key
```
overlay.py INPUT --image PNG [--scale W | --scale-percent P] | --text "..." [--font-file F.ttf] [--font-size N] [--box]
                  [--emoji auto|mono|none] [--emoji-assets DIR]
                  | --video CLIP [--chromakey COLOR [--chromakey-similarity 0-1] [--chromakey-blend 0-1]]
                    [--place SRC_START-SRC_END@AT ...]
           [--position top-right|bottom-left|center|X,Y] [--margin N] [--platform NAME] [--start T] [--end T] [--fade S] [--opacity 0-1] [-o OUT]
           [--keep-alpha [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied] | --drop-alpha]
```
`--keep-alpha` composites onto the input's alpha (a `background.py --transparent` canvas or an alpha
clip) and writes the result in an alpha line with the source's tags kept (an RGB input that is neither HDR nor BT.2020, on a
ProRes 4444/VP9 line: BT.709 YUV, tagged BT.709), checked as
`graphics.py --keep-alpha` is. A `--video` layer with alpha keeps it: VP9 with alpha (`export.py
--preset vp9-alpha`) is decoded with libvpx-vp9 (FFmpeg's own VP9 decoder drops the alpha), and an
RGB layer (qtrle, PNG in .mov, e.g. a `graphics.py --keep-alpha` element) is converted to BT.709 with
its alpha plane. Before, both covered the picture as an opaque rectangle. Without
`--keep-alpha` on an input whose alpha is used, the `alpha` step fails (`alpha_dropped`) unless
`--drop-alpha` is given.
`--platform NAME` (1.14) takes each edge's margin from that destination's safe zone
(`scripts/_platforms.py`), so a template's top-left logo clears TikTok's status bar instead of
sitting 24 px into it; an explicit `--margin` (or a brand `safe_margin`) wins.
`--scale-percent` and those margins use the displayed frame width and height:
a 90° or 270° rotation swaps the stored size, which is the frame the overlay
is composited on.
Alpha in PNGs is respected. Fades apply to the overlay only; the video keeps
playing. `--scale` / `--scale-percent` set the width of an image, logo or
`--video` layer. They are refused with `--text`: text size is `--font-size`.
`--video` composites a second video as a picture-in-picture layer
(same position/scale/opacity/time-range knobs as `--image`); only the main
input's audio is kept, the PiP layer's own audio is dropped. `--chromakey`
(with `--video`) keys out that colour first for green-screen compositing.

`--place SRC_START-SRC_END@AT` (with `--video`, repeatable) shows only that range
of the layer, starting at `AT` on the main timeline; outside its placed ranges
the layer is hidden and the main picture is untouched. One pass lays several
pieces of one layer at their own times -- e.g. graphics rendered back to back
(only the seconds that have graphics) and placed where each belongs:
`--video cues.mov --position 0,0 --margin 0 --place 0-2.5@12 --place 2.5-6@40`.
An `hh:mm:ss:ff` timecode counts the layer's frames in `SRC_START-SRC_END` and
the main video's in `AT` (an `@fps` suffix names the rate explicitly).
Refused (`kind: input`): a range that ends before it starts, negative times,
two pieces overlapping on the main timeline, a range past the layer's last
picture (by more than half a frame), a
piece starting after the main video ends, `--place` without `--video`, and
`--place` with `--start`/`--end`/`--fade` (the placements already say when).

`--fade S` fades the overlay in at `--start` (or 0); the fade-out happens
only at `--end`, so a logo with no `--end` stays to the last frame.

Since 1.15 the drawn text goes to drawtext in a **file** (`textfile=`,
`expansion=none`), so `'` and `%` survive verbatim — `--text "it's 100% done"`
used to lose both. `overlay.py` still draws through drawtext, which cannot shape
Devanagari/Thai-class scripts and cannot load a colour emoji font: a shaping
script is refused by name pointing at `caption.py`/`graphics.py`, and
`--emoji png|color` is refused the same way (`--emoji mono`, the default here,
draws whatever glyph the text font has; `--emoji none` strips them).
A multi-line `--text` is one block: the lines are left-aligned and the block is
placed by `--position`. FFmpeg 8.0, 8.0.1 and 8.1.0 draw the font's missing-glyph box
at each line break, so on those releases each line gets its own drawtext at the
place the block puts it (measured by one drawtext run on a generated frame, also
under `--dry-run`); the picture is the one a fixed release draws.

### sync.py — offset detection, alignment, drift correction
```
sync.py REFERENCE SOURCE [SOURCE ...] [--json] [--max-offset 30] [--analyze-seconds 120]
        [--fix-drift [--drift-window 60]] [--replace-audio | --trim-second] [-o OUT]
```
Cross-correlates loudness envelopes: coarse FFT search (20 ms), then a direct
1 ms refinement (pure Python, a 2-minute window takes ~1-3 s). Positive offset
= the source recording started later, so `--trim-second`/`--replace-audio` delay it by that
much (a negative one drops its first -offset seconds). `--replace-audio` writes the reference
video with the source file's audio aligned (video stream copied); the output
keeps the reference's full length -- a shorter or head-trimmed source file is
padded with silence, never allowed to cut the picture.
`--trim-second` writes the source file shifted to the reference timeline. A video source file is
re-encoded from the frame at the trim point (a stream copy would start at the keyframe before it);
a sound-only one is stream-copied (to the packet: within an AAC frame). Its start timecode moves
with the trim or the padded head.
`--fix-drift` measures the offset again near the end of the overlap, reports
the clock difference in ppm, and resamples the source file so a 60-minute
take stays in sync (typical consumer devices drift 20-500 ppm = up to 1.8 s/h).
Use it whenever the recording is longer than ~10 minutes. A correction that
could not be measured is skipped and says why: `drift_skipped_reason` is
`too_short` (no tail window far enough from the head) or `low_confidence`
(top level for one source, and in each `sources` entry; null when applied).
Check `confidence`
(0–1, normalised correlation with a runner-up penalty: the best other peak more than five
steps from the winner); below 0.3 the match is doubtful. Since A126 the runner-up is never the
winner's own neighbour, which held an exact match at 0.59, so a clean match can read near 1.0 and a
tie between two offsets reads at most 0.5. The benchmark below was measured with the earlier runner-up and has
not been re-run since; on real dialogue/music (±30 s offsets, gain, noise, EQ):
with the default 120 s window 40/40 within 10 ms (max 1.1 ms); with a 60 s
window 95 %, misses flagged below 0.3. Keep `--analyze-seconds` at least 4×
`--max-offset` (default 120 s vs 30 s): lags with under 35 % overlap are
ignored, so an offset larger than ~60 % of the window cannot be found.

**One reference, 1+ SOURCE (1.18).** With exactly one SOURCE the CLI keeps its
original shape byte for byte -- `second`, `offset_seconds`, `confidence`,
`meaning`, `drift` at the top level, `--replace-audio`/`--trim-second`
available -- with the same measurement additively mirrored under a new
`sources: [{path, offset_s, confidence, drift_ppm}]` list. With 2+ SOURCEs the
result is one offsets JSON, `{reference, sources: [...]}`, and no flat
`second`/`offset_seconds` (there is no single pair to put there);
`--replace-audio`/`--trim-second` refuse with `kind: input`, since each writes
one synced output and there is more than one source to choose from. This is
the same offset/drift measurement `multicam.py` already loops over per camera
internally (it imports `sync.measure_offset`); `sync.py`'s own N-source CLI
now exposes that loop directly, for aligning cameras without cutting between
them.

### color.py — HDR to SDR, LUTs, colour tags, Dolby Vision
```
color.py INPUT --to-sdr [--tonemap hable|mobius|reinhard|clip|linear|gamma] [--peak 1000] [--desat 0] [-o OUT]
color.py INPUT --lut grade.cube [--lut-strength 0..1] [-o OUT]
color.py INPUT --retag bt709|bt2020-pq|bt2020-hlg|bt601 [-o OUT]      # metadata only, stream copy (checked with ffprobe)
color.py INPUT --strip-dovi [-o OUT]                                 # drop the Dolby Vision RPU, keep the HLG/HDR10 base layer (stream copy)
color.py INPUT --to-sdr|--lut F|--correct ... --legalize bt709|ebu-r103                 # legal-range clamp after the 4:2:0 conversion, measured
color.py INPUT --correct [--exposure -3..3] [--contrast 0..2] [--saturation 0..2] [--gamma 0.1..10]
         [--temperature 2000..12000] [--tint -1..1] [--lift -1..1] [--gain -1..1]
         [--levels-in-black 0..255] [--levels-in-white 0..255] [--levels-out-black 0..255] [--levels-out-white 0..255]
         [--curves color_negative|cross_process|darker|increase_contrast|lighter|linear_contrast|medium_contrast|negative|strong_contrast|vintage] [-o OUT]
color.py INPUT --correct ... | --lut grade.cube ... -o OUT.mov [--keep-alpha [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied] | --drop-alpha]
```
`--keep-alpha` (with `--correct` or `--lut`) grades an alpha clip and keeps its alpha: the alpha is
split off before the grade, never touched, and merged back in front of the alpha line (ProRes 4444
by default, `--alpha-codec qtrle|png|vp9`); the grade runs at 4:4:4 and the source's colour tags are
kept (no BT.709 conversion, as `--codec prores`). An RGB source that is neither HDR nor BT.2020 (qtrle, PNG in `.mov`) has no matrix
to keep: a ProRes 4444 or VP9 line of it is BT.709 YUV and tagged BT.709 (an HDR or BT.2020 one is not: FFmpeg's own conversion makes its YUV, as before), a qtrle or PNG line keeps
its RGB. The `alpha` step compares the written alpha with
the source's frame by frame on 64x36 copies, each within 2 of 255. A source without an alpha plane is
refused. Without `--keep-alpha`, a grade of a source whose alpha is used writes opaque H.264 and the
`alpha` step fails (`reason: alpha_dropped`, `verified: false`); `--drop-alpha` makes it a note
instead. `--retag`/`--strip-dovi` are stream copies and keep the alpha as they keep every pixel;
when `--retag`'s copy cannot carry the tags it falls back to an H.264 re-encode, which holds no
alpha, and on a source whose alpha is used that run's `alpha` step fails (`alpha_dropped`).
A source that stores an alpha plane whose alpha cannot be read fails the step too
(`source_alpha_unmeasured`), and a VP9 source with alpha needs the libvpx-vp9 decoder
(`error.reason: decoder_missing` without it).
`--correct` is typed primary colour correction, no filter string ever accepted:
`--exposure`/`--contrast`/`--saturation`/`--gamma` (`exposure`/`eq` filters),
`--temperature`/`--tint`/`--lift`/`--gain` (`colortemperature`/`colorbalance`
filters — `--tint` sets midtones, `--lift` shadows, `--gain` highlights, a
classic three-way correction), `--levels-*` (`colorlevels`, 8-bit units
converted to the filter's own 0..1 range, only added to the chain when at
least one is given) and `--curves` (the `curves` filter's own built-in
presets, only added when given). Every flag is range-checked against this
script's own safe subset of what `ffmpeg -h filter=<name>` documents before
ffmpeg runs. `--json`'s `measurements` reports `analyze_levels()` (signalstats
luma/saturation) for input and output side by side.

`--legalize bt709|ebu-r103` (with `--to-sdr`, `--lut` or `--correct`; `--correct` with no
correction values clamps only) is the last filter before the encoder: the picture is made 8-bit
4:2:0 (a full-range source is scaled to limited range first) and every luma and chroma sample is clamped (`lutyuv` `clip()`) into the limits `check.py
--levels` counts against. Clamping after the subsampling matters: a clamp ahead of it lets the
chroma filter's overshoot put samples back out. The written file is then measured the same way
(`legalize.output`), and the `legal_levels` verification step fails when one frame keeps more than
1 % of its luma or chroma samples out: the encoder's error around a hard-clamped area can move a
few decoded samples a code or more past the limit (a `legalize_residual` warning gives the
shares; a lower `--quality` value shrinks them). Refused with `--retag`/`--strip-dovi` (stream
copies) and with `--codec` other than h264 or `--keep-alpha` (its alpha line), which would convert the
clamped picture again; `--drop-alpha` combines with it.

iPhone "HDR" video is Dolby Vision profile 8.4 on an HLG base layer:
`probe.py` reports `hdr_format: Dolby Vision profile 8` and `--to-sdr`
tone-maps it from the HLG base layer. When the user wants to keep HDR but
players mis-render the DV layer, `--strip-dovi` removes it losslessly.
`--to-sdr` does a real conversion: linearise (zscale, PQ or HLG, 1.0 = 100 nits),
tone-map the source peak to SDR white (`--peak` nits for PQ, default 1000; HLG
always peaks at 1000; default `hable`, `mobius` keeps more highlight detail; FFmpeg's CPU
`tonemap` filter has no BT.2390 curve), then BT.709 gamma + matrix. `look.py` shows an
HDR source through the same chain at its defaults. Refuses when probe says the
input is not HDR unless `--force`. `--lut` applies a 3D .cube with
tetrahedral interpolation (Log→709 conversions, creative looks); blend with
`--lut-strength`. Everything else in the skill assumes SDR BT.709, so run this
first on HDR or Log sources.

`--retag` relabels, never converts. H.264, HEVC, MPEG-2, AV1 and VP9 carry
their colour description in the stream itself, and decoders read that before
the container's, so the stream copy rewrites it with the codec's
`*_metadata` bitstream filter (the coded pictures are untouched) as well as
the container's `colr`/Colour. Every run then probes the output, stream and
first decoded frame (from FFmpeg 8.1 the two can disagree): when either
still reads other tags (a codec without such a filter, or a build that lacks
it) or the copy fails, the video is re-encoded with the tags on its frames
(`setparams`), `reencoded: true` and a `notes` line say so, and the check is
`verification`'s `color_tags` step. Tags that are still wrong after the
re-encode fail the run with `kind: verification`. The re-encode is H.264
unless `--codec` says otherwise, so an output container that cannot hold it
(`.webm`) is refused before it runs (`kind: input`, reason `output_container_codecs`) instead of
completing with the old tags.

### audio.py — clean-up, music, ducking, layout
```
audio.py INPUT [--voice [light|medium|strong]] [--denoise [--denoise-strength 25]] [--gain dB]
         [--music FILE [--music-volume -14] [--duck [--duck-amount 12] [--duck-threshold -26.02]
          [--duck-attack 20] [--duck-release 400]] [--music-loop]]
         [--effects FILE [--effects-volume -14]] [--stereo-widen 0..1]
         [--fade-in S] [--fade-out S] [--stereo | --mono | --downmix] [--replace FILE]
         [--tempo FACTOR] [--length-samples N] [--channel N] [--sample-rate HZ] [-o OUT]
audio.py INPUT --track FILE [--track FILE ...] [--track-name NAME ...] [--track-lang CODE ...] [--audio-stream N] -o OUT.mov|.mkv|.mp4
```
`--denoise` is `afftdn=nf=-N:tn=1`, where N is `--denoise-strength`, the noise
floor in dB below full scale (20..60, default 25). It is the starting floor that
`tn=1` then tracks, not an amount removed; ffmpeg's `nf` accepts -80..-20 only, so
values under 20 are refused before ffmpeg runs.

`--voice` takes a strength; a bare `--voice` is `medium`, the chain it has always
produced. The exact filter chains:

| level | chain |
| --- | --- |
| `light` | `highpass=f=80,acompressor=threshold=-18dB:ratio=2:attack=5:release=80:makeup=1` |
| `medium` | `highpass=f=80,deesser=i=0.4,afftdn=nf=-25:tn=1,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2` |
| `strong` | the `medium` chain, then `deesser=i=0.6,acompressor=threshold=-24dB:ratio=4:attack=5:release=120:makeup=3,alimiter=limit=0.891251:level=disabled:latency=1` |

`light` for a good room (rumble and level only, noise floor and sibilance left
alone), `medium` for a normal talking head, `strong` for phone/laptop audio.
`strong` is the only level with a limiter, so it is the only one whose peaks
stop at −1 dBFS: `medium` (the default, and the chain a bare `--voice` gets) can
clip a hot source, since its make-up gain has nothing above it — normalise
afterwards with `loudness.py`, or use `strong`, which measures quieter and safer.
`--voice` with `--denoise` runs the level's chain with `afftdn=nf=-N:tn=1` at
`--denoise-strength`: `light`, which has no denoise of its own, gets it after the
highpass, and `medium`/`strong` run their own denoise stage at that strength
(25 by default, the chain they have without `--denoise`). A parameter of a switch
that is off is refused, as the `--duck-*` flags are: `--denoise-strength` without
`--denoise`, `--music-volume`, `--music-fade-out` or `--music-loop` without `--music`,
`--effects-volume` without `--effects` (a value equal to the default is not seen as given).
`--duck` lowers the music by `--duck-amount` dB (0..60, default 12) while the speech is above
`--duck-threshold`, and leaves it at its level in the pauses: a sidechain gate keyed by the
speech passes the bed under speech, and that part, scaled by `-(1 - 10^(-amount/20))`, is added
back to the bed (`sidechaingate=threshold=0.05:ratio=9000:range=0:knee=1:attack=20:release=400`, then
`volume=-0.748811` for 12 dB, by default). Through 3.8.8 it was a sidechain compressor whose
ratio was `amount/3` (at least 2), so the depth followed the speech's level, not the flag
(audit A134). `--duck-threshold DB` (default −26.02 dBFS, i.e. the 0.05 linear),
`--duck-attack MS` (20) and `--duck-release MS` (400) move each one; a lower
threshold ducks on quieter speech, a shorter release brings the bed back faster.
`--json`'s `audio` block reports the settings the run actually used.
`--effects FILE` mixes a third track (sound effects, atmos) at
`--effects-volume` and is never ducked — effects are cut to the picture.
Every `--music` / `--effects` / `--replace` file is checked before ffmpeg runs (under
`--dry-run` too): missing, empty, unreadable or with no audio stream, all of them are named in
one refusal (`kind: input`, `problems: [{flag, path, reason}]`).
Each of those files, and under `--duck` the voice, is also measured (whole-file peak, not
under `--dry-run`): at or below `--silence-threshold` (default -50 dBFS) it is silent.
`--on-silent warn` (default) mixes it anyway and reports `silent: [{flag, path, peak_db}]`
plus a note; `--on-silent fail` adds it to the same refusal with reason `silent (peak X dBFS)`.
`--stereo-widen 0..1` widens the stereo image (`extrastereo=m=1+2*amount`) and
needs a real stereo source: it scales the side signal (L−R), so a mono track
duplicated to two channels has nothing to scale. A 1-channel input is refused
(`kind: input`) — `--stereo` duplicates it but does not widen it — and more than
two channels are refused unless `--downmix` is given too, in which case the
widening runs on the stereo fold-down. `--downmix` folds 5.1/7.1 to stereo with
the ITU-R BS.775 weights (centre and surrounds at -3 dB, LFE dropped), scaled so
each side's gains sum to 1: in-phase channels cannot clip, and a front channel
alone comes out 7.7 dB lower than it went in (9.9 dB on 7.1; follow with `loudness.py`).
`--mono` averages a stereo pair,
leaves a 1-channel input untouched and downmixes >2 channels through
swresample. Video is always stream-copied, and so is a subtitle/data track
when the container can hold it (`dropped_non_av_streams` says when it could not).
`--limit` (and `--voice strong`'s limiter) is `alimiter` with `level=disabled:latency=1`: the
look-ahead is compensated, so the limited sound starts on the input's own sample instead of
`--limit-attack` (5 ms, 240 samples at 48 kHz) late against the picture (#476). With `--music`
or `--effects` both limiters run on the mix, after the beds are added: the combined mix is
limited before it is encoded (A129). A lossy output (`.m4a`, `.mp3`, `.opus`, AAC beside a
picture) can then peak over the ceiling, since the encoder works after the limiter; use
`loudness.py` for final levels, which measures the written file. Without a bed they run on the
main track, where they always ran.
The typed dynamics flags speak dB where the filter takes a linear value: a knee
(`--comp-knee`, `--gate-knee`) is 0..18.06 dB, the filters' linear 1..8, default 9.03 dB
(2.82843); the defaults `--help` gives are ffmpeg's own, in the flag's unit (A135).
`--bitrate` is the AAC rate beside a picture (192k) and the rate of a lossy audio output's
codec (`.m4a`/`.aac` 256k, `.mp3` `-q:a 0`, `.ogg` `-q:a 6`, `.opus` 128k when it is not given);
`.wav`, `.aif`/`.aiff` and `.caf` (PCM), and `.flac` and `.mka` (FLAC), refuse it (A143). A `--music-fade-out` on a bed shorter than the output (and
not `--music-loop`ed) ends where the bed ends (A142).
With `--replace`, `--music` or a kept picture the sound is padded with silence or trimmed to the
source's length counted in samples at the track's rate (`apad=whole_len=N,atrim=end_sample=N`),
so it is exact to the sample, not to the millisecond (#478). Sound that starts after the picture
keeps its start and still ends with the picture (a trim on the timestamp follows the count).
A fade-out ends where the output ends, which is `--length-samples` when that is given.
`--tempo FACTOR` (0.1..10) changes the main track's tempo and keeps its pitch: `atempo` stages of
0.5..2.0 whose product is the factor (3 is `atempo=2,atempo=1.5`, 0.3 is `atempo=0.5,atempo=0.6`).
atempo's own output length is close to, not exactly, the input's divided by the factor, so
`--length-samples N` pads with silence or trims the output to exactly N samples per channel at the
track's rate; the result's `length_samples` verification step decodes the written track and counts
them (exact for PCM/FLAC/ALAC, within one codec frame for a lossy codec). Both need an audio output,
or for `--tempo` a `--replace` track beside the picture: the input's own sound beside its
stream-copied picture would drift from it (`fit.py --method speed` retimes both). `timing` reports
`{tempo, atempo, length_samples, sample_rate}`.
`--channel N` keeps channel N of the track (0-based, `pan=mono|c0=cN`, first in the chain) as a
1-channel output, or both sides of a stereo one with `--stereo`; an index past the track's channels
and `--downmix` are refused. `--sample-rate HZ` (1000..768000) resamples the output (`aresample`,
after the mix and the fades; `--length-samples` counts in this rate). Each is read back from the
output by probe as a verification step, `channels` and `sample_rate` (`expected`, `measured`), and
the `audio` block reports `channel` and `sample_rate`.
Run `loudness.py` after this for final levels.

`--track FILE` (repeatable, #420) writes several audio streams into one file, one per source: the
input's own sound (`--audio-stream N`) first, then the first audio stream of each FILE, after the
input's picture (stream-copied; an audio input writes no picture). Each track is written as it is
(no filter runs): its own channel layout, sample rate and length (nothing is padded or trimmed), as
PCM 24-bit in `.mov` and `.mkv` and AAC (`--bitrate`, default 192k) in `.mp4`. `--track-name NAME`
(alias `--track-title`, as caption.py's) and `--track-lang CODE` (alias `--track-language`) are repeated in the same
order, the input's own sound first; an empty value leaves that track as its source has it. A
language is an ISO 639-2 code of three lowercase letters. `.mov` keeps only the languages QuickTime
has a code for (`eng`, `jpn`, `fra`, `ger`, `chi` ...; `deu` and `zho` read back as none), `.mp4` and `.mkv` keep
any; a name is the title tag in `.mkv` and the handler name in `.mov` and `.mp4`. The result's `tracks`
lists each stream of the written file: `index`, `file` (its source), `title`, `language`,
`channels` and `duration` (the decoder's count, seconds), read back from the output; a
`track_tags` step compares the names and languages asked with the file (`verified` is false when
one was not kept) and the `streams` step counts the audio streams. A track longer than the picture
is kept whole and warned (`track_longer_than_picture`). Refused, with `error.reason`: an output that is
not `.mov`, `.mkv` or `.mp4` (`track_container`; a WAV holds one stream, and FFmpeg's MXF muxer
stores no names or languages and cuts every track to the shortest), a flag that changes the sound
(`track_rebuilds_sound`: run audio.py on each stem first, then add the results), more titles or
languages than tracks (`track_labels`), and a language that is not three letters (`track_language`).
A BWF or multitrack WAV with a start timecode is not written.

### loudness.py — EBU R128 normalisation
```
loudness.py INPUT [-I -14] [--tp -1] [--lra 11] [--measure-only] [-o OUT]
loudness.py INPUT --versions=streaming,ebu-r128,broadcast-jp[,-16/-1.5] [--lra 11]
```
`--versions` writes one file per target from the one master, each a full
two-pass normalisation measured after: `streaming` (-14 LUFS / -1 dBTP),
`ebu-r128` (-23 / -1), `broadcast-jp` (-24 LKFS / -1, ARIB TR-B32), or any
`LUFS/TP` pair (write `--versions=...` when the list starts with a `-`). Files are `<name>_loudnorm_<target>.<ext>` (`-o` is refused);
the result's `versions` lists each target, file and measurement, its
verification steps carry a `version` key, and `verified` holds only when every
version met its own target. An empty list (`--versions=`) is refused, and so is a `--plan` path
that is one of the version files.
`--lra N` is the loudness-range target in LU (default 11): lower it to squeeze a
wide-dynamic mix into a phone speaker, raise it to leave a film mix alone.
`--json` reports the measured range on both sides — `measured.input_lra` for the
input, `result.input_lra` for the written file, with `targets` echoing the
requested lufs / tp / lra.

Two-pass `loudnorm`: measure, then apply with measured values (linear mode when
the true-peak ceiling allows). An audio output of a source whose sound starts after its picture
holds that lead as silence, so the sound keeps its place (as in `audio.py` and `cut.py --accurate`). A video output
stream-copies the picture and carries subtitle/data tracks where supported (`dropped_non_av_streams` reports a track the container refused).
Audio-only outputs such as `.mka` keep the sound. Audio becomes AAC in
video containers or the codec matching the extension (.wav, .aif/.aiff, .caf → PCM, .flac/.mka → FLAC, .mp3).
The written file is measured again: a lossy encoder can push peaks past the
ceiling loudnorm held (ffmpeg's AAC at 192k turned one transient from -2.4 to
+3.7 dBFS). When it does, the tool re-encodes -- first at 256k then 320k if you
did not pass `--audio-bitrate` (an `.m4a`/`.aac` output starts at its 256k, so only 320k is
left), then with the loudnorm ceiling lowered by the overshoot -- until the file itself meets
`--tp`. A pinned `--audio-bitrate` reaches an audio output's codec as well as a video
container's AAC (through 3.8.8 an `.m4a` was 256k whatever was asked, and its retries too);
`.wav`/`.flac`/`.aif`/`.aiff`/`.caf`/`.mka` refuse it. `result` reports
`tp_ceiling_used`, `audio_bitrate_used`, `encodes`, and a `note` when the
integrated loudness ended more than 1 LU from the target because of it.

### export.py — delivery presets
```
export.py INPUT --preset youtube|youtube4k|reels|tiktok|shorts|linkedin|facebook|x|youtube-hdr|youtube-av1|prores|dnxhr-lb|dnxhr-sq|dnxhr-hq|dnxhr-hqx|dnxhr-444|prores4444|prores4444xq|qtrle|vp9-alpha|hap-alpha|key-fill|h265|gif|copy
                [--fit pad|crop] [--no-scale] [--allow-long] [--crf N | --max-mb MB] [--normalize | --no-normalize] [-o OUT]
export.py INPUT --preset copy --repair [-o OUT]
export.py --list
```
A still picture is refused (`kind: input`) by every preset: a delivery has a length, and
`insert.py` makes a clip of it.
Presets with a fixed width and height report `picture` after a real scaled export. It
describes the foreground rectangle and crop using the same fields as `fit.py`. It is
absent with `--no-scale` or under `--dry-run`. Inspect the written frame to judge framing.
Editing masters (`prores`, `dnxhr-lb/sq/hq/hqx/444`, and the alpha presets) keep the source's size,
rate and colour tags and read the written codec and profile back (`codec` verification step).
The alpha presets `prores4444`, `prores4444xq` (16-bit alpha), `qtrle`, `vp9-alpha` (WebM, Opus)
and `hap-alpha` (an ffmpeg built with snappy; width and height multiples of 4) refuse a source
without alpha, take `--alpha-mode straight|premultiplied` (default straight, reported as
`alpha_mode`), and compare the mean alpha of each written frame with the source's, frame by frame
on 64x36 copies, each within 2 of 255 (a region smaller than the copy's pixels can lose its alpha
unseen; `alpha` step; a different frame count falls back to the mean and the most transparent frame,
`comparison.paired: false`). A VP9 source is decoded with libvpx-vp9 (the
native decoder drops the alpha); a dry run decides from the pixel format and a VP9 stream's
`alpha_mode` tag without decoding. Under `--hw` these presets stay on the CPU (VideoToolbox's ProRes
is 422 HQ, with no alpha), and a note says so. PNG/EXR image sequences are not written by `export.py`.
`--preset key-fill` writes a switcher's key/fill pair from an alpha source in one run: the fill
(`-o`, the colour; `--alpha-mode premultiplied` premultiplies it) and the key (`<out stem>_key.mov`,
the alpha as a luma matte: alpha 255 is video white, 0 black), both ProRes 422 HQ with the source's
start timecode. It checks both have the same size, frame count, rate and video length (`key_fill_pair`)
and the key's level against the source's alpha over every frame (`key_level`), and reports both
SHA-256 hashes (`fill_sha256`, `key.sha256`). Both paths are guarded like `-o` (not the input, not
an existing file without `--overwrite`, written through a temp file); the source's subtitle/data
streams are not written (`non_av_streams.dropped`, `reason: key_fill`); `--max-mb` is refused.
`--repair` (2.24, `--preset copy` only) remuxes a damaged file: timestamps are regenerated
(`-fflags +genpts`), packets flagged corrupt are dropped (`+discardcorrupt`), demuxing goes on past
errors (`-err_detect ignore_err`) and negative timestamps are shifted to zero. The input is read,
never written. Both files are decoded once at `-v warning` and the lines counted:
`repair: {before, after}`, each `{timestamp_warnings, decode_errors}`, and a `repair` verification
step that fails when the output has more timestamp warnings than the input (decode errors are log
lines whose count changes with the container, so they are reported, not compared). A remux cannot
rebuild a damaged frame, so decode errors that remain are a `repair_incomplete` warning and a `notes` line (a
re-encoding preset decodes past them).
`--max-mb MB` (2.24) fits the file under MB MiB: the preset's x264 line gets the video bitrate the
running time leaves after the preset's audio bitrate (97% of the budget; the rest is container
overhead) in place of its CRF, and the encode runs in two passes. The written size is measured: a
`file_size` verification step. If the encoder overshoots, the export exits nonzero and
retains the file with a `size_over_limit` warning. Refused for a preset that does not encode
with x264 (and under `--hw`), with `--crf`,
for a source with no duration, and when the budget leaves under 100 kb/s for the picture.
Scales into the preset frame (pad by default), tags BT.709 (a BT.601-matrix or RGB source is converted to it, as by every re-encode), sets `+faststart`,
trims to the table's platform maximums (Reels 90 s, X 140 s; the table's as of its date, and
platforms change them) unless `--allow-long`, and says
so: `trimmed: {from, to}` and a `notes` line. For every platform preset (youtube, youtube4k, youtube-hdr, youtube-av1, reels, tiktok,
shorts, linkedin, facebook, x) the written file is measured and, since 4.0.0,
a usable measurement outside the platform's LUFS / true-peak spec runs
`loudness.py` on it by default (audio re-encoded, video copied;
`loudness.normalized: true`), so a platform export is one command instead of
export, loudness, export again. That pass can still leave the file outside the
spec (`loudness_outside_spec` beside `normalized: true`), and silent sound is
not corrected (`silent: true`); `loudness.ok` and `verified` say what was
achieved. `--no-normalize` keeps 3.x's behaviour: the
level is measured and only reported, the result's `loudness` (and a `notes`
line) naming the `loudness.py` call that fixes it; `--normalize` is still accepted. A
measurement that cannot be read is `loudness.measured: false` (values null) with
a failing `{step: loudness, ok: false, reason: not_measured}` and a
`loudness_not_measured` warning, so the export is `verified: false` rather than
unchecked. When a platform export returns `loudness`, `normalized: false` means the
export did not apply a correction pass. The human-readable measurement also states
whether export applied correction. For a vertical crop, run the Reels,
TikTok or Shorts preset to reach that platform's explicit frame size.

Subtitle and data streams (a soft-subtitle track muxed upstream, a camera's timecode) are kept
when the container can hold them: copied as they are, or a text track converted to the
container's own (mov_text in .mp4/.mov, SubRip in .mkv). A platform trim cuts the track at the
same point as the picture. A data stream the container refuses is dropped on its own retry, so
the subtitles are not lost with it (`non_av_streams_dropped` fallback). `non_av_streams: {kept,
dropped}` lists each source stream with its codec, its `output_codec` or the `reason` it was
dropped (`write_failed`, `gif`, `not_in_output`), read back from the written file; `dropped_non_av_streams`
is true when any was dropped, with a `notes` line. A GIF holds none. When the source has such a
stream, the picture and the sound are mapped explicitly: the first video stream that is not a
cover picture and the first audio stream, the ones `probe` describes.

Since 1.14 each social destination is its own preset rather than an alias: `tiktok`
(1080x1920, max 600 s), `shorts` (1080x1920, max 180 s), `reels` (1080x1920, max 90 s),
`linkedin` (1080x1080), `facebook` (1920x1080), each with its platform's loudness spec from the
same table `check.py` reads, so `--normalize` and the check agree. `youtube-hdr` writes HEVC
Main10 keeping the source's own HDR10/HLG tags and refuses an SDR source (`kind: input`, hinting
at `--preset youtube`) rather than labelling SDR as HDR; `youtube-av1` encodes AV1 with
SVT-AV1 (libaom fallback) and refuses with `kind: missing_tool` on an ffmpeg built with
neither.

### proxy.py — low-bitrate proxy for analysis/preview
```
proxy.py INPUT [--width W | --scale F] [--quality N] [--fps N] [--no-audio] [-o OUT]
```
Not a delivery preset: resizes to `--width` (default 640) or by `--scale`
factor, never wider than the source and never under 2 px (a `notes` line says
when either caps the width asked), re-encodes at a proxy-grade `--quality` (default 30) with the fastest
x264/x265 preset, keeps the source's own dynamic range (HDR stays HDR;
run `color.py --to-sdr` first if SDR is wanted) and keeps a subtitle/data
track when the container can hold it (`dropped_non_av_streams`). Only executes the spec
given — does not decide which asset to proxy or what for.
