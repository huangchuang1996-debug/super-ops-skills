# Ensemble Identity and Body Continuity

## Control Ensemble Complexity

- Without character reference images, prioritize limiting complex interaction shots to 3 to 4 people; for 5 or more people, switch to an environmental ensemble or split the shots.
- Explicitly state the exact total number of people; unannounced characters must not enter the frame.
- Allow a maximum of two characters to simultaneously perform actions requiring hand precision per shot, while keeping the other characters' reactions clear but simple.
- Do not push in, pull out, orbit, or drastically change the framing simultaneously when multiple people are reaching out, passing objects, or fighting over something; choose only one between complex actions and complex camera movements.

## Establish an Identity Difference Matrix

Assign a stable ID to each character and define at least:

| ID | Screen Position | Gender Presentation/Age Appearance | Face Shape & Hairstyle | Clothing Silhouette & Color | Accessories/Posture |
|---|---|---|---|---|---|

Characters who are adjacent, in the same age group, or of the same gender presentation must differ significantly in at least three visible cues:

- Facial contours, e.g., round/slender/angular;
- Hairstyle contours, e.g., curly/buzz cut/side-part/shoulder-length;
- Upper garment lightness and structure, e.g., dark green jacket/cream knitwear/light gray shirt;
- Accessories, e.g., thin-framed glasses/earrings, but do not rely solely on small accessories that easily disappear;
- Posture and sitting position, e.g., leaning forward actively/relaxed leaning back.

Do not let two adjacent characters simultaneously have similar black short hair, similar face shapes, same age appearance, same-colored crew neck tops, and same sitting positions. Having different clothing colors but almost identical faces and hairstyles is still not enough to prevent "same-face" issues.

## Lock Seating and Screen Direction

Before the timeline, write a line of fixed seating arrangements, for example:

`Screen Far Left A → Mid Left B → Center C → Far Right D; the order of the entire group remains unchanged.`

When crossing framing sizes, maintain:

- The left-to-right order, adjacency relationships, and orientations of the characters remain unchanged;
- The outer layer of clothing, cuff colors, and collar structures remain unchanged;
- Close-ups only retain characters who are adjacent in the wide shot, without suddenly moving distant characters into the center;
- Do not add, delete, swap, or merge characters during push-ins or pull-outs.

## Multi-Person Desktop Topology First

A screen left-to-right seating chart only applies to character arrangements at approximately the same depth of field; for table-gathering scenes, the 2D topology relative to the camera must also be declared. Choose the table shape and camera position first, then arrange the characters, preventing the model from auto-filling a round table group photo.

### Select Table Shape Based on Shot Objectives

- Needs to simultaneously clearly see four faces, central food, and sharing actions: Prioritize `open U-shaped seating + low oval or short rectangular table`, leaving a gap on the camera side.
- Needs natural chatting and side profile relationships: Can use an oval or rectangular table `2+2`, cover with shot-reverse-shot or adjacent two-shots; do not force a single frontal wide shot to see all faces clearly.
- True round tables are only used for overhead tabletop shots, orbital establishing shots, or scenes not requiring all full frontal faces. It is forbidden to have four people evenly surround a round table but simultaneously twist their bodies to face the same camera.
- Food sharing tabletops use solid colors, low-reflection, and patternless materials; do not let the generation model fill in board game boards, patterned placemats, extra Logos, or distracting clutter.

A four-person open U-shape can be written according to camera coordinates:

`Camera is fixed at 6 o'clock; A near-left approx 8 o'clock, B far-left approx 10 o'clock, C far-right approx 2 o'clock, D near-right approx 4 o'clock; the near-side center at 6 o'clock has no seating, serving as the line-of-sight channel for the camera and product.`

Simultaneously state clearly:

- The orientation of each chair, whether characters are looking at adjacent friends, central products, or action hands; do not require everyone to continuously look at the camera;
- Central product safe zone: packaging, bowls/plates, and the brand face are not obscured by forearms;
- A/B/C/D's respective desktop reach sectors: hands only enter and retreat from their own side;
- Only two adjacent people can approach the shared product at the same time; do not cross the entire frame from the opposite side of the table;
- Wide shots, two-person close-ups, overhead inserts, and ensemble recovery shots all maintain the same adjacency relationships and clothing cuffs.

If the shot requires all full frontal faces, natural conversation, unobstructed central products, AND multiple people reaching out simultaneously, split the shot first; do not cram conflicting visibility tasks into a single round-table wide shot.

## Limb Ownership Lock

Every hand entering the product interaction zone must explicitly state:

`Character ID + Left/Right Hand + Cuff Color/Material + Entering from which side of the frame + Contact Target + Final retreat position`

By default, only characters whose faces and upper bodies are visible in the current shot are allowed to reach out. Off-screen hands are only used when narratively necessary, and must retain forearms continuously entering from the corresponding body direction and distinctive cuffs; they must not cross through another character's chest, shoulders, or body silhouette.

When two hands approach the same object simultaneously, use a locked-off camera position. Do not pull out, boom up/down, or change the number of characters during this time. When an ensemble reaction is needed, complete the hand action first, then hard cut to the static ensemble.

## Recommended Shot Splitting

When multiple people react around a small object, use the three-shot method:

1. `Prop Insert Shot`: High-angle locked-off camera, only showing the object, container, and a maximum of two clearly owned hands;
2. `Character Reaction Shot`: Static two-shot of adjacent people, no off-screen hands appear;
3. `Ensemble Recovery Shot`: Static medium shot showing all declared characters, hands have left the product area.

Do not use a single continuous pull-out to simultaneously accomplish a close-up of a small object, interaction of two hands, characters exchanging glances, and ensemble recovery.

## Generated Output Review

First, compare the wide shot seating chart, then track the cuffs and body connections of the active hands frame by frame. The following situations are classified as identity/body continuity failures:

- Adjacent characters are highly homogeneous in face shape, hairstyle, age appearance, and clothing;
- The number of people changes in push/pull shots;
- Characters in close-ups are inconsistent with the seating order in wide shots;
- Hand cuffs are inconsistent with the clothing of the characters in the shot;
- Off-screen hands cross the body area of visible characters or cannot find a reasonable shoulder-elbow connection;
- Four people are only squeezed onto the far half-circle of a round table, with the near side completely empty, looking like a posed shot facing the camera;
- Table shape or tabletop patterns change during shot cuts, or board games, Logos, and clutter unrelated to the product appear;
- Character seating can only be explained using screen left/right, and cannot correspond to near-left/far-left/far-right/near-right positions after cutting to overhead or oblique camera angles.

When retrying, prioritize reducing the number of people, locking the camera position, or splitting shots; do not rely on generalized negative prompts like "everyone is different" or "correct hands" to fix things.
