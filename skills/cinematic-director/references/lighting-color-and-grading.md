# Color systems, naming and grading — detail

Detail for [lighting-and-color.md](lighting-and-color.md). Open when building a palette or color script, choosing a color phrase for a model, or writing grading language.

## Palette systems

| System | Structure | Concrete example |
|---|---|---|
| Monochrome | One hue across values and saturations | A submarine interior in graduated greens; skin is the only other hue in frame, which is exactly the point |
| Analogous | Two or three adjacent hues | Amber, orange and red in a firelit tavern; the shadows carry the red end, the flame the amber |
| Complementary | Two opposed hues | Sodium-amber street pools against a blue-black sky and blue-black windows |
| Split-complementary | A base plus the two neighbors of its opposite | Warm skin key against cyan and violet neon; softer than a straight complementary and harder to make look automatic |
| Triadic | Three evenly spaced hues | A red exit sign, a green fluorescent corridor, a blue monitor, all present in one wide; only works with strong value separation |

Teal-and-orange alternatives in full (the trap itself is in the main file):

1. Amber against deep green — sodium light on foliage or painted plaster. Same split, era-locked, and the green side has texture the teal side never has.
2. Warm-neutral skin against desaturated blue-grey — get it by pulling saturation out of the cool side rather than pushing orange into the warm side. Restrained, contemporary, and it leaves headroom to introduce a saturated color later as an event.
3. Magenta against cyan — the neon split. Reads as contemporary night rather than as "a film".
4. Monochrome plus a single reserved accent hue that belongs to one story object. The most information-efficient scheme available: the moment the accent appears, the audience knows what the scene is about.

Worked five-beat color script for a short about someone losing a place they belong:

| Beat | Palette | Saturation | Contrast | What the shift says |
|---|---|---|---|---|
| 1. Setup — home interior, evening | Tungsten warm, wood browns, one soft blue window | Mid | 2:1 | This is the baseline the audience will measure everything against |
| 2. Disruption — a caller at the door | Same tungsten, plus one cold blue-white source entering from the doorway | Mid | 4:1 | The outside has a color and it is not this room's color |
| 3. Escalation — the street at night | Sodium amber, saturation pushed | High | 6:1 | The warm from beat 1 has returned corrupted: same hue family, wrong source, no shelter |
| 4. Crisis — a lot, a corridor, an office | Mercury-vapour green; skin desaturated; no warm anywhere in frame | Low on skin, mid on environment | 8:1 | The character's own color has been taken out of the palette |
| 5. Resolution — dawn, outdoors | Overcast blue-grey; one small warm window far in frame | Low overall, one saturated accent | 2:1 | The warm exists again, but small, and at a distance |

## Naming color for models

| Phrase | The read it gives | Locks you into |
|---|---|---|
| sodium-vapour amber | Monochrome pooled street night, everything else desaturated | Roughly 1960–2015 exteriors |
| mercury-vapour green | Cold institutional exterior at 2 a.m. | Mid-century to 1990s lots and yards |
| tungsten warm | Domestic, lived-in, safe | Any electrified interior |
| candle-orange | Ritual, intimacy, extreme falloff | Pre-electric or blackout |
| firelight orange, irregular | Camp, hearth, disaster, faces lit from below | Any era |
| overcast blue-grey | Shadowless realism, grief, procedure | Any era, outdoors |
| moonlight blue-grey | Hard-shadow night convention | Any era, exteriors without power |
| CRT cyan-green | Screen-lit room, unstable, slightly sick. This is the graded convention, not the measured color — real CRT light is blue-white | Roughly 1950–2005 |
| phone-screen blue-white | Isolation, underlit face, present tense | Contemporary only |
| fluorescent green-white | Office, hospital, waiting, no shadow to hide in | Institutional, 1940s on |
| neon magenta and cyan | City night, wet reflections, artificial glamour | 1920s on, urban |
| daylight through a north window | Soft neutral painterly interior, no direct sun | Any era, daytime |
| golden-hour amber with blue sky fill | Warmth that still has a cool shadow; memory | Any era, exteriors |
| midday white | Heat, exposure, short hard shadows | Any era, exteriors |
| bleach-bypass silver | Desaturated with heavy black contrast; industrial, war | Contemporary or period-as-brutal |
| sepia-brown | Archival past — but flags as "old-timey filter" fast; use once | Period, or a deliberate document |
| deep teal shadow | A cool shadow without committing the whole frame to a teal grade | Any |
| warm grey concrete | Neutral environment that leaves skin as the only warm thing | Brutalist, institutional, modern |
| darkroom safelight red | Enclosure, alarm state, engine room, developing image | Any era with electricity |
| arc-lamp blue-white | Searchlight, projector, hard theatrical shaft | Carbon arc from roughly the 1870s; xenon arc from the 1950s |

## Grading descriptors

Generators generally respond to these as of writing — verify against your own tool before committing a scene to one: fine grain, heavy grain, halation around highlights (red bloom at bright edges — reads photochemical), milky lifted blacks, crushed blacks, bleach-bypass, cross-process (shifted hues, cyan shadows, yellow highlights), low-contrast flat log look.

