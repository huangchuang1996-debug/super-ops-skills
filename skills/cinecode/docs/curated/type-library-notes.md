# Type library: per-font notes, look families, kept out

Detail file for `docs/type-library.md` (§ Detail Files). Open this file for the per-font usage notes (size floors, axis moves, licence cautions), the look-family mapping used by `deal.py deal type --look`, and the kept-out lists (fonts missing Turkish letters, licence unconfirmed, Turkish unverified, overused defaults).

## Notes per font

- **Fraunces**: SOFT and WONK axes: the same word goes from crisp to soft; opsz 144 for titles, 9-14 for small lines.
- **Instrument Serif**: a condensed display serif with an italic; large and quiet, one weight.
- **DM Serif Display**: high contrast at large sizes; keep above 48 px at 1080.
- **Bodoni Moda**: opsz 6-96: the didone hairlines stay printable at small sizes.
- **Gloock**: heavy contrast serif for one-word cards.
- **Young Serif**: a sturdy 1970s-flavoured serif; food, craft, children.
- **Cormorant**: very fine at small sizes: titles only, never under 40 px at 1080.
- **Libre Caslon Display**: Caslon for large literary titles.
- **Newsreader**: opsz 6-72: one family from captions to titles.
- **Imbue**: condensed didone with opsz 10-100; tall fashion titles.
- **Piazzolla**: robust text serif with opsz 8-30, good for subtitles on texture.
- **Sorts Mill Goudy**: Goudy revival: intertitles, period letters.
- **Redaction**: sibling packages redaction-10 … -100 are progressively degraded cuts: swap one step per beat for decay or memory.
- **IBM Plex Serif**: with Plex Sans and Plex Mono: one superfamily voice.
- **Danfo**: ELSH axis (element shape) from Lagos bus lettering; animate it on the beat.
- **Bricolage Grotesque**: opsz 12-96 and wdth 75-100: ink traps grow with size.
- **Space Grotesk**: pairs with Space Mono as one voice.
- **Syne**: the weight axis also widens the letters: 800 is a different, wide voice.
- **Unbounded**: wide rounded display for launches.
- **Familjen Grotesk**: calm grotesque with character in a, g and y.
- **Schibsted Grotesk**: newsroom grotesque: labels, lower thirds, legal lines.
- **Epilogue**: squarish grotesque, black weight for posters.
- **Anybody**: wdth 50-150 and wght 100-900: stretch with the music.
- **Archivo**: wdth 62-125: condensed labels and expanded headlines from one file.
- **League Spartan**: geometric display in the Futura tradition.
- **League Gothic**: Alternate Gothic lineage, wdth 75-100: posters, trailers, westerns.
- **IBM Plex Sans**: wdth 75-100 includes the condensed cut.
- **Mona Sans**: wdth 75-125: one family for labels and wide headlines.
- **Instrument Sans**: companion to Instrument Serif; wdth 75-100.
- **Geist**: interface sans for UI hero shots.
- **Host Grotesk**: friendly product grotesque (by Turkish designers Doğukan Karapınar and İbrahim Kaçtıoğlu).
- **Apfel Grotezk**: from the Italian open collective Collletttivo; one latin file carries Turkish.
- **Anton**: trailer caps; track +2-4 % in caps.
- **Climate Crisis**: YEAR axis 1979-2050 melts the letters with Arctic sea-ice data: tie it to a date counter.
- **Bungee**: street signage; has vertical forms (vert).
- **Shrikhand**: Gujarati-lettering-inspired italic display; food, candy, festive.
- **Tilt Warp**: XROT and YROT axes -45..45: turn the letters in fake 3D.
- **Dela Gothic One**: very heavy gothic for impact cards.
- **Major Mono Display**: monospaced geometric display by a Turkish designer; mixed-case forms.
- **JetBrains Mono**: code on screen; tall x-height reads small.
- **IBM Plex Mono**: timestamps, data captions.
- **Space Mono**: retro-futurist mono with character.
- **Martian Mono**: wdth 75-112: monospace that narrows for long data lines.
- **Fragment Mono**: Helvetica-flavoured mono: labels and credits.
- **Commit Mono**: character variants cv01-cv11; one latin file carries Turkish.
- **League Mono**: mono with stylistic set ss01; one latin file carries Turkish.
- **Basteleur**: woodcut-flavoured display for folk tales and horror.
- **Le Murmure**: tall condensed display with ten stylistic sets.
- **Ouroboros**: sinuous 1970s-occult display.
- **Trickster**: mischievous display with swashes.
- **Clash Display**: contemporary display grotesk.
- **Boska**: Sharp contemporary serif with smcp, onum/lnum and tnum and a Turkish locl. ITF Free Font License: free for video and ads, no redistribution, no modification or subsetting.
- **Cabinet Grotesk**: Grotesk with ss01-ss05 and a Turkish locl. ITF Free Font License (no redistribution, no modification).
- **Sentient**: Calm text serif with onum/lnum and a Turkish locl. ITF Free Font License (no redistribution, no modification).
- **Big Shoulders**: Condensed industrial sans with opsz 10-72 (display and text cuts in one file); smcp; scoreboards, stencils, signage.
- **Chunk Five**: Ultra-bold slab; one weight; Americana, signage.
- **Grenze Gotisch**: Blackletter hybrid with wght 100-900, readable at title sizes; folk horror and fable titles.
- **Mourier**: Quasi-abstract geometric letters from 1971 with five stylistic sets. Local only.
- **Sligoil**: Mono with huge ink traps in optical cuts (Micro to Big); risograph and zine looks.
- **Ojuju**: Igbo-inspired display grotesk with ink cuts; dtls, tnum.
- **Recursive**: MONO 0-1, CASL 0-1, CRSV, slnt and wght 300-1000: sans to mono and linear to casual in one file; animate MONO or CASL on a beat.
- **Shantell Sans**: Marker handwriting with BNCE (bounce), INFM (informality) and SPAC axes: real hand-made jitter, seeded per glyph through BNCE.
- **Special Elite**: Worn typewriter; dossiers, letters, archival captions. Apache 2.0.
- **Pixelify Sans**: Pixel sans with wght 400-700; game and Y2K looks.
- **Monoton**: Inline neon tube caps; one weight; glow it, never stroke it.
- **Caveat Brush**: a quick brush hand for one or two words over a heavy grotesque.
- **Sedgwick Ave Display**: graffiti hand-style; one word, tucked into a black wide display.
- **Yellowtail**: 1950s sign-painter script; a single word over condensed caps.
- **Marck Script**: a light personal hand; the human note beside an industrial display.
- **Kalam**: felt-marker handwriting (use Bold) for a friendly aside.
- **Mynerve**: a quick school-notebook hand; one word next to a heavy gothic.
- **Square Peg**: a fine, tall casual hand; needs size, never small.
- **Figtree**: clean geometric text face for subtitles and body beside expressive displays.
- **Geist Mono**: the mono for labels and data beside Geist or Bricolage.

