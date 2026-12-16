# Voiceover and Sound Modes

## Let the User Choose First

Before finally compiling the prompts, explicitly offer three modes:

1. `With voiceover`: The voiceover carries the core proposition, brand attitude, or information that the visuals cannot express independently.
2. `Without voiceover`: Relies on visuals, product sounds, ambient sounds, and music to complete understanding. Suitable for sensory product commercials and multi-region versions without language.
3. `Generate both complete versions simultaneously`: Deliver both a version with voiceover and a version without voiceover at once; maintain the same creative motif, adjust shot duration and sound hooks separately, instead of just deleting the audio track.

Sound choices are independent of duration and the direct generation / nine-panel grid choices. When the user does not specify, recommend one option first and explain the reason, then ask in the unified configuration confirmation: `For sound, do you choose with voiceover, without voiceover, or generate both a version with voiceover and a version without voiceover simultaneously?`

When the user requests immediate output without answering questions, use the recommended mode and clearly state that it is a reversible assumption, while also providing the shot and sound positions that would change in the other mode.

## When to Recommend With Voiceover

- The core proposition is relatively abstract, and visuals can only express emotion, failing to accurately express the brand attitude;
- There is approved efficacy, technology, data, ingredient, or new product information that must be conveyed;
- A 30-second commercial requires a complete narrative perspective or brand manifesto;
- A memorable brand closure is needed before the endboard;
- The user explicitly requests a voiceover, spoken copy, VO, slogan, or a specified voice.

## When to Recommend Without Voiceover

- The product texture, action, and result can be clearly understood through visuals;
- The goal is sensory immersion, an international generic cut, or subsequent multi-language versions;
- A 15-second commercial has very little information and needs to retain product sounds and silent impact;
- There is no approved brand copy, and a voiceover can only repeat the visuals or fabricate a proposition.

## Writing the Voiceover

First, determine:

- Narrator: gender expression, perceived age, language/accent, perceived distance;
- Tone: restrained, intimate, rational, firm, poetic, or documentary;
- Function: asking questions, connecting shots, explaining/proving, or brand closure;
- Copy status: brand-approved, user-provided, or `[TBD: approved voiceover]`.

Let the voiceover add information not present in the visuals, rather than describing the ongoing action sentence by sentence. Unverified efficacy, data, and absolute statements must not be exempted just because they are written into the voiceover.

## Establish a Single Source of Truth for Voiceover

When there is a voiceover, first establish a single `master voiceover list` for the entire commercial, then write the visual timeline. The original voiceover text is only allowed to appear completely once in this list:

| VO ID | Unique Original Text | Start | Hard Stop | Speaker | repeat_count |
|---|---|---:|---:|---|---:|
| VO-01 | `[Approved or indicative copy]` | 1.20s | 3.40s | Same off-screen voiceover | 1 |

Execution rules:

- Assign a unique VO ID to each sentence; default `repeat_count=1`. Only change it to greater than 1 if the strategy explicitly requires repetition, and write time windows for each repetition separately.
- The shot timeline should only write `VO-01 enters`, `VO-01 hard stops`, and must not paste the original text again. Prevent the model from understanding the same sentence of text in each scene as a new vocalization request.
- The time windows of each VO must not overlap; the start and hard stop must be definite times, do not use "subsequently, continues, ends appropriately".
- The entire commercial has only one continuous voiceover identity and voice, do not reset the speaker due to changing scenes, shot sizes, or music segments.
- After a sentence reaches its hard stop point, it is forbidden to restart, echo, repeat, rewrite synonymously, complete the final word, or cross into the next scene to continue reading; the time segments without an assigned VO ID only have music, ambient sounds, or product sounds.
- For a 30-second commercial, the last sentence of the voiceover should ideally hard stop before 29.0 seconds, leaving at least about 1 second of pure music/product tail sound, to avoid truncation or tail sentence echoing at the generation boundary.
- If the same brand slogan appears simultaneously in the on-screen subtitles and the voiceover, leave the subtitles to post-production; do not input the vocalization instruction for the same sentence into the video model again just for the subtitles.
- Outside the master voiceover list, do not use Chinese or English quotation marks to wrap subtext, character thoughts, relationship copy, or slogans, nor write `the character uses their eyes to express a certain complete sentence`. Rewrite them into unreadable state tags and actions, for example, changing the subtext to `Relationship state: both parties confirm the same spicy sensation; performance only, no dialogue`.

