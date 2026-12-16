# Graphics, brand, report, multicam, verify, look and captions — full reference

Detail file for `references/scripts.md` — open it when a job needs the full semantics of: graphics templates, brand.json, report, multicam, verify, look, caption subtitles. Shared flags, time grammar and verdict thresholds live in `scripts.md`; `--help` on a script lists all its flags.

### graphics.py — motion-graphics templates
```
graphics.py INPUT --template lower-third|title|chapter|progress|countdown|bug|sticker|hook|meme
            [--name] [--title] [--subtitle] [--text] [--top] [--bottom] [--duration 3]
            [--from N] [--start S] [--end E] [--position CORNER] [--margin PX] [--platform NAME]
            [--brand brand.json] [--primary RRGGBB] [--scale 1.0] [--lang XX]
            [--wrap phrase|measured] [--text-render auto|ass|drawtext] [--write-ass OUT.ass]
            [--emoji auto|color|png|mono|none] [--emoji-assets DIR] [--emoji-scale 1.0] [--emoji-max 60] [-o OUT]
            [--keep-alpha [--alpha-codec prores4444|qtrle|png|vp9] [--alpha-mode straight|premultiplied] | --drop-alpha]
```
`--keep-alpha` draws the template on the input's alpha (a canvas from `background.py --transparent`,
or any alpha clip) and writes it in an alpha line (see `background.py` in `references/scripts-editing.md`; ProRes 4444 by default) with
the source's colour tags kept (an RGB input that is neither HDR nor BT.2020, on a ProRes 4444/VP9 line: BT.709 YUV, tagged BT.709): boxes and bars are composited as layers with their alpha, drawtext and
libass (`alpha=1`) draw into the alpha, all at 4:4:4. The `alpha` step checks that the written
stream stores an alpha plane, that no frame's alpha fell below the source's, and that the output
did not go opaque in every frame the source was transparent in. Without `--keep-alpha` on a source
whose alpha is used, the output is opaque and the `alpha` step fails (`alpha_dropped`);
`--drop-alpha` says an opaque output is wanted. `--codec` with `--keep-alpha` is refused.

Since 1.16 a label too wide for the frame is broken into lines by the same phrase-aware wrap
caption.py uses (`--wrap phrase|measured`; see caption.py below) instead of running off the edge —
the hook card, the meme lines and the sticker chip. A label that already fits is untouched.

Drawn with drawbox/drawtext/overlay — no PNG assets needed. Sizes scale with
the frame's short side; colours, font and safe margin come from `--brand`.
Lower-third slides in over 0.4 s and out over 0.3 s; title/chapter/bug/sticker fade in and out
over 0.3 s. A `--start`/`--end` window shorter than the two together shares itself between
them (the fades half each, the slide 4:3), so the graphic still leaves faded out or off the frame.
Non-Latin `--name`/`--title`/`--subtitle` text picks a font file by script the
same way `caption.py` does (`--lang XX` disambiguates Han-only text; no font for
the script fails the job). Arabic and Hebrew are already correct through drawtext
on a build with `--enable-libfribidi` (bidi + joining). What drawtext cannot do on
any build is reorder and re-cluster — Devanagari matras, Thai/Lao mark stacking —
because it does not use harfbuzz. Since 1.15 `--text-render auto` (the default)
therefore routes those scripts through libass: the template's geometry is written
as a generated `<output>_gfx.ass` (`--write-ass PATH` names it) and burned with
`ass=`, reported as `text_renderer: "ass"` with `script` and `ass` in the JSON.
Latin/CJK/Arabic frames are pixel-identical to 1.14 (the drawtext command
line is not: since 1.15 every drawn label is passed as `textfile=<tmp>:expansion=none`
rather than `text=`, so a `--dry-run` compared against 1.14 differs by design). `--text-render ass` forces the
route; `--text-render drawtext` with a shaping script is refused by name rather
than rendering a wrong frame. See `references/gotchas.md#fonts-by-script`.
`--emoji*` works as on `caption.py` below; a template whose text is *only* emoji
and that this machine can draw none of is `kind: input`, because that frame would
be blank. `--emoji none` strips the clusters from the drawn text, and a job whose
emoji would fall to `mode: mono` is routed through libass (which has a font
fallback chain) instead of drawtext (which does not, and would draw an empty box).
A label that is drawn on more than one line (given with newlines, or wrapped to the
frame) goes through libass the same way on FFmpeg 8.0, 8.0.1 and 8.1.0, whose drawtext
draws the font's missing-glyph box at the end of every line but the last (fixed in
8.0.2 and 8.1.1); `--text-render drawtext` keeps drawtext there and warns.

