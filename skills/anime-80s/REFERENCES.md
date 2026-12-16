# Reference Notes

Thirteen user-supplied images informed this skill. They are not stored here; rights stay with their creators and rights holders. Several show existing franchise characters and logos. They were studied for grammar only, and the originality firewall in `SKILL.md` forbids reproducing them.

| # | What it shows | What the skill takes from it |
|---|---|---|
| 01 | Red textured poster, huge yellow word, profile figure in black and electric blue, vertical katakana in circle and box markers | `format_color_field`, `pal_bounty_red`, `shot_profile_upturned`, `letter_worn_display`, `letter_vertical_markers` |
| 02 | Indigo colored-pencil figure and sleeping cat on tan paper, flat leaves | `format_pencil_plate`, `pal_kraft_indigo`, `shot_two_shot_companion` |
| 03 | Giant cropped bold lowercase word top and bottom, brush-and-pencil face with mint skin and pink blush, vertical Japanese, registration circle with date | `format_type_sandwich`, `pal_rice_cobalt_mint`, `letter_giant_crop` |
| 04 | Red engraving birds with blue doodles and condensed title; green dragon engraving with magenta brush kanji | `format_overprint`, both riso palettes, `letter_brush_kana`, `letter_condensed_riso` |
| 05 | Theatrical one-sheet: spaced tagline, top-down red motorcycle, small figure, massive condensed title, billing block | `format_one_sheet`, `pal_poster_red_sky`, `shot_top_down`, hero machine rule |
| 06 | Cobalt one-ink screenprint, cream linework as negative space, stipple, wind-blown hair and petals | `format_mono_screen`, `pal_cream_cobalt`, `shot_wind_bust` |
| 07 | Black folded poster, halftone silhouette with cyan rim, three single-tint insets on leader lines, katakana logo, italic serif tagline | `format_dossier`, `pal_night_dossier`, `letter_katakana_logo`, `letter_italic_serif_tagline` |
| 08 | Pink ground, one maroon ink, two-value stencil-like inking in a framed panel, three-quarter glance | `pal_bubblegum_maroon`, `shot_three_quarter_glance` |
| 09 | Anime magazine cover: pink masthead behind a full-body figure, high-waisted jeans, boots, cover lines | `format_magazine_cover`, `pal_masthead_pop`, `shot_full_body_stand`, `letter_masthead` |
| 10 | TV cel: character and black cat, violet turtleneck, blue-black hair with highlights, pale interior | blue-black hair rule, `era_late_pastel` (its full-colour TV palette was dropped when the skill converged on print) |
| 11 | TV cel gag shot: fall off a bike into a shop sign, painted background | `shot_comedy_wide`; its painted background was dropped when the skill converged on print |
| 12 | OVA cel: extreme low angle, huge fist on handlebar, laughing face, sky and power lines | `shot_low_foreshortened` |
| 13 | OVA cel: cyclist from behind riding into a painted lake-and-mountain vista | `shot_back_view_vista`; the cel-still format and its painted background were cut when the skill converged on print |

The structure of the skill (brief reading, recipe manifest, catalogs as source of truth, routing list, prompt compiler, firewall, quality gate) is adapted from [yanliudesign/mono-color-skill](https://github.com/yanliudesign/mono-color-skill) under the MIT License.

## Convergence

An early version of this skill also produced full-colour cel stills with painted gouache backgrounds, drawn from references 10 to 13. Those outputs read as anime screenshots rather than printed pieces and pulled the skill in two directions, so the format, its palettes and the film-wear family were removed. What survives from those references is the drawing grammar: cel shading, clumped hair, camera angles and era detail, now always printed with limited inks.
