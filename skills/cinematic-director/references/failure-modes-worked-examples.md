# Failure Modes — Worked Examples and Irreducible Failures

Detail file for [failure-modes.md](failure-modes.md). Open it for the full repair-note examples, the Off-screen stool worked example, or the full why/workaround/wording for an irreducible failure.

## Repair-note examples

Repair-note format, one per failed shot:

```markdown
Shot 07 — F5 (no end state), 2nd generation
Cause: prompt ends on "walks toward the door", no terminal pose; clip ran 8 s for a 3 s action.
Fix applied: L1 add end state + L2 duration 8 s -> 4 s.
Prevention: Step 6 blocking row lacked an end position.
```

When one clip carries more than one code, use the multi-failure form instead. The ordering rule is: diagnose the codes independently, then find the single upstream decision that produced them all — usually duration, shot size, or an over-scoped action — and fix that before you touch any symptom. Fixing symptoms one at a time re-spends the same generation on the same root.

```markdown
Shot 07 — three codes, 2nd generation
  F2  no motion ............... from 0:00
  F1  identity drift .......... onset 0:04.8
  F19 object permanence ....... envelope gone at 0:06.2
Shared root: 8 s on one face-carrying, hand-heavy, occlusion-heavy shot. One decision, three symptoms.
Ladder: L5 — skip rule (b), triage returned more than one code.
Fix applied: split into three shots of 3–4 s, one prompt each; no prompt edit alone reaches the root.
  07a face, 3 s, no envelope in frame
  07b insert on the envelope, 3 s, unoccluded, no face
  07c reaction, 4 s
Parameters: motion strength one step down on 07b; seed locked across all three.
Cut notes: the occlusion falls between 07b and 07c, so the disappearance becomes an edit.
Prevention: Step 7 let one row carry a face, a hand action, and an occlusion at 8 s.
```

## Three-strike Off-screen example

Worked example of Off-screen. The shot "she knocks the stool over as she stands" failed three times (F14: the stool tips without weight, then re-rights itself). Replaced with two clips: (1) locked frame on her hip and thigh with the stool beside her, floor visible at the bottom of frame — she pushes up and her body clears frame top, the stool leg scrapes and slides out of frame bottom-left, 1.5 s; (2) locked wide of the empty room, the stool already on its side, dust drifting in the window light, 2 s. The audience builds the fall. Nothing had to be simulated. See [blocking-and-staging.md](blocking-and-staging.md) for staging actions to exit frame cleanly.

## Irreducible failures

These do not respond to prompt craft. As of writing, models across every family this file covers fail them consistently enough to plan around, and the fourth attempt costs the same as the first. Re-test rather than assume if you are reading this a year later — but plan the shot as if the failure stands. The directorial answer is to get the story value without asking for the thing that fails.

- Sustained precise hand work — tying, threading, writing, buttoning, playing an instrument, knife work.
  - Why: hands self-occlude constantly and nothing holds their shape across frames; coherence collapses past roughly 1.5 s of continuous manipulation.
  - Workaround: intent, then off-screen, then result. Medium shot of the person beginning, cut to an insert of the finished object, cut to their face. Or an ECU under 1.5 s with the hand entering frame already in position.
  - Say it like this: "His hand enters frame already holding the needle. He lowers it toward the cloth. 1.2 seconds." Then cut.
- A hand operating a branded product in one clip — applying the lipstick, twisting the cap, tilting the bottle to camera. The most-requested commercial shot there is, and the one that most reliably fails.
  - Why: three failures compound and each is independently sufficient. Fine manipulation collapses past roughly 1.5 s of continuous contact (previous entry). The brand mark is letterforms or a trademarked silhouette, so it comes back as its own lookalike (F11). And the hue plus the specular roll-off on lacquer, metal or glass is a discrete target a continuous generator only approximates (F1, Cause 4). Multiply three per-clip probabilities and the fourth attempt is no likelier than the first.
  - Workaround: the product stays static and the **light** moves. Put the hero on a fixed mark, hold the camera, and travel a soft highlight across it — the shot reads as motion without asking the model to move the one thing that must not change. Give the hand its own clip: it enters already in position, holds under 1.5 s, and contact happens on the cut. Composite the real product over the generated surround wherever the mark or the hue has to be exact.
  - Say it like this: clip A, "The tube is static at frame centre, upright, label facing camera. A soft highlight travels across it left to right over 2 seconds. Camera locked. No hand in frame." Clip B, "Her fingers enter from frame right already closed around the tube and lift it 3 cm. 1.2 seconds." Cut between them.