Every drawn label goes to drawtext as `textfile=<path>:expansion=none`. The file
is UTF-8, mode 0600, in a private per-run temp directory created with
`tempfile.mkdtemp()`, written only when the command that names it actually runs
(so `--dry-run` and the ASS route write nothing) and removed when the process
ends. A plan printed by `--dry-run` therefore names a path that does not exist.

The templates are usable from a `render.py` project too: a `graphics[]` entry takes `text`, `top`,
`bottom`, `duration`, `margin` and `platform` alongside the older keys.
1.14 adds three social templates: `sticker` (`--text`, a filled chip that pops in at
`--position`), `hook` (`--title --duration 3`, the full-width opening card with a thin progress
bar along the top that empties as the card's time runs out) and `meme` (`--top` / `--bottom`,
upper-case white with a heavy black outline). `--platform NAME` takes each edge's margin from
that destination's safe zone (see "Delivery templates" in `references/scripts-render.md`), so a sticker stays off TikTok's
like column; `--margin PX` sets all four edges and wins over `--platform`.

### brand.json — one file for fonts, colours, logo, margins
```json
{"font": "Noto Sans CJK JP", "font_file": "fonts/NotoSansCJK-Bold.ttc",
 "colors": {"primary": "FF6A00", "text": "FFFFFF", "outline": "000000", "background": "0B1D2A"},
 "logo": "logo.png", "logo_position": "top-right", "logo_scale": 160, "logo_opacity": 0.9,
 "safe_margin": 48, "lang": "ja",
 "styles": {"caption": {"font": "Noto Sans CJK JP", "size": 28, "colour": "FFFFFF", "box": false, "position": "bottom"}},
 "caption": {"size": 28, "position": "bottom", "animate": "pop", "karaoke": true, "bold": true}}
```
`caption.py --brand`, `overlay.py --brand --logo`, `graphics.py --brand`, and
`"brand": "brand.json"` in a render project. Explicit flags still win.
`styles.caption` (1.12) is the one caption look every project shares —
`{font, size, colour, box, position}`, British or American spelling of colour —
read by `caption.py` and, for `font` and `colour`, by `graphics.py`; it wins
over the older top-level `caption` block where both set the same key, and that
block still carries the burn-in-only defaults (`animate`, `karaoke`, `bold`,
`outline`). `"lang"` is the script hint `--lang` would give. A key no tool
reads is refused, naming it (`loudness`, read by none, gets a note), and a
`font_file` that is not a font is refused where text is drawn with it. When a
user mentions brand guidelines, colours, "our font" or a logo, ask for or
write a brand.json once and reuse it across every output.

### report.py — HTML delivery report
```
report.py --after FINAL [--before SOURCE] [--platform youtube] [--commands cmds.txt] [--notes notes.md] [--title T] [--no-sheets] [-o report.html]
```
One self-contained HTML: before/after facts and contact sheets, loudness,
compliance table with fixes, commands. Produce it for any multi-step job and
hand the path to the user together with the numbers. Each section it builds is a
`verification` step (`loudness` per file with audio, `compliance` for
`--platform` with `passed` saying what the table found, `contact_sheet` per
file); a section that could not be built is `ok: false` with the child's
`reason` and `message` and a `report_section_missing` warning, so the report is
`verified: false` rather than silently shorter.