## Look families

Looks and recipes map to these families (`look_map` in the JSON); `deal.py deal type --look <look id>` favours matching pairings.

- **realist-cinematic**: photographic realism, documentary, epic landscapes, chiaroscuro. Looks: archive-lighttable, backrooms, cinematic-realistic, lidar-survey, microscope, satellite-briefing, tilt-shift, white-model.
- **noir-night**: night, rain, neon, fog, horror. Looks: backrooms.
- **period-classic**: silent film, engraving, period drama, pastoral. Looks: archive-lighttable, art-deco, engraving, halftone-dossier, handmade-ink, impasto, midcentury-toon, papercut-red, rubber-hose, shadow-puppet, silent-film, silkscreen-poster, spy-titles, stained-glass, ukiyoe, woodcut.
- **storybook-handmade**: storybook, picture book, papercut, watercolour, ink, clay, puppets. Looks: anime-cel, brick-toy, briefing-board, claymation, crayon-book, handmade-ink, hd-2d, impasto, ink-wash, line-boil, lowpoly-island, one-line, paper-lantern, paper-popup, papercut-collage, papercut-red, pastel-storybook, shadow-puppet, stained-glass, tilt-shift, ukiyoe, urban-sketch, watercolor, whiteboard, woodcut.
- **retro-futurist**: synthwave, VHS, Y2K, space-age. Looks: ascii-crt, cel-anime-80s, game-show, hd-2d, hologram-hud, microgame, pixel-rpg, retro-synthwave-vhs, scifi-toon.
- **glossy-commercial**: product studio, food, travel, fashion. Looks: art-deco, dark-keynote, glass-product, glossy-commercial, liquid-motion, shape-morph, teardown.
- **editorial-minimal**: Scandinavian minimal, explainers, isometric, magazine layouts. Looks: blueprint, briefing-board, data-physical, dataviz, halftone-dossier, iso-infographic, living-screencast, lowpoly-island, one-line, pictogram-motion, risograph, shape-morph, sticker-explainer, swiss-motion, urban-sketch, vox-explainer, white-model, whiteboard.
- **kinetic-bold**: kinetic type, music video, sports, comics, cartoons. Looks: anime-cel, brick-toy, cel-anime-80s, game-show, line-boil, liquid-motion, microgame, midcentury-toon, paper-popup, pictogram-motion, pixel-rpg, risograph, rubber-hose, scifi-toon, silkscreen-poster, spy-titles, swiss-motion, variety-captions, vox-explainer.
- **tech-ui**: software UI, data, space observatory, code. Looks: ascii-crt, blueprint, dark-keynote, data-physical, dataviz, glass-product, hologram-hud, iso-infographic, lidar-survey, living-screencast, microscope, satellite-briefing, sticker-explainer, teardown.

