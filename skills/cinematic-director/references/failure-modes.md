# Failure Modes: Diagnosis and Repair

Load when a clip is wrong: cause, cheapest fix, re-prompt vs re-plan.

[../assets/qc-checklist.md](../assets/qc-checklist.md) is the pass/fail gate; this is the manual behind it and sole owner of F1–F19 — other files cite a code and link here. Quote the code in every repair note. For one symptom, use the quick index and that code, then stop; full causes/examples are in the detail files.

## Order of operations

1. Run the triage tree. Collect one code per reported symptom, not one per clip. Two or more codes means the shot is over-scoped; go straight to L5. At three, it is not over-scoped, it is three shots.
2. Read each code's fixes and start at the lowest L number. Never skip upward without a reason from the skip rule.
3. Log every generation against the shot. At three failures, stop editing the prompt and apply the three-strike rule.
4. After delivery, run the code through the prevention map.

Repair note per failed shot: shot/code/generation; cause; fix + L level; prevention step. Example: `Shot 07 — F5 (no end state), 2nd generation. Cause: prompt ends on "walks toward the door", no terminal pose; 8 s for a 3 s action. Fix: L1 add end state + L2 duration 8 s -> 4 s. Prevention: Step 6 blocking row lacked an end position.`

Multiple codes: diagnose each, then fix the single upstream decision behind them all (usually duration, shot size, over-scoped action) before any symptom. Full example (F2+F1+F19, one 8 s shot split 07a/b/c): [failure-modes-worked-examples.md](failure-modes-worked-examples.md).

## 60-second triage tree

**Step 0.** One symptom: A then B once, first match. More: A+B *per symptom* to exhaustion; collect every code before any Fixes list (one pass returns one code and hides the rest). Two → L5; three+ → re-plan as three shots, re-triage survivors. Count mechanisms, not sentences (face+coat changed = F1).

**Step A — mood, not symptom.** "It feels fake" → weight/contact/gravity F14, then speed/floatiness F13, light that drifts F12, "only the face moves" F2. "It looks like AI" → melting geometry F3, hands/eyes/teeth F10, rubbery speed F13. "It looks cheap" → speed/motion strength F13, flat/shifting light F12. "It isn't my film" → palette/grain/lens feel F16. "It's boring" → not a generation failure; re-plan (L5) or cut (L6/L7).

**Step B — play once at 1x, once at 0.25x; first branch matching this symptom, then back to Step 0.**

- Nothing moves, or only slow zoom/parallax over a still → **F2**
- Subject ignores the action → **F4** · clip ends before the action's end state → **F5** · action cheats gravity/weight/contact → **F14** · wrong speed or mid-clip ramp → **F13** · unasked camera move, or camera never settles → **F6**
- Face/body/costume becomes a different person → **F1** · geometry melts, limbs fuse, background breathes → **F3** · only hands/fingers/eyes/teeth wrong → **F10** · person holds but palette/grain/lens feel changes → **F16**
- New person/animal/duplicate/object appears → **F9** · letters/captions/logos/watermarks/UI → **F11** · object wrong for era or place → **F8** · light source/direction/colour changes mid-clip → **F12**
- Prop gone, or back different after an occlusion → **F19** · garment/wardrobe detail gone → **F1**
- Heads cropped, subject outside safe area, wrong aspect → **F17**
- Start state contradicts previous shot's end state → **F7** · seam, pose reset, or pulse at an extend point → **F18**
- Picture acceptable, only sound wrong → **F15**

Split by hand: "she never falls" — never starts F4, ends mid-fall F5, floats/no impact F14 (watch last six frames). "Doesn't match last shot" — position/prop/hand F7, light F12, look/grade F16, person F1, pulse at join F18.

## Symptom-to-code quick index

