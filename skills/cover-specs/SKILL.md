---
name: cover-specs
description: Use before making a cover or thumbnail for any video (YouTube long-form and Shorts, TikTok, Instagram Reels, Facebook, Douyin, Xiaohongshu, Bilibili, X). Gives per-platform sizes, ratios, file-size limits, upload constraints, and heuristic safe zones for text, plus which set of images one video needs.
---

# Cover and thumbnail specs by platform

Do not write "16:9, 1280x720" from memory for every platform. Each platform wants different shapes. Facts below were checked in November 2026 (shelf life about 90 days: re-check before relying). Confidence is marked: OFFICIAL = stated on the platform's own page; SECONDARY = third-party guides; OBSERVED = seen in the platform's own upload screen.

## One video, these images

| Image | Pixels | For | Confidence |
|---|---|---|---|
| Landscape 16:9 | 3840x2160 is the documented best, but a 4K JPG often exceeds the 2 MB limit; 1920x1080 is a practical default; at least 1280x720 (minimum width 640) | YouTube long-form, Facebook long video, X landscape video | YouTube official (recommends 3840x2160, JPG or PNG) |
| Portrait 9:16 | 1080x1920 (2160x3840 for more detail) | YouTube Shorts, TikTok, Instagram Reels, Facebook Reels, X portrait video | YouTube official; others secondary |
| Landscape 4:3 | 1440x1080 | Douyin landscape cover | observed in the Douyin publish screen |
| Portrait 3:4 | 1080x1440 | Douyin portrait cover, Xiaohongshu | Douyin observed; Xiaohongshu secondary |

- Save as JPG by default (PNG is also accepted on YouTube, but is usually larger). File-size sources disagree: one reading of YouTube's documentation gave 50 MB, while YouTube Studio is reported to reject a 2.47 MB JPG for a 16:9 thumbnail, consistent with the long-documented 2 MB limit. Recommendation: compress YouTube thumbnails to 2 MB or less (export 4K art at a lower JPG quality, or at 1920x1080), and every other platform to 5 MB or less (the most conservative figure reported for TikTok).
- Re-lay out the 4:3 and 3:4 versions from the master art; do not crop blindly.
- Use the audience's language on the cover: local language on domestic-market platforms, English on overseas platforms.
- Do not put phone numbers, URLs or QR codes on covers or in descriptions where the platform forbids them (reported to be explicitly forbidden on Xiaohongshu and Douyin; check each platform's current rules).
- A cover is a designed image, not a frame grabbed from the video with text pasted on, unless you choose a frame deliberately as the base art.

## Heuristic safe zones (measured by screenshots of real profile grids; NOT official)

These coordinates come from looking at how Instagram, TikTok and Shorts profile pages crop and overlay covers. Treat them as conservative heuristics, and re-check on the current app versions.

- 9:16 portrait (1080x1920): keep all large text inside x = 110..970 (width at most 78%, at least 110 px margin each side) and y = 410..1180. Top margin of at least 410 px avoids the 3:4 grid crop (about 240 px lost at the top) and the Reels icon overlay at the top right (about x = 855..1080, y = 220..420). Bottom margin of at least 740 px avoids the caption area (about the bottom 35%) and the play count at the lower left on TikTok. Never fake a 9:16 by padding a landscape image with black bars.
- 3:4 portrait (1080x1440): text width at most 80% (at least 108 px each side), at least 170 px from the top (corner badge), at least 220 px from the bottom.
- 16:9 landscape (3840x2160 or 1920x1080): keep at least 7% margin on all sides (4K: left edge x at least 270 px). Keep the lower-right area, about 22% of width by 18% of height, free of text because the duration badge sits there.
- Do not upload a 16:9 cover to Instagram, TikTok or Facebook Reels: in an Instagram 3:4 grid a landscape cover was cut so a two-word title showed as halves of the words.
- YouTube Shorts: custom cover selection was announced in July 2026 as rolling out first to channels in the YouTube Partner Program; channels outside it may only be able to pick a frame. In that case the first 0 to 0.5 seconds of the video itself must carry a well-composed frame, inside the same safe zone, so the system does not pick a random blurry one.

## Layout rules for text-heavy covers (tech, explainer, talking-head)

1. Two lines of large text only. No small eyebrow line on top, no subtitle strip below, no tag capsules, no decorations. The cover does not repeat the full video title.
2. Very few words so it reads in 0.3 seconds: about 4 to 7 Chinese characters per line (at most about 12 in total) or 2 to 3 words per line in English (at most about 4 to 5 words), using short native words, not awkward abbreviations.
3. Size within the safe zone: 16:9 at 3840x2160, two lines on the left half, text block about 48% to 56% of image width, single-line type size roughly 340 to 480 px; 4:3 (1440x1080): about 150 to 200 px per line, 55% to 78% of width; 9:16 and 3:4: width at most 78%, type about 120 to 185 px, centered, not covering the face.
4. High contrast: bold heavy sans-serif, first line pure white, second line a bright yellow (a heuristic that suits tech and explainer content). For cinematic or animated drama covers, avoid bright yellow overlay text and avoid marketing subtitle lines; use the poster title only.
5. Verify at phone size: shrink to about 320 px wide and check that it reads in 0.3 seconds and does not cover a face.
6. Vary the subject between episodes: do not reuse one fixed pose or base photo across many covers, or the channel page looks copy-pasted. Generate a fresh pose, expression and prop per episode while keeping the same face, props free of text.

## Platform pitfalls

- YouTube Shorts: a vertical video given a 16:9 cover may be replaced on home surfaces by a system-generated 4:5 image.
- Instagram: officially, the cover cannot be changed after posting, so choose before publishing. The official page says 420x654 while secondary sources say 1080x1920; the two disagree. Make 9:16 with text centered in the safe zone and both readings work.
- TikTok: officially only confirms that you can upload your own image. Size limits are secondary (5 MB and 20 MB both reported; use 5 MB). Landscape videos should also get a portrait 9:16 cover: a 16:9 cover was cropped to portrait in the profile grid and the left-hand text was cut off.
- X: thumbnails can only be changed from a desktop browser in Media Studio (not in Safari); the image should match the video ratio.
- Douyin: guides that say 9:16 are describing the video frame, not the cover. The publish screen asks for a landscape 4:3 cover and a portrait 3:4 cover.
- Bilibili (checked by a real submission): the submission page accepts a single image and crops it to 16:9 (saved as about 1440x810), with a notice that covers of both ratios are shown to viewers; the 4:3 view is taken from the center of the 16:9 image. Upload a 16:9 image (1920x1080) with every important word and face inside the central 4:3 (the middle 1440 px). Uploading a 4:3 image crops the top and bottom in the 16:9 slot and cuts left-edge text in the 4:3 slot. If you only have a 4:3 cover, place it centered on a 16:9 canvas and fill the sides with a blurred mirrored copy.
- Xiaohongshu: no official source found; rely on the crop preview in the upload page and record what you see.
- Series collection or playlist covers on platforms that show them as squares should be freshly designed square art, not video frames.
