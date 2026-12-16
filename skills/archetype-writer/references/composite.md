# Composite Archetype

The composite path resolves a named persona body against the engine's own `references/archetypes/*.md` files and braids the declared components by role, supplying a narrator, an arc, and role-bearing beats that a subtractive filter cannot provide.

## The core reframe

A filter can only subtract wording. It cannot supply a persona that carries a narrator, a built-in arc, or a self-puncturing tick. Those elements require a second archetype with licensed scope, not a constraint list. The composite path provides that slot: a persona body casts component archetypes into roles, and the engine resolves each role against its live archetype file.

## Body format

A composite body is a Markdown file with the following required sections, in any order:

| Section | Required content |
|---|---|
| `# Persona` | Name + one-line identity statement |
| `## Cast` | Table: component, role, scope |
| `## House rules` | Bulleted hard subtractive constraints |
| `## Level` | Default CEFR ceiling + any exemptions |
| `## Channels` | Default channel hints |
| `## Exemplars` | Pointers to reference examples |

A body missing any required section is a **non-conforming body**. A missing `## Cast` is a named conformance error: the engine does not fall through silently to the single-stock path. The body is rejected and the caller is told which section is absent.

Each `## Cast` row assigns a component archetype to a role. There are two roles. The **lead** is the dominant archetype: its voice, vocabulary, and rhythm carry the whole piece. A **season** archetype flavors specific licensed beats only, the way a seasoning lifts a dish at a few points without taking over the meal. A cast names exactly one lead and one or more season roles; the scope column says which beats each season role is licensed to touch.

For the `## Level` ceiling, cite `references/language-level.md` and declare the default band plus any domain-term exemptions. Do not restate the CEFR band guide inline.

For the `## House rules` section, see `### The filter stack` in `SKILL.md`. House rules are the residual hard subtractive constraints; they occupy the voice/brand filter slot of that stack. The persona occupies the archetype slot, which the filter stack's "voice-guide-as-filter" wording predates. For the composite path, only the constraints filter; the persona is not a filter.

## Routing and recognition

The body's shape is the authoritative recognition signal. The engine detects input type; the caller never names a path.

There are exactly two engine paths:

- **Single-stock:** Input is a stock archetype name. The engine takes the existing selection guide and reading flow.
- **Composite:** Input is a body carrying a `# Persona` header. The engine takes the composite path.

A `# Persona` header triggers composite recognition. An inline shorthand such as `Sage + Jester` or `primary + secondary` desugars to a 2-cast composite body with the first named archetype as lead and the second as the season role. It is not a third path.

The caller never selects a tier. Tier selection is an engine decision driven by input type alone.

## Resolution

The cast is resolved by name against the live `references/archetypes/*.md` files. The body declares the cast; it does not ship copies. Each cast row names a component archetype and a role. The engine reads the corresponding archetype file and braids by that role.

Removing a referenced archetype file is the only thing that breaks resolution. A fix to any archetype file propagates automatically to every persona body that names it; no body needs updating.

---

## Braiding and conflict rules

These rules apply composite-wide, across every pass.

**Lead vocabulary dominance.** The lead's Language Domain dominates the whole piece. Season components contribute vocabulary only at their licensed beats. Outside those beats, the lead's native vocabulary applies.

**One shared cadence budget.** There is one cadence budget for the whole finished piece, spent across all passes, not one budget per component. The redistribution rule and opposite-ditch warning from `references/cadence.md` apply to the composite as a whole. When the lead fires a cadence figure in its pass, that figure is spent from the shared budget. When a season component fires a figure at a licensed beat, it spends from the same budget. Per-component budgets reintroduce over-firing and are not permitted.

**Lead precedence.** When components pull apart on tone, vocabulary, or rhythm, the declared lead wins outside the scoped beats of other roles.

**Mark once, use everywhere.** The role-bearing beats are marked once, on the persisted flat Phase-1 draft, at the edit-plan step. That single set of marks is the edit-plan predicate (which beats each role is licensed to touch in Phase 2), the checklist predicate (what the composite quality checklist asserts against), and the before/after target (what the exemplar demonstrates were actually hit). Do not create three separate beat annotations that can disagree. The source of truth is the marks on the flat draft, fixed before Phase 2 runs.