## Kept out

- Missing Turkish letters (checked in the font files): Avara (Velvetyne: no ĞğŞş); Bagel Fat One (Google Fonts: no İĞğŞş); Bagnard (Sébastien Sanfilippo (Open Foundry pick): no İĞğŞş); Blackout (League of Moveable Type: no all twelve); Bluu Next (Jean-Baptiste Morizot (Velvetyne): no İĞğŞş); Compagnon (Velvetyne: no İĞğş); DSEG7 (keshikan: no letters (digits only)); Fredoka (Google Fonts: no İĞğŞş); Gulax (Velvetyne: no İĞğ); Happy Times at the IKOB (Velvetyne: no İĞğŞş); Interlope (Velvetyne: no İıĞğŞş); Junction (League of Moveable Type: no İŞş); Knewave (League of Moveable Type: no İıĞğŞş); Mess (Velvetyne: no İĞğŞş); Norwester (Jamie Wilson: no all twelve); Orbitron (League of Moveable Type: no İĞğŞş); Ostrich Sans (League of Moveable Type: no İĞğŞş); Silkscreen (Google Fonts: no İıĞğŞş); Sixtyfour (Jens Kutilek: no İĞğŞş); Sporting Grotesque (Velvetyne: no İĞğŞş); Tanker (Fontshare: no ı); UnifrakturMaguntia (Google Fonts: no İıĞğŞş); VG5000 (Velvetyne: no İĞğŞş); Workbench / Sixtyfour (Jens Kutílek: no İĞğŞş). Fine for Latin-only lines; never for Turkish text.
- Licence unconfirmed: Lack (Velvetyne): no licence file in its repository when checked.
- Turkish unverified: Gap Sans (Open Foundry), Zodiak (Fontshare) (render the Turkish line on a specimen card before using them as the user's own answer).
- Overused defaults, not dealt (the user can still name them as their own answer): Inter, Roboto, Montserrat, Poppins, Bebas Neue, Playfair Display, EB Garamond, Caveat.
