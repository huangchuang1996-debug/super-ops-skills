# Lighting practicals and time of day — detail

Detail for [lighting-and-color.md](lighting-and-color.md). Open when choosing a practical, locking an era, or deciding a time-of-day window and its prompt wording.

## Practicals catalogue

| Practical | Color character | Quality | Falloff | Era / place it locks | Prompt phrasing |
|---|---|---|---|---|---|
| Oil lamp | Deep amber, unstable | Small source, steadier and slightly larger than a candle; a frosted globe softens it | Extreme; usable to about a metre | Pre-electric, rural, power-out | "a single oil lamp on the table, warm amber pool falling to black within a metre" |
| Candle | Orange, flickering | Small source; crisp on skin up close, soft overall | Steepest of all | Pre-electric, ritual, blackout | "one candle at chest height; the light dies just past her face" |
| Gas lamp | Warm with a green cast, steadier than open flame | Soft globe with a halo | Moderate, pooled | Roughly 1810s–1930s streets and halls | "gas street lamps, pale warm globes with soft halos in the damp air" |
| Tungsten bulb | Warm orange, steady | Bare bulb hard; shaded soft | Steep when bare | Any electrified interior, 1900s on | "a bare tungsten bulb overhead, warm and slightly orange, hard shadows below the brow" |
| Fluorescent tube | Green-cyan, faint flicker | Very soft, wraparound, near-shadowless | Almost flat across a room | Institutional, roughly 1940s on | "overhead fluorescent tubes, even green-tinged light, no visible shadow direction" |
| Sodium street lamp | Low-pressure sodium is genuinely monochrome and kills every other hue; high-pressure sodium is amber but still renders some color | Soft pool, hard-edged on the ground | Strong pools with black gaps between | Roughly 1960–2015 streets; absent in LED-retrofit cities | "low-pressure sodium street lamps, monochrome amber pools with black gaps between them" |
| Mercury vapor | Cold blue-green | Hard-ish, from height | Even at distance | Mid-century to 1990s yards, lots, industry | "mercury-vapour yard lights on high poles, cold blue-green, hard shadows" |
| Neon | One saturated hue per tube; magenta, cyan, red | Weak on faces, strong in reflections | Very steep; decorative, not functional | 1920s on; city night | "red and cyan neon signage across wet asphalt; the light is weak on his face and strong in the puddles" |
| CRT screen | Blue-white, hue and level jumping with picture content; often pushed cyan-green in the grade | Soft, from low-front; a rolling bar if the shutter is not synced | Steep | Roughly 1950–2005 | "a CRT television lighting his face from below, cool blue-white, the level jumping as the picture cuts" |
| LCD / phone screen | Blue-white, hue shifts with content | Very soft, small, close | Extremely steep | Contemporary only | "phone screen underlighting her face, cool blue-white; only the face is lit" |
| Headlight | Warm yellow-white for tungsten and sealed-beam lamps; blue-white only for HID and LED | Hard, near-parallel, long shadows | Moderate, but sweeps | Electric headlights 1910s on; the blue-white read only from roughly 2000 on, so it dates a shot instantly | "car headlights sweeping across, hard warm yellow-white beams throwing long moving shadows on the wall" (swap to "blue-white HID beams" for present day) |
| Firelight | Orange-red, irregular | Soft-ish, from low, flickering | Steep | Any era | "a low fire lighting them from below, warm orange, irregular flicker" |
| Lightning | Near-daylight blue-white, instantaneous | Hard, through whatever opening exists | None; fills the room | Any era | "lightning flashes through the window, brief hard blue-white from camera-left" |
| Moonlight (convention) | Cool blue-grey — a convention, not a measurement; real moonlight is neutral and simply too dim to see color by | Hard and single (the moon is about half a degree wide, like the sun); height varies with the hour, so pick one and hold it across the scene | None | Any era | "moonlight convention: cool blue-grey key from high camera-left, hard shadows, shadows still hold detail" |


## Time of day

| Window | Direction | Quality | Color | Contrast | Real duration | Register | AI note |
|---|---|---|---|---|---|---|---|
| Pre-dawn | None; sky dome | Flat, soft | Blue-grey, desaturated | Very low | 30–45 min | Sleeplessness, vigil, aftermath | Say "before sunrise, no sun, sky glow only, no visible source" or you get night-with-blue-filter |
| Dawn | Very low, from the horizon | Soft with haze | Pale gold into pink; cool shadows | Mid | 20–40 min | Beginning, or exhaustion after a night | State which way the sun is relative to camera; generators default to backlight |
| Golden hour | 0–10° elevation | Warm, long hard shadows | Amber key, blue sky fill | Mid-high | 30–60 min mid-latitude; ~20 min near the equator; hours near the poles | Romance, memory, endings | The most over-fitted look in current image and video models. Constrain it: "low sun, long hard shadows, warm key and cool sky fill, no orange atmospheric haze" |
| Mid-morning | 30–50° | Moderately hard | Neutral-warm | Mid | 2–3 h | Work, procedure, the ordinary | The most continuity-safe sunlit condition. Still state a direction |
| Midday | Steepest of the day: 70–90° in the tropics and at mid-latitude summer, but as low as 20–25° at mid-latitude midwinter — check your story's latitude and month before writing "overhead" | Hard, top | Neutral white | High and unflattering | 1–2 h | Heat, exposure, nowhere to hide | Generators drift back toward golden. Say "sun directly overhead, short hard shadows, dark eye sockets" |
| Late afternoon | 20–35° | Hard, warm | Warm neutral | Mid-high | 1.5–2 h | Decline, waiting, the day slipping | Good compromise between shape and continuity safety |
| Dusk (just after sunset) | Warm band low on one horizon, no direct sun | Soft | Orange band, blue everywhere else | Mid | 10–20 min | Parting, curfew, last chance | Name the band's side relative to camera or it lands everywhere |
| Blue hour (civil twilight) | None; the sky is the source | Very soft, omnidirectional | Deep blue sky; practicals read strong against it | Low in the sky, high between sky and practicals | 15–30 min, immediately after dusk | Threshold, transition, melancholy | Best way to shoot night and keep detail. "After sunset, sky still deep blue, street lights on". Avoid the word "magic hour" in prompts — the trade uses it for both this window and golden hour, so it resolves either way |
| Night-for-night | Practicals only | Pools with black between | Whatever the practical is | Very high | All night | The real world after dark | Generators tend to lift this into blue daylight. Add "no ambient fill; black between the light pools" |
| Moonlight | Single, hard; elevation varies with the hour — choose one and hold it | Hard, low level, cool | Blue-grey | High in shape, low in level | All night | Fable, exposure, exteriors without electricity | Always call it a convention in the prompt, or you get daylight with a blue grade laid over it |
| Overcast | None; the sky is one softbox | Extremely soft, shadowless | Cool neutral blue-grey | Very low, 1:1 to 2:1 | Hours | Grief, realism, procedural bleakness | The safest exterior in AI: direction cannot flip between shots because there is no direction |
| Storm | Flat base plus hard spikes | Soft base, hard intermittent | Dark blue-grey, white flashes | Momentarily extreme | Variable | Crisis | Write it as two elements: the base condition, and the flash as a discrete event with a direction |

