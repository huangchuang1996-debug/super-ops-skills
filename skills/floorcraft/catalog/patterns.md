# Floorcraft pattern catalog

93 rules, 82 in `patterns.json` and 11 rendered. Floor never ships. Reflex can be waived in DESIGN.md with a reason. Finish is answered in critique and does not fail the detector.

Static rules are enforced by `floorcraft detect`. Judge rules are read during `audit` and `critique`. The 11 rendered rules need a browser; `scripts/render-audit.mjs` checks them, and they are defined in `catalog/render-rules.mjs`, not in `patterns.json`.

This file is the index: each line gives a rule's check and its tell, verbatim. Surfaces are admin, product, and marketing unless a line says otherwise. The why, fix, and bad/good examples are in the detail files at the end — by tier for the first three sections, and in the rendered file for FC-RENDER rules. Open the matching one before fixing or citing a rule. By tier there are 18 floor, 57 reflex, and 18 finish rules; 3 floor and 8 reflex rules sit in the rendered section instead of their tier sections.

## Floor

15 rules here, plus FC-RENDER-01, FC-RENDER-02, and FC-RENDER-09 below.

- FC-COLOR-01 [static] A purple, violet, fuchsia, or indigo gradient running into blue, cyan, or pink.
- FC-COLOR-02 [static] A frosted panel: backdrop blur plus a translucent fill, used as a surface.
- FC-ICON-01 [static] An emoji standing in for an icon.
- FC-NEST-01 [static] A rounded, bordered, or shadowed container inside another one.
- FC-MOTION-01 [static] transition: all, or the Tailwind transition-all utility.
- FC-MOTION-02 [static] A transition on width, height, top, or left.
- FC-MOTION-03 [static] A @keyframes rule in a file that never mentions prefers-reduced-motion.
- FC-A11Y-01 [static] outline-none, outline: none, or outline-0 without a focus-visible replacement on that class.
- FC-A11Y-02 [static] A button whose only content is an icon or an emoji, with no accessible name.
- FC-HONEST-01 [static] A placeholder person, company, scaffold identity, or a trusted-by claim.
- FC-HONEST-02 [static] Success copy such as “You're on the list” in a file that never sends a request.
- FC-COPY-01 [static] Buzzwords: seamless, supercharge, empower, next-generation, world-class, and the same family.
- FC-TYPE-02 [static] A single italic, bold, or colored word inside a heading.
- FC-CHROME-01 [static] An arrow glued to the end of Learn more, Get started, Continue, or Submit.
- FC-STRUCT-01 [static; admin only] A marketing hero, including min-h-screen, inside an admin or dashboard file.

## Reflex

49 rules here, plus FC-RENDER-03 to FC-RENDER-08, FC-RENDER-10, and FC-RENDER-11 below.

