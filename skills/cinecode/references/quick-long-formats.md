# Quick mode: long films and saved formats

Detail for `quick-mode.md` §7 (long films) and §8 (saved formats). Read it when the film runs long or a format is saved; the main document keeps the rules in brief.

## Long films (up to about 3 minutes): one film in chapters

Chapters of 15–30 s are an internal structure for edits and renders; the viewer sees one film.

- **One arc:** each chapter is caused by the one before and the film builds to its ending; a turn, when the story has one, happens once.
- **One visual language:** the same recipe, palette family, type, texture and camera rules; light may develop, never jump.
- **Motifs travel:** a motif introduced early returns transformed; tracked in `STATE.md`.
- **Seams connect:** a match cut, motion carried over the cut, a morph of the motif or a J/L-cut; no unmotivated hard breaks; a smash cut only where the story asks for the shock.
- **One music track** on one `BPM` grid; sections (intro, build, peak, release) change on bar lines; the motif returns changed at the end.
- **Beats by chapter** at the gate, as one flow (the first progress stills come from four chapters and should look like one film): `C1 0:00–0:20 <what happens> · motif: <the motif> · <the camera line> · → C2 <the seam>`.
- **Variety within unity:** adjacent shots vary scale, tempo, move and text treatment; every chapter has an event; the big moves (dolly zoom, freeze, smash cut, speed ramp) once each at most.
- **Unity check:** watch every seam at 1× with sound (`python3 tools/qc.py strip renders/film-v1.mp4 <seam − 1> 2 6`); a seam that reads as a new clip gets a better transition or the motif across it.
- **One file, per chapter:** scene functions named `c3_bridge`, `SCENES` rows with `chapter: 'C3'`, chapter starts in `CUES`; a note on chapter 3 edits only `c3_*`.
- **Render time:** Canvas 2D runs at about 20–60 frames a second on a recent Mac, so 3 minutes (4,320 frames) takes minutes; heavy three.js chapters 10–30. Drafts at half size; finals in the background.

## Saved formats: the same language again

A film the user liked can become a format: the next film speaks its language about a new idea. A format is never a copy.

- **Save** (on request, after the final): `python3 tools/formats.py save "<name>" --rhythm … --hook … --ending …` keeps the source film's files and writes `FORMAT.md`; fill its language lines from the card (look and medium, palette logic, type style, camera and form, rhythm, hook, ending, sound language, atmosphere), each as a way of making the film, not a value, and naming no object, word or image of the source film: those are its content. One question before saving: does anything return in every film as the format's signature (★ none · the closing image · the opening move · a sound · own)? Each pick is saved with `--keep "<the signature>"` in its own section; only those return.
- **Use:** `formats.py list` → `python3 KIT/scripts/init_film.py <short-name> --quick --format <name>`: the new film starts from the fresh template with `FORMAT.md`, and the source film's code only as `research/format-reference.html` (to look up how a technique was drawn). Ask only the idea, and the length when it differs; when the format's sound language names a recording, one more question for the music (★ a new track in that genre and tempo range, three previews, `sound.md` §8 "A real recording"), never a score written in code in its place.
- **The card** writes each language line again for the new subject and says how it meets it ("palette logic: <the rule>, here <how this film meets it>"); the type is the same face or a sibling of the same voice; the hex values may change by the same logic.
- **Always new:** the story, every word, every scene and image (the hook's subject, every shape and the ending's image come from this idea; the source film's own images never return, unless FORMAT.md keeps one on purpose as the signature), CUES and SFX, and the music itself: a new progression, motif and arrangement in the same genre, tempo range and family of players. `make.py draft` holds a draft whose score, scenes or cues are the source film's again (FORMAT COPY).
