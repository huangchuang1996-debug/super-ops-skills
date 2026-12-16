---
name: reference_faithful_short_video
description: '产品与菜品保真视频。用户说整盘揭贴、原菜品和盘子不变、菜品不变、整盘像贴纸揭起、按参考片复刻时必用：先运行 search_catalog.py --route 查库读选中资源，只改允许清单。先锁定参考片规格再生成，逐帧动作复刻走姿态提取；指定人物先出首帧定妆经用户确认面容和服装，再生成视频并核原声。'
---

# Reference-Faithful Short Video

先运行 `python3 ~/workspace/custom-skills/kavi-all-workbench/scripts/search_catalog.py --route "<用户原话>"` 并读输出的选中资源内容再回答，不得未查先答或只写没查。整盘揭贴不是揭透明膜：前盘静止不动，后盘的菜与原盘沿作为一个整体像贴纸一样揭起，原盘原菜保留、不能重绘，桌面与光线锁定。

## Lock the spec before you generate

- Read the reference the user supplied and write down its duration, aspect ratio, frame count, frame rate, dimensions and style elements before you generate anything.

- Ask for the missing spec when the reference does not settle duration or format, and name what you could not verify from a link or a page that would not play through.

- Treat 10 seconds as the hard limit for one generated clip and never plan a longer single clip.

- Say plainly that no prompt can force a locked face and that consistency comes from discipline plus probability, not from a guarantee.

## Segment a multi-look video and lock the person

- Split a brief with more than two looks into one segment per look before you generate anything and tell the user why one clip cannot hold them all.

- Continue a continuous shot only from a verified tail frame of the previous segment. At a cut, re-hang the original anchor image instead, and check each seam plus the cumulative drift against that anchor, not only against the previous segment.

- Paste the same clean neutral portrait from the approved canonical views as the image input for every segment and do not rely on text alone to hold a face.

- Paste the same identity description verbatim in every segment prompt and change only the action, the scene and the per-segment wardrobe locked below. Do not let the text reshape the face or an outfit that a reference image already fixes.

- Lock wardrobe, hairstyle, lighting, lens and tone separately for each segment because a portrait locks the face and not the clothes.

- Put titles and labels on after generation and check the spelling of every word in the delivered file before you present it.

## Anchor a named character before any video

- Check the provenance and status of every identity image in the character library index or metadata before you use it. Use only the original reference or a canonical library view the user has approved. A rejected, removed or unconfirmed outfit swap is never an identity reference, even when it is the only image already wearing the target outfit. Regenerate the anchor from the canonical views plus an outfit reference instead.

- Produce a first-frame anchor still in the target outfit and scene before any video generation, using the canonical face and full-body views for identity and a reference image, not a text description alone, for an outfit that must match. Present the anchor and generate no video until the user confirms both the face and the outfit.

- Do not certify that the person matches yourself. List the objective checks and every deviation you can see in the anchor and in the finished clip, and let the user judge likeness.

- State the limits before generating, not after. A written action timeline gives approximate order and timing, never a frame-matched copy, and generator music is not the original music. Plan to lay the original audio track over the result from the matching offset, or say plainly before generating that the original audio cannot be carried over.

- Keep the usable parts of the original clip and only remake the missing parts. Bind each specified person to their own face and full-body images, check they can appear in the same frame, then check whether the tool can actually take the original motion and the independent person as inputs together. When either check fails, stop and report the gap instead of defaulting to a white model or a prompt simulation presented as a replica. A subtitle-only change skips generation entirely and goes to editing.

## When the reference is a motion clip and an approximate remake is enough

- Say plainly before generating that native video generation cannot take the reference clip as a motion driver, so only still frames plus a written action order can be carried over.

- Extract keyframes at each action change and write the action order with its timing, camera framing and which side each person stands on, then generate from the locked first frame.

- Discard any earlier person image or prompt the user replaced, and use only the corrected reference they named.

- Compare the result frame by frame against the reference for face, action order, arm and head position, background and speed, and name every mismatch before you present it.

