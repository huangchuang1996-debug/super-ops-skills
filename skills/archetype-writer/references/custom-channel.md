# Custom Channel

The supplied-spec path lets the caller replace a stock channel name with a `# Channel` format spec. The engine reads that spec in place of a stock channel guide. A channel is one format: it tells the engine where the piece lives and what shape it takes. There is no blending, no competing voices, no role assignment.

## Body format

Conformance depends on whether the spec carries an `Extends:` directive (see `## Extends` below).

**No `Extends` present:** A conforming `# Channel` spec is a Markdown section with the following required section:

| Section | Required content |
|---|---|
| `## Structure` | The output shape: layout, length, sections, ordering, texture |

Other sections are allowed but optional.

A body missing `## Structure` is a **non-conforming body**. A missing `## Structure` is a named conformance error: the engine does not fall through silently to the stock-channel-name path. The body is rejected and the caller is told which required section is absent.

**Contract skeleton** (minimum conforming spec with no `Extends`):

```markdown
# Channel

## Structure
...
```

Fill `## Structure` with the output shape the channel requires: its layout, the sections it expects, length guidance, and the texture or register constraints that apply. See the content reference pointer below for the kind of detail that belongs here.

**`Extends` present:** `## Structure` is optional and is not the override mechanism. Omit it to inherit the base channel's structural sections whole. Including a `## Structure` section does not override the base's structure: no stock guide carries a literal `## Structure` header, so it is added as an ordinary section that overrides nothing (clause c in `## Extends`). To override structural sections, restate the base guide's real header names (for example linkedin's `## Post structures`), per the precedence rule in `## Extends`. A bare `# Channel` + `Extends: linkedin` with no further sections conforms and means pure inheritance: the base channel applies plus nothing. There is no need to restate what you intend to inherit; restating a section identically just hits the override clause and replaces it with an identical copy, which is harmless but pointless.

## Routing and recognition

The body's shape is the authoritative recognition signal. The engine detects input type; the caller never names a path.

There are exactly two engine paths:

- **Stock-channel-name path:** Input is a stock channel name. The engine takes the existing channel routing table and reads the corresponding stock channel guide.
- **Supplied-spec path:** Input is a section carrying a `# Channel` header. The engine reads the supplied spec in place of a stock channel guide and routes it into `[Channel]`.

A `# Channel` header triggers supplied-spec recognition.

Within the supplied-spec path, there are two modes: a full replacement (no `Extends` directive) and an extension (with an `Extends:` directive directly beneath the `# Channel` header, before any `##` section). The three modes available overall, and how the engine chooses among them, are described in `## Channel routing` in `SKILL.md`. The `Extends` mechanics are in `## Extends` below.

The caller never selects a path. Path selection is an engine decision driven by input type alone.

There is no channel shorthand: a `# Channel` spec is always the full section. The composite axis desugars an inline form like `Sage + Jester`; the channel axis has no equivalent, because a channel is one format, not a blend.

## Extends

A supplied spec MAY carry an `Extends:` directive. When present, the spec inherits from a named stock channel and overrides only the sections it restates.

**Directive syntax.** `Extends:` is a single key line placed directly beneath the `# Channel` header, before any `##` section. The value is a stock channel name from the `## Channel routing` table in `SKILL.md` (website, linkedin, ui, micro, email, headline; shown lowercase here but matched case-insensitively against the Title Case table). It reads as a directive, not a content section.

```markdown
# Channel
Extends: linkedin

## Structure
...
```

**Section-level precedence (the three-clause conflict rule).** This is precedence over a fixed base: a coarse, mechanical rule that leaves no room for instruction-level merging, conflict arbitration, or allocation of influence across two sources. Sections are replaced whole or inherited whole; nothing blends inside a shared section.

(a) **Override:** the spec wins on any `##` section whose header *literally matches* (exact string, case-sensitive, unlike the case-insensitive base-name match below) a section that exists in the named base stock guide; that section replaces the base's same-named section whole. A header that differs only in casing does not match, so it adds rather than overrides (clause c).
(b) **Inherit:** every base section the spec does not restate is inherited whole.
(c) **Add (no literal match):** a `##` section the spec states that has no literal match in the base is added alongside the base's sections; it overrides nothing.

