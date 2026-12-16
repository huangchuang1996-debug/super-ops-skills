# Case evidence: the 83 s Su Shi motion-typography film, eight rounds

Round-by-round evidence behind the type, particle, producer-review and motion-review rules in `remaking.md`,
where the reusable rules are stated once. Scores and left-as-is items are that film's history.

## Words as the picture (the fourth film: Su Shi, 定风波)

An 83 s motion-typography film (Remotion; paper, ink and one orange), 37 windows, remade in four rounds on the user's
notes: `compare` 0.529 to 0.638, Jev's likeness 0.506 to 0.556 (from the second round).

| step | compare | what moved it |
|---|---|---|
| every scene built once | 0.529 | |
| sizes from measured ink; the reference's camera per window | 0.55 | the mosaic 0.41 to 0.60, 也无风雨 0.36 to 0.55, Lushan's ridge 0.41 to 0.54 |
| the particles as the reference's | 0.584 | the scroll's grit 0.32 to 0.71, the cards' cloud 0.46 to 0.72, the closing grit 0.43 to 0.63, the spray 0.80 to 0.90 |
| the narrative lines in Kai, at measured sizes | 0.588 | 此心安处是吾乡 0.85 to 0.93, the timeline 0.64 to 0.79 |
| a director's pass on the named shots; the reference's own faces | 0.598 | 58 s 0.49 to 0.60, 12 s (Jev) 0.21 to 0.38, the title, the four works, the timeline and the cards up |
| the weakest windows read at 640 px, one by one | 0.638 | the moon 0.34 to 0.53, 大江东去 0.38 to 0.61, 谁怕? 0.33 to 0.49, the wall 0.44 to 0.58, the goose 0.44 to 0.89 |

- **Read the type as families, and tell them by their marks.** Such films set two or three faces: here a heavy serif
  for the emphasis, an upright Kai for the narrative lines, a monospace for numerals. Name each line's face from full
  size crops beside renders of the candidates, by the glyphs that differ: 〇 a thin round ring (Noto Serif SC) or a
  heavy one (Songti SC); Kai upright and thin (LXGW WenKai) or slanted (Kaiti SC); a dotted zero (JetBrains Mono). One
  block set in Kai that the reference sets in a plain serif cost its window 0.92 to 0.79. The system's nearest faces
  came close; the reference's own (open fonts, downloaded with the user's leave, fonts/ in the film) closed the rest.
- **Size from the ink, not from contact sheets.** Sizes read off 240 px strips were wrong by 1.4 to 2.8 times. The
  ink's box in a region of both films gives the factor (`moodreel probe --region` round a line reports its `type`:
  the ink's box, its height and stroke width); Jev's boxes agree on the large ones ("text: 0.48x the size").
- **Particles: set every particle moment side by side at full size and name what differs**: density, the spread of
  sizes, the shape (a disc with 36 thick rays), the direction (sand falling straight down, not blown sideways), what
  it comes from and becomes. Draw text in particles from points sampled off the type itself; clouds dense in the
  middle from normal deviates; ink that is grit as speckles drawn `source-atop` over the type.
- **A flat film still has a camera.** `moodreel camera` read the reference's pushes, pulls and pans per window (the
  ink burst +69 %, the mosaic -46 %, the bamboo panning about 70 px a second, 也无风雨 -62 %); as 2D transforms they
  took most of the windows that had read "too slow".
- **Don't add texture the reference doesn't have.** Its later paper measured smooth (Laplacian 0.3, luma 243); fibres
  darkened the tone and stood in for detail the reference gets from heavier type.
- **Read the named shots for what they mean** (`directing.md`, "What a typography film's reading found"): the remake
  had them right in pixels and wrong in meaning, and each was fixed by its reading.
- **Read the weakest windows at 640 px, not in strips.** Strips of 192 px hid what was wrong; at 640 px each was plain:
  the moon a third too small, its clouds blobs where the reference's are banks lit silver at the rims (fbm noise sampled
  again toward the light), its path a line where it is a band; the place names a third of their size; a white flash the
  reference never has (tone 46 levels off); 大江东去 rising from below where the camera flies over the sea and through
  each character standing on the horizon, swelling as it nears.