- FC-COLOR-03 [static] Pure #fff or #000 in a component, outside a token file.
- FC-TYPE-01 [static] Small type set in uppercase with wide letter-spacing.
- FC-CHROME-02 [static] Metadata joined with middle dots, as in Billing · Active · USD.
- FC-STRUCT-03 [static; admin, marketing] Three equal columns, each an icon tile over a title.
- FC-STRUCT-04 [static] Numbered markers such as 01 / 02 on content that is not a sequence.
- FC-STRUCT-05 [static; admin, product] Three or more same-sized stat cards in a grid, and nothing on the page a person can scan or select.
- FC-RADIUS-01 [static] A radius of 20px or more, including rounded-3xl, on a container.
- FC-COLOR-04 [static] shadow-2xl, or a zero-offset glow shadow.
- FC-COLOR-05 [static] Tailwind indigo or violet in the 400–700 range used as a brand color.
- FC-COLOR-06 [static] Cream paper, a serif display face, and a terracotta accent, together.
- FC-COLOR-07 [static] A near-black field with a single acid green or lime accent.
- FC-COLOR-08 [static] Gradient text, including bg-clip-text on a gradient.
- FC-TYPE-03 [static] Inter, Roboto, Open Sans, Poppins, Lato, or Arial, unless DESIGN.md allowlists the face.
- FC-TYPE-04 [static] Monospace on a label that is also uppercase or tracked.
- FC-TYPE-05 [static] More than two font families in one file.
- FC-MOTION-04 [static] Three or more fade-up or slide-in load animations in one file.
- FC-MOTION-05 [static] A card, tile, or panel that rises, scales, or gains a shadow on hover, with no link, button, or click handler on it or around it.
- FC-MOTION-06 [static] ease-in, or a bounce, on interface motion.
- FC-MOTION-07 [static; admin, product] A counter or tween component wraps a KPI, a total, or a row figure and runs it from zero, or from the last value, over a few hundred milliseconds on mount.
- FC-COPY-02 [static] An eyebrow class or label sitting above a heading to announce it.
- FC-COPY-03 [static] “Learn more” or “Get started” as the action.
- FC-ICON-02 [static] An icon inside a colored rounded tile.
- FC-CHROME-03 [static] A 8px colored dot used as a status.
- FC-STRUCT-06 [static; admin, product] A sidebar with variant inset or floating.
- FC-NAV-01 [static] A navigation href or url whose entire value is #.
- FC-COLOR-09 [static; admin, product] A gradient wash from the primary color across a card, including bg-gradient-to-t from-primary/5.
- FC-COPY-06 [render; admin, product] The h1 reads the same as the navigation item marked current beside it: Tickets under Tickets, Settings under Settings, Dashboard on the dashboard.
- FC-COPY-07 [judge; admin, product] A muted line under a heading that says the heading again in more words: "Manage your carrier accounts", "View and track all your orders in one place".
- FC-COPY-08 [static; admin, product] A dashboard that opens with "Welcome back, Sam" or "Good morning", often with "Here’s what’s happening today" under it.
- FC-COPY-09 [static; admin, product] Toasts and notices such as "Saved successfully!" or "Success!", headings that end in "!", or errors that open with "Oops", "Whoops", or "Sorry".
- FC-COPY-10 [static; admin, product] {rows.length} results, {count} members, "1 days ago".
- FC-CHROME-06 [static; admin, product] A card, panel, or notice with a thick border or inset shadow on one side only, in an accent or status color, and rounded corners on the same element.
- FC-A11Y-04 [static] A raw input or textarea with no label, no aria-label, and no id, in a file that has no label at all.
- FC-A11Y-05 [static] onClick on a div, span, tr, or td with no role, no tabIndex, and no key handler.
- FC-A11Y-06 [static; admin, product] A Checkbox in a file with a table, with no aria-label, aria-labelledby, or id.
- FC-ACT-01 [static; admin, product] A click, select, or submit handler named delete, remove, or destroy, in a file that sends the request and has no dialog, no confirm, and no undo.
- FC-ACT-02 [static] A dialog that asks “Are you sure?” or answers with Yes, No, OK, or Confirm.
- FC-NAV-02 [judge; admin, product] A list or table whose filters, sort, page, tab, or selected record live in useState and never reach the address bar.
- FC-NAV-03 [render; admin, product] The navigation holds a link to the route on screen, and that link carries no aria-current and looks like its siblings.
- FC-STATE-04 [judge; admin, product] A submit button with disabled bound to the form being invalid or incomplete, and no message saying what is missing.
- FC-STATE-05 [judge; admin, product] A form whose invalid fields are reported by a toast, an alert banner, or a generic message, with nothing on the fields.
- FC-ACT-03 [judge; admin, product] An edit form, drawer, or dialog that tracks dirty state nowhere and closes on Escape, the backdrop, or a link without asking.
- FC-ACT-04 [judge; admin, product] Delete, Remove, or Void drawn in the filled accent beside Save, or a confirm dialog that focuses the destructive button.
- FC-ACT-05 [judge; admin, product] A disabled button or menu item with no visible text, tooltip, or helper line that says what unlocks it.
- FC-ACT-06 [judge; admin, product] Row or card actions with opacity-0 or hidden at rest and revealed by group-hover alone.
- FC-A11Y-07 [judge] An onPaste handler that calls preventDefault, or a field that rejects pasted text.
- FC-A11Y-09 [judge; admin, product] A table header that sorts on click through an onClick on the th, or an arrow icon, with no button inside and no aria-sort.
- FC-COLOR-10 [judge] A dark theme or dark class that swaps tokens but never sets color-scheme, so scrollbars, native selects, date pickers, and autofill render light.
- FC-DATA-04 [judge; admin, product] A +12% or an arrow next to a figure, or a sparkline in every tile, with no period or comparison in the tile, its label, or its column header.

## Finish