| User says | Code |
|---|---|
| "Slideshow/PPT/photo with a zoom" | F2 |
| "Nothing happens" | F2 or F4 |
| "Face changed/stops being her"; "clothes changed colour"; "not our red/logo changed" | F1 |
| "Melts/turns to soup"; "background breathing" | F3 |
| "Never falls/opens/turns" | F4, F5, or F14 |
| "Stops in the middle" | F5 |
| "Camera crazy/won't hold"; "locked but pushes in" | F6 |
| "Doesn't match last shot" | F7 (also F1, F12, F16, F18) |
| "Cup jumped to other hand" | F7 |
| "Car in my 1930s street" | F8 |
| "Second person walked in" | F9 |
| "Three hands" | F10 or F3 |
| "Fingers wrong" | F10 |
| "Gibberish sign"; "watermark appeared" | F11 |
| "Light flips side"; "warmer/greener as it went" | F12 |
| "Unasked slow motion"; "speeds up at end" | F13 |
| "Weightless/floaty"; "glass falls, doesn't break" | F14 |
| "Mouth doesn't match words" | F15 |
| "Doesn't look like rest of film" | F16 |
| "Head cut off" | F17 |
| "Extension has a jump" | F18 |
| "Envelope vanished"/「信封也消失了」; "cup gone after turn"; "gone under his hand"; "back as different bottle" | F19 |

## The cost ladder

Ordered by work thrown away, not only money: L1 a sentence, L4 a keyframe, L4.5 only the clip's surface, L5 the plan. Most jump to L3 when L1 would fix it, and stay at L3 when only L5 answers.

| Level | Move | Real cost | Usually fixes |
|---|---|---|---|
| L1 | Prompt edit | ~2 min writing + 1 generation | F2, F4, F5, F6, F9, F11, F13, F19 |
| L2 | Parameters where exposed: duration down, motion strength down, prompt-adherence up, seed locked, frame rate | ~1 min + 1 generation | F1, F3, F6, F13, F19 |
| L3 | Regenerate unchanged (seed roulette) | 1 generation per pull, budget 2 | F10, F9, intermittent F3 |
| L4 | Rebuild the keyframe | 1 image + 1 video generation | F1, F8, F11, F12, F16, F17 |
| L4.5 | Video-to-video pass on the delivered clip: relight, regrade, reframe | 1 generation; approved take survives | F12, F16, F17, framing-only F9 |
| L5 | Re-plan: shorter, closer, simpler, split | ~10 min planning + 1–2 generations; saves 5+ | F14, F15, F19, sustained F10, anything irreducible |
| L6 | Fix in the edit: trim, cutaway, dissolve, retime, mask | No generation; 0.3–1.0 s of screen time | F13, F18, F5, late-onset F3 |
| L7 | Cut the shot | No generation; costs a beat — verify it survives elsewhere | Any code once one shot has eaten >~8% of planned generation budget |

- **L3 economics.** Two unchanged pulls failing the *same* way = deterministic; stop. Failing *differently*, one more is rational. The budget of two is serial re-rolls after diagnosis. A parallel batch of four on a Green shot is sampling, under band budgets in [production-workflow.md](production-workflow.md) (owns retry economics); never batch a suspected keyframe/prompt.
- **Skip straight to L5** when: (a) the shot needs something irreducible; (b) triage returns 2+ codes; (c) >~1.5 s continuous precise contact, hand–object or between two people; (d) clip >8 s and failure onset after second 5; (e) three generations already spent.
- **L4.5 precondition:** take right apart from surface. Inherits blocking/timing; cannot fix action, end state, or angle — only light/grade/style/crop. Then it pre-empts L4. Tool exposure: [ai-video-tool-adapters.md](ai-video-tool-adapters.md).
- **L6 is not defeat.** A 0.5 s trim before the melt beats a fourth generation. The ladder governs *another generation*; localized defects (in trim handles, <8 frames, grade mismatch vs neighbour) go straight to L6, per [editing-and-assembly.md](editing-and-assembly.md), outranking ladder order.
- Numbers here (two pulls, three generations, 8%) are preset thresholds, not measured success rates.

## The three-strike rule

After three failed generations of one *design*, **change the shot, not the prompt**. Pick exactly one move, regenerate once. Count resets on design change; ceilings across designs are band budgets in [production-workflow.md](production-workflow.md). L4.5 adds no strike.