**What "override" targets.** The override target is whatever exact `##` header names the named base stock guide carries, not a canonical cross-channel section name. Under `Extends:`, `## Structure` is an ordinary header: if the spec includes it, it is added alongside the base's sections (no literal match, clause c applies), not treated as a canonical override anchor. To override a section the base guide carries, the spec author reads the base stock guide and restates the exact header name to be replaced. This is the same "restate anything you want to change" cost already accepted for section-level precedence: the spec states what it overrides, the engine inherits the rest.

**Single-stock target, no chains.** `Extends:` names exactly one stock channel from the routing table. It cannot target another supplied spec, and there is no multi-level chain (no extends-of-an-extends).

**Named conformance error for an unknown base.** A spec whose `Extends:` names a base channel not in the routing table is a named conformance error. The engine does not fall through silently to a stock preset or to the replacement path. The base name is matched case-insensitively against the routing table. The body is rejected and the caller is told the named base is not a recognized stock channel.

**Filter-stack slot.** An extended channel enters the same `[Channel: where it lives]` slot that a full replacement would. Nothing downstream changes: see `## Filter-stack slot` below.

**Worked example: inherit-vs-override.** A spec `Extends: linkedin` that restates `## Post structures` replaces the linkedin guide's `## Post structures` whole and inherits everything else:

```markdown
# Channel
Extends: linkedin

## Post structures

### The Reframe Post
1. The common reading (1-2 lines)
2. What it misses (2-3 lines)
3. The sharper frame (2-3 lines)
4. What changes if you see it this way (1-2 lines)
```

The engine loads the linkedin stock guide first, then applies the spec on top. `## Post structures` is replaced by the spec's version because the header is a literal match. The sections that survive inherited untouched: `## Formatting rules` (including the 150-250 word length band), `## Story coherence`, and the first-line hook rule from `## The transformation process`. The cadence pass and the CEFR ceiling are not inherited sections: they are global passes that run on every channel regardless of `Extends`, sit outside the inherit/override mechanic, and cannot be overridden by restating a header.

**Informal precedent.** This rule generalizes the existing cross-channel composition in `references/channels/headline.md`: "A headline always sits on top of something written in another channel, so it borrows that channel's length and placement rules and adds its own craft on top." The formal `Extends` rule makes that layering explicit and available to any supplied spec.

## Filter-stack slot

The supplied spec occupies the same `[Channel: where it lives]` position in the filter stack that a stock channel name would. Nothing downstream changes: see `### The filter stack` in `SKILL.md` for how `[Channel]` feeds the CEFR ceiling and the cadence pass.

## Phase note

Phase mode is decided by the short-copy carve-out (the short-UI/longer-content split in `## Channel routing` in `SKILL.md`; the inherited carve-out in `references/composite.md`). The deciding signal is the described output kind, never a phase declaration in the spec.

**Stated `## Structure` present:** The engine reads the output kind the spec describes in `## Structure` and matches it against the short-copy carve-out. It classifies the shape the structure describes rather than counting its words or sections against a threshold, holding to composite.md's "no separate numeric length threshold." Short-copy output is written directly, one-shot; longer content gets the two-phase edit plan.

**`Extends:` present and `## Structure` omitted:** The engine inherits the phase-mode signal from the base channel's output kind rather than falling through to the two-phase default. A base whose stock guide is short-copy one-shot (for example `Extends: micro`) stays short-copy one-shot. A base whose stock guide is longer-content two-phase (for example `Extends: linkedin`) stays two-phase. This is the same "inherit what you did not state" rule applied to the kind signal.

**Fallback:** The two-phase default applies only when there is neither a stated `## Structure` nor an inheritable base kind.

The structure template is a Phase-2 input: Phase 2 shapes the persisted draft into the channel's form. Phase 1 drafts substance and stays flat. Threading the template into Phase 1 collapses two-phase into one-shot-with-narration.

For the process, see `### The two-phase model` and `### Human-in-the-loop` in `SKILL.md`.

## Content reference

The stock channel guides in `references/channels/` (for example `linkedin.md`, `website.md`) show the kind of structural and texture detail a `## Structure` section carries: length guidance, layout rules, register, workflow, before/after examples.

These are **content reference only, not conformance examples.** The stock guides carry no `# Channel` header, are not recognized through the supplied-spec path, and must not be copied as a conformance template. A caller who pastes a stock guide body as a supplied spec will produce a body the recognition rule does not fire on: there is no `# Channel` header and no `## Structure` section by that name. Use the stock guides to understand the level of detail that belongs in a `## Structure` section; author the spec fresh for the format you are defining.
