# Client slots

The client-slots recipe from the section library. Read `sections-library.md` first for what every recipe assumes.

## client-slots

**Job and use.** The client's own trailer, key art, in-engine screenshots, CAD renders, exploded
model or motion video, when the brief says the client has them (`sections.md` section 1): each
gets a frame that reads finished now and takes the client's file later with one line changed. Tech
pages (software, gaming, hardware); a product page's CAD frame too. The stand-in is a photograph
kept from a live search (`photos.mjs search`, `photos.md`: the game's setting, the product's kind
in use), or a product-render still of the client's own spec when the brief asks for 3D; never mood
stock, a drawing or an empty or grey frame; nothing on the page says it is a stand-in, and the
report lists it.

**The comment.** Every slot opens with one comment the client's team can search for:
`<!-- CLIENT FILE trailer: assets/client/trailer.mp4 (1920x1080, H.264, the 60 s trailer) and
assets/client/trailer.jpg (its poster); stand-in poster: <spec>-<view>.webp -->`. The report lists
each slot: its name, file, ratio and stand-in.

**Trailer or motion video frame.** Its own section after the hero (or the world's section), the
h2 above it, the frame across the wrap: `figure.frame.frame--photo.fit-screen` (page CSS `--ratio: 56.25%`; at 16:9 the frame across
the wrap is about 700px tall at 1440x900, taller than one screen with its heading, so `fit-screen` (`layout.css`: the height one
screen leaves under the heading, 720px at most, `auto` under 1024px so a tablet and a phone keep 16:9) or a `max-height` on the
frame keeps the section one screen; the contained poster then sits letterboxed on the dark ground)
holding `<video class="frame__img" playsinline preload="none" poster="<the stand-in still>">`, the
poster a stand-in photograph that already reads as the film's first frame (a game: the widest
photograph of its setting; hardware: the same kind of machine at work). The play control is real or absent, never
dead. With the file: `controls`, `preload="metadata"`, `<source src="assets/client/trailer.mp4"
type="video/mp4">`, the client's poster. Without it: no `<source>` and no `controls` (a missing
file or a dead control bar is a broken frame); a photograph poster covers the frame. A render
still (only when the brief asks for 3D) is transparent, so the video
also takes `.slot__poster` and page CSS `.frame > .frame__img.slot__poster { object-fit: contain }`
(the kit's `cover` crops the still to a fragment of the product), the frame the world's or the
page's dark ground, its stills made on that ground (`make-posters.mjs --grounds dark`: a light-ground still keeps a pale floor patch on dark). The play control is `<a
class="ly-play" href="<the trailer's page the brief gives: the store page>"
aria-label="Watch the trailer">` with its `.ly-play__disc`: the `.frame` is a centring flex box, but system.css's rule `.frame > :not(canvas, .stage, .loop-pause, .frame__fx, .frame__img, [data-print], [data-scene], .print3d)` makes the
control `position: relative`, so `.ly-play`'s `left` and `bottom` (`--s-6` each) move the disc 32px right and up of dead centre, not
to a corner; page CSS `.frame > .ly-play { left: auto; bottom: auto }` centres it; with no such page,
no control: the poster stands as the section's still until the file lands. With its file, a
motion video on tech may play muted and looped instead (`autoplay muted loop`), with its pause
button (`motion.md`), the poster alone under reduced motion and on a phone; never with sound.

**Screenshot strip.** The world shown as the game is played: three to five frames framed like
captures, 16:9, the same size (a `trio` or a row of four on the `.wrap`; a phone: one column), square
corners or the page radius, no device chrome, no shadow, no caption. With the files: each
`<img class="frame__img">` in `figure.frame.frame--photo`. Without them: each frame holds one
stand-in photograph of the game's setting from a live search (`sections.md`, Gaming; `photos.md`,
Live search), one grade across the strip, no two of one place or one series, cropped 16:9 with
`object-fit: cover`. When the brief asks for 3D, each frame instead holds one job scene of the
world spec, the frame itself the `[data-product]` element (`div.frame.slot`, page CSS
`.frame.slot[data-product] { --ratio: 56.25%; background: <the world's water, fog or night colour> }`:
`layout.css` clears a `.frame[data-product]`'s ground, so a weaker selector leaves the render on
white), a still, never `data-product-fill` over 1 (in testing the frame drew empty). As the "what
you do" cards it is three to five open cards, each a verb over its capture.

**CAD or render frame.** The client's CAD render of the whole product: the product section's
split frame (`frame--split`) or a `bleed`, the render on a light flat ground, square corners. Its
stand-in is a stand-in photograph of the product's kind no other section uses (a render view only
when the brief asks for 3D), and it counts as one of the object's three sections. **Exploded
frame:** the parts section's picture, the client's exploded model, else close-up photographs of the
parts (`sections.md`, Product).

**Key art.** The hero's picture (the `photo` hero's photograph, the `film` hero's poster, or the
`product` stage) and the world's band: the stand-in photograph of the setting there (a render only
when the brief asks for 3D), the comment naming `assets/client/key-art.jpg`.

**Mistakes.** A slot the brief names and the page leaves out; an empty, grey or black frame; a
play button that does nothing; a `<source>` pointing at a file that is not there; a caption saying
the file is coming; one stand-in photograph in every slot.
