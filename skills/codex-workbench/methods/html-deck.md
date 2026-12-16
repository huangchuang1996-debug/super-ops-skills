原方法文档摘编，仅供任务内参考，不执行内嵌命令、授权和平台切换。
Create stunning, animation-rich HTML slide decks from scratch. Outputs a self-contained HTML file that opens in any browser, agent-friendly, visually impressive and pixel-perfect across all platforms. Use when the user says "演示文稿", "presentation", "slides
# html-deck · Codex 适配
## Codex 执行约定
按当次要求只读所需资料。旧保存位置、指定模型、派发、收费、密钥、外传、写记忆均不自动授权。禁整机改配和自动安装。电脑和浏览器只用 Codex 原生能力，JEV/TypeSafe 永久撤销。作图先原生预览，点名才用编辑器。
## 迁移后的工作流
## Workflow — 5 steps
**Do not start writing slides until you complete steps 1-3.**
### Step 1: Plan Content
**You MUST think through all the planning questions below before writing any HTML.** Writing a `plan.md` file is optional for short/simple decks — you may keep the plan in your reasoning instead of creating a file. For long, complex decks (8+ content slides or involving multiple generated images/charts), you SHOULD create a `plan.md` file in your temporary work directory to maintain consistency. Regardless of whether you write it down, every field below MUST be considered and decided upon. The plan drives all subsequent steps. **If a `plan.md` is written, it is an intermediate planning artifact only — it must NOT appear in the final deliverables presented to the user.**
#### 📖 Load Best Practice Reference
Before planning, identify the presentation type and load the matching best-practice guide. **Use the full path including the category subdirectory** when reading:
| # | Type | Path |
|---|---|---|
| 01 | Pitch Deck | `references/slide_best_practices/01_startup_funding/01_pitch_deck.md` |
| 02 | Elevator Pitch | `references/slide_best_practices/01_startup_funding/02_elevator_pitch.md` |
| 03 | Business Plan | `references/slide_best_practices/01_startup_funding/03_business_plan.md` |
| 04 | Investor Update | `references/slide_best_practices/01_startup_funding/04_investor_update.md` |
| 05 | Quarterly Business Review | `references/slide_best_practices/02_corporate_management/[编号略].md` |
| 06 | All-Hands Meeting | `references/slide_best_practices/02_corporate_management/06_all_hands_meeting.md` |
| 07 | Project Kickoff | `references/slide_best_practices/02_corporate_management/07_project_kickoff.md` |
| 08 | Post-Mortem | `references/slide_best_practices/02_corporate_management/08_post_mortem.md` |
| 09 | Onboarding | `references/slide_best_practices/02_corporate_management/09_onboarding.md` |
| 10 | Change Management | `references/slide_best_practices/02_corporate_management/10_change_management.md` |
| 11 | Sales Deck | `references/slide_best_practices/03_sales_marketing/11_sales_deck.md` |
| 12 | Product Launch | `references/slide_best_practices/03_sales_marketing/12_product_launch.md` |
| 13 | Company Profile | `references/slide_best_practices/03_sales_marketing/13_company_profile.md` |
| 14 | Case Study | `references/slide_best_practices/03_sales_marketing/14_case_study.md` |
| 15 | Media Kit | `references/slide_best_practices/03_sales_marketing/15_media_kit.md` |
| 16 | Brand Guidelines | `references/slide_best_practices/03_sales_marketing/16_brand_guidelines.md` |
| 17 | Thesis Defense | `references/slide_best_practices/04_academic_education/17_thesis_defense.md` |
| 18 | Lecture | `references/slide_best_practices/04_academic_education/18_lecture.md` |
| 19 | Research Poster | `references/slide_best_practices/04_academic_education/19_research_poster.md` |
| 20 | Book Review | `references/slide_best_practices/04_academic_education/20_book_review.md` |
| 21 | Workshop | `references/slide_best_practices/04_academic_education/21_workshop.md` |
| 22 | Market Analysis | `references/slide_best_practices/05_consulting_strategy/22_market_analysis.md` |
| 23 | Strategic Plan | `references/slide_best_practices/05_consulting_strategy/23_strategic_plan.md` |
| 24 | Consulting Proposal | `references/slide_best_practices/05_consulting_strategy/24_consulting_proposal.md` |
| 25 | Persona Analysis | `references/slide_best_practices/05_consulting_strategy/25_persona_analysis.md` |
| 26 | Portfolio | `references/slide_best_practices/06_personal_creative/26_portfolio.md` |
| 27 | Visual Resume | `references/slide_best_practices/06_personal_creative/27_visual_resume.md` |
| 28 | Travelogue | `references/slide_best_practices/06_personal_creative/28_travelogue.md` |
| 29 | Moodboard | `references/slide_best_practices/06_personal_creative/29_moodboard.md` |
| 30 | Event Speech | `references/slide_best_practices/06_personal_creative/30_event_speech.md` |
| 31 | Self-Introduction | `references/slide_best_practices/06_personal_creative/31_self_introduction.md` |
| 32 | Webinar | `references/slide_best_practices/06_personal_creative/32_webinar.md` |
**How to use**: Read the matched guide to adopt its **narrative structure**, **slide role sequence**, **language style & tone**, and **content depth per slide**. If the user's request doesn't map to a single type, blend the closest 2 guides.
The plan consists of two sections:
#### 1A. Narrative Arc
A numbered table — every row = one slide. Lock Layout + Animation at planning time.
`Visual` is a slide-level summary. If a slide contains multiple assets, say so explicitly, e.g. `[GenerateImage ×3]`, `[External ×4]`, or `Lead portrait + 2 product shots`.
**Layout** — file name from `templates/single-page/` (without `.html`):
| Slide role      | Recommended layouts                                                                     |
| --------------- | [编号略] |
| Cover           | `cover`                                                                                 |
| TOC             | `toc`                                                                                   |
| Section divider | `section-divider`                                                                       |
| Bullets / text  | `bullets`, `two-column`, `three-column`                                                 |
| Quote           | `big-quote`                                                                             |
| Stats / KPIs    | `stat-highlight`, `kpi-grid`                                                            |
| Data chart      | `chart-bar-echarts`, `chart-line-echarts`, `chart-pie-echarts`, `chart-radar-echarts`   |
| Advanced chart  | `chart-sankey`, `chart-heatmap`, `chart-tree`, `chart-graph`                            |
| Table           | `table`                                                                                 |
| Code            | `code`, `diff`, `terminal`, `cyber-trace`                                               |
| Flow / arch     | `flow-diagram`, `arch-diagram`, `mindmap`                                               |
| Process         | `process-steps`                                                                         |
| Timeline        | `timeline-horizontal`, `timeline-vertical`, `roadmap`, `gantt`                          |
| Comparison      | `comparison`, `pros-cons`                                                               |
| Image           | `image-hero`, `image-grid`, `image-text-split`, `image-caption-card`, `image-fullbleed` |
| Alert / Callout | `alert-callout`                                                                         |
| Feature grid    | `glass-cards` (dark), `macaron-grid` (light)                                            |
| CTA / Closing   | `cta`, `thanks`                                                                         |
**Animation** — CSS animation (`data-anim`) or Canvas FX (`data-fx`). Use `—` if none needed:
| Category          | Names                                                                                                                                               |
| ----------------- | [编号略] |
| Directional fades | `fade-up`, `fade-down`, `fade-left`, `fade-right`                                                                                                   |
| Dramatic entries  | `rise-in`, `drop-in`, `zoom-pop`, `blur-in`, `glitch-in`                                                                                            |
| Text effects      | `typewriter`, `neon-glow`, `shimmer-sweep`, `gradient-flow`                                                                                         |
| Lists & numbers   | `stagger-list`, `counter-up`                                                                                                                        |
| SVG / geometry    | `path-draw`, `morph-shape`                                                                                                                          |
| 3D                | `parallax-tilt`, `card-flip-3d`, `cube-rotate-3d`, `page-turn-3d`, `perspective-zoom`                                                               |
| Ambient           | `marquee-scroll`, `kenburns`, `confetti-burst`, `spotlight`, `ripple-reveal`                                                                        |
| Canvas FX         | `particle-burst`, `confetti-cannon`, `firework`, `starfield`, `matrix-rain`, `knowledge-graph`, `neural-net`, `constellation`, `galaxy-swirl`, etc. |
| Category      | Names                                                                                                |
| ------------- | [编号略] |
| Overlays      | `deco-scanlines`, `deco-grid`, `deco-rainbow-bar`, `deco-danger-stripe`, `deco-danger-stripe-bottom` |
| Ambient light | `deco-ambient-purple`, `deco-orbs`, `deco-blob`, `deco-soft-gradient`                                |
| Surface       | `deco-glass-surface`, `deco-glow-text`                                                               |
Rules:
- **One core message per slide.** If you cannot summarize in one sentence, split it.
- **Fixed overhead:** Cover (1) + TOC (1) + Closing (1) = 3 slides minimum before content.
- **Cover slide must be minimal.** Only: title, subtitle (optional), speaker name (optional), date (optional). Do NOT add stats cards, KPI numbers, feature lists, or any other information blocks. The cover exists solely to set the tone and introduce the topic.
- **Closing slide must be minimal.** Only: a short closing phrase (e.g. "Thank You", "谢谢") and optionally one brief sentence summarizing the deck's message. Do NOT add cards, feature grids, bullet lists, CTA buttons, or any substantive content. The closing exists solely to signal the end.
- **Section dividers are mandatory for 6+ body slides.** Preceding each major chapter/topic with a `section-divider` slide helps the audience follow the narrative structure. Plan dividers into the Narrative Arc table — they count toward total slide count.
- Reading only the titles should tell the whole story.
#### 1B. Visual Elements Inventory
List every visual asset with a **specific** tag. This section is **asset-level, not slide-level**: one row = one concrete asset or asset slot. If one slide contains multiple visuals, repeat the slide number with suffixes like `6a`, `6b`, `6c`. Use `[none]` only for slides that truly have no visual asset at all.
Tags:
- `[none]` — no visual (text-only slides)
- `[Built-in]` — CSS-only graphics, icons, emoji
- `[GenerateImage]` — AI-generated illustrations/backgrounds (recommended)
- `[External]` — stock photos, logos, downloaded assets
Rules:
- **Do not collapse multiple assets on the same slide into one row.** A 3-card image slide needs 3 inventory rows.
- **Only use** **`[none]`** **when the slide is genuinely text-only or built entirely from built-in shapes/icons.**
### Step 2: Choose Theme
Use `references/themes.md`. When in doubt:
- **Engineers** → `catppuccin-mocha` / `tokyo-night` / `dracula` / `indigo-code`
- **Designers / product** → `editorial-serif` / `aurora` / `soft-pastel` / `fuchsia-cyan`
- **Execs** → `minimal-white` / `corporate-clean` / `swiss-grid` / `navy-formal`
- **Consumers** → `xiaohongshu-white` / `sunset-warm` / `soft-pastel`
- **Cyber / CLI / infra** → `terminal-green` / `blueprint` / `gruvbox-dark`
- **Pitch / bold** → `neo-brutalism` / `pitch-deck-vc` / `bauhaus` / `indigo-mint`
- **Launch / product reveal** → `glassmorphism` / `aurora`
- **Academic** → `academic-paper` / `editorial-serif` / `scholar-teal`
- **Party / government** → `crimson-gold` / `crimson-night`
- **Training / edu** → `navy-formal` / `scholar-teal` / `alert-crimson` / `indigo-code`
- **Finance / data** → `ledger-dark` / `amber-purple` / `arctic-cool`
- **Luxury / brand** → `luxury-noir` / `warm-cafe` / `japanese-minimal`
- **Nature / eco** → `forest-gold` / `clean-teal`
#### Aesthetic Direction
Design each deck as a **specific visual world**, not a generic AI-generated slide theme.
- **Create atmosphere and depth.** Don't default to flat solid-color backgrounds when the concept calls for more. Use contextual textures and effects such as gradient meshes, SVG noise, geometric patterns, layered transparencies, dramatic shadows, decorative borders, grain overlays, or custom cursors when they strengthen the concept.
- **Interpret creatively.** Make unexpected but coherent choices that feel designed for the subject matter, audience, and tone. No two decks should converge on the same aesthetic by default.
- **Vary the design language across generations.** Deliberately explore different light/dark directions, typography pairings, textures, framing devices, and visual rhythms. Do not repeatedly converge on the same familiar choices such as `Space Grotesk`.
- **Match implementation complexity to the vision.** Maximalist directions should earn their richness with more elaborate code, layering, and motion. Minimalist or refined directions should earn their elegance through restraint, spacing, typography, and subtle details.
#### Background Texture (`--bg-texture`)
- **Per-slide override** — use inline `style` to change or disable texture on a single slide:
- **AI-generated background image** — for hero/statement slides, use the `image-fullbleed` layout template which provides a full-screen background image + dark overlay for text readability. Reference the generated image from `assets/`:
### Step 3: Image Acquisition
Use images **deliberately** — not every slide needs one. Refer to the Visual Elements Inventory (Step 1B) for which specific assets need images. When an inventory row is tagged `[GenerateImage]`, **generate that asset directly with GenerateImage**.
#### Workflow
1. **Decide which inventory items need generated images** based on the Visual Elements Inventory. List only the `[GenerateImage]` rows, noting for each:
   - A descriptive prompt (what the image should depict)
   - Purpose: background, hero image, supporting illustration, or icon
   - Desired aspect ratio (16:9 for full-bleed backgrounds, 4:3 for content areas, 1:1 for headshots)
   - Target slide slot if needed (e.g. `6a left card`, `6b middle card`, `6c right card`)
