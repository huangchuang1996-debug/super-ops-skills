# Organic UGC Editing Guide & `edit.json` Reference

## 1. Organic UGC Pacing Benchmarks

| Element | Organic Winner Sweet Spot | Avoid |
|---|---|---|
| **Subtitle style** | White bold rounded/sans, crisp black outline (`9px` at 1080p), sentence case, 3–4 words max per chunk | Word-by-word karaoke neon flashes, giant colored pill boxes on every word |
| **Caption Y-position** | `y = 1380–1450px` on `1080x1920` (centered inside 880px width, 90px side margins) | Lower than `1560px` (collides with TikTok/Reels caption & handle UI) |
| **Emojis** | Light accents: 0–1 on the opening hook or key payoff beat (use `--renderer html` for crisp full-color emojis) | Cluttering every subtitle line with 2–3 emojis |
| **Pause trimming** | Trim dead lead-in (`0.12s` pad), dead tail (`0.22s` pad), and internal blanks `> 0.35–0.45s` down to a `0.12s` breath | Leaving 0.8s+ AI generation stalls or chopping syllables mid-word |
| **Audio mix** | Voice normalized to `-14 LUFS`, optional music bed at `-22 LUFS` with sidechain ducking, final limiter `-2 dBTP` | Unbalanced clip volumes or music competing with speech |

---

## 2. Complete `edit.json` Schema

```json
{
  "output": "final/final.mp4",
  "work_dir": "work",
  "width": 1080,
  "height": 1920,
  "fps": 30,
  "trim_internal_silences": true,
  "max_pause_s": 0.40,
  "keep_breath_s": 0.12,
  "silence_db": -38.0,
  "audio": {
    "voice_override": null,
    "bgm": "audio/bgm.mp3",
    "voice_lufs": -14.0,
    "bgm_lufs": -22.0,
    "duck": true,
    "final_lufs": -14.0,
    "final_tp": -2.0
  },
  "captions": {
    "enabled": true,
    "preset": "tiktok-native",
    "max_words": 4,
    "max_chars": 24,
    "font_px": 62,
    "y_px": 1410,
    "font_name": "SF Pro Rounded"
  },
  "overlay": {
    "enabled": false,
    "template": null,
    "events": [
      {
        "kind": "hook",
        "start_s": 0.0,
        "end_s": 2.6,
        "slots": {
          "line1": "Stop overpaying for café matcha ✨",
          "line2": "90-second home version"
        }
      }
    ]
  },
  "clips": [
    {
      "id": "clip-01",
      "file": "clips/01-hook.mp4",
      "script": "Stop paying eight dollars for iced matcha when this takes ninety seconds.",
      "emoji": "🍵",
      "in_s": null,
      "out_s": null,
      "lines": null
    },
    {
      "id": "clip-02",
      "file": "clips/02-demo.mp4",
      "script": "One scoop, warm water, quick whisk, pour over ice.",
      "in_s": null,
      "out_s": null
    },
    {
      "id": "clip-03",
      "file": "clips/03-cta.mp4",
      "script": "Starter kit is linked right below.",
      "emoji": "👇"
    }
  ]
}
```

### Field Notes

- **`in_s` / `out_s`**: Leave `null` for automatic speech-onset and tail trimming via 20ms RMS envelope (`-38 dBFS` gate). Set explicit numbers in seconds to override manually.
- **`lines`**: Optional list of strings (`["One scoop, warm water", "quick whisk, pour over ice"]`) to hand-set exact caption chunks for a clip instead of automatic DP chunking.
- **`emoji`**: Optional single emoji appended cleanly to the first caption chunk of that clip.
- **`overlay.enabled`**: When `true` with `--renderer html`, uses `templates/captions-cards.html` (or your custom HTML file in `overlay.template`) to render animated cards (`hook`, `compare`, `stat`, `receipt`, `cta`) synchronized to `start_s`/`end_s` (or word anchors).

---

> 本库安装注：原 §3（VidLab 配音/配乐 API 调用）已整段剔除；配音与配乐只用本地已有音频文件。
