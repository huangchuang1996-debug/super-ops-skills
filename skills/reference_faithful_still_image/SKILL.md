---
name: reference_faithful_still_image
description: '参考图忠实静帧：锁定原图环境人物产品不变，只改允许清单；人物视图单张生成，换装候选经用户确认面容后才入资产库。'
---

# Reference-Faithful Still Image

## Lock the standing constraints before you generate

- Write down what must stay unchanged from the supplied photo before you generate anything, such as walls, ceiling, floor, furniture position, kitchen fixtures, people, and the dish or product itself.

- Write down every word, phrase, date, and era label the user banned, and check each one against the prompt before you generate anything.

- Write down what may change, such as removable soft decoration, tableware, props that sit on a surface, and framed pictures that lean on a wall, and change nothing outside that list.

- Lock the format, aspect ratio, dimensions, full bleed or margins, and text layers before you generate anything, and name any limit you cannot meet with the available generator.

## Generate one sample first

- Generate one sample first when the user asked for a batch or a series, and keep the rest unstarted until the user approves the sample, unless the user has since ordered full production as described below.

- Apply a correction the user names to the sample first, and carry the corrected constraints into the rest of the batch.

- Tell the user plainly when the generator rebuilds the subject instead of preserving it pixel for pixel, and do not claim a cutout or an exact copy when the tool cannot deliver one.

- State whether the delivered dimensions are native or upscaled, and name the measured dimensions before you describe the file as high definition.

## Build a character view set or an outfit swap

- Generate each view as its own single image at the locked resolution. Do not generate a multi-panel sheet and split it into views, and do not deliver a contact sheet preview in place of the single images, unless the user explicitly asked for a sheet. A sheet repeatedly crops full-body views, drops panels and shrinks each face.

- Lock the view list and count, the framing for each view such as head to foot with feet visible, and the hair, outfit and accessory details taken from the reference images. Check every delivered file against that list, including anatomy joins such as the back of the neck and small added details such as buttons that were not in the reference, and regenerate the flawed view instead of presenting the set as complete.

- Take identity only from the original reference or a library view the user has approved. An outfit, expression or action variant is a candidate until the user confirms the face is consistent. Never add an unconfirmed or drifted variant to the character asset library, never use one as the identity reference for the next generation, and record its rejected or removed status in the library index or metadata so a later session cannot pick it up again by filename alone.

- Stop and report the exact change when a generation is blocked or the outfit would have to change to get through, such as a longer skirt or removed sleeves. Do not silently change the garment and present the result as the reference outfit.

- Do not certify face consistency yourself. List the objective checks you made and every deviation you can see, and let the user judge likeness. Say the face matches only after the user has confirmed it.

- Keep sample first as the default, but follow the latest production instruction when the user orders full production without batch questions. Produce continuously, report counts and progress, and stop when the user pauses. A named confirmation gate, such as face consistency before library admission, still stops the work even in full production.

## Verify the delivered image before you claim it is done

- Read the delivered image yourself and check that the environment, people, and dish match the supplied photo, with no wall, furniture, or person moved or rebuilt.

- Read every word in the delivered image and check that no banned word appears, that the text is spelled correctly, that each title appears once, and that no label repeats.

- Check the edges for full bleed or margins against the locked format, and check that the headline, main copy, and subcopy are present and do not overlap.

- Fix a flaw you spot before you present the image as done, and name any flaw that remains instead of leaving the user to find it.

## Plan a batch larger than one message allows

- State the total number of images in the batch before you start, and name the group you are delivering and the items still pending in every reply.

- Deliver the batch in groups of four when you cannot deliver the whole batch in one message, and do not claim the batch is complete until the last group is delivered. The delivery group is not the generation unit, so a group of four still means four separately generated single images.

- Check the delivered file first when the user repeats a request for an item you already delivered, and resend the same file instead of generating it again.

## Available connectors

- [Krea](/opt/hatch/connectors/krea/CONNECTOR.md) for generating and editing images from a reference.

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for generating and editing images and video.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Translate a plain language request into a structured prompt first with the layman prompt library, then lock the constraints in this skill before you generate anything.

- Offer a true cutout plus post design when pixel fidelity of the dish or product matters more than a generated restyle.

- Keep the locked constraints in the reply so the user can correct one value without restating the whole brief.

