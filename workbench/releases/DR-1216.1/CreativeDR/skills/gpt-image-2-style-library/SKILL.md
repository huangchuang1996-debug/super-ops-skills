---
name: gpt-image-2-style-library
description: Retrieve GPT-Image2 style templates and examples when the user requests a library template, or when a reference style needs specific matching evidence.
---

# GPT-Image2 Style Library

Use this skill when a request benefits from an actual template or example in this library. Ordinary image generation and editing go directly to the native image tool.

## Using a Library Template

- If the user wants an actual image, select the strongest applicable template and constraints here, then call the available image-generation skill or tool in the same turn.
- If the user asks only for a prompt, return the prompt without generating an image.
- For a simple localized edit where a full style template would reduce fidelity, preserve the source image and user instructions first, and use only the relevant constraints from this library.

## Example Output

![City life system map example](assets/city-life-system-map.png)

Example request: `用 gpt-image-2-style-library 技能生成城市生命系统图谱`

## Reference

- Read `references/style-library.md` before choosing a template or style.
- The reference is generated from `data/style-library.json` in the repository.
- Prefer the reference over memory when template names, categories, covers, or style tags matter.

## Workflow

1. Detect the user's language and answer in that language.
2. Identify the user's target output: product, poster, UI, infographic, brand, photo, illustration, character, scene, history, document, or special task.
3. Match the request in this order: template category, visual style tag, scene tag, then nearest example cases.
4. If one template is clearly strongest, use it directly. If several are plausible, choose the strongest match from the user's intent and proceed; offer alternatives only when requested or when a material choice cannot be inferred safely.
5. Build the final prompt with these blocks:
   - subject and task
   - composition and layout
   - visual style and materials
   - text and label requirements
   - aspect ratio and output format
   - constraints and negative details
6. Include the selected template name and any useful example case IDs.

## Output Defaults

- Provide a copyable prompt first.
- Keep constraints concrete: exact text, aspect ratio, readable labels, layout hierarchy, and avoided artifacts.
- For Chinese requests, write the final prompt in Chinese unless the user asks for English.
- For English requests, write the final prompt in English unless the user asks for Chinese.
- When the user asks for multiple concepts, reuse one template and vary subject, composition, palette, and scene.

## Maintenance

When the source repository changes, run:

```bash
npm run generate:style-skill
```

To install the skill into the local Codex skill folder, run:

```bash
npm run install:skill
```
