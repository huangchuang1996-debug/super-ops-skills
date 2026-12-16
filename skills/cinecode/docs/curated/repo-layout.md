# What is inside: the kit and a film folder

Detail file for `README.en.md` and `README.md` (§ Detail Files). Open this file when you want the repository layout, the layout of a film folder the kit sets up, or where things are saved.

## The kit

```text
cinecode/
├── SKILL.md              the skill: the flow, the questions and the hard rules; every film chat starts here
├── AGENTS.md             the entry point for agents that read AGENTS.md
├── references/           the craft guides
│   ├── quick-mode.md     Quick mode, step by step
│   ├── film-mode.md      Film mode: six approved steps
│   ├── writing.md        script, hook, prediction test, overlap check
│   ├── looks.md          look, light, texture; with craft.md and finish.md
│   ├── camera-moves.md   camera language; motion with motion.md and motion-design.md
│   ├── typography.md     type; sound.md for sound, music-video.md for your own song
│   └── purpose-*.md      cinematic film, or ad and product
├── scripts/              the tools (Python standard library and Node)
│   ├── init_film.py      sets up the film's folder
│   ├── make.py           stills, draft and final, one command each
│   ├── capture.mjs       frame-by-frame render in headless Chrome
│   ├── deal.py, dice.py  sparks and the outside dice
│   ├── direction.py      the style board; with styles.py, asset_search.py, fonts.py
│   ├── mix.py            the mix; master_audio.py (−14 LUFS), tts.py (narrator), beat_grid.py
│   ├── qc.py             quality checks; with scene_check.py, words_check.py
│   └── guard.py          the guard: enforces the rules on the spot (with hook.cjs, Claude Code)
├── templates/            a new film's files and the Quick mode starter page
├── starter/              the three.js scene: eight looks, named camera moves, a type layer
├── styles/               58 style recipes (51 from lemo-opuscar, MIT; 7 the kit's own)
├── docs/                 README images and the font library
└── tests/                the test suite, run on Windows and Linux on every push
```

## A film folder the kit sets up

```text
my-film/
├── <title>.mp4           the finished film
├── STATE.md              where the film stands; every new chat continues from here
├── film.html             Quick mode: the film itself, one page of code
├── ROADMAP.md, SCRIPT.md Film mode: roadmap and script; the scenes live in engine/
├── refs/, research/      your references and the research
├── audio/, assets/       sound and downloaded material; their licences in LICENSES.csv
├── review/, renders/     check frames and drafts
└── tools/                this film's copy of the kit's tools
```

## Where things are saved

Each film is its own folder (the finished film sits at its top as `<title>.mp4`). What carries over from film to film lives in `~/.cinecode/`: your API keys (`keys.env`, entered once), saved formats, the taste log and download caches. The kit's own folder is never written to.
