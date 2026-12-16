# Prompt Lexicon — Worked Examples

Detail file for [prompt-lexicon.md](prompt-lexicon.md). Open for the token-economy worked cut and the eight before/after pairs (performance, crowd, environment, product, period drama, action, dialogue, transition).

## Token economy — worked cut

An image-to-video prompt at 128 words, well over budget:

```text
Beautiful cinematic shot of a young woman with long dark hair in a red wool coat standing on a wet railway platform at dusk, atmospheric and moody, 8K, highly detailed. She waits nervously as rain falls around her and steam drifts along the platform and the departure board flickers overhead and pigeons move near the bench. The camera slowly pushes in toward her while also drifting slightly to the left, then holds. She turns her head to look down the track, as if she had been waiting a long time, and her expression changes. Same face, same red coat, same platform, same lighting, same time of day. No extra people, no text, no watermark, no logo, no distortion, no morphing, no blur, no jitter, no anime, no cartoon.
```

Same shot at 67 words, cut in the main file's order:

```text
The camera pushes in slowly along the lens axis; it does not pan, tilt, zoom, or drift. She stands still on the platform, hands in her coat pockets. She turns her head left to look down the track and holds there. Rain streaks past the platform lamp behind her. End with her head turned and her body unmoved. Same face, same coat. No face change, no text.
```

What went, in order: the style block and "8K" (item 1); hair, coat colour, location, dusk, and the five-clause invariant list, all already in the still (item 2); steam, the board, and the pigeons, leaving rain as the one element (item 3); nine of the ten negatives, with an identity negative added back in their place because identity drift is the one class this shot actually invites (item 4); the second camera move (item 5); the "and… and… and…" chain, rewritten as short declaratives (item 6); "as if she had been waiting" (item 7). What survived: turns the head, left, and holds — verb, direction, end state.

## Before and after

Eight pairs. Each ends with the single change that mattered — not the whole rewrite, the one edit that moved the result. Every After is written to be sent as an image-to-video prompt, so each sits inside the 40-80 word budget in *Token economy* in [prompt-lexicon.md](prompt-lexicon.md); the two that run over say underneath what bought the excess.

### Character performance

```text
Before: A woman stands at a door holding a gift, feeling conflicted and emotional. She hesitates, struggles with her decision, then walks away dramatically. Cinematic, moody, 8K.
```

```text
After: Locked medium shot at chest height. She faces the closed door, the right hand raised with the knuckles about 5 cm off the wood. Over two beats that hand lowers to her side without touching the door. Her jaw sets. She turns her shoulders left and walks out of frame left, slow and even. End on the closed door and the unmoved handle. Same face, same coat, same parcel. The door never opens. No text, no extra people.
```

The one change: "hesitates" became a raised hand that lowers without ever touching the door.

### Crowd

```text
Before: A busy market, lots of people moving around, lively atmosphere, dramatic energy.
```

```text
After: Static wide shot, camera at chest height. The soup vendor in the foreground keeps ladling steadily. Behind him, shoppers drift right to left in a continuous stream; nobody stops and nobody faces the lens. Two figures cross the foreground and exit frame left. Steam rises off the pot and bends left with the draught of the crowd. End with the vendor still ladling and the stream unbroken. No one looking at camera, no extra vendors, no text.
```

The one change: gave the crowd one direction and anchored the shot to one repeating foreground action.

### Environment

```text
Before: A beautiful misty forest, atmospheric, epic nature scene, stunning light.
```

```text
After: Static wide shot, 35mm-equivalent, camera low near the leaf litter. Mist drifts left to right between the trunks at walking pace. Three shafts of low sun rake through the canopy from the upper right and the drifting mist turns visible inside them. The same drift tips the nearest fern fronds once and they settle. Nothing else moves. End on the same framing with the foreground mist thinner than at the start. No animals, no people, no text.
```

The one change: the mist got a direction and a speed, and the light became a countable number of shafts.

### Product