Perform two audits before final compilation: first, strip punctuation and spaces to compare each original text, any identical or highly overlapping sentences without a clear `repeat_count` are considered scheduling errors; then, search for quotation marks, character colons, slogans, and readable complete sentences outside the master voiceover list, assign VO IDs to all of them or rewrite them as neutral actions.

## Duration and Pacing

- Leave space for breathing, product sounds, and brand tail sounds; do not let the voiceover cover the entire commercial.
- A 15-second commercial usually only arranges an opening question, one proposition, and a brand closure.
- A 30-second commercial can use three to five short sentences, distributed among the hook, product trigger, experience fulfillment, and before the endboard.
- After completion, you must read aloud to time it at the target speaking rate; rely on actual reading time, do not rely on word count estimation.
- If the voiceover participates in the hook in the first three seconds, the first sentence must create a question or desire together with the first frame; if the visual hook is already strong, allow product sounds to impact first, then enter the voiceover after the 1st second.
- Check for voiceover gaps after aligning with the visuals. If there is a low-movement physical action lasting more than about 2.5 seconds between two sentences of voiceover, compress the visuals first, no need to add copy to fill the invalid time; when a connection is needed, use a causal action sound or music beat only once.
- The entry point of the final brand voiceover and the complete packshot cut point are scheduled separately. The brand name can first cover the character fulfillment, handheld product, or material detail; the complete frontal full bottle still enters on time according to the ending budget, preventing the model from entering a static freeze-frame seconds early because it hears the brand name.

## Compiling Sound Versions

### Version With Voiceover

- Use a master voiceover list to annotate the entry, pause, and hard stop positions of each voiceover sentence; the visual timeline only references the VO ID;
- Lower sync ambient sounds and music to leave room for human voices;
- Put brand information that must be understood into the voiceover, leave visible actions to the visuals;
- Make it clear that the voiceover is off-screen to avoid the model generating unnecessary lip movements.

### Version Without Voiceover

- Use product sounds, action sounds, ambient sounds, or music changes to carry the rhythm originally carried by the voiceover;
- After deleting the language, check whether the core proposition can still be understood by the visuals;
- When subtitle explanations are needed to understand, you should not claim that the version without voiceover is established.

### Generate Both Complete Versions Simultaneously

- Deliver two independent and complete Seedance prompts at once, clearly labeled as `Version with voiceover` and `Version without voiceover`;
- Both versions share the core proposition, product lock, character identity, and main story nodes;
- The version with voiceover leaves room for human voices, while the version without voiceover redesigns the rhythm with product sounds, ambient sounds, music changes, or silence;
- When using the nine-panel grid mode, they can share the same set of approved storyboard states, but adjusting shot duration for sound rhythm is allowed, and the version without voiceover cannot be defined as a muted export.

## Generation and Post-Production Boundaries

Seedance's native audio track is suitable for proof of concept and rhythm guidance, and should not default to bearing the responsibility of word-for-word, second-by-second, zero-repetition broadcast-level dubbing. When the brand copy must be verbatim accurate, cannot be read more than once, or requires a stable voice:

1. Still provide the master voiceover list in the prompts to control visual rhythm;
2. Treat the generated voiceover as a guide VO;
3. Use an independent TTS/human voice actor to generate the official audio track according to the same cue sheet;
4. Replace the guide VO in post-production, and verify the number of occurrences of each VO ID with transcribed timecodes.

When doing a post-mortem on the final cut, first transcribe the text with timecodes, then align it line by line with the master voiceover list. If the same sentence appears in two non-overlapping time windows, it is classified as a `voiceover scheduling/single source of truth failure`, not a copy creative failure; only fix the sound instruction or post-production audio track, do not automatically overturn the successful visuals.

If complete sentences outside the master voiceover list appear in the transcription, first reverse search for the same or similar wording in the visual description, director's intent, and sound summary of the prompts. Once found, delete the sentence or change it to a state tag; do not just append "the actor does not speak", because the readable text itself may still be treated by the model as a vocalization request.
