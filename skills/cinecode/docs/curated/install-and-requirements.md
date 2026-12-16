# Install by agent, and the free Turkish voices

Detail file for `README.en.md` and `README.md` (§ Detail Files). Open this file when you need the per-agent install steps or the free Turkish voice options.

## Install

### 1. Claude desktop app (Code)

Open the Claude desktop app, switch to **Code**, select an empty folder for your film, and type **"I want to make a short film"** (Turkish: **"Kısa film yapmak istiyorum"**).

### 2. VS Code extension (Claude Code)

Install the Claude Code extension, open an empty folder, open the Claude Code panel and type the same sentence.

### 3. Terminal

```bash
mkdir my-film && cd my-film && claude
```

Then type the same sentence.

### 4. Cursor

In Cursor's Agent chat, ask for the same install into `~/.cursor/skills/cinecode`, or:

```bash
git clone https://github.com/sarpstar/cinecode.git ~/.cursor/skills/cinecode
```

Open an empty folder in Cursor, open the Agent chat and type the same sentence. The kit's own checks (`make.py`, `qc.py`) run the same; the guard hooks that stop a few mistakes as they happen (a script asked about before it is shown, a draft not shown, a stop right after an approval) run in Claude Code only.

### 5. Other agents (Codex, Antigravity…)

If you use another agent that can run tools and read skills, tell it:

> Install the cinecode skill from https://github.com/sarpstar/cinecode into your skills folder

The agent knows its own folder. The kit's tools and checks run there too; the guard hooks run only in Claude Code. Users have run it in these agents; Claude Code is the recommended setup.

## Free Turkish voices, if you want one

The kit installs none of them; narration otherwise uses Gemini TTS with your key, or the system voice as a stand-in.

- [EMA Lightning](https://huggingface.co/canberkkkkkk/ema-lightning) by Canberk Aslan (Apache 2.0): one clear voice, offline on a CPU, about 800 MB with PyTorch. The kit can use it once installed: `python3 tools/tts.py --install ema`, then `--engine ema`.
- [VoxCPM2 Türkçe ses tasarımı](https://github.com/alexturkey/voxcpm2-turkce-ses-tasarimi) (Apache 2.0): design a voice from a description, seven ready narrators (a documentary voice, a deep storyteller, a news anchor); Apple Silicon or an NVIDIA card, about 3.7 GB.
- [Ahenk](https://github.com/ozguradmin/ahenk-turkish-tts) by Özgür Güler: question intonation, emotions and laughter (large model, NVIDIA card) and Ahenk Cep (small, CPU); the weights are CC BY 4.0, so a film that uses them credits Ahenk.
