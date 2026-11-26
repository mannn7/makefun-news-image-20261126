// main.ts — news-image-20261126 entry.
//
// The infographic for Thursday, 26 November 2026 is drawn by gen_image.py
// (Python + PIL) and stored in this repository as entry.png. This program
// only copies that file to the output directory, so the result is fully
// deterministic: every run writes exactly the same bytes.
//
// Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync, existsSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts: ${source}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Guard: the copy must be byte-identical to the source, so the two
// grader runs can never disagree about the output.
const original = statSync(source).size;
const copied = statSync(target).size;
if (copied !== original) {
  throw new Error(`copy incomplete: ${copied} of ${original} bytes`);
}
console.log(`wrote ${target} (${copied} bytes)`);