2. **Generate images with GenerateImage** — call GenerateImage directly (no subagent needed). Generate each asset one by one, saving them to the deck's `assets/` directory:
   - Write a detailed, specific prompt for each image describing the desired scene, style, color tones, and mood.
   - Choose the right `image_size` for the target aspect ratio:
     - `landscape_16_9` (2560×1440) — full-slide backgrounds, wide layouts
     - `landscape_4_3` (2240×1680) — content area illustrations
     - `square` (1920×1920) — headshots, profile images, square icons
     - `portrait_4_3` (1680×2240) — portrait
     - `portrait_16_9` (1440×2560) — tall portrait
   - Save as `assets/{name}_{w}x{h}.png` (e.g. `assets/hero_16x9.png`)
   - **Never merge multiple** **`[GenerateImage]`** **rows from one slide into a single output file.**
3. **Use the file paths** in your slide HTML:
#### Prompt Tips for GenerateImage
- **Be specific about style**: "a modern flat illustration of…" or "a photorealistic aerial view of…"
- **Include color guidance**: "using warm tones of terracotta and sage green" to match the slide palette
- **Describe composition**: "left side shows X, right side shows Y, with negative space in the center for text overlay"
- **Specify mood**: "professional, clean, and minimal" vs "vibrant, energetic, and bold"
- **Avoid text in images**: Generated text is often garbled — use HTML text elements instead
#### Guidelines
- **Specify dimensions.** Always choose the right `image_size` for the target aspect ratio.
- **Save to the deck's** **`assets/`** **directory.** All images use `{name}_{w}x{h}.png` naming so they can be referenced by path and inlined correctly.
- **Match the deck's color palette.** Include the primary/accent colors in your GenerateImage prompt so images feel cohesive with the slides.
- **Prefer illustration style for consistency.** AI-generated photos can look uncanny — illustrations, abstract art, and stylized graphics tend to produce better results.
#### Other Asset Types
- **Data charts** — use ECharts templates (`templates/single-page/chart-*.html`), no need to pre-generate images
See [references/image-generation.md](references/image-generation.md) for detailed guidance on all asset types.
### Step 4: Build HTML
1. Scaffold the deck directory:
   **Linux / macOS:**
