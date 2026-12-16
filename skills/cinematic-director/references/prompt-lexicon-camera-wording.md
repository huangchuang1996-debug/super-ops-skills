# Prompt Lexicon — Camera Wording (full)

Detail file for [prompt-lexicon.md](prompt-lexicon.md). Open for the canonical phrasing of any move beyond the main file's short table.

## Camera vocabulary

Terminology and story function live in [cinematic-language.md](cinematic-language.md). This section only fixes the wording so a model executes what you meant.

### Canonical moves and unambiguous phrasing

Many models collapse a dolly-in and a zoom-in into the same operation — a centre crop. The two are not the same operation. Perspective is set by camera distance alone: a dolly changes the size relationship between near and far because the camera moves; a zoom changes only how much of the same view you see, so every object magnifies by the same factor and the near/far relationship is untouched. That difference is the difference between "we approach her" and "we look harder at her". Say what changes in the geometry, not just the name of the move.

| Move | What physically changes | Write this | Do not write |
|---|---|---|---|
| Dolly in / push-in（推镜） | Camera translates forward; near objects grow faster than far ones; the background spreads outward past the frame edges | "the camera moves forward through the space toward her; she grows faster than the wall behind her, which spreads out past the frame edges; the focal length does not change" | "zoom in", "push closer" |
| Dolly out / pull-back（拉镜） | Camera translates back; more set enters frame at the edges; near objects shrink faster than far ones | "the camera moves backward, revealing more of the room at the frame edges; focal length unchanged" | "zoom out" |
| Zoom in | Focal length increases; the view narrows; everything magnifies equally and the camera does not move | "the camera stays put and the lens zooms in; every object in frame magnifies by the same amount, so her size relative to the background does not change" | "camera moves in" |
| Truck / crab（横移） | Camera translates laterally; near and far objects shift at different rates | "the camera slides left along a line parallel to the wall; foreground posts pass faster than the far wall" | "pan left" |
| Pan（摇镜） | Camera rotates on a fixed vertical axis; no parallax | "the camera stays in place and rotates left" | "moves left" |
| Tilt（上下摇） | Camera rotates on a fixed horizontal axis | "the camera stays in place and rotates upward from her hands to her face" | "camera goes up" |
| Pedestal（升降） | Camera body rises or lowers, angle unchanged | "the camera rises straight up about one metre, staying level" | "tilt up" |
| Orbit / arc（环绕） | Camera travels around the subject; background sweeps, subject stays framed | "the camera circles her clockwise about 30 degrees while keeping her centered; the background sweeps behind her" | "rotate the camera" |
| Crane / boom（摇臂 / 升降臂） | Large vertical translation with reframe | "the camera booms up and back, ending looking down on the courtyard" | "drone shot" unless you want a drone look |
| Handheld follow（手持跟拍） | A follow move plus continuous low-amplitude positional noise | "handheld, level with his shoulders, drifting right with him; small natural instability, no whips" | "shaky cam" |
| Static / locked（固定镜头） | Nothing | "the camera is locked on a tripod and does not move" | leaving camera unspecified |
| Rack focus（移焦） | Focal plane moves; framing unchanged | "focus shifts from the glass in the foreground to her face behind it; the framing does not change" | "focus on her" |
| Dolly zoom（滑动变焦） | Dolly and counter-zoom together; background scale inverts | "the camera moves forward while the lens zooms out at the same rate, so she stays the same size and the background stretches away" | "vertigo effect" |
| Whip pan（甩镜） | Very fast rotation, motion blur | "a fast whip pan right, blurring through, settling on the doorway" | "quick pan" |

### Speed qualifiers

These are relative, not calibrated. The property you can lean on is ordering: within one tool and one sequence, "very slow" generally renders as less movement than "slow", and "slow" as less than "fast". Use them comparatively across a shot list, never as units. The percentages below are the intent you are aiming at on a roughly 5-second clip — your director's shorthand, not a promise about any model:

| Term | Practical intent | Frame change over 5 s |
|---|---|---|
| almost imperceptible | pressure the audience should not consciously notice | under 5% |
| very slow | dread, realization, held tension | 5-10% |
| slow | the standard narrative push | 10-20% |
| steady / even | movement that reads as deliberate | 20-35% |
| brisk | urgency without chaos | 35-50% |
| fast | pursuit, impact, panic | 50%+ |

Above "brisk", faces and hands commonly degrade — motion blur and interpolation cost fall hardest on small, high-detail, fast-moving regions. If the shot needs speed and a recognizable face, split it: one fast clip on the body, one slower clip on the face, and cut between them.

### The one-dominant-move rule

One camera move per generated clip. Two moves means the model picks a blend of both, or oscillates, and the clip reads as drift. Enforce it in the prompt by naming the one move and forbidding the rest by name:

```text
Camera: one move only — a slow dolly in along the lens axis. The camera does not pan, tilt, zoom, orbit, roll, or shake.
```

A camera forbid-list is the one safe exception to the summoning risk described under negatives in [prompt-lexicon.md](prompt-lexicon.md): "does not pan" names an operation, not an object, so there is no noun for the model to instantiate. Do not extend the trick to things — "no red umbrella" behaves differently from "does not pan".

If the tool exposes a numeric camera-motion strength or a camera-path widget, set the move there and delete all camera words from the text prompt — a text description competing with a UI control is a common source of unwanted drift. See [ai-video-tool-adapters.md](ai-video-tool-adapters.md).