| Move | Do this | Use when |
|---|---|---|
| Shorten | Cut duration 40–50% (8 s → 4 s); same action, drop its tail | Late onset: F1, F3, F18 |
| Push in | One size closer, two if anatomical (full wide → medium → MCU); less body, fewer joints/objects | F3, F9, F10, F17 |
| Simplify | Delete every motion except one; camera locked, environment still | F4, F6, F13 |
| Split | Two clips joined on a cut, not one clip containing a transition | F5, F14, F19, any multi-code shot |
| First/last frame | Build both endpoints as stills, tool interpolates, where the slot exists | F5, F7, F19, controlled transformation |
| Substitute | Reaction shot or insert that implies the action | F10, F14, F15 |
| Off-screen | Action leaves frame; show only its consequence | F14, F10, violent/contact-heavy |

Off-screen stool example: [failure-modes-worked-examples.md](failure-modes-worked-examples.md). Staging exits: [blocking-and-staging.md](blocking-and-staging.md).

## Root-cause checklist — infer, don't interrogate

Infer, don't interrogate: read prompt, clip, timecode, tool, brief; stop at the code; deliver. Ladder of ≤3 rungs: give it, ask nothing. F2 needs no question (L1/L2/L4 cover its causes). State load-bearing inferences as assumptions with what they'd change ("assuming image-to-video from a still you like — if text-to-video, F8/F17, first fix L4").

One question maximum, last, after the cause-agnostic fix, and only if it changes the **deliverable** — usually item 1, else item 2.

1. **Intended last frame.** Can't be named in one sentence by user or prompt → F5. Highest yield; the question worth spending if the deliverable turns on it.
2. **Input mode/image.** Image-to-video, good input → prompt/duration (F2, F4, F5, F13). Soft/small/low-contrast/warped input → asset failure (F1, F3, F16), L4. Text-to-video adds F8, F9, F12, F17. Infer from attached still, keyframe mention, tool mode.
3. **Length and onset.** Frame 1 → keyframe/framing (F1, F16, F17). After ~60–70% → identity/geometry budget (F1, F3, F19). At a join → F18. "About halfway" answers it.
4. **Prompt wording.** >1 primary verb → F4/F5; >1 camera verb → F6; adjectives > concrete nouns → F2. Rewrite: [prompt-lexicon.md](prompt-lexicon.md). No prompt supplied: don't invent one; hand back its *shape*.
5. **Generations this design has had.** Three or more → three-strike rule regardless of code. "Tried this a bunch of times" is the answer.
6. **Same way every time?** Same → deterministic: prompt, keyframe, or plan is wrong (L1, L4, L5). Differently → stochastic, at the edge of competence: two L3 pulls, then L5. Unstated, assume deterministic — the cheaper mistake.

## Failure taxonomy F1–F19 (compact)

F1 identity = anything recognised twice: face, garment, product colour, brand mark. Full entries: [failure-modes-taxonomy.md](failure-modes-taxonomy.md); read only your code.

