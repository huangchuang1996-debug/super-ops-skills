# Skill authoring best practices

Good Skills are concise, well-structured, and tested with real usage. This is Anthropic's authoring guide; worked examples and platform detail are in the detail file listed at the end. Conceptual background: [Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

## Core principles

### Concise is key

The context window is a public good, shared with the system prompt, conversation history, other Skills' metadata, and the actual request. At startup only each Skill's metadata (name and description) is pre-loaded; agents read SKILL.md only when the Skill becomes relevant and additional files only as needed. But once SKILL.md loads, every token competes with conversation and other context, so conciseness still matters.

Default assumption: agents are already very smart. Only add context they don't already have, and challenge each piece: does the agent really need this explanation, can it be assumed known, does this paragraph justify its token cost? A short instruction naming the tool and showing the code beats a paragraph explaining what the file format is and why the library was chosen.

### Set appropriate degrees of freedom

Match specificity to the task's fragility and variability:

- **High freedom** (text instructions): multiple approaches are valid, decisions depend on context, heuristics guide the approach. E.g. a code-review process.
- **Medium freedom** (pseudocode or scripts with parameters): a preferred pattern exists, some variation is acceptable, configuration affects behaviour. E.g. a report generator template.
- **Low freedom** (specific scripts, few or no parameters): operations are fragile and error-prone, consistency is critical, a specific sequence must be followed. E.g. a database migration: run exactly this script, do not modify the command or add flags.

Think of a narrow bridge with cliffs on both sides (one safe way; exact guardrails) versus an open field with no hazards (general direction, trust the agent to find the route).

### Test with all models you plan to use

Skills are additions to models, so effectiveness depends on the model. For a fast, economical model (Claude Haiku), check the Skill gives enough guidance; for a balanced one (Sonnet), that it is clear and efficient; for a powerful reasoning model (Opus), that it avoids over-explaining. What works for Opus may need more detail for Haiku; aim for instructions that work across all of them.

## Skill structure

SKILL.md frontmatter requires two fields: `name` (human-readable, 64 characters maximum) and `description` (1024 characters maximum, one line saying what the Skill does and when to use it).

### Naming

Use consistent patterns. Gerund form (verb + -ing) is recommended because it describes the activity: "Processing PDFs", "Analyzing spreadsheets", "Managing databases". Noun phrases ("PDF Processing") and action forms ("Process PDFs") are acceptable. Avoid vague names ("Helper", "Utils", "Tools"), overly generic ones ("Documents", "Data", "Files"), and inconsistent patterns within a collection. Consistent naming makes Skills easier to reference, understand at a glance, organise, and search, and keeps the library cohesive.

### Writing effective descriptions

The description enables discovery: agents use it to choose the right Skill from potentially 100+ available, so it must say both what the Skill does and the specific triggers or contexts for using it, with key terms. The rest of SKILL.md holds the implementation details. Each Skill has exactly one description.

Always write in third person. The description is injected into the system prompt, and inconsistent point of view can cause discovery problems: "Processes Excel files and generates reports", not "I can help you process Excel files" or "You can use this to process Excel files". Avoid vague descriptions such as "Helps with documents" or "Processes data".

### Progressive disclosure

SKILL.md is an overview that points to detailed materials as needed, like a table of contents in an onboarding guide. Keep its body under 500 lines; split content into separate files when approaching that limit. A basic Skill is just SKILL.md; as it grows, bundle reference files and scripts that load or run only when needed.

Three patterns:

1. **High-level guide with references**: quick start in SKILL.md, links to a form-filling guide, API reference, and examples that agents load only when needed.
2. **Domain-specific organisation**: one reference file per domain (finance, sales, product, marketing), so a sales question loads only sales schemas and keeps token use low and context focused. SKILL.md lists the datasets and can show grep searches for finding specific metrics.
3. **Conditional details**: basic content inline, advanced content linked — simple edits described in SKILL.md, tracked-changes and format internals in their own files.