- Move to the next section when the motion itself must match frame by frame. Offer a short real performance clip of the same person doing the action when the same real face and the exact action must both match, instead of promising another redraw will lock both.

## When the motion must match frame by frame

- Route a one-to-one motion copy to pose extraction from the source file, not to generated segments. Stills plus a written action order invents the in-between motion, so never present a generated segment as an exact motion copy.

- Get the actual source file first and record its hash, dimensions, frame rate and decoded frame count. Every later count is checked against that decoded count, not against a container header or a duration estimate.

- Extract pose per frame on the machine the user authorised, with models only from a trusted publisher source after checking licence and hash. Keep raw and smoothed tracks, per joint scores where the model gives them, and mark missing joints null and interpolated frames as interpolated. Never invent a score for a repaired frame.

- Track each person as their own left or right track by position and appearance across frames. Never assign identity by sorted detection order, because detections swap when people cross or come close. A missing person stays unknown on that frame.

- Audit the tracks before rendering. Check frames where hip centres crowd together, where identities swap, and where one track duplicates the other, then repair from neighbouring reliable frames or local re-detection and list the repaired frame numbers.

- Render exactly the source frame count and verify by decoding the output file. Do not pad with still frames and do not let an audio track shorten the video. Cut reused audio from the matching start offset.

- Measure bone lengths from the final coordinates, not from an intermediate stage. When a foot is locked to the ground, re-solve the knee with a fixed length constraint, project unreachable targets into reach, and report the real residual and the contact coverage instead of filling zeros or claiming foot slide is solved.

- Give each person an independent unwrapped facing angle when depth or turning matters. Check that one person's angle was not copied to the other, keep full turns continuous instead of shortcutting across the back position, and label estimated depth and hand calibrated keyframes as estimates, never as captured 3D.

- Test any reusable entry point end to end on a short segment before claiming it works. The entry must accept source, cache, frame range and output choices and actually produce the pose data, mask, preview and run report it promises.

- Deliver a downloadable package with the preview, pose data, scripts, hashes, rerun command and measured errors, and preserve earlier versions beside it. Internal paths alone are not a delivery. Name what is approximate, such as a skeleton mask rather than a pixel outline, and what remains unknown, such as identity on back facing or low detail frames.

## Generate one sample first

- Generate one sample first when the user asked for a batch or a series, and keep the rest unstarted until the user approves the sample.

- Preserve the reference person's likeness and the reference setting when the user asked for a swap or a remake, and change only the element the user named.

- Keep the ingredient or element list at the smallest granularity the user asked for, and keep every label tied to one visible element.

## Verify the delivered file before you claim it is done

- Read the duration, frame count, frame rate, dimensions and file size by decoding the delivered file itself before you describe it to the user.

- Compare each of those values with the locked spec, and fix a mismatch before you claim the video is done.

- Confirm the delivered audio is the track the spec calls for, such as the original clip audio at the matching offset, and name it plainly when the file still carries generator music instead.

- Look at the final freeze frame and check that the dish name or title appears once, that each annotation line points to one element, and that no label repeats.

- Look at the opening and the closing seconds and check that the style elements from the reference are present, such as the background, the motion and the closing freeze frame.

- Check every look in a multi-look video against its time range and name any look that is missing or any label that conflicts with another label in the same frame.

- When a generation call fails, report the failure and the spec you were trying to meet, and do not describe a failed file as finished.

## Present the sample and wait for a verdict

- Present the sample with its measured duration, frame count, dimensions and file size, and name any flaw you already spotted.

- Ask for a verdict on the sample before you start the next item in the batch.

- Apply a correction the user names to the sample first, and carry the corrected spec into the rest of the batch.

## Available connectors

- [Krea](/opt/hatch/connectors/krea/CONNECTOR.md) for generating images and video with a choice of models.

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for generating and editing video and images.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to send the reference file itself when a link will not play through or a page will not confirm duration or order.

- Offer a still image or a short silent clip when full video generation cannot preserve a likeness or a dance order.

- Keep the locked spec in the reply so the user can correct one value without restating the whole brief.
