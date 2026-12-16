# FAQ detail: where films go, tokens, offline, tests

Detail file for `README.en.md` and `README.md` (§ Detail Files). Open this file for the longer FAQ answers: where films are stored, token use, offline behaviour and the test suite.

**Where do my films go?** Into the folder you started the agent in: if it is empty or holds only films, each film gets its own subfolder there; otherwise (your home folder, the desktop, a code project) the agent makes one `Films` folder there and keeps every film in it. The agent tells you the path. Start the agent in the same place next time and "continue" lists your films by name. If you start without choosing a folder (a chat with no folder in the Claude app), your films go to a `Films` folder in your home folder and the agent moves the chat into the film's folder, so stills, music and drafts show in the chat.

**Where is my film? Do I need git?** The finished film is copied into your film folder as `<title>.mp4`, and the agent gives you that path; that file is all you need. You never have to touch git: if it is installed, the agent keeps a local history of the film's text files (so a bad edit can be undone). Nothing is uploaded anywhere, and videos are not part of it.

**How many tokens does a film use, and how do I see it?** A film is a long chat in which the agent writes code, renders and checks: a 30–60 second Quick film usually takes 100–250 steps. Every step re-reads the whole chat; most of that comes from the cache and is cheap, but each step grows as the chat does. So when a step is done and the chat has grown, the kit offers to continue in a new chat; nothing is lost, because the film lives in its files. `python3 tools/usage.py` in the film folder shows each chat's tokens (Claude Code). Every chat also starts with the short description of every installed skill and the tool definitions of every connected plugin and connector (a skill's full instructions load only when it is used); turning off the ones a film does not need makes every step cheaper.

**Offline?** Rendering, mixing and the checks work offline, and so does the Quick mode starter (Canvas 2D, Web Audio); searches need the network (references, music, the first font and style downloads, which are then cached). The three.js scene needs the network once for its libraries (or a local copy, see `references/looks.md` §6); `starter/index.html` needs nothing.

## Tests

From the kit folder run `python3 -m unittest discover -s tests`; put `CINECODE_BROWSER_TESTS=1` in front for the real Chrome and ffmpeg tests. The suite also runs on every push on Windows (with and without Git and bash) and on Ubuntu. If something goes wrong, report it on GitHub.
