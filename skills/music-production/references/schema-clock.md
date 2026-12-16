# Schema detail: clock, rubato, meters and tail

Open when writing `clock.rubato`, `clock.meters`, rubato `spans`, or checking `tail_seconds`. Core clock rules are in [schema.md](schema.md).

## Tempo and rubato

`clock.tempo` is a step map of [beat, quarter-note BPM] points starting at beat 0. Optional `clock.rubato` shapes it as played: `{"final_ratio": 0.6, "final_beats": 4, "phrase_ratio": 0.94, "phrase_beats": 1, "q": 2}`. The last `final_beats` slow to `final_ratio` of the written tempo along Friberg and Sundberg's (1999) final-ritardando curve (q = 2 a steady braking force, 3 softer), and the last `phrase_beats` before each section boundary ease to `phrase_ratio` and come back at its downbeat. A tempo point written inside either changes the tempo that is slowed, and the slowing goes on. Optional `spans`, `[[from_beat, to_beat, ratio], ...]`, lay further slowings along the same curve, each easing to `ratio` at `to_beat` and back at it; `excerpt.py` writes them so that a passage keeps the piece's ritardandi, which may begin before its first beat or end after its last. MIDI export, audio and every measurement share the played map; the project keeps the written one.

## Meter changes

Optional `clock.meters` changes the meter by bar: `[[1, [4, 4]], [9, [7, 8]], [10, [4, 4]]]`, starting at bar 1 with `clock.meter`, the bars in order, each meter as `clock.meter` takes it. Each bar is as long as its meter, and a section starts on a bar line; notes, controllers, tempo points and rubato spans stay in quarter-note beats from the start, so a 7/8 bar is 3.5 beats long. A composition script writes it as `Song(..., meters=[[9, (7, 8)], [10, (4, 4)]])`, and `part.note(bar, beat, ...)` and `song.harmony(bar, beat, ...)` place by that bar's length. The MIDI files a render delivers (score.mid, composition.mid and each part's) and `export-midi` carry each change as a time signature; review, analysis, excerpts and loops count written bars, and review reads a position's metric weight in its own bar's meter and compares a bar's rhythm only with bars of the same meter (our choice). A project with `meters` cannot use `swing`, whose pairs are counted from bar lines of one length.

## Tail

`clock.tail_seconds` is the time kept after the last bar for note releases and reverb (1 to 15; a master that still sounds at its end fails a full render's `tail_quiet`, and a draft says how much longer the tail would have to be: [outputs.md](outputs.md)). The render's files and `validate`'s `seconds` include it, so a piece asked for at a length is that long in its bars, and its files run the tail longer; a game loop folds the tail back onto its start.
