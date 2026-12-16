---
name: travel-vlog-autoedit
description: Turn local travel footage, including Insta360 exports, phone videos, supplied music, humming, dialogue, ambient sound, and subtitles, into a polished and verified travel vlog. Use when the user asks to 剪旅行 Vlog、整理旅拍素材、给旅行视频加 BGM/文案、把某段哼唱移到开头、保留人声但调整现场声、优化火锅店/街道/雨天等旅行段落, or requests iterative, versioned revisions to an existing vlog.
---

# Travel Vlog AutoEdit

Create a story-led travel film rather than a riding montage. Let people,
weather, place, food, small reactions, and changes of time carry the edit.
Keep every render versioned and preserve the accepted previous version.

## Establish the edit contract

Extract from the request and approved versions:

- exact source scope and missing-file policy
- current accepted render, if any
- supplied BGM and its authorized use
- target duration, resolution, frame rate, and aspect ratio
- mandatory scenes, spoken moments, opening hook, and ending preference
- requested audio behavior for dialogue, location sound, and external BGM
- elements that must remain unchanged

Do not ask again for facts already established in the task or discoverable from
local files. Ask only for a missing high-impact creative choice, absent source,
credentials, destructive overwrite, or external publication permission.

## Inspect before editing

1. Read project instructions and the files that will be changed.
2. Locate the actual video and audio sources; reject cloud placeholders and
   incomplete caches.
3. Record stream metadata, duration, frame rate, dimensions, channel layout,
   and duplicate candidates.
4. Sample the full requested range using contact sheets and targeted audio
   listening. Do not infer a scene boundary from one timestamp alone.
5. Create a versioned run folder with `scripts/`, `text/`, `intermediate/`,
   `delivery/`, and `verification/`.

Keep originals immutable. Prefer FFmpeg/FFprobe and filesystem operations that
do not foreground editing applications.

## Build the story map

Classify candidate moments by:

- arrival, movement, discovery, pause, meal, reaction, and farewell
- day, night, sunny, rain, indoor, outdoor, and transitions between them
- place identity, human presence, emotional value, visual cleanliness, and
  continuity
- dialogue, humming, environmental sound, music contamination, and silence

Choose a simple arc:

`hook → arrival → changing places/weather/time → human or food climax → aftertaste`

Travel edits may breathe between cuts. Do not force continuous beat cutting.
Use music accents for emphasis, while preserving meaningful gestures, spoken
sentences, and spatial transitions.

Read [references/story-and-text.md](references/story-and-text.md) before
writing captions or choosing an ending.

## Move a hook without duplicating it

When moving humming, dialogue, a gesture, or another action to the opening:

1. Find the first frame and first audible sample of the complete action.
2. Continue through the whole gesture or phrase to the first frame of the next
   genuine scene or transition.
3. Move that exact interval to the opening.
4. Remove the same interval from the body.
5. Inspect frames immediately before, inside, and after both edit points.
6. Listen through the original location where the material was removed.

Never cut from a guessed range such as “24–27 seconds” without frame and audio
inspection. The acceptance condition is: the hook appears once, remains
complete, and does not leak into the following body scene.

If the opening hook should stand alone, end it with a short fade and insert
0.5–1.0 seconds of black and silence before the main film. Start the external
BGM with the main film, not under the unaccompanied hook, unless explicitly
requested otherwise.

## Mix by source role

Treat these as separate conceptual stems:

- dialogue or intentional humming
- location/space sound, including a venue's own music
- supplied external BGM

Do not interpret “现场音乐降低” as permission to lower the external BGM.
Write the intended automation for each stem before rendering.

For a humming cold open, use moderate gain, a high-pass filter, and light
compression; avoid aggressive denoising that makes the voice metallic. Check
the rendered segment by ear and with short-window loudness measurements.

At a restaurant or other venue:

- keep the external BGM at its established level when requested
- lower the location bed, including the venue's own music and reverberant
  space
- recover dialogue with a restrained dialogue-focused layer
- use a short ramp at entry rather than an abrupt gain jump

Read [references/audio-mixing.md](references/audio-mixing.md) before building
multi-layer audio filters.

## Write precise, image-led captions

Caption the image that is actually on screen. Use the user's semantic cues as
writing anchors, not as literal one-word labels:

- 白天: express light, movement, arrival, or openness
- 晚上: express neon, heat, quiet, crowds, or intimacy
- 雨: express softened streets, delay, reflection, or weather texture
- 晴天: express brightness, distance, color, or release

Keep captions brief and place them only over the matching shot. Shorten a line
rather than allowing it to spill into the next visual condition. For jokes or
spoken context, preserve the factual setup—for example, a Chongqing hotpot in
Malaysia being unexpectedly hotter—before the reaction line lands.

Use ASS subtitles or the active editor's native title system. Check legibility,
safe margins, line breaks, timing, and collisions on rendered frames.

## Choose an ending

Avoid ending on an accidental, unattractive residue shot unless the story
deliberately calls for it. Search the complete footage for a 1–2 second visual
aftertaste such as:

- sunset, skyline, receding street, window view, closing gesture
- a smile, glance, wave, departure, or quiet environmental detail

Prefer an image that emotionally resolves the trip. Fade only as much as needed
and preserve useful ambient sound when it improves the sense of place.

## Revise surgically

When the user corrects one issue:

1. Identify the accepted base version.
2. Translate the correction into explicit picture and audio invariants.
3. Change only the affected timeline, filter, subtitle, or ending fields.
4. Shift all downstream subtitle and event times when inserting or removing
   frames.
5. Create a new version instead of overwriting the accepted delivery.

Document the changed and locked behavior in a small change note.

## Verify before delivery

Run `scripts/verify_video.py` on the final file, then perform visual and audio
checks that automated probes cannot replace.

Require:

- playable output and full decode with zero reported errors
- expected dimensions, frame rate, duration, codec, and channel layout
- video/audio durations aligned within one frame, preferably exact
- intended black transition detected at the expected time
- no unintended black or silence intervals
- hook completeness and zero duplication
- captions match the visible condition and do not cross scene boundaries
- external BGM and location sound follow separate requested automation
- restaurant dialogue remains intelligible after lowering the location bed
- ending is intentional and visually clean

Create targeted contact sheets around every fragile cut. A contact sheet should
include frames before the cut, through the transition, and after the cut.
Repeat any failed check after correcting the render.

## Deliver

Return:

1. the playable video embedded from its absolute local path
2. a concise list of the requested changes
3. duration and core format
4. links to the transition contact sheet and verification report
5. any remaining perceptual choice that genuinely requires the user's taste

Do not call a render complete when a verification was skipped or failed.
