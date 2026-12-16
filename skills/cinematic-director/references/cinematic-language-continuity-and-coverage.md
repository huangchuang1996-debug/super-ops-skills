# Cinematic Language — Continuity and Coverage Detail

Detail for [cinematic-language.md](cinematic-language.md). Open when planning axis positions, crossing the line, three-handers, or choosing a coverage pattern.

## The axis of action (180-degree rule)

Draw a line through the two people (or along the direction of travel). Keep the camera on one
side of it for the whole sequence. Then A stays screen-left looking right, B stays screen-right
looking left, and the audience never has to rebuild the room.

```text
Plan view, looking down on the room. The axis is the line through A and B;
further down the page means further out from the axis.

                            [X]  a camera here is across the line

     A (*)= = = = = = = = = AXIS = = = = = = = = = (*) B

     A faces camera-right            B faces camera-left

 [1]                        [2]                           [3]

                                                             [4]

     [1] behind A, shooting past her  -> OTS over A; we see B
     [2] centre, square to the axis   -> two-shot
     [3] behind B, shooting past him  -> OTS over B; we see A
     [4] past B and further out       -> clean single of A; B clears frame

     [1]-[4] all sit below the axis, so in every one of them A is
     screen-left looking right and B is screen-right looking left.
     Cut to [X] and they swap sides: A is now screen-right looking
     left, and the audience reads it as the two of them changing seats.

     A third figure C standing off the line changes nothing while A
     and B hold the beat; once C takes it, the live line is B-C or
     A-C and [1]-[4] must be re-checked against that line instead.
```

The camera does not have to stay in a narrow arc: anywhere below the line is legal, including a
position past B. What matters is the side, not the distance or the angle.

With three or more people the axis belongs to the currently dominant pair — whoever is exchanging
the beat — and it is redrawn the moment attention shifts to a different pair. For the shot list
that means the redraw is a shot (a wide holding all three in their new relation) or it is a move
(an arc that carries the audience onto the new line); it is never a silent cut, or the third body
reads as having teleported. Name the owning pair in every row of a three-hander — `axis:
ANNA–MARCO` — because a model has no concept of the redraw and will place the third figure
wherever composition suggests. Three-body staging patterns are in
[blocking-and-staging.md](blocking-and-staging.md).

Legitimate ways across the line, in ascending order of how much they interrupt the scene:

1. Let a character move and re-form the axis: when A crosses to the other side of B, the line
   redraws itself and every new position is legal. Costs nothing; the scene does the work.
2. Move the camera across on screen — a dolly or arc that carries the audience over the axis.
   Costs a move, but the audience never loses the room.
3. Cut to a neutral shot on the axis itself — head-on, or straight down the line of travel —
   then land on the new side. Costs one shot.
4. Cut away to something else entirely (an insert, a third party), then re-establish. Costs a
   shot and a beat of attention.
5. Re-establish with a wide. Blunt, always works, costs you a shot and drops the scene's
   temperature back to zero.

Crossing by accident fails loudly: the audience feels seasick without being able to say why,
and in an action beat two people appear to change which way they are running.

AI note: put the axis in the [continuity bible](continuity-bible.md) as a per-scene field —
"axis: corridor runs camera-left to camera-right; ANNA always screen-left facing right; MARCO
always screen-right facing left". Then enforce it in the **keyframes**, because that is the only
memory the pipeline has. Every keyframe prompt should name screen position and gaze direction
explicitly: "Anna occupies the left third of frame, in three-quarter profile, looking off-screen
to the right." Never let a model decide which way a character faces.

## The 30-degree rule

Consecutive shots of the same subject must differ by at least 30 degrees of camera angle around
that subject, or by roughly two size steps, or the cut reads as a stutter. In practice change
both. It fails when neither change is big enough: a punch-in from MS to MCU on the same axis is
one size step and zero degrees, and it looks like a glitch; the identical size from 20 degrees
away looks like the camera hiccupped. Note that the new angle must stay on the same side of the
axis — a 30-degree move is not a licence to cross the line.

AI note: the model cannot compute an angle it never saw. Specify the new angle as visible
content — "now from her other side, the window is behind her left shoulder instead of her
right" — and change the shot size in the same instruction.

## Screen direction

Direction of travel must survive the cut. A character leaving toward screen-right should be
moving screen-right in the next shot, until something on screen turns them. Two characters
travelling toward each other must be moving in **opposing** directions; two travelling together
must move in the same direction. It fails on chases first: reverse a runner's screen direction
and the audience believes they turned around.