Keep references **one level deep** from SKILL.md. With nested references agents may partially read files (previewing with `head -100` rather than reading whole files), resulting in incomplete information. All reference files should link directly from SKILL.md.

For reference files longer than 100 lines, put a table of contents at the top, so agents can see the full scope even on a partial read and jump to the section they need.

## Workflows and feedback loops

Break complex operations into clear, sequential steps. For particularly complex workflows, provide a checklist the agent can copy into its response and check off as it progresses — this works for analysis tasks without code (research synthesis: read sources, identify themes, cross-reference claims, structure the summary, verify citations) and for scripted ones (PDF form filling: analyze, map fields, validate, fill, verify). Clear steps prevent agents skipping critical validation.

Build in feedback loops: run validator → fix errors → repeat, and only proceed when validation passes. The validator can be a document (draft against a style guide, review against its checklist, revise, review again) or a script (validate edited XML immediately, fix and rerun on failure, rebuild only after it passes). This pattern greatly improves output quality and catches errors early.

## Content guidelines

**Avoid time-sensitive information.** Don't write "before August 2025 use the old API, after use the new one" — it becomes wrong. Put the current method first and legacy material in a collapsed "Old patterns" section with its deprecation date, as historical context that doesn't clutter the main content.

**Use consistent terminology.** Choose one term and use it throughout: always "API endpoint", "field", "extract", not a mix of synonyms. Consistency helps agents understand and follow instructions.

## Common patterns

- **Template pattern**: provide an output template, matched to strictness — an exact structure that must always be used for strict requirements like API responses or data formats, or a sensible default the agent adapts with its own judgment when flexibility is useful.
- **Examples pattern**: where output quality depends on seeing examples, provide input/output pairs as in regular prompting (e.g. commit messages: change described → `type(scope): description` plus a detailed explanation). Examples convey style and level of detail better than descriptions alone.
- **Conditional workflow pattern**: guide agents through decision points — determine the type, then follow the matching sub-workflow (creating new content versus editing existing content). If workflows become large, push them into separate files and tell the agent which to read for the task at hand.

## Evaluation and iteration

**Build evaluations first**, before writing extensive documentation, so the Skill solves real problems rather than imagined ones: run the agent on representative tasks without a Skill and document specific failures; build three scenarios that test those gaps; measure baseline performance; write just enough instructions to address the gaps and pass; then execute the evaluations, compare against baseline, and refine.

**Develop iteratively with the agent.** One instance ("Agent A") creates and refines the Skill; another ("Agent B", fresh, with the Skill loaded) tests it in real tasks — not test scenarios. To create: complete a task without a Skill and notice what context you keep supplying; identify the reusable pattern (table names, field definitions, filtering rules, query patterns); ask Agent A to capture it; review for conciseness and remove explanations the agent doesn't need; improve information architecture by moving schemas and detail into reference files; test with Agent B on similar tasks; and iterate from specific observations of where B struggled. Modern agents understand the Skill format natively — no special system prompt is needed to get help creating one. For existing Skills, bring Agent A the current SKILL.md plus the observed failure; fixes are often about prominence (reorganising, or stronger language such as "MUST filter" instead of "always filter"). Gather team feedback too: does it activate when expected, are instructions clear, what is missing?

**Observe how agents navigate.** Watch for unexpected exploration paths (structure may not be intuitive), missed connections to important files (links need to be more explicit or prominent), overreliance on one section (that content may belong in SKILL.md), and ignored bundled files (unnecessary, or poorly signalled). Name and description are particularly critical, since agents use them to decide whether to trigger the Skill.

## Anti-patterns

- **Windows-style paths**: always use forward slashes (`scripts/helper.py`, `reference/guide.md`), even on Windows. Unix-style paths work everywhere; backslashes cause errors on Unix.
- **Too many options**: don't present multiple approaches unless necessary ("pypdf, or pdfplumber, or PyMuPDF, or..."). Provide a default with an escape hatch: use pdfplumber for text extraction; for scanned PDFs requiring OCR, use pdf2image with pytesseract instead.

