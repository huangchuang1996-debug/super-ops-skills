# Schema detail: game loops

Open when writing `loop` or `loop.layers`, or checking the loop files and seam. Core loop rules are in [schema.md](schema.md).

The optional project `loop`, for music that repeats in a game: `{"start_bar": 0}` loops from the start of that bar (zero-based, like sections) to the end of the last bar. Bars before it play once as an intro. The render then also writes:
- `loop.wav`: 24-bit, with the loop points in a `smpl` chunk;
- `loop.ogg`: Vorbis, with `LOOPSTART` and `LOOPLENGTH` comments in samples;
- `loop.json`: the loop points in samples, seconds and bars.

In all three, everything that sounds after the last bar (note releases and reverb, up to `tail_seconds`) is folded back from the loop start. The WAV carries a cue point at every section start, labelled with the section id; `loop.json` lists them too, and with a constant tempo gives `bpm`, `bar_beats` and `beat_count`. `report.json` gains a `loop` entry with its checks and a description of the seam, and `review` asks about the seam. A loop from bar 1 gets no fade-in at the start of the file, because those frames replay on every repeat. See [game-music.md](game-music.md).

## Layers

Optional `loop.layers`, bus chain only, splits the loop into 2–8 layers for vertical layering: `{"start_bar": 0, "layers": {"base": ["strings", "harp", "bass"], "drive": ["drums", "timpani"], "lead": ["horn"]}}`. Every track belongs to exactly one layer. Each layer is also written as `layers/<id>.wav` and `.ogg`, mixed alone through the same buses and spaces with the master's gain and EQ but not its dynamics, and folded like the loop; together the layers add up to the mix before the master's compressor and limiters.