| Code | Likely causes, ranked | Fixes, cheapest first |
|---|---|---|
| **F1 Identity drift**（人物漂移） | Length (decays by frame index, even static; F1+F2 co-occur), rotation >~45°/occlusion, weak anchor (face <~15% frame height), brand hue/mark approximated | L1 noun anchors, not adjectives. L2 3–5 s, motion down. L4 closer keyframe MCU+. L5 split. Brand: composite real product/mark; judge vs swatch, never sign off generated hue |
| **F2 No motion**（PPT感） | Prompt is a picture not an event; keyframe pose has no next instant; motion control down / preserve-still mode | L1 ≥2 of body, cloth/hair, environment layers + weight shift. L2 motion up. L4 mid-gesture keyframe |
| **F3 Warping/mush** | Simultaneous subject+camera+environment motion; fast/rotation; too many objects | L1 keep one motion source. L2 motion down, 3–4 s. L5 push in. L6 trim before melt |
| **F4 Wrong/absent action** | Mental state with no pixels; 2+ primary verbs; contradicts keyframe | L1 observable mechanic, one verb. L4 keyframe with somewhere to go |
| **F5 No end state** | No terminal pose; duration too long and stretched; action longer than clip | L1 terminal sentence. L2 duration to action + hold (head turn 1.5–2 s, 3 steps ~3 s, sit 2.5 s, hold +0.5–1 s). L5 first/last frame（首尾帧）. L6 trim |
| **F6 Camera chaos** | Multiple camera verbs; no instruction (silence = drift licence); widget contradicts text | L1 one behaviour + magnitude + negatives. L2 motion/camera value near zero for lock. L5 two moves = two clips ("locked then push" included) |
| **F7 Continuity break** | B not from A's last frame; different sessions/seeds/phrasing; eyeline/screen-direction planning error | L1 inherited state atop B. L4 A last = B first. L5 intentional cut point. L6 1 s cutaway |
| **F8 Anachronism** | Contemporary location defaults; era in prompt not keyframe; category negatives | L1 nameable negatives, 4–6 budget, verify truly anachronistic; period light technology. L4 era in keyframe (max one prompt edit first) |
| **F9 Extra people/objects** | Open walkable depth; prompt implies population; camera reveals off-screen | L1 exact count, no entrances. L3 re-pull. L4 near occluding background. L4.5 edge intruder reframe. L5 tighten |
| **F10 Anatomy** | Small self-occluding structures drift by ~frame 40; hand <~8% frame height; precision work | L1 hands together/closed/on body/out. L3 two pulls (stochastic). L5 insert on object. L6 trim/mask/reaction |
| **F11 Text/watermark** | Keyframe text/logo; lettering-bearing scene; stock composition furniture | L1 negatives (text/captions/logos/watermarks/UI). L4 text OOF/occluded/removed in keyframe. L5 voice/title card/composite |
| **F12 Light/colour drift** | No named source; key follows face not room on rotation; no exposure anchor | L1 source+side+quality, forbid change (undressed window is soft). L2 shorten. L4 visible practical in keyframe. L4.5 relight. L6 grade |
| **F13 Speed wrong** | Action–duration mismatch; no pace (default slow/floaty); interpolated frame rate glide | L1 pace number ("footfall ~0.55 s", constant, no ramp). L2 duration to action. L6 retime ~115% |
| **F14 Physics** | No simulation (fall/impact/fracture/splash/load); contact instant; full event in one clip | L1 anticipation, not event. L5 split at contact / off-screen + consequence. L6 sound sells impact |
| **F15 Audio/lip-sync** | Mouth/audio slip by ~6th word; two speakers/pronouns; ambience-space mismatch | L1 one speaker, ≤6 words, MCU+, ≤4 s. L5 hide mouth / lines on listener → VO. L6 replace ambience |
| **F16 Style drift** | Adjective style; keyframes from mixed sessions/models; lens not translated to mechanics | L1 focal/DOF/palette/contrast/grain/key mechanics. L4 one seed+reference keyframes. L4.5 regrade. L6 LUT |
| **F17 Framing/crop** | Keyframe/output aspect mismatch; composition as feeling; camera reframes out | L1 frame-relative (headroom ~10% medium/MCU, ~5% full wide, ~0 deliberate CU). L2 delivery aspect first. L4 keyframe at delivery aspect. L4.5 reframe. L6 if resolution spare |
| **F18 Seam on extend** | Motion restarts from rest; colour/exposure flash; prompt replay | L1 continuation state. L2 shorter segments. L5 two shots on cut. L6 cutaway/wipe/4–6-frame dissolve |
| **F19 Permanence**（对象消失） | Occlusion/re-reveal regenerated (dominant, even short); prop <~5% frame height/low contrast; >~5 s handled/small; leaving frame | L1 unoccluded in frame whole clip; 2–3 noun name every mention. L2 ≤4 s. L5 occlusion on cut; first/last frame（首尾帧）. Occlude+reveal+legible in one clip = irreducible |

## Prevention map: failure to pipeline step

Once = generation problem; same code three times = process problem below. Fix the step. Track counts in the retry log ([production-workflow.md](production-workflow.md)).