## Skills with executable code

Skip this section if the Skill is markdown-only.

**Solve, don't punt.** Scripts should handle error conditions rather than failing and leaving the agent to figure it out — create the file if missing, return a default on permission errors. Justify configuration values too: no "voodoo constants" (Ousterhout's law). Comment why a timeout is 30 seconds or retries are 3; if you don't know the right value, the agent cannot determine it either.

**Provide utility scripts** even when the agent could write them: pre-made scripts are more reliable than generated code, save tokens and time, and ensure consistency. Make execution intent clear — "Run `analyze_form.py` to extract fields" (execute, the usual case) versus "See `analyze_form.py` for the extraction algorithm" (read as reference). Executing is preferred: more reliable and efficient, and only the output consumes context.

**Use visual analysis** when inputs can be rendered as images: convert to images with a script, then have the agent analyse each page visually to identify layout and fields.

**Create verifiable intermediate outputs** for complex, open-ended work. The plan-validate-execute pattern — analyze → create a structured plan file → validate it with a script → execute → verify — catches errors early, gives machine-verifiable checks, keeps planning reversible, and makes debugging clear. Use it for batch operations, destructive changes, complex validation rules, and high-stakes operations. Make validation scripts verbose, with specific errors that name what was expected and what is available.

**Dependencies and runtime.** List required packages in SKILL.md, verify they are available in the execution environment, and never assume tools are installed — give the explicit install command and then the usage. Skills run with filesystem access, bash, and code execution: metadata is pre-loaded, files are read on demand, scripts execute without their contents entering context, and large reference files, data, or documentation cost nothing until read. So name files descriptively (`form_validation_rules.md`, not `doc2.md`), organise directories by domain, bundle comprehensive resources freely, prefer scripts for deterministic operations, and test that the agent can navigate the structure with real requests.

**MCP tool references**: use fully qualified names, `ServerName:tool_name` (e.g. `BigQuery:bigquery_schema`, `GitHub:create_issue`). Without the server prefix, agents may fail to locate the tool, especially with multiple MCP servers available.

## Checklist for effective Skills

Before sharing a Skill, verify:

Core quality:

- [ ] Description is specific, includes key terms, and says both what the Skill does and when to use it
- [ ] SKILL.md body is under 500 lines, with additional details in separate files if needed
- [ ] No time-sensitive information (or it sits in an "old patterns" section)
- [ ] Consistent terminology throughout
- [ ] Examples are concrete, not abstract
- [ ] File references are one level deep; progressive disclosure used appropriately
- [ ] Workflows have clear steps

Code and scripts:

- [ ] Scripts solve problems rather than punt to the agent; error handling is explicit and helpful
- [ ] No "voodoo constants" — all values justified
- [ ] Required packages listed and verified as available
- [ ] Scripts have clear documentation; no Windows-style paths
- [ ] Validation/verification steps for critical operations; feedback loops for quality-critical tasks

Testing:

- [ ] At least three evaluations created
- [ ] Tested with Haiku, Sonnet, and Opus, and with real usage scenarios
- [ ] Team feedback incorporated, if applicable

## Detail Files

- `~/workspace/custom-skills/writing-skills/references/anthropic-best-practices-examples.md` — the worked examples behind this guide (concise vs verbose, degrees of freedom, names/descriptions, the three progressive-disclosure patterns, full workflow and feedback-loop examples, template/examples/conditional patterns, evaluation JSON, the Agent A/B creation and iteration steps, error-handling and constants code, utility-script and plan-validate-execute examples) plus platform-specific notes on package installation and runtime, and the source guide's next-step links. Open it with `muse.read` when writing or reviewing a concrete SKILL.md and you want a model to copy, or when checking those platform details.
