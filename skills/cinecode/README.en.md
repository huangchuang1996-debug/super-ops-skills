<p align="center">
  <img src="docs/media/lockup.png" alt="cinecode" width="560">
</p>

<p align="center">
  <b>Films written in code.</b><br>
  Short films, long YouTube videos, ads, explainers and music videos. You bring the idea and the taste; an AI coding agent writes the script, builds every frame in code, designs the sound and hands you a finished MP4.
</p>

<p align="center">
  <a href="README.md">Türkçe</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="#install">Install</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#faq">FAQ</a>
</p>

<p align="center">
  <a href="https://github.com/sarpstar/cinecode/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/sarpstar/cinecode/tests.yml?branch=main&label=tests&style=flat-square" alt="tests"></a>
  <img src="https://img.shields.io/badge/license-MIT-C37232?style=flat-square" alt="license: MIT">
  <img src="https://img.shields.io/badge/agents-Claude%20Code%20%C2%B7%20Cursor%20%C2%B7%20Codex%20%C2%B7%20Antigravity-1a1a1a?style=flat-square" alt="agents: Claude Code, Cursor, Codex, Antigravity">
  <img src="https://img.shields.io/badge/render-three.js%20%C2%B7%20ffmpeg-1a1a1a?style=flat-square" alt="render: three.js, ffmpeg">
  <a href="https://x.com/sarpstar"><img src="https://img.shields.io/badge/X-%40sarpstar-1a1a1a?style=flat-square&logo=x&logoColor=white" alt="X: @sarpstar"></a>
</p>

<p align="center"><sub>30 seconds from films made with cinecode. Every frame is rendered from code in headless Chrome. Gallery: <a href="docs/curated/films-gallery.md">docs/curated/films-gallery.md</a>.</sub></p>

It runs on your own computer: best in **Claude Code** (desktop app, VS Code extension, terminal), also in **Cursor**; users have run it in Codex and Antigravity too. No paid service is required; a narrator, only if you want one, uses your own Gemini key (free tier), ElevenLabs, or a free Turkish voice.

## What you can make

- **Short films, made of code.** Say what's on your mind in one sentence; you shape the rest together. The agent crosses your idea with something real drawn at random from the world (a museum piece, an animal, a photo from space, an old invention, a historic site, a craft), so you get takes you hadn't thought of yourself; suggestions are checked against films you've already made, so you never get the same film twice. You choose what the film is made of (3D with real light, 2D animation, paint, ink, paper, clay, motion graphics or pixels), pick the look from a board of stills from real films, and approve the first two scenes before the whole film is built.
- **Long videos for YouTube** (10 minutes and more, Film mode in acts and chapters): a researched script where every claim about a real person or event carries its source; an open question in the first minute and a curiosity map; a narrator in your language with its own voice treatment, never the raw engine; archive photos, maps, documents and footage from open archives, plus code where no picture exists (self-drawing maps, counters, diagrams, rebuilt places); chapter cards when the form wants them; music chosen by ear per act; a −14 LUFS master and credits file.
- **Ads and product films.** Your product, colours, fonts, logo and call to action; the product built in detail and lit like a studio shot, software gets UI hero shots; a specificity test keeps the film from fitting any other brand; 9:16, 1:1 and 16:9 versions with safe areas.
- **Explainers for social video.** Vertical films of 30–60 seconds: a question in the first second, kinetic type from an open, Turkish-checked font pairing, diagrams that build line by line, words that read at phone size.
- **Music videos.** Bring your song: its beat grid is measured, the cuts sit on its bars and the hits on its beats, one picture for each lyric line.
- **Like a video you love, but different:** its form is measured (cuts, tempo, light, colour) and the film is made new on it, never from its frames.
- **An edit of your own footage:** a talking head or a screen recording cut from a word-timed transcript, pauses trimmed, graphics timed to the words.
- **A series in one format:** save a film's format and make the next episode in it.

From a 15-second clip to films of ten minutes and more. Quick mode: up to about 3 minutes in one session; Film mode: longer films through approved steps. Longer film, more time and usage.

## How it works

