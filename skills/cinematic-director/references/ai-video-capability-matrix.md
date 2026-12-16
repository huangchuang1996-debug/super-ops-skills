# AI Video Capability Matrix (detail)

Detail for [ai-video-tool-adapters.md](ai-video-tool-adapters.md). Open when choosing a tool or checking which control surfaces a family usually exposes. Snapshot 2026-08.

This matrix describes **capability classes as of writing, not a live feature list.** Vendors ship, rename, and remove features constantly, and different surfaces of the same product (web UI, app, API) expose different controls. Verify against current documentation before promising a user a specific control — no cell here is a fact you can quote to a client. Legend: `yes` / `part` (exists but limited, or only on some surfaces) / `no` (not exposed on the surfaces we looked at — treat as "check", not as "impossible") / `varies` (differs by surface, tier, or release often enough that only the docs can answer). Length classes are deliberately coarse, because published limits move constantly: `short` is a few seconds, `std` is the common single-generation length most tools default to, `graph` means you set it yourself as frame count over fps. Read the class as a planning bucket, never as a ceiling you can quote.

| Capability | Runway | Veo | Kling 可灵 | Luma | 即梦 / Seedance | 万相 Wanxiang |
|---|---|---|---|---|---|---|
| Text-to-video | yes | yes | yes | yes | yes | yes |
| Image-to-video, first frame | yes | yes | yes | yes | yes | yes |
| Last-frame slot | part | part | yes | yes | yes | yes |
| Keyframe interpolation, 3+ frames | no | no | no | part | part | part |
| Video-to-video, existing clip as driver | yes | varies | part | varies | part | part |
| Character / subject reference | yes | part | part | yes | yes | part |
| Style reference | part | part | part | yes | yes | part |
| Explicit camera-control UI | yes | part | yes | part | part | part |
| Numeric motion strength | yes | no | part | no | yes | part |
| Motion brush / region control | yes | no | yes | no | no | no |
| Native audio | part | yes | part | part | part | part |
| Dialogue + lip-sync | part | yes | yes | no | part | part |
| Single-generation length class | std | std | std | short-std | short-std | std |
| Extend / continue | yes | part | yes | yes | part | part |
| Loop | part | no | no | yes | no | no |
| Multi-shot timestamps | no | part | part | no | part | yes |
| Seed control | yes | part | part | part | yes | yes |
| Negative-prompt field | varies | part | yes | varies | part | yes |
| Aspect-ratio control | yes | yes | yes | yes | yes | yes |

Second six families, same legend and caveat:

| Capability | Sora-class | Hailuo / MiniMax | Pika | Vidu | Midjourney Video | OSS / ComfyUI |
|---|---|---|---|---|---|---|
| Text-to-video | yes | yes | yes | yes | varies | yes |
| Image-to-video, first frame | part | yes | yes | yes | yes | yes |
| Last-frame slot | varies | part | part | yes | no | yes |
| Keyframe interpolation, 3+ frames | no | no | no | part | no | yes |
| Video-to-video, existing clip as driver | part | part | part | varies | no | yes |
| Character / subject reference | part | yes | part | yes | part | yes |
| Style reference | part | part | part | part | part | yes |
| Explicit camera-control UI | no | part | yes | part | no | part |
| Numeric motion strength | no | no | yes | part | part | yes |
| Motion brush / region control | no | no | part | no | no | part |
| Native audio | yes | part | part | part | varies | part |
| Dialogue + lip-sync | yes | part | part | part | varies | part |
| Single-generation length class | std | std | short | short-std | short | graph |
| Extend / continue | part | part | yes | part | yes | yes |
| Loop | part | no | part | no | part | yes |
| Multi-shot timestamps | part | no | no | no | no | no |
| Seed control | varies | part | yes | part | part | yes |
| Negative-prompt field | varies | part | yes | part | part | yes |
| Aspect-ratio control | yes | part | yes | part | part | yes |

If the user's tool is not in this matrix, ask three questions and route from the answers: does it take an input image? does it have a last-frame slot? does it have a negative field or a motion number? That is enough to pick a shape.
