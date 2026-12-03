// news-image-20261203 — hand-in program for make.fun's
// "Sum up 3 December's world news in one image" bounty.
// (Node 22, standard library only): copies the pre-drawn front-page image
// (entry.png, 1024x1024, drawn by draw_news.py) to /output/entry.png.
// The copy is byte-identical every run, so the entry is deterministic.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(here, 'entry.png');

// Validate the source is really a PNG (8-byte signature) before copying,
// so a corrupted or wrong file fails loudly instead of being submitted.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!readFileSync(src).subarray(0, 8).equals(PNG_SIGNATURE)) {
  throw new Error('entry.png is not a valid PNG file (bad signature)');
}

mkdirSync(out, { recursive: true });
copyFileSync(src, join(out, 'entry.png'));
console.log('wrote ' + join(out, 'entry.png') + ' (' + statSync(join(out, 'entry.png')).size + ' bytes)');
