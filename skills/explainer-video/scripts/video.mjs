#!/usr/bin/env node
// explainer-video · 9:16 explainer video from video.json (doctor / check / make / voices …).
// Runs the engine installed inside this skill (engine/), see NOTICE.md for the install layout.
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
const engine = process.env.ARTICLE2MEDIA_ENGINE ? pathToFileURL(process.env.ARTICLE2MEDIA_ENGINE.replace(/\/?$/, '/scripts/')) : new URL('../engine/scripts/', import.meta.url);
if (!fs.existsSync(new URL('video.mjs', engine))) {
  console.error('✗ 找不到本技能内置引擎 engine/（见 NOTICE.md）；可用 ARTICLE2MEDIA_ENGINE 环境变量指向另一份引擎。');
  process.exit(2);
}
process.env.A2M_CLI = 'video.mjs';
await import(new URL('video.mjs', engine));
