# Modes, purposes and the production flows

Detail file for `README.en.md` and `README.md` (§ Detail Files). Open this file when you want the full mode and purpose tables, the step-by-step production flows, or the rules for who does the work.

## Two modes

The agent asks this first and recommends one for your goal.

| | **Quick mode** | **Film mode** |
|---|---|---|
| In one line | the whole film in one file, a few questions, a low-res draft, 1–2 revisions | the roadmap and the whole script approved first; then production stage by stage with your OK, or straight to the draft; research, layered sound |
| Best for | anything under about a minute, brand and client pieces included; social clips, explainers, ads, pieces up to about 3 minutes; a short film's first draft in minutes, about 3 approvals | longer films with several scenes, research or archive material: documentaries, narrated pieces, festival shorts; about 6–8 approvals stage by stage, about 3 straight through |
| How | a few questions (incl. the medium, voice-over, music and references) → optional research (stills from films that look like yours, plus real shapes where the subject is real) → the plan as text (beats, director card, the reference board) → two scenes as stills for your OK, then the rest → low-res draft → up to 2 revision rounds on drafts → final render | 6 questions → roadmap → script → style frame → animatic → render; stage by stage each with your OK, or straight from the script to the draft |
| Picture | one self-contained `film.html`: scenes as functions of time, Canvas 2D or three.js / WebGL, on-screen text | three.js scenes with eight look presets, per-shot renders |
| Sound | designed from version 1 in the same file (Web Audio, rendered offline): an ambience bed per scene, effects on the picture's cue table, one shared reverb, music from an arrangement table | a designed sound identity with layered beds, foley, hero moments, voice and music |
| Agents | one main chat builds, renders and revises (fast); research in the background, helpers only for the prediction test, the overlap check, narration takes and an independent viewer of each draft | the main chat builds what it holds; helpers take the independent parts in parallel (sound, narration, research, review) and the chapters of a long film |

You can start in Quick mode and move a film to Film mode later: the beats become the roadmap.

## Two purposes

Asked together with the mode: the mode decides how deep the work goes, the purpose decides what kind of film it is. Everything after it (question defaults, references, gates, checks) follows the purpose.

| | **Cinematic film** | **Ad & product** (brand, launch, promo, explainer) |
|---|---|---|
| Aim | a story, mood or art piece that looks filmed, not rendered | a film that belongs to one subject, says whose it is and what to do next |
| Picture | the cinematic pass: shallow focus and lens character, grain, an operator's inertia, and on request (off by default) 180° motion blur on fast moves, film tonality from the kit's own print curve and gate weave; camera moves chosen for each shot | the specificity and competitor test, names on screen as lower thirds, UI hero shots for software, your brand colours and fonts (open fonts from Fontsource; your own brand font stays local), an end card with a call to action |
| Sound | ambience-led, a signature sound, the music your pick | narrator + music by default |
| Delivery | the format you choose | 9:16, 1:1 and 16:9 variants with safe areas |
| Extra | — | optional: your own footage or screen recordings cut from a word-timed transcript (needs Whisper): pause trims, stutter and retake flags you approve, graphics timed to the words |

Details: `references/purpose-cinematic.md`, `references/purpose-ad.md`, `references/footage-edit.md`. Motion, the camera vocabulary, fonts, sound sync, the hook, one action per shot and the checks are shared by both.

## Quick mode, step by step

| # | Step | You do |
|---|---|---|
| 1 | **A few questions:** your idea, the medium (what the film is made of), length and format, style and mood, sound (narrator + music, music and effects only, or on-screen text + music; with a narrator also voice type and language), the music on its own (a real recording you pick by ear, your own track, written in code, or none), references (search, only yours, or skip); the sound identity is suggested in one line | answer, or "ok" |
| 1b | **Light research, if you chose it:** open-licence references for the subject's key elements, more as the film gets longer (2–3 for 15–30 s, 3–5 for 60 s, 2 per chapter beyond; plus your `refs/`) | — |
| 2 | **The plan (one text gate):** logline, the turn, a second-by-second beat table with camera lines (one flow, grouped by internal chapter for longer films), text or lines; the reference board when research ran; a short director card (look, camera, motion, tempo, transitions, type, sound, finishing) you can change line by line | OK, swap a reference, one note, or ask for more references |
| 3 | **Two scenes first:** the look and two scenes (the opening and the one least like it) as stills, before the rest is built | go on, or one note |
| 4 | **Build and draft:** one `film.html` with picture and sound, a half-size draft without finishing effects, mastered to −14 LUFS, hook checked | watch, then OK or notes |
| 5 | **Revisions on drafts:** up to two rounds of targeted edits, each shown as a new draft | send notes in one batch |
| 6 | **Final render:** full size, with the finishing effects you turned on (motion blur, print tone, gate weave; all off by default), checked again | watch |

## Film mode, the six steps

| # | Step | You do |
|---|---|---|
| 1 | **Interview:** six questions in three short rounds, the direction board between them | answer, or pick the ★ options |
| 2 | **Roadmap:** concept, shots with timings (as many as the length needs: 4–8 for 30 s, grouped in chapters and acts for longer films), look, sound identity, hook, risks | approve or change lines |
| 3 | **Script and text:** the angle, the turn, the lines (or wordless), on-screen text; the whole script shown at once | approve or change; choose how production runs: stage by stage, or all of it straight to the draft |
| 4 | **Style frame:** one still at final quality, the bar for every later frame | approve or give a note |
| 5 | **Animatic:** a low-res timed video with temp sound | is the pacing right? |
| 6 | **Render, sound, final:** a half-size draft cut with the mixed sound first, then the full-size picture, master, checks, delivery | watch, send notes in one batch |

Notes are applied only to the shots, lines or sound layers they touch; each round is a new version. After you approve the final, the agent asks whether to clear the drafts and in-between files; the delivered film, your references, assets, audio sources and notes always stay.

**Built-in rules (both modes):** the first 2 seconds move from frame 1 (measured); every frame is a pure function of time (re-renders are identical); every outside file gets a licence row when it is downloaded; long renders run in the background with a status file; the agent looks at small contact sheets instead of full-size frames, which keeps cost down.

## Who does the work (Film mode)

The main chat builds what it already holds the context for; a fresh helper agent, briefed from the project files with its model named, takes an independent part that runs in parallel (sound, narration takes, research, the independent viewer) or a chapter of a long film; your notes are saved verbatim in `notes/round-N.md` and only the shots they touch are worked on; a defect is diagnosed on a few test frames before anything is rebuilt. At checkpoints the agent may offer a new chat: in the Claude desktop app it opens by itself after your yes; elsewhere you open one and paste a single line, **"Continue from STATE.md"** (Turkish: **"STATE.md'den devam et"**). Details: `references/context-protocol.md`. Every step of a chat re-reads the whole chat, so a short chat is what keeps a film cheap: each helper starts on the model its task needs (taste and judgement on your chat's model, file work and sourcing on lighter ones), the renders answer in four lines (`tools/make.py`), and images stay small. In Claude Code the skill enforces this with three hooks that start the kit's guard; among its checks: a reminder when the chat grows large, no large images in the chat, a 25-step limit per helper, nothing asked about that the user has not seen, the key file kept closed.