1. **You say the idea.** One sentence is enough; a full brief goes straight to work.
2. **It asks a few questions** (the idea's readings, the medium, length and format, the look, the sound and the music), each with a recommended answer marked ★.
3. **It shows the plan** as text: the beats second by second and a director card you can change line by line. Then two scenes as stills, before the rest is built.
4. **It renders a draft,** checks it (motion from the first frame, loudness, legibility, repeats), and an independent viewer watches it cold. Your notes change only what they touch.
5. **The final:** full size, mastered to −14 LUFS, with the credits file.

## Two modes

The agent asks this first and recommends one.

| | **Quick mode** | **Film mode** |
|---|---|---|
| In one line | the whole film in one file, a few questions, a low-res draft, 1–2 revisions | roadmap and script approved first; then stage by stage with your OK, or straight to the draft; research, layered sound |
| Best for | anything under about a minute, brand and client pieces included; social clips, explainers, ads, up to about 3 minutes; about 3 approvals | longer films with several scenes, research or archive material: documentaries, narrated pieces, festival shorts; 6–8 approvals staged, about 3 straight through |
| How | questions → optional research → plan as text → two scenes as stills → low-res draft → up to 2 revision rounds → final render | 6 questions → roadmap → script → style frame → animatic → render; stage by stage, or straight to the draft |
| Picture | one self-contained `film.html`: scenes as functions of time, Canvas 2D or three.js / WebGL | three.js scenes, eight look presets, per-shot renders |
| Sound | designed from version 1 in the same file (Web Audio, offline): ambience per scene, cue-table effects, one shared reverb, arrangement-table music | a designed sound identity: layered beds, foley, hero moments, voice and music |

You can start in Quick mode and move a film to Film mode later: the beats become the roadmap. Full tables and step-by-step flows: `docs/curated/modes-and-purposes.md`.

## Two purposes

Asked together with the mode: the mode decides how deep the work goes, the purpose decides what kind of film it is.

| | **Cinematic film** | **Ad & product** (brand, launch, promo, explainer) |
|---|---|---|
| Aim | a story, mood or art piece that looks filmed, not rendered | a film that belongs to one subject, says whose it is and what to do next |
| Picture | shallow focus and lens character, grain, operator inertia, on-request 180° motion blur, print-curve tonality and gate weave | specificity and competitor test, lower-third names, UI hero shots, your brand colours and fonts, end card with a call to action |
| Sound | ambience-led, a signature sound, the music your pick | narrator + music by default |
| Delivery | the format you choose | 9:16, 1:1 and 16:9 with safe areas |

Details: `references/purpose-cinematic.md`, `references/purpose-ad.md`, `references/footage-edit.md`. Motion, camera vocabulary, fonts, sound sync, the hook, one action per shot and the checks are shared by both.

## What you get

A writing system (diverge then converge, ending first, show don't tell, banned-cliché list, read-aloud and 30% cut pass), a named camera and transition vocabulary, a Quick mode starter with deterministic timeline and Web Audio voices, eight look presets plus a custom-look path, a voice treatment per film, a direction board, designer-grade typography with a taste log, sound design essentials, and small dependency-free tools. Full list: `docs/curated/features.md`.

**Built-in rules (both modes):** the first 2 seconds move from frame 1 (measured); every frame is a pure function of time (identical re-renders); every outside file gets a licence row when downloaded; long renders run in the background with a status file; the agent looks at small contact sheets, not full frames, which keeps cost down.

## Requirements

- An AI coding agent that can run local tools: **Claude Code** (desktop app, VS Code extension or terminal); **Cursor** or another agent that can run tools (Codex, Antigravity…) works too. The regular chat at claude.ai cannot run tools on your computer; Claude Code can.
- Node.js 22+, Python 3.9+, ffmpeg and Google Chrome (or Chromium / Edge); the agent installs what is missing, with your OK. Nothing else, on Windows either (the kit runs in Claude Code's PowerShell, no bash; Git only installs and updates it, never renders). If the kit's guard does not run in a Claude Code session, the setup says GUARD OFF (tests run on Windows and Linux on every push, macOS before each change; a whole film made on Windows is not tried yet). The hooks need Claude Code 2.1.295 or newer; on an older client the guard may not register and the film still runs.
- A GPU that Chrome can use (any recent Mac, or a PC with a working graphics driver).
- Disk space: Quick mode pipes frames straight into the MP4, a few hundred MB is enough; Film mode needs a few GB per film while rendering.

Missing one of them? Just start: the agent checks the machine first and offers to install what is missing (it asks before installing anything). Nothing else is installed: the scripts use only built-ins, and three.js loads pinned versions from a CDN. Free Turkish voices (EMA Lightning, VoxCPM2, Ahenk) are optional; see `docs/curated/install-and-requirements.md`.

## Install

Open Claude Code (desktop app **Code** tab, VS Code extension or terminal) and say:

> Install the cinecode skill from https://github.com/sarpstar/cinecode

It fetches the kit with git into `~/.claude/skills/cinecode` (Windows: `%USERPROFILE%\.claude\skills\cinecode`); on a Windows computer without git it installs git first (`winget install --id Git.Git -e`), after your OK. Then open a new chat. Later, **"update cinecode"** brings the newest version. Install it in one place only.

By hand, in one line:

```bash
git clone https://github.com/sarpstar/cinecode.git ~/.claude/skills/cinecode
```

The skill starts on everyday film, animation and ad phrases ("kısa film", "animasyon", "reklam filmi", "ürün videosu", "tanıtım videosu", "make a short film", "product video", "ad"). Per-agent install steps: `docs/curated/install-and-requirements.md`.

## Quick start

1. Open an empty folder in your agent.
2. Write your idea. The idea is all you need; leave the rest out if you are not sure, and the agent asks:

   ```text
   Let's make a film with cinecode: <what it is about, a sentence or two>.

   (Add these if you know them; leave them out and the kit asks:)
   Length: <15 s / 1 min / 5 min…>
   Where it will be shown: <Instagram vertical / YouTube horizontal…>
   Sound: <a narrator / no voice / my own song: file>
   Look: <a film, a photo or a painter you have in mind, or "suggest one">
   ```

   Leave the mode out: the agent suggests one from the size of the work. The less you write, the more it asks; a complete brief goes straight to a draft without questions.
3. Pick a mode and a purpose (cinematic film, or ad & product), answer the questions in one or two short rounds (recommended option marked ★).
4. Approve or change at each checkpoint. The finished film lands at the top of the film's folder as `<title>.mp4`.

## FAQ

**Code only, or hybrid?** Code is the core: the pictures are made by code, at no model cost. The longer and more factual a film is, the more real material joins it where code cannot show the real thing: open-archive footage and photos (Wikimedia Commons, the Internet Archive, NASA, museums) and Pixabay stock (your free key, asked once), each logged with its licence and credited. For sound the kit recommends a recorded score and ready-made CC0 effects; fully synthetic sound is a choice. You can add your own footage, photos and recordings. If you connect an image or video generator yourself (Higgsfield, fal or another), the agent uses it only when you ask, as a last resort; it never suggests one. Faces work best stylised or as silhouettes.

**Do I enter my API key for every film?** No. The first time narration needs one, enter it once: the agent opens the key file in your text editor with an empty `GEMINI_API_KEY=` line; paste the key after the `=`, save and close (or, in a terminal, `python3 tools/keys.py set GEMINI_API_KEY`, typed without showing). Later films reuse it; keys in an older film's `.env` move with `keys.py import`. Keys never go into a film folder or a repository.

**How do I know what it can do?** Ask: "what can you make?" ("neler yapabilirsin?"). You get a short menu: a short film, an ad or product video, a music video on your song, a film like a reference video, an edit of your own footage, a new film in a saved format, a look through the styles. Or just say what you want; the agent takes the right route.

**Which mode should I pick?** Quick mode for a finished film today or frequent posting; Film mode when one piece has to be as good as it can be.

**How long does a film take?** In Quick mode a 30-second film is one short session (questions, plan, two scenes, draft, final render). In Film mode a 30-second film is usually a few sessions (interview and roadmap in minutes, script and style frame in one sitting, render in minutes on a recent GPU). Most of the time goes into your notes, which is the point.

**Do I need a powerful GPU?** Any recent Mac (Apple silicon) or a PC with a working graphics driver is enough (the agent checks at the start, `capture.mjs --probe`). Without a GPU, rendering falls back to the CPU: fine for tests, slow for a whole film.

**Can I use my own references?** Yes: drop images into `refs/` and links or film titles with timestamps into `refs/links.txt`. Copyrighted references are for mood only, never in frames.

**Can I use my films commercially (ads, client work, monetised channels)?** As far as the kit is concerned, yes. Every font it deals or finds is under a licence that allows commercial use with nothing owed on screen or in the description (SIL OFL, Apache, MIT, Ubuntu Font Licence, CC0); the font is used in the picture, never sold or shared as a file. Four curated faces come from Fontshare (ITF Free Font License): free for commercial work too, but you download them yourself and never pass the files on. Agent-found references are mood and shape only; an image or a sound enters the film only with a licence that allows it, logged in `LICENSES.csv`. Your own logos, brand fonts, footage and songs stay your responsibility. Open music and images: only public-domain, CC0 and CC BY material, and CC BY-SA for images (CC0 first for music), each licence recorded with credits written beside every final; check an item's source page before you publish, and keep the credits file with the film (it answers a YouTube Content ID claim on a CC BY track). Whoever publishes a film is responsible for its licences; the kit comes as is (MIT licence). This is not legal advice.

**Where do I write the credits?** In the video's description (YouTube) or the post's caption (Instagram, TikTok, X), nowhere on the picture. Every final leaves `<title>-credits.txt` beside the film: paste it as it is. Public-domain and CC0 material needs no line (the file lists it anyway, briefly); CC BY and CC BY-SA material needs its line, with the licence link the file already carries.

**Where do my films go? Where is my film? Do I need git?** The finished film lands in your film folder as `<title>.mp4`; the agent gives you the path, and that file is all you need. Films go into the folder you started the agent in, and "continue" lists them by name. You never have to touch git: if installed, the agent keeps a local history of the film's text files (so a bad edit can be undone). Nothing is uploaded anywhere, and videos are not part of it. Full answers: `docs/curated/faq-detail.md`.

**I liked a film. Can the next one have the same format?** Yes. Say "save the format" ("formatı kaydet") after the final; next time say "same format" ("aynı formatta"). The look, type, sound, camera style and rhythm are kept, only the idea is asked, and the scenes and words are made new for it. Formats stay on your computer (`~/.cinecode/formats`).

**How many tokens does a film use, and how do I see it?** A 30–60 second Quick film usually takes 100–250 steps; every step re-reads the whole chat, so when the chat has grown, the kit offers to continue in a new chat (nothing is lost: the film lives in its files). `python3 tools/usage.py` shows each chat's tokens (Claude Code). Turning off skills and connectors a film does not need makes every step cheaper. Full answer: `docs/curated/faq-detail.md`.

**Which languages?** The agent replies in your language. Subtitles are off unless you ask (at most two languages, stacked).

**Offline?** Rendering, mixing and the checks work offline, and so does the Quick mode starter (Canvas 2D, Web Audio); searches need the network (references, music, first font and style downloads, then cached). Full answer: `docs/curated/faq-detail.md`.

## Tests

From the kit folder run `python3 -m unittest discover -s tests`; put `CINECODE_BROWSER_TESTS=1` in front for the real Chrome and ffmpeg tests. The suite runs on every push on Windows and Ubuntu. Report problems on GitHub.

## Credits

Made by Sarp Yıldız ([@sarpstar](https://github.com/sarpstar)) together with Claude, in Claude Code and Cursor. MIT licence, see [LICENSE](LICENSE). Built on three.js (MIT) and pmndrs/postprocessing (Zlib), loaded at render time. Styles from lemo-opuscar (LemoLab, MIT); beat grid and music-video lessons follow opus-video-skills (MIT), rewritten; recorded instruments and ready sound effects are CC0; typefaces from Fontsource. Full attributions: `docs/curated/credits.md`.
Repository: [github.com/sarpstar/cinecode](https://github.com/sarpstar/cinecode)

## Detail Files

Detail that lives outside this page. Open each one with `muse.read`:

- `docs/curated/films-gallery.md` — the reel and the gallery of films made with cinecode (12 films with kinds and lengths). Open for examples of what the kit makes.
- `docs/curated/modes-and-purposes.md` — the full two-mode and two-purpose tables, the Quick mode step-by-step, the Film mode six steps, the built-in rules, and who does the work (helpers, context discipline, guard hooks). Open when running a production flow or choosing a mode/purpose in detail.
- `docs/curated/features.md` — the full "What you get" feature list: writing system, camera vocabulary, Quick starter, look presets, voice treatments, direction board, typography, sound, tools. Open when you want a feature described in full.
- `docs/curated/install-and-requirements.md` — per-agent install steps (desktop app, VS Code extension, terminal, Cursor, other agents) and the free Turkish voices (EMA Lightning, VoxCPM2, Ahenk). Open when installing in a specific agent or setting up narration voices.
- `docs/curated/repo-layout.md` — the repository tree, the layout of a film folder, and where things are saved (`~/.cinecode/`). Open when you need to find a file or a script.
- `docs/curated/faq-detail.md` — the longer FAQ answers (where films go, tokens, offline) and the test suite instructions. Open when the short FAQ answer is not enough.
- `docs/curated/credits.md` — the full attribution list (three.js, lemo-opuscar, opus-video-skills, motion-graphics-skills, VCSL, Fontsource, and all rewritten sources). Open for complete credits.
