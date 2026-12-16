# Lighting worked examples — detail

Detail for [lighting-and-color.md](lighting-and-color.md). Open when a worked two-hander, silhouette, full scene invariant, or before/after prompt pair is needed.

## Two-hander worked example

Kitchen at night, split pool, on the beat where one of them decides to answer:

```text
Two-shot, 40 mm. One bulb over the sink, nothing else in the room switched on. She stands
in the pool at frame-left, shadow side about one stop under. He is at the table a metre and
a half deeper into the room, outside the pool: only the spill off her shoulder and off the
white fridge door reaches him, his shadow side is three stops under, and his lit edge is a
thin line down the cheekbone facing her. No fill. Nothing lights him from his own side of
the room. The edge of the light falls across the table between them.
```

Cut to his single and the bulb becomes camera-right; the source, height, quality and color are pasted unchanged. His ratio is the only field allowed to move, and it moves once — from three stops under to one and a half — on the line where he answers.

## Silhouette worked example

A silhouette that is not a sunset:

```text
Wide. She stands in an open freight-elevator doorway. The corridor behind her is lit by
overhead fluorescent tubes and sits about four stops over her; her face and coat carry no
detail at all, only the outline of her shoulders and the bag hanging at her camera-right side.
Foreground floor unlit. No rim, no fill, no sky.
```

The scheme is specified by its stop difference and its background material, not by the word "silhouette" — which on its own returns a person on a hill against an orange sky.

## Worked example: the doorway scene

The control scene the director style modules and [genre-playbooks.md](genre-playbooks.md) share, lit end to end: *a person stands at a closed apartment door holding something they intend to give away, hesitates, and leaves without knocking.*

| Decision | Choice | Why this and not the neighbour |
|---|---|---|
| Time window | Night-for-night, no daylight anywhere in frame | Daylight would make the visit an errand; she does not want to be seen doing this |
| Motivation | One caged bulkhead lamp high on the stairwell wall behind her, plus a warm tungsten strip leaking under the door | Two sources with opposed color and opposed meaning: the corridor she is in, and the room she will not enter |
| Ratio | About 6:1 at the door (two and a half stops), opening to 3:1 as she turns to leave | She is withholding, then stops. The ratio move is the beat |
| Direction | Lamp on the stairwell wall opposite the door, above head height — three-quarter back on the door-facing setups; the door face itself throws nothing | Her face stays mostly shadow while she faces the door and only fills in on the turn |
| Quality and falloff | Small caged source, hard, steep — the stairwell behind her goes black inside two metres | She needs somewhere to disappear to, and the falloff supplies it |
| Grade | Crushed blacks, fine grain. Nothing else | Two descriptors, per the stacking rule in [lighting-and-color.md](lighting-and-color.md) |

Scene lighting invariant, pasted verbatim into every prompt in the scene. No camera-relative word appears in it, which is why every angle can paste it:

```text
Lighting: single caged bulkhead lamp high on the stairwell wall opposite the door, well above
head height, small and hard, cool green-white, shadow side about two and a half stops under,
plus a thin warm tungsten strip spilling under the door onto the concrete. No fill.
Stairwell falls to black within two metres.
```

Shot 2 — MCU, her face at the door — is the invariant plus its per-shot line, which carries the camera-relative direction and one visible consequence, because the lamp is out of frame here:

```text
Medium close-up. A woman faces a closed apartment door, a brown paper parcel held against her
chest. Lighting: single caged bulkhead lamp high on the stairwell wall opposite the door, well
above head height, small and hard, cool green-white, shadow side about two and a half stops
under, plus a thin warm tungsten strip spilling under the door onto the concrete. No fill.
Stairwell falls to black within two metres. This shot: the lamp is out of frame behind her
camera-right shoulder, three-quarter back — a hard edge of light runs down her camera-right
cheekbone and jaw, the camera-left half of her face holds no detail, the wire cage throws a
faint grid shadow on the wall beside her, and the warm strip lights only the toes of her
shoes. She does not knock. Crushed blacks, fine grain.
```

The reverse — camera behind her shoulder, looking at the door — is where this scene would normally break. That same lamp is now behind and to the left of camera, so it is no longer a back light at all: it becomes a near-frontal key from camera-left, the back of her coat and the door face carry it, and her body throws a hard shadow across the door toward camera-right. The pasted clause does not lose a word — same lamp, same wall, same height, same color, same stop difference; only the per-shot line is rewritten. It is derived from the world-anchored fact stored once in the [continuity bible](continuity-bible.md) rather than remembered from the last prompt.

## Before and after

Each pair isolates exactly one decision. The rest of the prompt is held constant on purpose.

Ratio and key direction on a close-up:

```text
BEFORE: Close-up of the woman, tense, dramatic lighting, she looks up slowly.
AFTER: Close-up. The window is out of frame camera-right; hard daylight strikes the
camera-right side of her face and the camera-left side sits about three stops under, holding
only the edge of her cheek. No fill. She looks up slowly into the light. Background dark and
unlit.
```

Night exterior:

```text
BEFORE: Moody night street, cinematic atmosphere, he walks toward camera in the rain.
AFTER: Night street, night-for-night. Low-pressure sodium street lamps every thirty metres,
monochrome amber pools with black gaps between them. No ambient fill. He walks toward camera,
passing through three pools; his face brightens and goes black three times. Wet asphalt holds
the amber reflections.
```

Grading restraint:

```text
BEFORE: Bleach bypass, heavy grain, halation, crushed blacks, cross-process, teal and orange
grade, film emulation, an interrogation room.
AFTER: Interrogation room. Single fluorescent fixture directly overhead, fluorescent
green-white, near-shadowless, eye sockets dark. Fine grain, crushed blacks. No other grade.
```
