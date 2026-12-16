# Register (how formal or spoken it reads)

Detailed guidance for the fourth writing axis. Read this on every piece of prose, alongside the archetype file, `language-level.md`, and `references/cadence.md`.

## The core reframe

The skill already filters on three axes. The archetype sets **stance and vocabulary**. CEFR sets **how hard the text is to read**. Cadence sets **rhythm**. None of those catches the most common reason a rewrite feels colder than the source, because that reason lives at a different level: in the **register**.

Register is how formal or spoken the prose reads. It is orthogonal to both CEFR and the archetype. A B2 sentence can be spoken or formal: contractions are not complexity, and removing them does not raise the reading level. A Sage piece can carry the easy warmth of "we don't" or the cooler distance of "we do not"; neither is more Sage than the other. Register is its own axis, not a side effect of difficulty or stance.

## Why it creeps in

A language model carries a strong prior toward formal-neutral prose. When it rewrites a sentence, it reaches for the register of "carefully written text," and that default strips contractions, expands hedges, and stiffens connectives, even when the source was plainly spoken.

The failure rarely surfaces on a word-level check. No single word is wrong, and the archetype's stance is intact, so both the CEFR pass and the archetype check wave it through. What surfaces it is the register shift: the source said "it's not ready" and the rewrite says "it is not ready."

**The general property is how formal or spoken the prose reads. The named, concrete, falsifiable tell is de-contraction: full-form expansion of a source contraction.** When a rewrite expands a contraction from the source, that is formal drift in its most checkable form. The rule governs register broadly; contractions are the lead checkable example, not a contractions-only banlist. Register includes formalized connectives ("however" for "but"), hedge inflation ("it may be worth considering" for "consider"), and vocabulary stiffening, but de-contraction is the tell you can audit in thirty seconds by diffing the source and the output.

This is not a banlist. Any of the tells below can appear in a rewrite when the source register calls for it or when the user asks for a more formal output. What the rule catches is the tell working as an unrequested default, not as a deliberate choice.

## The catalog

For each: the pattern, why it reads as formal drift, and the fix. Read each fix as "check whether this was requested," not as "delete on sight."

### 1. De-contraction

"It's not ready" becomes "It is not ready." "We don't ship half-built" becomes "We do not ship half-built."

_Why it reads as formal drift:_ the contraction in the source carries the spoken register the writer chose. Expanding it to full form does not change meaning or difficulty. It changes temperature. The prose reads as if it were proofread for a formal document rather than kept at the energy the source had.

_The fix:_ on a rewrite, keep the source's contractions. If the rewrite also edits for energy, the contracted form survives the edit; the only thing that changes is the part that was actually being fixed.

_Budget:_ contractions in the source are preserved unless the user has explicitly asked for a more formal register or the persona's `## Register` baseline calls for one. There is no case where de-contracting is the right default move on a rewrite.

### 2. Formalized connectives

"And" becomes "Furthermore." "But" becomes "However." "So" becomes "Therefore."

_Why it reads as formal drift:_ spoken connectives carry velocity; formal connectives carry weight. Swapping them without instruction lifts the register of the whole sentence, not just the word.

_The fix:_ use the connective the source used, or a connective of equivalent register. Upgrade only when the tone of the full piece already calls for it.

### 3. Hedge inflation

"Consider X" becomes "It may be worth considering whether X." "Try Y" becomes "One approach that could be explored would be to try Y."

_Why it reads as formal drift:_ informal hedging is tight (a single verb or adjective); formal hedging stacks clauses. The extra clauses do not add precision; they add distance.

_The fix:_ match the source's hedging weight. If the source is direct, keep the rewrite direct. Add hedging only when the user has asked for more caution, not as a default rewrite move.

## The preservation rule

An edit preserves the source's register the way it preserves meaning: as a baseline constraint, not an afterthought.

De-contraction as an **unrequested side effect of an edit** is a drift to fix. The edit changed the words; it should not have changed the temperature. Overrides are explicit only: a user instruction to change the register, or a persona's `## Register` baseline targeting a more formal register. Intent is explicit and stated; it is never inferred from the content's subject, perceived formality, or "arc." A piece about compliance is not automatically formal. A piece about innovation is not automatically spoken.

