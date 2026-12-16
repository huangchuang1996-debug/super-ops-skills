# Rock and metal: writing the guitar part in detail

Detail for [rock-and-metal.md](rock-and-metal.md). Open this when choosing how a riff is laid out, or writing cutting, octaves, ringing arpeggios or a building intro. The sources describe the repertoires they studied, none a whole style's rule; a part that keeps to one way throughout is one choice among many. Each entry says how it is written for the direct guitar played by string (`fsbs_direct` through `mix.amp`, `strings` set).

## A riff's two parts (Easley 2015)

In the early American hardcore punk Easley studied (four bands' recordings, 1978–1983; a riff most typically repeated four times), a riff tends to be a statement and a contrasting close. Four ways the repetition inside one is laid out:

- a gesture two or three times, then a contrasting one;
- a statement, then a new gesture twice;
- a statement, then the same begun again, from the same pitch and place, and altered;
- a gesture, then the same transposed: the hand's shape moved along the neck, most often upward.

## Riff types by time feel (Garza 2021)

A time feel keeps the tempo and changes how often kick and snare alternate: normal time, half time, double time, and faster. Garza finds six kinds of riff in metal since 2000, a list he calls not exhaustive, each at home in some feels:

| Riff | What the guitars play | Feel, and where he finds it |
|---|---|---|
| Straight, open divisions | a steady stream of the beat's divisions, not palm-muted; accompaniment | normal time; often choruses, where it leaves the listener the melody |
| Pedal tone | a repeated palm-muted note, typically the open low string, with fretted notes played open above it (single notes, power chords or full chords), as long as the pedal's notes or longer | normal or double time; all metal, thrash and death above all |
| Breakdown | low notes in uneven rhythms, in unison with the bass and sometimes the kick, staccato with silence between the strokes | half time; metalcore and deathcore above all |
| Long durations | notes longer than a beat | slow feels; doom |
| Weak-beat syncopation | rests or ties where weak beats would be struck; played open, on the kick's and the snare's rhythm | double time; black metal, metalcore, grindcore |
| Tremolo | constant double picking at very fast tempos, single notes or chords | faster than double time (the blast beat); death, thrash, black above all |

Palm muting strengthens the low bass and reduces the middle and treble (Herbst 2017a, measured). Written: the pedal's notes on the open string with `"mute": "palm"`, the notes above it without; a breakdown's strokes with `"mute": "palm"`, or as short open notes with the rests written between them; tremolo as repeated sixteenths or thirty-seconds on one string. Bassists in these riffs tend to play open notes rather than palm-muted ones (Garza 2021).

## Sixteenth-note strumming with scratches (cutting)

In Japanese teaching, cutting. The strumming hand moves down and up on every sixteenth without stopping, and the fretting hand decides what each stroke is: pressed, the chord sounds; released until the fingers only rest on the strings, the stroke is a percussive scratch (Bowman 2023).

- Chord stabs are kept short. Moving a stab among the four sixteenths of a beat moves the accent; a beat may hold one, two or three stabs, and the beats of a bar may differ: "there is no right or wrong, and most players tend to lean toward a few favorite combinations" (Bowman 2023).
- His examples use a chord's upper strings, and a whole groove can stay on one chord. Striking the muted lower strings along with the sounding upper ones adds percussive weight (Fujioka 2021).
- Written: every sounding stroke a `shape` of short notes on the upper strings, every scratch the same strings with `"mute": "dead"`; `musiclib.expression` with `{"strum": 4, "strum_grid": 0.25}` moves the hand down and up on the sixteenths ([performance-and-mix.md](performance-and-mix.md)).

## Octaves (Clay 2013)

The same note on two strings an octave apart thickens a line without adding to the harmony. The string between the two is kept quiet: the fretting hand's first finger rests against it while the pick strums across all three. A phrase in octaves moves the hand along the neck a great deal. Clay shows them as rhythmic punches with the band and as the answer to a phrase first played in single notes.

Written, in standard tuning: `part.shape(bar, beat, [(5, f), (3, f + 2)], beats)`; the same offsets from string 6, and from strings 4 and 3 the upper note three frets up instead of two. The damped string between them gives a click under the strum: add it on the string next below the root's, at the root's fret (`part.fret(bar, beat, 4, f, beats, mute='dead')` for the shape from string 5), or leave it out for two strings sounded alone. In drop D the sixth string's octave on string 4 lies on the same fret: `[(6, f), (4, f)]`.

## Chords left to ring, note by note

The chord's notes struck one at a time, the earlier ones left ringing: in Japanese guitar teaching, an arpeggio for intros and verses, ballads above all, on an electric guitar clean or lightly crunched, often with delay or reverb, under the voice rather than against it (UtaTen 2022, a practitioner page). Open strings ring through chord changes as a mark of rhythm-guitar playing, and an open string kept as a pedal under a shape that moves gives sevenths, ninths and elevenths from the hand's position; one routine keeps open-string chords in the verse and barre or power chords in the chorus, another the reverse (Koozin 2011, ¶11–16).

In the skill: each note of the chord on its own string, written as long as it should ring; a string's note stops when that string is struck again and the others ring on. `clean` or `edge`, with the part's effects after the amplifier; the chord's added notes on their strings as they lie under the hand.

## An intro that builds

Almost every song of Hudson's (2021) corpus begins by building the riff up an instrument at a time, a way of starting found across popular music (Attas 2015, in Hudson 2021): one guitar plays the riff alone, and after one or two repetitions the others enter, together or one by one, often first only on accents. The first guitar may stand hard to one side, the band's entry filling the image (Smialek 2016, in Hudson 2021); on recordings since the 1970s, intros and breaks leave one side's guitar alone, and the other side's entry heightens the wall of sound (Herbst 2017a).

Full citations: [rock-and-metal-studies-and-sources.md](rock-and-metal-studies-and-sources.md).
