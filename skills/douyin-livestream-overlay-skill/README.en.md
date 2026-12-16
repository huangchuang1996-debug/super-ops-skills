# Douyin Livestream Shopping Overlay Skill

[![Switch to Simplified Chinese](docs/language-zh.svg)](README.md)
[![English](docs/language-en.svg)](README.en.md)

Turn a product brief into transparent overlays for a Douyin shopping livestream with one prompt. Specify a style or explore four visual directions based on the product. Each kit includes at least one top banner and four individually placeable overlays.

## Install

- **WorkBuddy**: Download the [v1.2.0 WorkBuddy ZIP](https://github.com/w2968066/douyin-livestream-overlay-skill/releases/tag/v1.2.0) and import it under **Skills → Add Skill → Upload Skill**.
- **Codex**: Clone or download this repository. Copy the entire [`livestream-overlay-design/`](livestream-overlay-design/) folder into your Codex skills directory, then invoke it with `$livestream-overlay-design`.

## Start with one prompt

Attach a product brief. You can also attach a livestream still to preview placement.

**Specify a style**

> Create livestream overlays from this product brief in a vintage woven-label style.

**Explore styles**

> Create livestream overlays from this product brief.

With no style specified, the skill explores four directions suited to the product. With a style specified, it explores four layouts and silhouettes within that style.

## Deliverables

- **Independent transparent overlays.** At least five RGBA PNGs per kit. The default visible artwork ratio is at most 3:1 for the top banner and 5.7:1 for long labels.
- **Visual references.** Each direction uses a reference viewed during design. The output includes the reference and source notes, with checks for layout, color, texture, and Chinese typography.
- **Placement previews.** With a source image, the skill composites each full kit onto it for comparison. With a product brief alone, it delivers transparent assets and a component comparison.

The workflow uses an image-generation tool available in the host environment for both artwork and text. The optional background-removal and transparency-check scripts use Python, Pillow, and NumPy. See [SKILL.md](livestream-overlay-design/SKILL.md) for the full workflow.

## License

[MIT](LICENSE)