```text
Before: A luxury watch on a table, cinematic product shot, high quality, elegant, 8K.
```

```text
After: Extreme close-up, static camera, 100mm-equivalent macro, focus on the crown. The watch rests on brushed slate. A single soft source above and camera-left travels slowly right, so the highlight walks across the polished steel bezel; as it passes, the sapphire crystal clears and the second hand is visible sweeping. The leather strap does not move. End with the highlight resting on the crown. No hands, no reflected lighting rig or crew, no text, no logo change.
```

The one change: the light moves instead of the camera — the travelling highlight is the whole shot.

### Period drama

```text
Before: 1930s Shanghai street at night, a man in period clothes walks, very cinematic and dramatic, film noir style.
```

```text
After: Static medium-wide, camera at waist height. A man in a waxed cotton overcoat walks left to right across wet cobblestone, unhurried, the coat hem swinging with each step. A single gas-mantle streetlamp behind him throws a hard rim on his shoulders; his shadow swings across the cobblestone as he passes. Rain beads and runs off the coat. He exits frame right and the empty wet street holds. Same face, same coat, same street. No moulded plastic, no printed or backlit signage, no fluorescent light, no rubber soles, no text, no watermark.
```

The one change: "period clothes, film noir" became two material words — waxed cotton, wet cobblestone — and one named light source. Note also what the negatives became: four nameable era instances instead of "no modern objects", and no ban on cars or neon, both of which are period-correct in 1930s Shanghai and would have cost the frame something real. This is the first of the two Afters that run over: 91 words, where the era list is 18 of them and is the lesson of the pair — the direction around it comes in at 73, inside the band. On a tool with a negative field those 18 words leave the positive prompt entirely and it is in band as written. For the local nouns that would tighten this further — 弹格路, 石库门, 阴丹士林蓝布, 煤油灯 — see [prompt-lexicon-material-and-noun-banks.md](prompt-lexicon-material-and-noun-banks.md).

### Action

```text
Before: The fighter attacks powerfully and dramatically, fast intense action, dynamic camera moves everywhere.
```

```text
After: Camera: one handheld follow at his shoulders, drifting right. It does not pan, zoom, orbit, or whip. He plants his left foot, drives his right shoulder forward, and swings once. The blow lands; the bag folds around it and swings away. Dust jumps off the bag seams and hangs in the light. End with the bag at the top of its swing, his fist withdrawn. Same face, same hand wraps, same gym. No extra fighters, no speed ramp, no smearing.
```

The one change: one strike with a stated impact result, replacing "attacks powerfully".

### Dialogue

```text
Before: Two people argue emotionally in a kitchen, they react to each other, tense dramatic conversation.
```

```text
After: Static medium two-shot, eye level, both faces visible.
WOMAN IN RED APRON, jaw set, quietly: "You said you would tell them."
Her hands do not move.
MAN IN GREY SHIRT, looking at the counter, flatly: "I will."
On the last word his thumb stops rubbing the mug handle. She holds her gaze on him one beat
longer, then turns her head to the window. End with both still, neither looking at the other.
Same faces, same kitchen, same light. No cutaway, no camera move, no third person, no subtitles.
```

The one change: each speaker got a permanent visual label, and each line got one body part that stops moving on it. The second of the two Afters that run over: 89 words, of which the two spoken lines and their speaker labels are 24 — the direction around the dialogue is 65, inside the band.

### Transition

```text
Before: Transition dramatically from the hospital to the beach, dreamy and emotional, beautiful dissolve.
```

```text
After: Starting from the first image and ending on the second image. The camera holds a slow forward drift throughout. The horizontal slats of the white window blind in the first frame widen and become the parallel white lines of surf running across the second frame's shoreline. Most of the change happens in the second half and settles before the end. Colour temperature stays constant. No cut, no dissolve, no fade to black, no new elements appearing. No text, no watermark.
```

The one change: named the shared graphic element that carries the morph, instead of asking for a mood.
