# Type library

74 distinctive, licence-clean typefaces and 80 pairings (72 standard + 8 mixed-style) for the TYPE DIRECTION step. The data lives in `references/type-library.json` (read by `deal.py deal type`); this page is the same library for people. Checked 2026-10-16: Fontsource API metadata; Turkish coverage, OpenType features and axes read from the font tables (cmap, GSUB, fvar) of the pinned web files; foundry repositories for local-only fonts; the Fontshare licence page for ITF-FFL; full-font features, cap/x-height (OS/2) and Turkish locl from the font files; Velvetyne files at pinned GitLab commits; Fontshare web files for Fontshare coverage.

## How to read the data

- **Turkish**: `verified` = every one of İıĞğŞşÇçÖöÜü is in the font's cmap (read from the exact web files the film loads); `missing` lists the absent letters (Latin-only lines, or another family for Turkish text); `unverified` = render the Turkish line on the specimen card and look before choosing it. Every font in this library is `verified`; `locl TRK` = the font also carries Turkish localised forms (e.g. a dotted i in small caps). **Cap / x**: cap height and x-height as a share of the em (OS/2), used to size text from the phone minimum (typography.md §2).
- **Features**: OpenType features present in the pinned web files (what will actually render; Fontsource web files keep few). `features_full` in the JSON lists the full font features, available when the full file (`load.full`) is loaded locally. Apply them per role through `features` in the TYPE block (FontFace `featureSettings`).
- **Axes**: variable axes `tag min-max`. `wght` animates through the font weight; any other axis through axis stops (TYPE block `stops`).
- **Load**: `fontsource` = pinned on jsDelivr (`@fontsource/<pkg>@<version>`, variable files from `@fontsource-variable/<pkg>`). `local` = the user downloads the files from the foundry into the project's `fonts/` folder (gitignored); OFL files may travel with the project with their licence file, Fontshare (ITF-FFL) files are used in the video and never shared, committed or subset.
- **Licences**: SIL Open Font License 1.1 unless marked ITF-FFL (Fontshare: free for commercial video, no redistribution, no modification). Every font used gets a LICENSES.csv row.
- **Sources**: independent open foundries (Velvetyne, Collletttivo, The League of Moveable Type, Open Foundry; fonts on the Badass Libre Fonts by Womxn list are marked ♀), quality Google Fonts via Fontsource, and Fontshare where its licence fits.

## Pairing principles

Each pairing keeps two families at most plus a mono, built on structural contrast with shared proportions (typography.md §1). `setup` in the JSON gives tested weights and axis values per role. `deal.py deal type --look <look id>` favours pairings matching the look's family (9 look families: realist-cinematic, noir-night, period-classic, storybook-handmade, retro-futurist, glossy-commercial, editorial-minimal, kinetic-bold, tech-ui).

Mixed-style pairings (tag `mixed`, 8 of them) use one dominant voice + one script or italic accent (typography.md §12), dealt with `deal.py deal type --mixed`; the subtitle face is the `text` role, the mono label is small and does not count as a family.

## Highlight picks per mood

- **Cinematic, literary**: Fraunces (SOFT/WONK, opsz 144), Libre Caslon Display, Newsreader, Cormorant for fragile titles.
- **Period and western**: League Gothic over Newsreader, Sorts Mill Goudy intertitles, Big Shoulders for civic documentary.
- **Noir, horror, folk**: Basteleur, Ouroboros and Mourier (Velvetyne, local), Grenze Gotisch, Redaction with its degrading siblings, Special Elite for archives.
- **Luxury and fashion ads**: Bodoni Moda (opsz), Imbue, DM Serif Display, Boska and Sentient (Fontshare, local), Le Murmure (Velvetyne, local).
- **Launch, tech, UI**: Unbounded, Geist, Mona Sans (wdth), Cabinet Grotesk and Clash Display (Fontshare, local), Recursive (MONO/CASL axes), Tilt Warp for playful 3D.
- **Kinetic, sports, music**: Anybody (wdth 50-150), Archivo, Syne 800, Danfo (ELSH), Bungee, Dela Gothic One.
- **Warm, food, storybook**: Young Serif, Shrikhand, Shantell Sans (bounce axis), Bricolage Grotesque, Piazzolla, Trickster (Velvetyne, local).
- **Data and documentary**: Climate Crisis (YEAR axis), IBM Plex trio, Redaction, Martian Mono.
- **Retro, games, zines**: Pixelify Sans, Monoton, Major Mono Display, Sligoil (Velvetyne, local), Chunk Five, Ojuju.

## Kept out

The kept-out lists (24 fonts missing Turkish letters, one licence-unconfirmed font, two Turkish-unverified fonts, and the overused defaults that are not dealt) are in the notes detail file below.

## Detail Files

- [type-library-fonts.md](curated/type-library-fonts.md): the full 74-font tables (Serif / Sans and grotesque / Display, script and expressive / Mono) with foundry, roles, character, axes, features, cap/x, Turkish and load pin per font. Open it when choosing or specifying a specific font.
- [type-library-pairings.md](curated/type-library-pairings.md): all 80 pairings (72 standard + 8 mixed-style) with display/text/mono, purpose, look families and why each works. Open it when picking or dealing a pairing.
- [type-library-notes.md](curated/type-library-notes.md): per-font usage notes (size floors, axis moves, licence cautions), the look-family mapping, and the kept-out lists. Open it for a font's usage details, for `--look` matching, or to check why a font is not in the library.