AI note: motion direction is one of the most reliable things you can force in a video prompt.
Always write it: "she walks from frame-left toward frame-right, exiting right". Do not write
"she walks away" — the model will pick.

## Eyeline match

An eyeline is a vector, not a glance. Three things must agree: horizontal direction (if A looks
off-screen right, then B is standing off-screen right of A's frame, so in the reverse B must
look off-screen **left** — two characters looking the same way are not looking at each other),
**height** (if B is taller or standing while A sits, A looks up and B looks down — mismatched
eye height is the most common amateur error), and distance (a person 1 m away is looked at
differently from one 8 m away, and the lens should match). It fails when both singles are shot
at the same neutral height, giving two people who are apparently the same height staring past
each other.

Shot-reverse-shot geometry, concretely: to shoot B, put the camera behind A's shoulder, roughly
20–35 degrees off the eyeline, and mirror that position exactly to shoot A. Keep the same lens
and the same distance-to-subject on both sides unless you intend a power imbalance, and keep
the same headroom. The two foreground shoulders should mirror each other: A's shoulder sits in
the lower-left of every shot of B, B's shoulder in the lower-right of every shot of A. If the
shoulder jumps corners between setups, you have crossed the line.

AI note: eyelines get generated wrong constantly. Name the off-screen target's screen side and
height in the prompt — "he looks slightly up and off-screen to the left" — and check the pair
side by side before committing to a sequence. If the pair fights you, generate a two-shot and
crop two singles from it; the geometry is then guaranteed.

## Enter-frame and exit-frame

If a character exits frame-right, they enter the next frame from frame-left, continuing the same
travel. Exiting **toward** or **away from** camera is a neutral reset: you may then enter from
any side. A character can also exit by being wiped past camera in foreground, which both hides a
cut and resets direction. It fails when you match an exit-right with an enter-right; the
character appears to have doubled back. This section covers only what the cut must preserve —
how to stage the entrance or exit itself lives in
[blocking-and-staging.md](blocking-and-staging.md).

AI note: exits and entrances are where AI clips are cheapest to join. Ask for the exit
explicitly as the clip's end state ("she walks fully out of frame right, leaving the empty
doorway") and the entrance as the next clip's opening state ("frame starts empty, she enters
from frame-left"). A body wiping past camera is the most forgiving seam an AI sequence has.

## Coverage patterns

| Pattern | What it costs | What it buys | AI-video adaptation |
|---|---|---|---|
| Master + singles | Most setups, most time; performance must repeat | Total edit freedom; you can find the scene in the cutting room | You cannot re-shoot one performance from another angle. Generate the master, then generate each single from the **same keyframe world state** (same wardrobe, light, props, position), not from a re-description. Extract a frame from the master and re-angle it with an image model where supported |
| Triangle system (three cameras on one side: two singles + one two-shot) | Careful axis discipline; the two-shot constrains blocking | Cuttable dialogue with guaranteed screen direction | Build all three keyframes from one source image so identity holds; keep the axis fixed in the continuity bible; fails if you let the model re-invent the room in each keyframe |
| Oner / continuous take | Rehearsal, one bad beat kills the whole thing | Real time, unbroken pressure, spatial truth | A single generation is short, and shorter still once a face has to stay legible for its whole length — see the duration strategy in [ai-video-tool-adapters.md](ai-video-tool-adapters.md). Build the oner as a chain instead: feed each clip's last frame in as the next one's first frame where the tool exposes that slot, and hide the seam on a whip, a body-wipe, or a dark passage. Fails as soon as the model drifts identity — check the face at every seam |
| Walk-and-talk | Track/steadicam, background continuity, sound | Momentum; exposition that does not feel static | Worst case for AI: sustained gait plus lip movement produces leg-swapping and gait morph. Shorten to 3–4 s, shoot in profile or from the front at MS rather than a long backward dolly on faces, and cut on footfalls |
| Over-shoulder pair | Two matched setups; foreground shoulder eats frame | Confrontation with both parties present | Generate the pair from one two-shot keyframe so the shoulder, wardrobe, and light match. Fails when each OTS is generated independently — the shoulder changes size and the room flips |
| Insert cluster (hands, objects, clues, faces of things) | Cheap to shoot, easy to over-shoot | Rhythm, subtext, and the ability to rescue any edit | The highest-yield AI shots: short, small, no faces, no gait. Generate 3–5 per scene as insurance. Fails only when the object was never planted in a wider shot, so the audience does not know what they are looking at |
