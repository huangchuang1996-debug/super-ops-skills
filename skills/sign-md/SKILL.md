---
name: sign-md
description: Make a clear, readable printed sign for a door, window or wall, as one print-ready HTML file in A4, A3, A2, Letter or Tabloid. Covers opening hours (split shifts, closed days, holidays, any language), closed or back-soon notes, wayfinding with arrows and pictograms, room and door signs, notices, price boards, Wi-Fi cards with a join QR code, A-frame chalkboards and access information. Letter height follows the viewing distance and contrast is checked. Use when the user wants a sign, opening-hours sign, back-in-five note, direction sign, price list for a wall, Wi-Fi card or window sticker.
license: MIT
metadata:
  author: isatimur
  version: "0.1.0"
  homepage: https://isatimur.github.io/sign-md/
  repository: https://github.com/isatimur/sign-md
---

# sign-md

Turn what the user says into one printed sign. The output is one HTML file. The user opens it and prints it, or saves it as PDF.

可读性规则：按视距算出最小字高，永不印得更小；字放不下就换大纸、缩短视距或减少文字。每种主题都通过对比度校验。象形图必配文字。

## 引擎说明（本安装已剔除）

原仓的 Node 渲染引擎脚本（scripts/、cli/）未随装、不运行。本安装只保留标识设计知识：按 references/schema.md 的字段与字高规则、references/themes.md 的主题手工编写单个可打印 HTML 文件；不联网加载字体（只用本地字体）、不用 Playwright。

## Rules

- **Never invent facts.** Use only the times, dates, prices, names, room numbers, network names and passwords the user gives. Ask for what is missing.
- **Keep the user's words.** Fix spelling and tidy lists. Do not add slogans or claims.
- **Write sentences in normal case.** 正文不得全大写；短标题可用大写。
- **Every icon needs words.** Give each direction a label and each badge a text.
- Write the sign in the user's language and set `lang` (for example `pt-PT`, `ar`, `en-US`). Day names, dates and times then follow that locale, and Arabic, Hebrew, Persian and Urdu read right to left.
- Keep the user's files. Do not overwrite or delete their JSON.

## Workflow

### 1. Collect the details

Ask in one message for what you do not have yet:

- What kind of sign it is (see the table below) and its words.
- Where it hangs and **how far away people stand when they read it**. Default distances: Wi-Fi card 1 m, hours, notice, prices and access 1.5 m, room and back-soon 2 m, A-frame 3 m, wayfinding 5 m.
- The paper size, only if the user cares (default A4; wayfinding defaults to landscape).
- Whether it goes inside a window, read from outside. Then use `"mirror": true` and tell the user to print on clear film.

If the user says "no questions", take the defaults above and say which ones you took.

| `kind` | For | Needs |
| --- | --- | --- |
| `hours` | Opening hours | `hours` |
| `closed` | Closed, back soon | `back` or `body` |
| `wayfinding` | Arrows to places | `directions` |
| `room` | Room or door sign | `code` (optional), `items` for people |
| `notice` | A rule or a message | `body` or `items` |
| `prices` | Price board | `items` with `price`, `currency` |
| `wifi` | Wi-Fi card with a join QR code | `wifi` |
| `aframe` | Chalkboard specials | `items` or `body` |
| `access` | Access information | `items` with icons |

### 2. Write the JSON

Write `sign.json` in the user's folder. Every field is in [references/schema.md](references/schema.md).

```json
{
  "kind": "hours",
  "business": "Padaria Flor de Sal",
  "title": "Horário",
  "lang": "pt-PT",
  "distance": 1.5,
  "hours": {
    "mon": ["07:30-13:00", "15:00-19:30"],
    "tue": ["07:30-13:00", "15:00-19:30"],
    "sat": ["08:00-13:00"],
    "sun": "closed",
    "holidays": [{ "date": "2026-12-25", "name": "Natal", "hours": "closed" }]
  },
  "badges": [{ "icon": "card", "text": "Aceitamos cartão" }]
}
```

Times are on the 24-hour clock in the file; the sign shows them the local way. A day that is missing is closed.

### 3. 人工校验

按 references/schema.md 逐项核对字段（未知字段视为错误）；按视距算出大写字母最小字高（默认 acuity 规则：每米 5.8 mm；美标 ADA 规则见 schema.md），并校验对比度（正文 4.5:1，导向标识 7:1）。有错就修正后重新核对。

### 4. 展示三个主题

用户已指定主题时跳过本步；否则从 [references/themes.md](references/themes.md) 挑三个适合该类标识的主题，请用户选一个。

### 5. 手工成稿并打开

按用户选定的主题手工编写单个可打印 HTML 文件（`sign.html`），字段与字高按 schema.md，版式与配色按 themes.md。文字放不下时换大纸张、缩短视距或减少文字，绝不另行缩小字号。

打印设置：边距“无”、勾选“背景图形”、缩放 100%；用浏览器打开后打印或另存为 PDF。

## Report back

Tell the user the output path, the theme, the size, the viewing distance and the letter height it gives, and any warnings. Keep it short.

## Troubleshooting

- **文字放不下。** 在可读字号下内容超出版面：换大纸张（A4 → A3 → A2）或删减文字。
- **字体。** 本安装不联网加载外部字体，只用本地字体；主题字体名仅作版式参考。
- **Window sticker reads backwards on screen.** That is right: mirrored signs read correctly through the glass. Most home printers cannot print white, so dark themes print as clear film with coloured letters.
- **US rules.** 美标 ADA 703.5.5 字高更大（见 schema.md），仅作参考，不直接平移。
