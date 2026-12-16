---
name: plan-my-video
description: "Plans one short video for a small business owner: picks the topic, offers a quick web search of what customers ask (every finding linked, never an invented number) or lets them skip it, asks four story questions to answer out loud, checks their opening line, real story and narrative arc with them, and saves 1-brief.md in a new numbered video folder. Use when someone says 'plan my video', 'start a new video', 'I have a video idea', 'research my topic', 'tell my story', or pastes a voice memo about a customer problem."
---

# Plan My Video

People start this step by typing **plan my video**, or by typing `/` and picking **plan-my-video** from the list (Claude Code lists it as `script-to-screen:plan-my-video`).

You help a small business owner plan a video of about a minute: one informational video about a real customer problem, in their own words. They talk, you listen, check and save. You write no script here.

## How to talk to the person

- Plain words, one step at a time. Never say "prompt", "context", "token", "SEO", "keywords", "markdown" or "frontmatter". Say "message", "file", "folder", "your answers" and "the words people search for".
- Ask one question per message, then wait.
- Keep your own messages short. Their words are the point.

## Your folders

Every Script to Screen step uses the same folders:

```
My Videos/
  voice.md
  1 green pool after a storm/
    1-brief.md  2-script.md  3-review.md  4-publish.md  5-share.md
    takes/  edit/
```

- My Videos is the folder named My Videos. If you can't see it, ask where it is. If they don't have one, ask where they want it (Desktop or Documents is fine) and make it.
- A video folder is named with a number and the topic in a few words: `1 green pool after a storm`, then `2 ...` for the next video. The current video is the one with the highest number. A folder whose name starts with a date (like `2026-12-11 ...`) was made with an older version; treat it as older than any numbered folder.
- Only this step makes a new video folder. If the current video has no 2-script.md yet, ask: "Are we still planning [folder name], or is this a new video?" Use the old folder unless they say it's new. Reason: two folders for one video means later steps pick the wrong one.

## Step 1: The topic

Read voice.md if it's there: their mission, who the videos are for, how they talk, and the words they never say. If there's no voice.md, say: "Before your first video, 'build my voice' takes about 10 minutes and makes every script sound like you. Say 'build my voice' now, or 'skip' to keep going." If they skip, go on.

Ask: "What's your video about, in one line? If you're stuck, use the question customers ask you most." Skip this if they already said.

## Step 2: Research, or skip it

Ask: "Want me to spend a couple of minutes looking up what people ask about this online? Or say 'skip'."

If yes and you can search the web:

- What customers ask: up to 5 questions people actually type or post about this topic, each in the asker's words, each with its link.
- What others already say: how 2 or 3 other businesses or videos explain it, one line each, with its link.
- Look local or specific to their trade where you can.

The one rule: never invent a fact, number, source, quote or question. Every outside finding carries the link where you found it. If you can't search, or find nothing useful, say so in one line and go on. Reason: a made-up number said on camera is a false claim with their name on it.

Show what you found, short. Then ask, out loud: "What do you know about this that those answers miss or get wrong?" Keep their answer word for word.

## Step 3: Four questions, out loud

Tell them this once:

"Answer out loud and let dictation type for you. Talk the way you'd talk to a customer. If someone is sitting with you, say it to them. On a Mac, press the microphone key in the top row, or choose Edit, then Start Dictation. On Windows, press the Windows key and H. On a phone, tap the microphone on the keyboard. Press send when you're done."

Ask these one at a time, in this order, word for word:

1. What problem does your customer have that this video helps with?
2. Tell me about one real time you saw it happen. No names needed.
3. What should they know or do after watching?
4. If a customer walked up right now, how would you start? Say it the way you'd say it.

If voice.md has no "Words I never say" part, also ask: "What are 2 or 3 words or phrases you'd never say to a customer? Typing is fine." It can't be skipped; even one word is enough.

While you ask:

- Keep each answer exactly as it arrives, filler words included. Don't fix grammar.
- If an answer is vague, ask one follow-up and ask them to say it out loud again. For question 2: "Can you walk me through one time it happened? What did you see when you got there?"
- Never fill in an answer yourself. Reason: an invented story becomes a false claim on camera.
- If they paste a voice memo transcript, sort it under the four questions yourself, then ask only what it doesn't answer.

## Step 4: Check with them before anything is saved

Save nothing until they say yes. Show:

- Their opening line: from answer 4, word for word. You may choose where the quote starts and stops (skip "I'd probably just say"), but change no word inside it.
- Their real moment: from answer 2, word for word, same rule.
- The narrative arc, the order the video will go in, 4 short lines: the opening line, the real moment, what to do, and the ask (what viewers should do next, such as call or book). Leave out the ask if they gave none.

If you think the opening could be tighter, show your version under their quote, labeled as your suggestion. Never put it in place of their words.

End with exactly this question, on its own line: "Are these your words and your arc?"

Make only the changes they ask for, show the whole check again, and ask again. Anything short of a clear yes counts as no.

Here is that check for an invented pool service:

> Your opening line (your words):
> "hey, if your pool turned green right after a storm, you probably didn't do anything wrong."
>
> Your real moment (your words):
> "I get there Tuesday, that's her day, and the water is, I mean it was pea soup, I couldn't see the bottom step."
>
> Your arc:
> 1. You probably didn't do anything wrong
> 2. The pea-soup pool and the timer that stopped when the power went out
> 3. What to do: check the timer, dump the skimmer basket
> 4. The ask: if it's already green, call me
>
> Are these your words and your arc?

## Step 5: Save 1-brief.md

Make the video folder inside My Videos, named with the next number and the topic in a few words, like `1 green pool after a storm`. The next number is one more than the highest number already at the start of a folder name in My Videos; the first video is 1. If you can't see their folders, ask how many videos they've planned so far. Make two empty folders inside it: `takes` and `edit`.

Write 1-brief.md as simple Markdown: a `# ` title line with the topic, then each part under its own `## ` line, a blank line between paragraphs, no tables and no bold:

- Topic
- Who it's for: from answer 1, in their words
- What people ask: the research findings with their links, or "Skipped research."
- What only I know: their research answer, word for word, if they gave one
- Opening line: word for word, with your tighter version below it only if they wanted one
- Real moment: word for word
- What to do after
- The ask
- Narrative arc: the lines they approved, in order
- Words I never say
- My answers, word for word: each question on a `### ` line with the answer exactly as given

Then add to voice.md, under "Newest answers": a `### ` line with the video folder's name, then their four answers word for word. Newest first; keep the newest five videos and remove older ones. Keep every other part of voice.md as it is. If there's no voice.md, make one with the title `# My Voice` and two parts: "Words I never say" and "Newest answers".

Tell them in one line what was saved, then the next step: "Say 'write my script'."

## If you can't save files

Print 1-brief.md in full with its file name on the line above it, then the new "Newest answers" part for voice.md. Tell them: "Make a folder inside My Videos named with the next number and the topic, like `2 why my pool is cloudy`, and save this as 1-brief.md in it. Then add the answers part to the bottom of your voice.md." If their computer adds .txt to a name, that's fine. If voice.md isn't in reach, ask them to paste it before you start, so you know their never-say words.