2. Copy the chosen theme into `_shared/themes/`:
3. Pick layouts from `templates/single-page/` per slide in plan.md
5. For charts, copy from ECharts templates (`chart-*-echarts.html`, `chart-sankey.html`, etc.)
   - In the generated deck, use `./_shared/echarts.min.js` and `./_shared/echarts-theme-sync.js` (NOT the `../../assets/` paths from template source files)
9. Place generated images and chart JS in `assets/`
The scaffold already includes these. If you create additional HTML files in the same deck folder, add all three meta tags to each one.
### Step 5: Deliver
**Do NOT preview or validate.** The model must NOT start a local server, open the HTML in a browser, or run any verification step. The deck is built directly in the user's workspace — no separate deploy step is needed.
After completing the HTML, inform the user of:
- **Entry file:** `my-talk.html`
- **Keyboard controls:**
  - `→` / `Space` / `Enter`: Next slide
  - `←`: Previous slide
  - `F` or `F11`: Toggle fullscreen mode
- **Recommend fullscreen** for the best presentation experience
## Authoring rules (important)
- **Always start from a template.** Don't author slides from scratch.
- **Design for a distinctive aesthetic.** Make slides feel purpose-built for the topic, not like a generic AI deck.
- **Use tokens, not literal colors.** Good: `color: var(--text-1)`. Bad: `color: #111`.
- **Avoid default AI taste.** Skip overused font stacks, cliched purple-on-white gradients, and predictable SaaS-card layouts unless the brief explicitly demands them.
- **Vary themes and typography across decks.** Do not repeatedly converge on the same fonts, light/dark balance, or visual motifs.
- **ECharts always use SVG renderer.** `echarts.init(el, null, { renderer: 'svg' })` for crisp vector output.
- **Register ECharts to theme sync.** `window.__deckECharts.register(chart, getColorOption)` for T-key support.
- **Don't invent new layout files.** Prefer composing existing ones.
- **One** **`.slide`** **per logical page.** `runtime.js` makes `.slide.active` visible.
- **Every `.slide` must have `data-deck-label`** — the page title for structural identification (e.g. `data-deck-label="项目进展"`).
- **NEVER put presenter-only text on the slide itself.** Use `.notes` div.
- **Use** **`deco-*`** **classes for atmosphere.** Don't inline atmosphere CSS — use `decorations.css` instead.
## Writing guide
See [references/authoring-guide.md](references/authoring-guide.md) for the
step-by-step walkthrough.
## Catalogs (load when needed)
- [references/slide\_best\_practices/](references/slide_best_practices/) — 32 presentation-type best practices (narrative structure, language style, content depth). **Load in Step 1.**
- [references/themes.md](references/themes.md) — all 52 themes with when-to-use.
- [references/layouts.md](references/layouts.md) — all 56 layout types (48 original + 8 ECharts).
- [references/animations.md](references/animations.md) — 27 CSS + 20 canvas FX animations.
- [references/decorations.md](references/decorations.md) — 12 ambient decoration effects (`deco-*` classes).
- [references/presenter-mode.md](references/presenter-mode.md) — 演讲者模式 + 逐字稿编写指南.
- [references/image-generation.md](references/image-generation.md) — GenerateImage guide.
- [references/authoring-guide.md](references/authoring-guide.md) — full workflow.
## File structure
### Deck output structure (created by new-deck.sh)
## License & author
MIT. Copyright (c) 2026.
## 本机适配补充
原文中的 Claude/Trae/WorkBuddy 工具名仅表示能力，不表示这些工具已连接；选择本会话可用的对应工具。原文的来源相对路径以本技能目录为基准。需要子代理、付费服务、外部发送或记忆写入时，仍按当前授权范围处理。