- **Read the flow cell by cell in a flat film too** (`compare --motion`). The text wall's edges spread outward and
  everything moved down: a push-in the camera fit had read as 3 %; the sea's texture flowed away from the camera
  (flow -0.43) where it comes on.
- **Each scene has its own ground.** Most of the paper measured smooth, but under the goose it is grain, snow on mud
  (Laplacian 15 to the rest's 0.3): one speckle layer took that window from 0.44 to 0.89. Measure the ground per scene.
- **A pull-back is a field, not a scatter.** The mosaic is the camera pulling back off the name over a field of cells,
  a few big ones first and more, smaller, as it widens; scattering loose characters read as another shot.
- **Compose a 3D camera from the reference's layout.** The horizon's height gives the pitch (here near the top: 18
  degrees at a 40 degree lens) and a row's height on screen gives the camera's height above it (13 degrees down to the
  first row: 3.5 units at 7.6 away).
- **Edits that replace a whole function drop what sits between functions** (a table of counts, a comment), and an
  inline comment after a comma ends a declaration list. Render a still in every scene after such an edit, not only a
  syntax check: a page that throws renders nothing after it.

## The producer's review (the fourth film's fifth round)

The user named seven faults in the fourth round's cut (the character turning into a bird, the bird, the paper, the
rain, the monk, words missing behind a line, details) and asked for the review first: find the faults, understand
each design, then fix from first principles. The review found twenty-seven (out/challenge4/review-r5/faults.md);
fixing them took `compare` from 0.638 to 0.662 and Jev's likeness from 0.556 to 0.586, Jev's largest gain of the film's
rounds, most of it in the shots the user named (the opening drop 0.17 to 0.57 by Jev, the grove 0.40 to 0.52, 大江东去
0.45 to 0.50, the tiles 0.47 to 0.70 by compare).

- **Review every window at full size, not the weakest.** The scores ranked the weakest windows; the faults the user
  named were in windows that scored well (the grove 0.59-0.70, the goose 0.89). A score is a distance, not a list of
  what is wrong.
- **Audit colour per window: ground, ink, accent.** The paper was 20 levels too dark at the title's corners with twice
  the reference's texture; the text wall and the tiles were neutral grey where the reference is warm white; 谁怕?'s
  orange #b44a2c where it is #eb5925. None of this showed in the mean score; dE per part of the palette showed all of it.
- **Read what a shot is for, then build that.** The text wall is the floor of words seen from above, a pull-back that
  hands over to the tiles' shot (one page, then two, three, six); 大江东去 is a flight over the sea toward 赤壁, the cliff
  the poem names, surging through each character; 盛 drains from orange to grey as 乌台诗案 is read; the seized poem is
  seen from the floor of a cell; 飞鸿 becomes the goose that leaves its prints in the snow and flies. Each had been
  built to its pixels as something else.
- **Draw the subject as its makers would.** Ink bamboo is stalks that taper, with nodes, twigs and clusters of narrow
  drooping leaves, the leaves in the canopy, layered into the fog by depth (painted once into layers that pan at their
  own speeds: `grove.js` in the film); a monk is a 斗笠 hat, a straw 蓑衣 hanging in strands, a robe and a staff. Plain
  bars and a cone read as another film however the colours are matched.
- **Fit a 3D camera to the reference's layout.** Four points on screen (the rows of tiles, the rising tile) and the
  horizon fix the camera: a small search over position, target and roll matched the reference within 0.02 of the
  frame at two moments, where camera moves keyed by eye had the rows a twelfth of the frame too low.
- **When the eye's score rises and the pixels' falls, read the pixels' parts.** After the rebuild Jev rose and
  `compare` fell in the grove; its parts named three real faults: the fog 12-18 levels too bright, the rain making the
  picture busier (detail 1.26), and the pan running the wrong way (flow: the reference's cells move right, ours left;
  written the right way in the first round and reversed in the new module). Each fixed, the window rose 0.52 to 0.66.