- Readable text — signage, letters, newspapers, screens, labels, numbers on a clock face.
  - Why: what comes back is the look of letterforms without the spelling — the right rhythm of strokes, the wrong word.
  - Workaround: text out of focus, at a raking angle, partially occluded, or under three characters. Carry the content by voice, by a cutaway you composite in the edit, or by a title card.
  - Say it like this: "The label is soft and half-covered by his thumb; only the red band is readable."
- Multi-person contact choreography — handshake, hug, fight, dance, passing an object, a kiss.
  - Why: two bodies have to stay coherent at once, and the contact frame is where it breaks — limbs interpenetrate, fuse, or pass through each other at the instant they touch.
  - Workaround: split by person. Two singles joined on the cut, with matched eyelines and matched screen direction. Contact happens between the frames.
  - Say it like this: Clip A, "she extends her hand toward camera-right and stops." Clip B, "his hand closes, already joined, and pulls back." Cut on the contact.
- Exact object permanence over long clips — one specific prop surviving 8+ s, or surviving an occlusion and re-reveal. This is the irreducible tail of **F19**; the F19 entry in [failure-modes-taxonomy.md](failure-modes-taxonomy.md) covers cases prompt craft and a cut still reach.
  - Why: an object that passes behind a body or the frame edge comes back different when it reappears — nothing carries its identity across the occlusion.
  - Workaround: keep the prop continuously in frame, keep clips ≤ 5 s, or let the reveal be the cut rather than a camera move. Register the prop's state in [continuity-bible.md](continuity-bible.md) so the next keyframe rebuilds it correctly.
  - Say it like this: "The green enamel cup stays in the lower right of frame for the whole shot, never occluded, never leaving frame. 4 seconds." If it has to disappear and come back, the reappearance is a new shot built from a new keyframe.
- Complex reflections — mirrors with a matched subject, water with a full reflected figure, glass showing both interior and exterior.
  - Why: a mirror image is a second view of the same scene that has to agree with the first, and in practice the reflection drifts away from its source instead of tracking it.
  - Workaround: shoot into the reflection only, with the real subject out of frame. Or break the surface — rain, steam, dust, condensation, a cracked or dark mirror that reflects a shape rather than a face.
  - Say it like this: "Only the reflection is in frame; rain breaks the surface every second or so."
- Consistent crowd faces — a background of individuated people who stay themselves.
  - Why: whatever consistency a clip has goes to the foreground; background faces change from second to second.
  - Workaround: crowds as silhouette, backs of heads, out-of-focus bokeh, or motion blur. Keep named faces to two per frame. Crowd wides under 3 s.
  - Say it like this: "Behind her, the crowd is backlit silhouette only — no faces resolved, no eyes, heads and shoulders as dark shapes drifting left. Two people in focus: her, and the man at her right shoulder."
- Exact counts and legible quantities — "seven candles", "three coins", a dial reading a specific value.
  - Why: quantity is unstable frame to frame. Count the candles at the start and again at the end and the numbers differ, whatever the prompt said.
  - Workaround: use one, two, or many. If a number matters to the story, put it in dialogue or in an insert built as a still image, not in generated motion.
  - Say it like this: "A single candle burns at the centre of the table; the rest of the table is dark." If the script needs seven, the line "seven of them, one for each year" carries the number and the picture only has to show flame.

When a shot needs one of these and the story genuinely depends on it, the honest options are: build it as a still image and animate only the camera; shoot it practically; or rewrite the beat. Say so plainly rather than burning the generation budget.

## Detail Files

- [failure-modes.md](failure-modes.md) — triage, quick index, cost ladder, three-strike rule, prevention map. Open with `muse.read` first when the code is not yet known.
- [failure-modes-taxonomy.md](failure-modes-taxonomy.md) — full F1–F19 causes, mechanisms, fixes, before/after pairs. Open with `muse.read` when this file points to it.