### multicam.py — align several cameras and switch between them
```
multicam.py REF CAM2 [CAM3 ...] [--switch "START-END:CAM,..."|energy [--min-shot 1.5]] | [--auto N]
            [--audio IDX] [--fix-drift] [--edl cuts.txt]
            [--offsets-only] [--width W --height H --fps N] [-o OUT]
```
All inputs are aligned to the first one by audio (same engine as `sync.py`,
`--fix-drift` for long takes). `--switch` names which camera is on screen for
each range of the reference timeline (gaps fall back to camera 0; ranges that overlap are
refused, `kind: input`, since each moment has one camera), `--auto N`
simply alternates every N seconds. Under `--fix-drift` a drifting camera's picture is retimed
with its sound (`setpts=(PTS-STARTPTS)/ratio`), so a range lasts its reference length on both;
`--write-project`'s clips name that camera's own in/out, with the ratio as the clip's `speed`
(render.py plays it at that rate, so it lasts its reference length there too), and the project states
`"transition": {"type": "none"}`: a switch is a cut, and render.py's default 0.5 s crossfade at every join
would run the timeline 0.5 s a switch short and move each later switch. Audio comes from the reference unless
`--audio` picks another input, e.g. an external recorder that has no video.
`--offsets-only` reports offsets and confidence without rendering. `cuts` names
the camera actually rendered: a range whose camera has not started yet plays
camera 0, and a `camera_not_started` entry in `diagnostics.fallbacks` names the
camera that was asked for.

**`--switch energy` (1.18)** auto-switches to whichever camera (of those with
a video stream) measures the loudest audio at each 0.25 s window on the
reference timeline, then folds any run shorter than `--min-shot` (default
1.5 s) into its neighbour so the cut never lingers on a shot too short to
read. A measured loudest-camera pick, the same spirit as `scenes.py
--rank-by audio`: a proxy for who is talking, not a judgement — a loud crowd
or a hot mic wins over a quiet subject exactly like the scene ranking does.
`--edl` (1.18, any switch mode) writes the resulting cut list as `cut.py
--segments`-format `START-END` lines; the camera index for each cut is
already in the JSON `cuts` field (`[[start, end, camera], ...]`), which is
what `--edl` leaves out on purpose — one file for an NLE's cut list, one
field for the camera it came from. The multicam timeline needs no dedicated
project format: each cut is a `render.py` clip (`{"src": ..., "in": ...,
"out": ...}` on that camera's own timeline, shifted by its measured offset),
so a switch list can be re-rendered with different `--min-shot` values by
editing `project.json`'s `clips`, not by inventing a second timeline schema.

### verify.py — real-footage verification kit
```
verify.py FILES_OR_FOLDERS [--quick] [--report verify.md] [--out DIR --keep] [--seconds 6] [--json]
```
Runs the toolchain on the user's own files (phone HDR, GoPro, OBS, Log, Zoom)
and prints a PASS/FAIL table per step (probe, copy cut, accurate cut, fit,
caption, overlay, look, export, loudness, silence, plus `color --to-sdr` for
HDR and `audio --downmix` for >2 channels). Exit code 1 if anything fails.
Each step runs with `--json`, and a failed one keeps its tool's own `kind`,
`reason`, `message` and `exit_code` (`error` is the one-line table cell); a
completed one carries the tool's `verified`. Steps that do not apply are listed
under the file's `skipped` (`quick`, `no_video`, `no_audio`, `not_hdr`,
`not_multichannel`, `input_unreadable`) and as SKIP rows in the report.
`--overwrite` and `--fast` given to verify.py reach every step, so a rerun into the same
`--out` replaces the earlier outputs. The outputs are kept in `--out`, or with `--keep` alone
in a new folder; either is the result's `out_dir` (`null` when they were deleted).
Run this first when a user hands over footage from a device you have not
seen before, and fix or report what fails.