- **Tools that edit code need their own boundaries.** A whole-function replacement that ran to the next declaration
  dropped what sat between functions three times (a table of counts, a module's state); it now ends at the function's
  own closing brace. A canvas `filter` set while drawing thousands of leaves blurred each one and stalled the page:
  paint sharp, blur the finished layer once.

## The motion designer's review (the fourth film's seventh round)

The user's notes on the sixth round's cut named seven moments, all motion: the type case filling at 4 s, the floor of
words vanishing in a circle at 10 s, the monk's walk and the water at his feet at 15 s, the push into the peak at 33 s,
the pull-back at 39 s, the rows coming in one by one at 60 s, 废物 cracking apart at 63 s; and the step the loop
lacked, a motion designer's review beside the producer's. The review's motion half (`moodreel review`, motion.md)
found six of the seven unprompted (the monk's gait is drawn under rain that moves more than he does) and some thirty
more. Fixing them took `compare` from 0.673 to 0.689 and Jev's likeness from 0.592 to 0.608, the reference's snaps the
remake missed or eased from 34 of 59 to 21, and the score's speed part from 0.48 to 0.58 (six rounds had taken it
from 0.23 to 0.48).

- **A still review can't see how a thing arrives.** The producer's review compares two moments of each window; a line
  that slams in and one that fades in look the same at 40 % and 80 % of it. Most of what was left after six rounds was
  arrival and departure: the year landing as a blow with its colours split, the places landing at twice their size,
  the year's digits flipping like cards, 废物 shattering, words leaving upward. The motion review finds the frames
  where the reference's picture changes at once and asks whether the remake's changes at the same frames, and how.
- **Name the film's arrival grammar and build it once.** Here every line that matters lands in three frames from
  about twice its size (the year with an RGB split, 侧成峰 a character at a time, the place names, 废物); one `slam`
  option on the text helper carried it to every line. A slam is there at full size on its first frame: an opacity
  ramp over that frame halves the change the review measures.
- **Measure a move's shape before keying it.** The pull-back at 39 s had the reference's size (-14 % against -16 %)
  and the wrong shape: the reference holds the moon until 40.0 s, then pulls back gathering pace and easing into its
  end (the moon 0.045 W to 0.036 W, rising a little); the remake pulled back evenly from the first frame. The push into
  the peak grows its height 2.7 times in 0.6 s about a point below the apex, taller faster than wider.
- **A figure walks with weight.** The monk faces left and walks, a step every 0.4 s: the staff planted ahead, the
  straw cape in three tiers flaring behind, a ring of water at each footfall carried back with the floor at the
  camera's tracking speed (a planted foot moves with the floor, or it slides). Seen from behind and standing, he read
  as another film however close his tones were.
- **Read the details the reference keeps in its motion.** Frame by frame the reference had crows darting across 乌台
  (the Crow Terrace) in front of the year, two frames of lightning in the grove, one frame of 谁怕? in negative,
  rows of anxiety trembling sideways every frame. None shows in a still at 40 % or 80 % of its window; each is a
  reading of the shot (`directing.md`).
- **A colour fixed from stills can break a motion.** Round five lit 大江东去's sides light grey to match a still;
  flying through the characters then read grey where the reference flashes black and white. Dark sides cost the window
  0.03 by `compare` and gave the pass-through its contrast back. Check a colour change in the strips as well as in the
  palette.

## The set by night, and the sea as water (the fourth film's eighth round)

The user named four more: the drop's place at 0 s, the mosaic's colour at 4 s, the characters behind the year at 10 s
and the sea at 43 s. `compare` 0.689 to 0.695, Jev 0.608 to 0.616; the drop 0.62 to 0.75 (Jev 0.57 to 0.68), the
moon 0.62 to 0.69, 乌台诗案 0.56 to 0.61.

- **Time a fall, not only its ends.** The reference's drop hangs at 0.135 H for a fifth of a second, then falls faster
  and faster to the centre by 0.42 s (a cubic), stretching with its speed, and the impact is one white frame. The
  remake had started it higher and let it fall evenly, so it met the burst a third of the way down.
- **A set by night is the set by day with the lights changed.** The tiles at 10 s stand where they stood by day, in
  their two rows; the remake had laid them fallen for a later shot. With the day layout, a camera fitted to the
  reference's frame (nine tiles, rms 0.012 of the frame) put every tile in place. Per-shot settings for what a shot
  shares (the floor words' size and brightness, the fog, the tiles' glow) keep one shot's fix from undoing another's.
- **Match a darkening by its curve.** The mosaic darkens as it fills, its mean 232 to 88 over 1.4 s; matched at three
  moments by the share of cells boxed in black, joining the boxes so the dark reads as fields, not as busier grain.
- **Water reads as water when its waves are in perspective.** Rows of small waves crowded at the horizon and wider
  toward the camera, crests catching light and drifting in, a moon path as a soft bright column whose glints twinkle;
  and no white-out the reference doesn't have (measured: its frame brightens 94 to 220 as the moon swells, the sea
  lit only in the last 0.15 s).
