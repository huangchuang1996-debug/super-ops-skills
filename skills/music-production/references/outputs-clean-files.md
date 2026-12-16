# Clean and files.json — full detail

Full detail for the `clean` report and `files.json`/`files.journal` in every folder. Start at [outputs.md](outputs.md) for the essentials and what stays local when sharing.

## clean (its report)

`studio.py clean` writes nothing of its own; `--json` prints its report: `dry_run` (true unless `--remove` was given),
`listed` (each folder it takes files from, or would: `kind` render, round, audition, review or cache entry, `path`, `bytes`,
`whole` whether the folder goes (with any empty folder in it; clean touches no other empty folder), and `kept_inside`, the first 20 of what stays in it: files no tool recorded or changed
since, and the folders inside it that stay, ending in `/`),
`bytes`, `kept` (the folders kept: a round by its own folder, which stays whole with its render) and `cache_entries_kept`, `left_alone` (folders of another piece, whose piece cannot be read, with no
files.json (made before 0.4.0), a render, round or audition at work, or inside one, a folder of which nothing can go
(`why` names what stays in it: a file no tool recorded, a take a kept render plays), a cache that cannot be shown to be this piece's or whose entries a render that stays may play (`kind` cache), cache entries holding files renders did not write there or that changed since: `kind`,
`path`, `title`, `why`) and `not_removed` (what was held open or in use by a render, with the
`error` and, for a folder, `bytes_removed`, what of it did go).  A render, round or audition holds its folder's lock file `work.lock` while it runs and removes it when it
ends, `analyze` and `compare` hold the renders they read, and clean takes the same lock before it looks inside a
folder, keeping it, and those of the tool folders holding it, until it is done there; its dry run looks at each lock
without creating any.

## files.json (every folder)

Every folder a command makes for what it writes (a render, a round, a review, an audition, a cache entry) holds `files.json`; a project's own folder, where `words`, `start` and `vst3 setup` (its `vst3/`) write, holds none, nor does the folder of `vst3 check`'s profiles, and `clean` takes nothing there that a record does not name. It has `kind` (`music-production files`) and `files`, each file the tools
wrote there (`files.json` itself apart) by its path relative to the folder, with its size, modification time and file number (`st_ino`). `clean`
removes a file only while that record lists it unchanged, as Ninja's clean tool removes only the outputs its build log
names (Ninja manual); a file put in such a folder, or changed since, stays, and so does a copy put in a file's place,
even one that keeps its size and time. A folder copied elsewhere, rather than moved, is so not the tools' any more:
`clean` leaves it and `--resume` refuses it. Installed banks and tools keep one in the runtime folder: an installer
replaces only what it recorded there and sets anything else aside as `<name>.replaced-<time>`.

While a render works, its folder and each cache entry it writes also hold `files.journal`, appended line by line: each
new file's name before the file is made and again, with its file number, once it is made (the render writes every file
under a new name of its own and gives it its name when it is whole), and each file's size, time and number before it
takes its name, as a database logs a change before it makes it (PostgreSQL documentation, Write-Ahead Logging). A
killed render so leaves only files its record or its journal proves: `--resume` removes those half written and takes
up the rest, and `clean` removes them with the recorded files. A name alone proves nothing: the journal proves the
file it noted, by its number, so a file put later under a name it holds, a copy even, is not the render's, and a
render killed in the instant between making a new file and noting it made leaves that file unproven. `--resume` names
such a file and stops, and `clean` leaves it. A file the render made stays the render's whatever is written into it
afterwards, as the programs it runs write their output into the file made for them: the temporary files of a render
(`.<name>.<random part>`) are its working space, so copy elsewhere what a stopped render left under such a name and is
worth keeping, before the next `--resume` or `clean`. A program the killed render had started (FluidSynth, FFmpeg, the
Surge host) can run on to its end and hold its new file meanwhile, which Windows will not let go: that file stays, the
journal naming it, until the next render or `clean` removes it. One case more leaves a file nothing proves: a
`--resume` or `clean` run before such a program has opened its output removes the file the render made for it, and the
program then makes another under that name (FluidSynth opens its output once its SoundFont is loaded: 0.1 to 6 seconds
after it starts on the three banks we measured, on one machine). That file stays too, named, until it is removed by
hand; the master is the same. The journal goes when the render ends and its record lists everything. A cache entry
keeps a `files.json` of its own, of what renders wrote in it, and `clean` removes an entry by it; an entry of 0.4.0,
which has none, goes by the names renders gave their files, its key and its receipt, as before. A render killed before
its first file, `render_input.json` (which names the piece too), leaves a folder `clean` cannot tell for a render's:
it stays, and `--resume` takes it up.