- FC-COPY-04 [judge] Straight quotes or three periods where a quote or an ellipsis belongs.
- FC-COPY-05 [judge] A button verb that does not match the confirmation.
- FC-A11Y-03 [judge] A skipped heading level.
- FC-CHROME-04 [judge] More than one primary button style on a page.
- FC-CHROME-05 [judge; admin, product] A status badge whose word is repeated in a title tooltip, a hidden span, or behind a "Status:" prefix in a Status column. Or the opposite: Failed set in the same weight and color as Succeeded, so the row that needs action hides.
- FC-ICON-03 [judge] Two icon libraries on one screen.
- FC-DATA-01 [judge; admin, product] A chart with no text or table equivalent.
- FC-STATE-01 [judge; admin, product] The never-had-data empty state and the filtered-to-nothing state share one sentence.
- FC-STATE-02 [judge] An async primary action with no pending state.
- FC-TYPE-06 [judge; admin, product] Numbers in a column or a comparison without tabular figures.
- FC-LAYOUT-01 [judge] Truncated text inside a flex child that is missing min-width: 0.
- FC-STATE-03 [judge; admin, product] A table of records that maps over its rows with no branch for zero rows.
- FC-STATE-06 [judge; admin, product] An await or mutation call with no catch, no onError, and no rollback, followed by UI that already shows success or the new value.
- FC-STATE-07 [judge; admin, product] An error panel that says Something went wrong, with no cause, no retry, and no route back.
- FC-A11Y-10 [judge; admin, product] Fifty Edit, Delete, or View buttons in one table, each with the same label or aria-label.
- FC-DATA-02 [judge; admin, product] An ISO timestamp, an unrounded float, a bare integer amount, or an enum slug such as in_progress printed in a table cell or a detail row.
- FC-DATA-03 [render; admin, product] One total appears in the page header, again in a summary strip, and again above the table, or a stat tile and a chart title both state it.
- FC-TYPE-07 [judge; admin, product] An amount, quantity, or percentage column aligned left, or centered, with its header on the other side.

## Rendered rules

- FC-RENDER-01 [floor; render] Computed text color against the painted background is under 4.5:1, or 3:1 for large text.
- FC-RENDER-02 [floor; render] Tabbing to a control changes no outline, shadow, border, background, or text decoration.
- FC-RENDER-03 [reflex; render] The document is wider than the viewport, so a horizontal scrollbar appears.
- FC-RENDER-04 [reflex; render] Text is cut off by overflow: hidden with no ellipsis, spills past its box or the card that holds it, sits under a neighboring element, or draws over other text.
- FC-RENDER-05 [reflex; render] A button, link, or control renders smaller than 24px in a direction, and a 24px circle centered on it overlaps another target.
- FC-RENDER-06 [reflex; render] With reduced motion emulated, a CSS or script animation is still playing after the page settles.
- FC-RENDER-07 [reflex; render] console.error output or a page error during load.
- FC-RENDER-08 [reflex; render] An axe-core rule other than color contrast fails, such as a missing page language, image alt, or form label.
- FC-RENDER-09 [floor; render] Rendered text shows a value the code never filled in, such as a cell that reads undefined or a heading with {{name}} in it.
- FC-RENDER-10 [reflex; render] A button or link is visible, but a sticky bar, an overlay, or a sibling sits on top of most of it.
- FC-RENDER-11 [reflex; render] The first family in font-family is a name, not a system keyword, and the browser drew the text in some other face because the font is not installed and was never loaded.

## Detail Files

- `~/workspace/custom-skills/floorcraft/references/floor/floor.md` — full why, fix, and bad/good examples for the 15 non-rendered floor rules. Open with `muse.read` when a floor finding needs its fix or example.
- `~/workspace/custom-skills/floorcraft/references/floor/reflex.md` — full why, fix, and bad/good examples for the 49 non-rendered reflex rules, including the per-rule waiver conditions. Open with `muse.read` when a reflex finding needs its fix, example, or waiver terms.
- `~/workspace/custom-skills/floorcraft/references/floor/finish.md` — full why, fix, and bad/good examples for the 18 finish rules. Open with `muse.read` when answering a finish rule in critique.
- `~/workspace/custom-skills/floorcraft/catalog/rendered-patterns.md` — full why, fix, and bad/good examples for the 11 FC-RENDER rules. Open with `muse.read` when a rendered finding needs its fix or example.