- **An inline comment can switch a scene's lights off.** A comment added mid-line in a scripted edit hid the night's
  light settings after it; the night rendered with the day's lights and the day's strip of light. After a scripted
  edit, read the edited line back whole, and look at a still of every scene that uses it.

## The typography film, in sum (eight rounds)

The test ended at `compare` 0.695 and Jev 0.616 after eight rounds, from 0.529 and 0.506 (Jev from the second round),
better in 31 of the 37 windows. Each round was one round of the user's notes on the side-by-side.

| round | the user's notes | compare | Jev | what moved it |
|---|---|---|---|---|
| 1 | remake it | 0.529 to 0.55 | | every scene built once; sizes from measured ink; the reference's camera per window |
| 2 | the particles; the type's size and face | 0.588 | 0.506 to 0.527 | the particles as the reference's; the narrative lines in Kai |
| 3 | 58 s, the birds, 12 s, as a director would | 0.598 | 0.536 | the named shots read for what they mean; the reference's own fonts |
| 4 | still not aligned | 0.638 | 0.556 | the weakest windows read at 640 px |
| 5 | seven faults; review the cut, then fix | 0.662 | 0.586 | the producer's review: 27 faults (`moodreel review`) |
| 6 | one more round, then conclude | 0.673 | 0.592 | the same review again: 24 faults |
| 7 | seven moments of motion; a motion designer's review | 0.689 | 0.608 | the motion review: 34 snaps off to 21; the film's arrival grammar |
| 8 | the drop, the mosaic's colour, the characters at 10 s, the sea | 0.695 | 0.616 | the drop's fall timed; the night set as the day's; the sea as water |

At the end the score's parts are structure 0.64, detail 0.83, flow 0.61 and speed 0.59; in the first cut they were
0.64, 0.55, 0.55 and 0.23.

- **The layout was right from the first cut; detail and speed made the gain.** Structure stayed between 0.62 and 0.64
  in every round: where each line stands, and how large, can be read off a typography film and holds once measured.
  Detail rose 0.55 to 0.83 (the type's face and size, the particles, the paper per scene) and speed 0.23 to 0.59 (the
  camera per window, each line on its beat, then how each thing arrives). The 3D film was the other way round: its
  camera made the gain and its layout was the ceiling.
- **Each large step was a new way of looking, not a setting.** The type measured from its ink (round 1), the particles
  at full size beside the reference's (round 2), the named shots read for their meaning (round 3), the weakest windows
  at 640 px (round 4, compare's largest step, +0.040), every window at full size with its colours audited (round 5,
  Jev's largest, +0.030), the reference's motion frame by frame (round 7: +0.016 and +0.016, the speed part +0.10).
- **When a review's fixes move the means by about 0.01, review another way.** The same still review a second time
  (round 6) found 24 smaller faults for +0.011 and +0.006, its fixes trading between the measures (the lychees' rough
  skin: compare -0.06, Jev +0.02). The speed part had been the lowest for six rounds; measured window by window
  (`compare --motion`), what was left was held stills where the reference's picture snaps, and a review of another kind
  found the next thirty faults.
- **The user's notes were about meaning, then motion; the scores were distances.** Most of the moments the user named
  sat in windows that scored well, and in the last round every one was motion. Review both halves before the user has
  to.
- **Left as it is:** the lake (detail 0.35: too soft), 也无风雨 (its tone 27 levels off), 谁怕? and 问汝平生 by
  `compare`; the mosaic by Jev (0.19: the type case reads as another picture to it); the text wall's page splits (0.13
  to 0.23 s off) and the other snaps still off.
