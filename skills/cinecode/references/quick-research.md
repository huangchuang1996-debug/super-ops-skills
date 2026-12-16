# Quick mode: research detail

Detail for `quick-mode.md` §1b (research in the background). Read it when research runs; the main document keeps the gates and the two-kinds rule.

## Look references (always, unless references are skipped)

2–3 films or cinematographers the card points to, the user's own names first ("Villeneuve" → *Blade Runner 2049*, *Sicario*, or `cat:Roger Deakins`), 1–2 stills each:

```bash
python3 tools/asset_search.py search --q "<film title>" --sources filmgrab --n 6 --out research/look-<a>
python3 tools/asset_search.py search --q "cat:<cinematographer or director>" --sources filmgrab --n 3 --out research/look-<b>
```

FilmGrab stills are mood only: copyrighted, never in the film or git; the first stills are compared with them side by side.

**Pick films by their light and frame, never by their topic:** a film about the same topic is not a reference for how this frame must look. Ask what the frame must look like (its light, its colour, its framing) and name films whose pictures look like that. A title search takes stills from across that one film (a wrong or missing title says so; fix it); search 6 and keep the 2–3 that show the light you mean, dropping faces and wide shots that say nothing about it (`board --drop look-<a>:1,4`). A `cat:` search gives one still from each of that person's films, whatever they look like; prefer titles. When the look lives in ads or product films rather than features (macro products, food, watches), FilmGrab has little: say so in one line, and let the style's poster and the subject references carry the look.

## Subject references (real places, objects, costumes, creatures only)

The key elements, counted by length (`craft.md` §0: 2–3 for 15–30 s, 3–5 for 60 s, 2 per chapter beyond), one search each, English, the shape in the words (the part of the thing that is seen, never only the place it is in):

```bash
python3 tools/asset_search.py search --q "<element>" --sources wikimedia,met,aic --n 2 --out research/<element>
```

(`aic`, `cleveland` or `rijks` for artworks, `nasa` for space.) Drop off-topic results, tourist snapshots, duplicates, another brand's product (a real brand's watch, car or bottle is someone else's design), illustrations and museum pieces from another era unless the film is about them (`board --drop <folder>:<numbers>`); a weak board is worse than a short one.

## One board

Look references first, with `refs/` (the same picture twice is left out by itself); read only its summary lines (one per reference and a measured palette), never single images or the full JSON:

```bash
python3 tools/asset_search.py board --dirs research/look-<a> research/look-<b> research/<element> --per 3 --refs refs --out research/board-v1
```
