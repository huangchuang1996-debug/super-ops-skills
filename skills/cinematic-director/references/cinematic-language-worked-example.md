# Cinematic Language — Shared Control Scene

Detail for [cinematic-language.md](cinematic-language.md). Open to diff a director style module against this neutral baseline, or to see function/size/height/lens/angle/move decisions worked end to end.

## Worked example: the shared control scene

Every director style module directs this same beat, so you can diff a style against this neutral
baseline: *a person stands at a closed apartment door holding something they intend to give
away, hesitates, and leaves without knocking.* Decisions taken in the main file's order — function,
size, height, lens, angle, move.

| # | Function | Size / lens | Height / angle | Move | Why |
|---|---|---|---|---|---|
| 1 | Establishing | EWS, 24mm, camera ~14 m back at the far end of the hall | 1.5 m, level | Locked, 4 s | The corridor is the antagonist. A 24mm on full frame sees a frame height roughly equal to the subject distance, so at 14 m she reads about an eighth of frame height and the door and the length of the hall stay legible with her. A level axis refuses to editorialize before she has done anything |
| 2 | Relation (person vs door) | MS, 40mm | Her eye height, level, swung ~40° round to her side | Push-in ~15 cm over 6 s | 40mm at her own eye height takes no side, so the only thing that changes is the push, and the audience reads the change as coming from her rather than from the camera |
| 3 | Insert | CU, 50mm at f/8, camera ~0.5 m out | Just above her hands, tilted slightly down | Locked, 3 s | The object carries the beat, so all of it must be sharp. Even stopped to f/8, 0.5 m away buys only about 5 cm of depth — her fingers and the face of the parcel, nothing behind. The door therefore has to be planted in shot 1; do not expect to hold it here |
| 4 | Aftermath | EWS, 24mm, identical to shot 1 | 1.5 m, level | Locked, 5 s | Repeating the opening frame with her gone is the whole point. Nothing new may enter the frame, or the repeat stops registering as a repeat |

Geometry check on those cuts. Shot 1 to shot 2 moves two size steps and about 40 degrees
around her, so it is comfortably clear of the 30-degree rule; had shot 1 been a WS *and* shot 2
stayed on the corridor axis, it would have been one step and no angle change, and read as a
stutter — either change on its own would have saved it. Shot 4 deliberately returns to shot 1's
exact setup: an identical repeat is not a stutter, because the intervening shots break it and
the content has changed — she is no longer in it.

Axis: the corridor runs camera-left to camera-right; she faces the door screen-right in shots 1
to 3. She turns on screen before leaving, so exiting screen-left in shot 4 is legal — hold on the
empty door for at least two seconds after she clears frame.

Shot 2 as a finished image-to-video prompt:

```text
Medium shot, 40mm, camera at her eye height, level. A woman stands facing a closed apartment
door, her body three-quarters away from us toward the door at the right of frame, holding a
small wrapped parcel against her chest with both hands. The corridor recedes behind her to the
left. The camera pushes in very slowly, about 15 centimetres across the whole shot. She lifts
the parcel about an inch, holds it there, then lowers it and lets her shoulders drop. She does
not knock and does not speak; her feet stay planted. A single ceiling fixture lights her from
above and behind; the door stays in shadow.
```

Why it is written that way: one camera move, one actor action, one light source, and the
hesitation is spelled out as three timed physical events — lift, hold, lower — rather than as
the word "hesitates", which a model has no way to render.