### look.py — see the result
```
look.py INPUT [--tiles 4x3] [--width 1280] [-o sheet.png]         # contact sheet with timecodes (-o basename -> basename_sheet.png)
look.py INPUT --at 2.5 [--at 7] [-o basename]                     # single frames -> basename_2.500s.png
look.py BEFORE --compare AFTER --at 4 [-o cmp.png]                # side-by-side frame (-o basename -> basename_vs_AFTER_0_4.000s.png)
look.py SOURCE --at 12.5 --compare CUT --compare-at 0 -o start.png # requested in-point beside cut start
look.py INPUT --safe tiktok [--at 3]                              # shade what the app's UI covers
look.py INPUT --guides title,action,4:3 [--at 3]                  # broadcast safe-area outlines
```
`--guides` draws safe-area outlines on the PNG only (look.py writes no video, so a guide never
reaches a delivery): `action` 93 % and `title` 90 % of the frame (SMPTE ST 2046-1), and `4:3` the
centre 4:3 window of a wider frame with SD's 90 % action and 80 % title safe inside it (refused on
a frame that is not wider than 4:3). It combines with `--safe PLATFORM` (the app's own UI zones)
and works on a contact sheet's tiles as on a single frame; the result's `guides` lists them.
`--compare-at` sets the right-hand seek on the comparison file's clock. Repeat it once per
`--at`, in the same order. The default uses each `--at` seek on both sides. Each seek is
checked against its own file's duration (`kind: input` if past the end). A still picture
has one seek position, at zero. `comparisons`
pairs each PNG with its two requested seek times. Inspect the frames to judge the cut.
Outputs PNG. View it with the Read tool (or any image viewer) and judge the
frame like an editor would. Use `--compare` to show before/after to the user. `--safe NAME` (1.14) shades the zones that
destination's own UI covers -- TikTok's description block and like column, the Reels/Shorts
chrome -- on the sheet or the frame, so "is the caption readable" can be answered about the app
rather than about the file. The "wrong aspect" note compares the displayed frame, so a phone
file stored sideways is not flagged when the picture already matches the destination.

### caption.py — subtitles (static, animated, karaoke)
```
caption.py INPUT --srt FILE[:LANG] | --ass FILE | --text CUES.txt [--write-srt OUT.srt]
           [--mode burn|mux] [--srt FILE:LANG ...] [--track-title T ...] [--default-track LANG]
           [--audio-stream N] [--fps N] [--lang XX] [--offset TIME]
           [--max-lines N] [--min-duration S] [--wrap phrase|measured]
           [--font NAME] [--fonts-dir DIR] [--size N] [--color RRGGBB] [--outline N] [--outline-color RRGGBB]
           [--fit-size auto|on|off] [--min-size N] [--fit-size-scope file|cue]
           [--bold] [--box] [--position bottom|top|center|top-left|...] [--margin N]
           [--animate none|fade|pop|slide] [--karaoke [--highlight-color RRGGBB]] [--write-ass OUT.ass]
           [--emoji auto|color|png|mono|none] [--emoji-assets DIR] [--emoji-scale 1.0] [--emoji-max 60] [-o OUT]
caption.py --text CUES.txt --write-srt OUT.srt        # generate the SRT only
```
**Side files and `--overwrite` (2.2.4).** The files caption.py writes besides the
video -- the `.srt` from `--text`/`--transcribe` (or `--write-srt`), the generated
`.ass` (or `--write-ass`), `<output>_adjusted.srt`, `<output>_offset.ass` -- are
refused like the video when they already exist, all named together, before speech
recognition and before the first write, dry runs included; `--overwrite` replaces
them. A hand-corrected transcript next to the output is never replaced silently.

**Caption margins (1.17.2).** `--margin` is the **vertical** distance from the
edge, in ASS units against the 288-line script grid (default 30; with
`--platform` it becomes that destination's `safe.top`/`safe.bottom`, e.g. 22 %
of the frame height = 63 units for TikTok's description bar). It is the ASS
Style's `MarginV` and nothing else. The **side** margins come from the
destination's horizontal safe zone — `safe.left` / `safe.right` in
`scripts/_platforms.py`, 5 % and 14 % for TikTok, so a line stays off the
like/share rail — and with no `--platform` from the conventional
`(1 - SAFE_WIDTH_FRACTION)/2 = 5 %` border per side. The wrapper and `--fit-size`
measure against exactly that column (`play_w - MarginL - MarginR`), so the line
breaks the ASS states are the line breaks libass draws.

Before 1.17.2 `--margin` was written into `MarginL` and `MarginR` too: at TikTok
geometry that left a 240 px column on a 1080-wide frame and libass stacked one
word per line while the tool reported no wrap at all. The `subtitles`/
`force_style` burn path (no `--animate`/`--karaoke`) only ever set `MarginV` and
is unchanged.

**`--fit-size` (1.17): the size is fitted before a cue is split.** At the TikTok
caption size (24 ASS units against the 288-line script grid) a line has about
six em, so an ordinary sentence needs four lines — and `--max-lines 2` then cut
it into consecutive cues, so half of it arrived late. That was the size, not the
breaker. `--fit-size` walks the size down until every cue wraps within
`--max-lines`, and only then lays the cues out.

- `auto` (default) shrinks only a size the *skill* chose. An explicit `--size`,
  or a `brand.json` `styles.caption.size`, is a statement about the look and is
  never overridden.
- `on` always fits, `--size` or not. **`off` is 1.16.1 exactly, byte for byte**
  (a pinned ASS fixture asserts it).
- `--min-size` is the floor, default `ass_units(0.045) = 13` — **4.5 % of the
  frame height**, one floor for every destination (87 px of type on a 1920-tall
  frame, above the ~3.5 % where mobile legibility and the platforms' own caption
  UIs bottom out). Nothing per-platform is measured, so nothing is claimed.
- `--fit-size-scope file` (default) uses one size for the whole file; `cue`
  writes a per-cue `{\fsN}` override. A size that changes from cue to cue reads
  as a mistake, so it is opt-in — it exists for the one outlier cue that would
  otherwise shrink a ten-minute file. Each cue is laid out at the size it will
  be **drawn** at: a cue drawn larger has a narrower line in em, so wrapping
  everything to the file-wide budget and then drawing some cues large would put
  lines off the side of the frame.

The text is **never** touched: this skill does not rewrite, shorten or
paraphrase a caption to make it fit. Below the floor the cue is split exactly as
before and `fit_exhausted: true` says so, with `--min-size` named as the flag
that would go smaller and `|` as the manual break. `--min-size` above `--size`
is a `kind: input` refusal. `--mode mux` is unaffected: soft subtitles carry no
size, so a muxed track is neither fitted, wrapped nor split (a player wraps it at
the size it draws it; through 3.8.7 it was wrapped at the burn-in size), and
`--max-lines` or `--wrap measured` with `--mode mux` is refused.

Results, alongside the existing caption stats:
`fit_size`, `size_requested`, `size_used`, `size_floor`, `size_pct_height`,
`shrunk`, `fit_scope`, `fit_exhausted`, and `size_source` (`input` or
`platform-frame`).

**"caption text unchanged" (1.17.1).** When the drawn text equals the cues that
were handed in — nothing transcribed, no cue dropped, no cue *split* across two
consecutive cues and no glyph stripped by `--emoji none` — the summary says
`caption text unchanged: the cues were burned exactly as given (line breaks,
timing and type size only)` and the result carries `text_unchanged: true`. It is
the honest sentence for a report, made automatic: only the line breaks, the
timing and the type size ever move, and those do not count as a change. The key
is burn mode only; `--mode mux` never touches the text and omits it.

**Cues that can be seen (2.2.6).** A burn counts the cues it actually draws:
`cues_burned` (non-blank, overlapping `[0, duration]`) and `cues_outside`
(non-blank, wholly after the end or before 0) in the `caption` block, with a
warning note naming the outside count. When no cue is visible — the only cue
starts after the video ends, every cue is blank, or an `--ass` file has no
`Dialogue` lines — the run is refused with `kind: input` (`no cue falls inside
the video (0–3.0 s); first cue starts at 10.0 s`, `every cue is blank`), dry
runs included. `waveform.py --srt` passes the refusal on. `graphics.py` and
`overlay.py` treat whitespace-only `--title`/`--name`/`--text` as missing.

Under `--dry-run`/`--plan` on an input that does not exist yet there is no
geometry to measure. With `--platform` the destination's own frame is used —
that frame *is* what the real run will have, so the planned `FontSize` is the
one the run will burn. Without a platform nothing can stand in for the frame
and `size_used` is `null`, rather than presenting the requested size as a
fitted one. It is `null` too under `--transcribe --dry-run`, where there are no
cues to fit yet. `--fit-size-scope cue` sizes each cue only on the generated-ASS
route (`--animate`, `--karaoke`, emoji overlays); a plain SRT burn draws one size
and reports `fit_scope: file` with a note. With a caller's own `--ass` the file sets its
sizes itself, so `fit_scope` is `null` with a note.

| ASS size | px on 1920 | % frame h | em per line |
|---|---|---|---|
| 24 (default) | 160.0 | 8.3 % | 6.08 |
| 19 | 126.7 | 6.6 % | 7.67 |
| 16 | 106.7 | 5.6 % | 9.11 |
| 13 (floor) | 86.7 | 4.5 % | 11.22 |

Text cue format, one per line: `0:00-0:03 Hello`, `00:00:03.500 --> 00:00:06 Two | lines`,
or `00:00:03:15 --> 00:00:06:00 SMPTE non-drop-frame timecode` (`hh:mm:ss:ff`, frame count
converted with `--fps`, or the input video's own fps when `--input` is given and `--fps` is
not). An `@fps` suffix on a cue boundary overrides that rate. Use `hh:mm:ss;ff` for drop-frame
labels at 29.97 or 59.94 fps. An invalid or skipped drop-frame label is refused. If the cue rate
differs from the probed input rate, `caption_timecode_rate_mismatch` names the affected boundary
and the estimated time difference when the input has a stable frame rate and the label is
valid at that rate. Use seconds or
word-level timestamps from a transcript when the source has a variable frame rate.
Lines without a time run for `--auto-seconds` (3 s) after the previous cue. `|` is a line break.
For Hebrew, Arabic and other right-to-left cues, generated styles use libass's
whole-line bidirectional layout so edge punctuation and karaoke retain their reading order.
An authored `--ass` file uses the styles in that file.
`--animate`/`--karaoke` generate a styled ASS (PlayRes = video size) from the
SRT/text cues: `pop` is the short-form "bouncy" entrance, `--karaoke` fills each
word from `--color` to `--highlight-color` across the cue; `--karaoke-timing
energy` (default) follows the speech loudness in the audio, `even` splits the
cue equally (word timing is derived, not transcribed). SRT markup in the cues is styled the
way ffmpeg's own SRT route styles it: `<i>` `<b>` `<u>` `<s>` and `<font color>` become
ASS overrides and a `{\anN}` keeps its position, measured as no width; any other tag or `{...}`
stays text (escaped), and under `--karaoke` `<font color>` is dropped for the highlight's
colours. The ASS is kept next to the output, so the
user can hand-tune timings and re-run with `--ass`.
Emoji (1.15): `--emoji-assets DIR` is a directory of PNGs named by code point
(`1f389.png`, `1f1ef-1f1f5.png`, `1f469-200d-1f4bb.png` — the Twemoji
convention; Noto Emoji's `emoji_u1f389.png`, `emoji_u0031_20e3.png` are found too), also read from `brand.json` `styles.caption.emoji_assets` and
`FFMPEG_SKILL_EMOJI_ASSETS`. With one, the cue text keeps its place in the ASS
with an invisible placeholder reserving the emoji's box and each PNG is
composited on top (`--emoji-scale` sizes the box, `--emoji-max` caps the count).
Without one the run still succeeds and says `emoji: {"mode": "mono"}` plus a
warning; `--emoji none` strips them; `--emoji color` insists on a colour-capable
libass and refuses otherwise. An emoji is what Unicode draws as one by default: a text
symbol such as `♪ ✓ ★` is never one, and `♥ ✔ ☺` only with VS16 (`♥️`) or a skin tone
after them; the font draws the rest. Nothing is ever downloaded. What this machine can
do: `doctor --json` → `.fonts.emoji`. Details: `references/gotchas.md#emoji`.

Readable by default (1.12, rebalanced in 1.15): every cue is wrapped to the safe area — the
frame width minus the two side margins below, 90 % of it without a `--platform` — at the chosen
`--size`, measured per script — CJK and Thai count a
full em per character, Latin per character from a table read off DejaVu Sans (so
an all-caps line measures as wide as it draws), Cyrillic/Greek about 0.55,
Arabic/Hebrew 0.6, Devanagari 0.7, and a combining mark nothing at all —
breaking between characters for Chinese and Japanese (a katakana word stays whole) and at
spaces otherwise (Korean included: it is written with spaces between words, and a space
that stood at a break is kept when a later pass moves the break), but never between a
character and the combining marks that belong to it (Devanagari matras, Arabic and Hebrew points). Thai (1.16.1) is never
broken inside a run: it writes no space inside a phrase and the wrapper has no
dictionary, so the break goes where you put a space or a `|`, and a run with
none stays long on its own line — `caption.py` counts such lines as `overlong`
and says so. A cue that would need more than `--max-lines` (default 2) is split
into consecutive cues sharing its time; a cue shorter than `--min-duration`
(default 1.0 s) is held longer, never past the next cue's start; `--offset
TIME` shifts every cue (seconds, `mm:ss`, `hh:mm:ss.ms` or `hh:mm:ss:ff`, a
leading `-` for earlier) for `--text`, `--srt` and `--ass`. One `cues:` info line reports what changed;
with `--ass`, `caption.ass_shifted` / `ass_unshifted` count the Dialogue lines moved and those whose
timestamps could not be read (copied as they were), and `ass_malformed` the lines that could not be
read at all and are not counted as cues (each above 0 is a warning). A file you passed in is
never edited: the adjusted copy is written next to the output
(`<out>_adjusted.srt`, `<out>_offset.ass`) and burned instead — under `--dry-run`
/`--plan` the planned command names that same copy and the plan says where it
comes from, but nothing is written until the real run. `--min-duration` and
`--offset` also work with `--write-srt` alone; `--max-lines` does not, because
wrapping needs the input video's real frame size.

Phrase-aware breaking (1.16), `--wrap phrase` (default) — four rules over the
break positions that already fit, so a line is never widened and the line count
never changes: **R1** never inside a word, and a hyphenated token may break only
after its hyphen (never after a non-breaking `‑`, nor a leading/trailing
one); **R2** no line that is a lone digit, one or two punctuation characters, or
a single kana, checked at every boundary rather than only the last; **R3** for
Japanese and Chinese, a break is preferred after `。、！？」』），；：` and (Japanese
only) after a particle — a particle attaches to the word before it, so kinsoku
forbids opening a line with one — discouraged between a kanji stem and its
okurigana, and forbidden before a small kana, `ー`, a closing bracket or the
fullwidth `，；：．` (and after an opening bracket); in `phrase` mode the first
fill does not take such a break either while a permitted one fits, so a cue of three or more lines, and each
piece of a cue split past `--max-lines`, keeps the punctuation on the line it
ends; **R4**
for en/es/pt/fr/de/it, an article or preposition is kept with the phrase it
governs: the break before it is preferred and the break after it penalised (a
frozen table, matched case-folded; `--lang`, else the script detector, picks the
set, and with no language the union of the six is used). `--wrap measured` is 1.15's
width-only wrap exactly, kept so an older split can be reproduced. The result's
`caption` object carries the layout counts plus `wrap` and `phrase_breaks`.
For Chinese cues, phrase wrapping keeps a short list of common two-character words,
including `视频`/`視頻`, `效果` and `功能`, on the same line when they fit.
This list works in Simplified and Traditional captions, including when the script is
inferred. Use manual line breaks for other words that should stay together.
graphics.py takes the same flag for the labels that can hold more than one line
(the hook card, the meme lines, the sticker chip). The breaker never rewrites,
shortens or translates the text: a cue that cannot fit `--max-lines` is split
into consecutive cues, as it always was.

Several languages in one file (1.16): `--srt` is repeatable and each file may
carry a `:lang` suffix — `--mode mux --srt en.srt:en --srt ja.srt:ja --srt
es.srt:es -o ep.mkv` writes one deliverable with three language-tagged,
toggleable streams and copies the video and audio bit for bit. The suffix splits
on the last colon, and only when the tail is a BCP-47-shaped code *and* the whole
token is not itself a file on disk, so `C:\subs\en.srt` and a file named
`a:b.srt` are never mangled; a single `--srt` with no suffix still takes
`--language` (in a mux only: a burn reads `--language` as the script and wrap
hint, not as a track tag). `--offset` shifts every added track (each later one as a
`<output>_trackN.srt` copy); `--min-duration` lengthens the first `--srt`'s cues
only, and a note says so when it changed them. `--track-title` names a track (repeated in `--srt` order;
otherwise a frozen display-name table, and a code the table does not know gets
the code itself — never a guessed or translated name), `--default-track LANG`
marks one for auto-selection. Every other new track is explicitly marked *not*
default, because ffmpeg otherwise flags the first one itself -- so with no
`--default-track` a Matroska file really does leave every track off. Two tracks with the same code, a
code that is not BCP-47-shaped, a `--default-track` no track carries, and more
than one `--srt` with `--mode burn` are all refused. **Container note:** `.mp4`
and `.mov` accept several `mov_text` tracks but many players show only the
first, and MPEG-4 stores an ISO-639-2 code — a two-letter one is silently
dropped, so this tool converts it (`en` → `eng`); Matroska keeps the code you
give. Past two tracks in an MPEG-4 container the result carries a note
recommending `.mkv`. Two further MPEG-4 limits are reported rather than papered
over: it has no per-track title the muxer writes back (so `tracks[].title` is
`null` there, with a note) and it always enables its first subtitle track
whatever disposition is asked for (so that track is reported `default: true`,
again with a note). `.mkv` has neither limit. The result gains `tracks` and `subtitle_tracks`; check.py
prints an informational `subtitles` row (WARN for an untagged stream, never
counted in `failed`). The skill never translates and never generates a second
language.

Fonts by script (1.12): with no `--font` and no font named in your brand file, the
script of the cue text (Japanese, Chinese, Korean, Arabic, Hebrew, Devanagari,
Bengali, Gurmukhi, Gujarati, Tamil, Telugu, Kannada, Malayalam, Sinhala, Thai,
Lao, Khmer, Myanmar, Cyrillic, Greek) picks a font file
that covers it, logged as `font: <file>
(covers ko)`. Han-only text is read as Chinese unless `--lang ja|ko` (or
brand.json `"lang"`) says otherwise; `--language` is the same flag, and still
tags the subtitle stream under `--mode mux` and sets `--transcribe`'s language.
No font for the script fails the job (`kind: input`) instead of rendering boxes
— but only when fontconfig answered: with no working `fc-list` the coverage is
`unknown`, and the job runs with the font as given behind one info line. An
explicit font is always kept, with an info line when it does not cover the text;
`--fonts-dir` is searched first and checked with `fc-scan`, and a directory that
does not cover the script gets one line and a font resolved by script anyway. A directory
with no face named `--font` leaves libass to fontconfig, and `font_used` reports what
fontconfig resolves (`substituted: true` only when that is another family); one holding the
family only in other styles than the one asked names no `file`, with a note. `doctor --json` `fonts.scripts` lists what this machine can render. See
`references/gotchas.md#fonts-by-script` (RTL: use captions, not drawtext).

`--karaoke` uses real per-word timings when the transcript has them (a whisper
`<stem>.json` or `<stem>.words.json` next to the SRT, `{"segments": [{"words":
[{"word", "start", "end"}]}]}`); otherwise `--karaoke-timing` decides. The
highlight waits for the first word (the silence before it is an empty `\k` in
`sweep`, an event with no active word in `word`), and `--offset` moves the word
timings with the cues. With `--karaoke-style word` each word is its own event, and
`--animate` is spread over them as the cue's one envelope: it fades in at the
first event and out at the last, and a slide or a pop carries on across them.
`--animate slide` ends on the line's own anchor (`--position`, a cue's `{\anN}`,
the side margins).

`--mode burn` (default) renders subtitles into the picture and always
re-encodes both streams. `--mode mux` copies video and audio untouched and
adds the SRT as a separate, player-toggleable subtitle stream instead —
takes only a plain SRT (`--srt`/`--text`/`--transcribe`, not `--ass`, since
styling has no soft-subtitle equivalent) and no `--animate`/`--karaoke`. The
subtitle codec follows the output container: `mov_text` for `.mp4`/`.m4v`/`.mov`,
`srt` for `.mkv`, `webvtt` for `.webm`.
`--audio-stream N` (default 0, the first track) picks which audio stream of a
multi-track input (dubbed languages, M&E stems) is kept — applies to burn's
re-encoded audio, mux's stream-copied audio, `--transcribe`'s speech-to-text
source, and karaoke's energy-timing analysis alike, so all four agree on the
same track instead of each silently defaulting to whichever one ffmpeg's own
stream selection would have picked.