Do not write "we do not" in place of "we don't" on a rewrite unless you were asked to. That is the whole rule.

## The two responsibilities (register as a pass)

Register applied as a pass carries two responsibilities. For the overall process, see `### The two-phase model` in `SKILL.md`.

**1. Preservation (rewrite path):** generic, no declaration needed. On any rewrite, the output keeps the source's register. No baseline is required; no user instruction is needed. The source is the baseline. This is the default path for all editing work.

**2. Target (generation path):** when writing from scratch, aim at the persona's declared `## Register` baseline if one exists. A persona may declare an opt-in baseline using a `## Register` section in the archetype file, for example:

```markdown
## Register

Spoken and direct. Contractions throughout. No formal connectives. Write as though the speaker is talking to a peer, not presenting to a committee.
```

If the persona declares a `## Register` baseline, use it as the generation target: that register should be the default output register for all content written under that persona. If no `## Register` baseline exists in the persona file, leave the existing default: match the register the user's content or brief implies, with no systematic drift in either direction.

No archetype in this skill ships with a `## Register` baseline. The hook exists for callers to declare one at the persona level; the hook is described here, not exercised here.

For the filter stack and how register relates to it, see `### The filter stack` in `SKILL.md`. Register is a pass applied after the stack, the same way cadence is: it does not change which words are allowed (CEFR) or which stance they carry (the archetype); it checks the temperature of the result.

## Worked example

A sentence through the preservation path.

**Source (contraction-rich, spoken register):**

> It's not ready, and we don't ship half-built.

**Formal-drift failure (de-contraction as unrequested side effect):**

> It is not ready, and we do not ship half-built.

Tell: de-contraction. Both contractions ("It's," "don't") have been expanded to full form without instruction. The meaning is identical; the temperature has dropped.

**Preserved rewrite (keeps the spoken register, edits for energy):**

> It's not ready. We don't ship half-built.

The contractions stay. The edit splits a compound sentence into two shorter ones to increase pace. Register preserved; energy gained.

Generation target: if a persona declares `## Register: formal, no contractions`, the generation path would produce "It is not ready. We do not ship half-built." That is a valid target-register output. The point of this example is the preservation path, not the target path; no baseline ships with this skill.

## The opposite ditch

There are two ways to fail this layer, not one. The first is formal drift: every rewrite quietly stiffening the register, contractions gone, connectives elevated, every hedge formalized. The second is over-correction: a writer so wary of formal drift that they force contractions into genuinely formal source, or strip all formal register from a piece that was written to be formal.

Over-correction reads as its own kind of tell. A legal summary that starts "you don't gotta worry about this clause" has not preserved register; it has imposed a spoken register on a formal source. The rule is preservation and appropriate targeting, not a directive to always be spoken.

The failing direction to watch: over-correcting on a genuinely formal source (a policy document, an executive statement, a legal notice) because the rule against de-contraction made contractions feel mandatory. They are not mandatory. They are the right default when the source uses them. When the source is formal and uses full forms, the rewrite keeps full forms.

## Checklist

The preservation question behind every rewrite: did the register survive the edit, or did formal drift come in as a side effect?

- [ ] Source contractions preserved: no de-contraction as an unrequested side effect of a rewrite.
- [ ] Connectives match the source's register: spoken connectives ("and," "but," "so") not upgraded to formal ones ("furthermore," "however," "therefore") without instruction.
- [ ] Hedging weight matches the source: no hedge inflation as a default rewrite move.
- [ ] Register shift, if any, was explicitly requested: a user instruction, or the persona's `## Register` baseline, covers any delta.
- [ ] Opposite ditch checked: formal source kept at formal register; no forced contractions into a source that was written formally.
- [ ] If generating under a persona with a `## Register` baseline, the output register matches that baseline.
- [ ] No `## Register` baseline has been authored into any archetype file (this skill ships baseline-free; the hook is described above).