| Code | Owning step | Check that should have caught it |
|---|---|---|
| F1 | 8 Keyframe strategy | Face large enough in keyframe; length inside identity budget |
| F1 brand | 1 Intake & scope | Hero/hue/logotype composite-only before budgeting generation |
| F2 | 6 Blocking & staging | Every row start → motion → end, with cloth or environment layer |
| F3 | 7 Shot list & coverage | One motion source per shot; size tight enough |
| F4 | 6 Blocking & staging | Action as body mechanic, not interior state |
| F5 | 6 Blocking & staging | Every row states an end position |
| F6 | 7 Shot list & coverage | Exactly one named camera move with magnitude |
| F7 | 8 Keyframe strategy | Shot N end state recorded as N+1 start state |
| F8 | 1 Intake & scope | Era and forbidden-object list before any keyframe |
| F9 | 6 Blocking & staging | Frame population count declared per shot |
| F10 | 7 Shot list & coverage | Precision hand work reassigned to insert before generation |
| F11 | 8 Keyframe strategy | Keyframes audited for text/logos before animation |
| F12 | 5 Director's book | Named key source and side per location, in every prompt |
| F13 | 7 Shot list & coverage | Duration from action's real length, not tool default; pace in shot row |
| F14 | 6 Blocking & staging | Contact/impact moments scheduled on cuts |
| F15 | 11 Sound & dialogue | Lines assigned to VO or listener coverage at plan time |
| F16 | 4 Style lens | Style translated to mechanics before shot 1 |
| F17 | 1 Intake & scope | Delivery aspect fixed before keyframes |
| F18 | 12 Edit & assembly | Long beats planned as cut sequences, not extends |
| F19 | 8 Keyframe strategy | Props in continuity bible; unoccluded whole clip or handed to a cut |

## Irreducible failures

No prompt craft fixes these; as of writing every model family covered fails them consistently, and attempt four costs the same as one. Re-test if reading a year later; plan as if they stand. Full why/workaround/wording: [failure-modes-worked-examples.md](failure-modes-worked-examples.md).

- **Sustained precise hand work** — tying, threading, writing, buttoning, instrument, knife. Self-occlusion collapses coherence past ~1.5 s. Intent → off-screen → result, or ECU <1.5 s with hand entering already in position.
- **Hand + branded product** — lipstick/cap/bottle; most-requested, most reliably fails (manipulation + F11 mark + F1 hue compound). Product static, **light** moves; hand in own <1.5 s clip, contact on cut; composite real product for exact mark/hue.
- **Readable text** — signage, letters, newspapers, screens, labels, clock numbers. Letterform look, wrong spelling. Out of focus, raking angle, occluded, or <3 characters; content by voice, composited cutaway, or title card.
- **Multi-person contact** — handshake, hug, fight, dance, passing object, kiss. Contact frame interpenetrates/fuses. Two singles on a cut, matched eyelines/screen direction; contact between frames.
- **Exact permanence, long clips** — 8+ s or occlusion/re-reveal (F19 tail). In frame continuously, ≤5 s, or reveal = cut; register in [continuity-bible.md](continuity-bible.md).
- **Complex reflections** — matched mirror subject, full reflected figure in water, glass inside+outside. Reflection drifts from source. Shoot reflection only, subject out of frame; or break surface (rain, steam, dust, condensation, cracked/dark mirror).
- **Consistent crowd faces.** Consistency goes to foreground. Silhouette, backs of heads, out-of-focus bokeh, motion blur; named faces ≤2 per frame; crowd wides <3 s.
- **Exact counts/quantities** — "seven candles", dial value. Count changes frame to frame. One, two, or many; number in dialogue or a still-image insert.

If the story depends on one: still + camera only, shoot practically, or rewrite the beat — say so, don't burn budget.

## Detail Files

- [failure-modes-taxonomy.md](failure-modes-taxonomy.md) — full F1–F19: symptom, ranked causes/mechanism, ranked fixes, before/after pair. Open with `muse.read` when a code is known and the compact table is not enough; read only that code.
- [failure-modes-worked-examples.md](failure-modes-worked-examples.md) — repair-note examples, Off-screen stool example, irreducible failures in full (why/workaround/wording). Open with `muse.read` for a multi-code note or re-planning an irreducible shot.
