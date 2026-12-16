# AI Video Worked Examples (detail)

Detail for [ai-video-tool-adapters.md](ai-video-tool-adapters.md). Open when you want a filled example to copy the shape of, or to check a motion-budget score against a worked one. The door scene, the qipao alley, the two-hander, and the latch split are teaching examples, not templates to reuse verbatim for a different shot.

## The same scene in all four shapes

One beat, written four ways, so you can see what each shape carries and what it drops: *a person stands at a closed apartment door holding something they intend to give away, hesitates, and leaves without knocking.*

S1, motion-only from a keyframe that already shows her at the door (score 3):

```text
The camera is locked. She stands square to the closed door, the folded coat held against her chest
in both hands. She lowers the coat to waist height, slowly, then turns her head left, away from the
door. The overhead strip light flickers once. End with her chin turned off-frame left, the coat
still in both hands. Her face, her clothes, the door, and the corridor light do not change.
```

S2, text-to-video with no input image (score 3):

```text
16:9, shot on 35mm spherical, mild halation on the highlights. A woman in her thirties, dark hair
pinned back, charcoal wool coat, holding a folded grey coat against her chest. Narrow apartment
corridor, late evening, brown carpet, a numbered door. She lowers the folded coat to waist height
and does not knock. Medium shot, eye level, 50mm. The camera is locked. Light is one overhead
fluorescent strip behind her plus a warm gap under the door. Audio: corridor hum, one distant lift
chime, no music. One continuous shot, no cuts, the same face throughout.
```

S3, keyframe pair — frame 1 square to the door, frame 2 three-quarters turned away (score 2):

```text
Starting from the first image and ending on the second image. The only change is her body
orientation: she rotates from square-on to the door to a three-quarter turn away from it. The
camera holds its position and the framing is identical in both frames. Steady, decelerating into
the last frame. Face, hair, both coats, door number, and corridor light are identical throughout.
```

S4, multi-shot timestamped (each segment scored separately, ≤3 each):

```text
Overall: late evening, narrow apartment corridor, brown carpet, one overhead fluorescent strip.
Woman, mid-thirties, dark hair pinned back, charcoal wool coat, carrying a folded grey coat. Same
face, same coats, same corridor light in every segment. Hard cuts only, no dissolves.
[00:00-00:03] Medium, eye level. She stops at the door and lifts the folded coat slightly. Camera locked.
[00:03-00:06] Close on her free hand rising toward the door, then stopping short. Camera locked.
[00:06-00:10] Wide from down the corridor. She turns and walks away from camera. Slow push in.
```

Note what changes between them: S1 spends nothing on appearance because the still holds it; S2 spends more than half its words there; S3 buys a guaranteed endpoint by permitting exactly one change; S4 buys three shots by giving up per-shot control. Pick the cheapest shape your tool supports.

## Video-to-video worked instance

Worked instance: a 5s clip is approved for performance and comes back beautified — blacks lifted to grey, wet pavement nobody wrote, every source pulled to one white balance. The keyframe is right and the take is right, so rebuilding either throws away work that already passed. Restyle the delivered clip instead, carrying the positive facts from *Night exteriors get beautified* in [ai-video-tool-adapters.md](ai-video-tool-adapters.md), hold face, wardrobe, and framing, and check the landmark on the first, middle, and last frames before you conform it.

## Worked example — over budget and rebalanced

Over budget:

```text
A woman in a red qipao runs down a rainy alley as paper lanterns swing overhead and a crowd
scatters behind her; the camera orbits her and cranes up to reveal the whole street. 10 seconds.
```

Score: subject 3 (run) + camera 3 (orbit plus crane) + environment 3 (rain, swinging lanterns, scattering crowd) = 9; ×1.3 for 10s = 11.7; `+1` because the orbit holds her face large in frame through the first half = **12.7** against a ceiling of 6. The scattering crowd is already paid for in the environment row and is not charged a second time as extra people. It will warp, and the fix is not a better adjective, it is two clips.

Rebalanced as clip A — 5s, subject 2 + camera 0 + environment 2 = **4** against a ceiling of 6, with no face modifier at this size:

```text
Medium shot, the camera is locked. She stops at the mouth of the alley, chest heaving, and turns
her head left to look back the way she came. Rain falls steadily; one paper lantern swings above
her. End with her eyes fixed off-frame left, breath still ragged. Same face, same red qipao,
same wet alley, same lantern light.
```

Rebalanced as clip B — 5s, subject 3 + camera 1 + environment 1 = **5** against a ceiling of 8, because she runs away from camera and no face stays legible:

```text
Wide shot, the camera pushes in slowly along one axis. She runs away from camera down the alley
into the depth of the frame. Rain streaks the foreground; the alley behind her is already empty.
End with her small at the far end, still moving. Same red qipao, same lantern light.
```

Note that the camera in B is a slow single-axis move, worth 1, not the crane in the original, which the table prices at 3 — swapping the move is most of the saving. Face load now lives in A where the camera is locked, and travel lives in B where no face is legible. Both come in under their ceilings, and cutting A to B buys a size change you would not have had from one clip.

## Worked example — a two-hander

Over budget: two men argue across a table, both gesturing, handheld camera whipping between them, candle flickering, ten seconds of dialogue. Score: subject 2 + camera 3 (whip) + environment 1 (candle) = 6; ×1.3 for 10s = 7.8; `+1` for the second man acting independently and `+1` for a face over a third of frame = **9.8** against a ceiling of 4.

Rebalanced: shoot singles. Clip A is a locked medium of the first man speaking, candle flickering, 5s: subject 2 + camera 0 + environment 1 = 3. Clip B is a locked medium of the second man listening and then answering, 4s: the same 3. Both sit well inside the ceiling of 6, and you have gained real coverage instead of one unusable whip-pan. Shoot the two singles from opposite sides of the axis so the eyelines oppose — two singles from the same side gives you two men looking the same way ([cinematic-language.md](cinematic-language.md) owns the geometry). Cut logic lives in [editing-and-assembly.md](editing-and-assembly.md).

## Worked split at the pivot

Intended action: "he opens the door and steps into the hallway." Pivot = the latch releasing. Clip A, insert on his hand and forearm, locked, 3s: the hand closes on the handle, turns it, and the door begins to swing, ending with the door edge just clear of the jamb — subject 2 + camera 0 + environment 0, `+1` for fine hand work, so 3. Clip B, wide from inside the hallway, locked, 4s: the door swings toward camera and he steps through into frame, ending stopped and facing down the hall — subject 2 + camera 0 + environment 1 for the door, so 3. Cut on the door's motion. Two easy clips replace one hard one. Note that A and B sit on opposite sides of the door, which in a wider A would be a line crossing; an insert this tight carries no screen direction, so the reverse reads clean.