## Draft-then-edit hand-off

**Inherited short-copy carve-out.** The composite path inherits the existing single-stock short-copy carve-out. The same channels that one-shot for a stock archetype one-shot for a composite: tooltip, micro, UI, button. The same channels that get two-phase treatment get it whether the input is a stock name or a body: website, email, long LinkedIn. Channel is the trusted proxy; there is no separate numeric length threshold.

**The compress-Phase-1 shortcut does not apply at the composite path.** On the composite path, Phase 1 must produce a full, deliberately flat draft. The "do both phases but compress Phase 1 internally" instruction in `### The two-phase model` applies to the single-stock path only; the composite path overrides it here.

**Hard turn boundary.** The lead writes a full, deliberately flat Phase-1 draft. The engine then presents the beat-marked, role-scoped Phase-2 edit plan: for each beat, which component is licensed and which of the six editorial operations (CUT, COMPRESS, HOOK, VARY, EDGE, DEFER) it will apply. The engine then stops and returns control. Phase 2 runs only on the user's next turn after the user approves, redirects, re-marks, kills a beat, or forks a variant. This is an extension of the edit-plan hook in `### Human-in-the-loop`: the composite path carries the persisted flat draft into that hook and enforces a real turn boundary.

An in-turn "reply to continue" prompt that runs Phase 2 in the same turn without returning control is the one-shot-with-narration failure. It is indistinguishable from a one-shot that claims it drafted first. It is forbidden.

**Persisted artifact identity.** When the user opts to persist the flat Phase-1 draft, the artifact uses a stem + role + variant-id naming pattern. The flat draft and the braided result share a stem: `landing.draft.md` and `landing.sage-jester.final.md`. A Sage-only variant of the same source would be `landing.sage-only.final.md`. This identity makes one-source/many-results comparisons legible. Default: held in-context, not surfaced. Surface on user opt-in, notably to run variants against the same flat draft.

**Delivery tiers.** Delivery depends on surface capability, detected by the engine:

1. Filesystem present (Claude Code, Cowork environment): write the draft/result pair to the working directory or a user-named path.
2. No filesystem (Claude.ai, ChatGPT): present the draft and result as named artifacts sharing the same stems.
3. Neither: inline both under labelled fences as the floor.

Do not impose a folder. This is plain guidance, not a capability-detection API.

---

## Quality checklist

Composite supplement. Run after the braided result is complete, in addition to the `## Quality checklist` in `SKILL.md`. Every item below verifies against the **marks on the flat Phase-1 draft** (the fixed beat set established at the edit-plan step), not against the braided output's own beat selection. The braider cannot grade its own beat-selection.

- [ ] Lead vocabulary dominates: all non-beat sections use the lead's native vocabulary; the season component's native vocabulary does not appear outside its licensed beats. Check against the archetype's Language Domain in its `references/archetypes/*.md` file.
- [ ] Single shared cadence budget: the total figure count across the whole finished piece (fragment beats, negation reveals, triads with twist, anaphora stacks, mic-drops, callback bows) is within one piece-level budget, not summed per component. Verify using `references/cadence.md` budgets.
- [ ] Lead precedence outside scoped beats: where the lead and season instructions conflict (for example, lead favors measured rhythm and season favors unexpected turns), the braided result honors the lead's preference at all non-beat locations.
- [ ] lead-only failure signature written and checked: the result does not read as the lead archetype alone. The lead-only failure state looks like this: all vocabulary in the lead's own domain, no unexpected tonal turns or self-puncturing moments anywhere in the piece, rhythm uniformly measured throughout, no section faster or lighter than the lead's baseline. If the result fits this description, braiding did not fire. Verify against the source's role-bearing beats: the marks on the flat Phase-1 draft, not the output's self-selected content.
- [ ] Season beats absent from flat draft, visible in braided result: the flat Phase-1 draft contains no season-component vocabulary or moves at the marked beat locations. The braided result contains them. The before/after difference at each marked beat is unmistakable, not a minor tonal adjustment.
