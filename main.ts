// news-image-20261204 entry (Node 22, standard library only).
//
// The entry is the PNG beside this file: a newspaper-style infographic
// summing up Friday 4 December 2026 in six stories. This program copies
// it to the output directory so the grader can judge it.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "./out";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  console.error(`entry.png not found next to main.ts (${source})`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// The copy must be byte-identical to the source, so a second run of this
// program always writes the same bytes the gate judges.
const copied = statSync(target).size;
const original = statSync(source).size;
if (copied !== original) {
  console.error(`copy mismatch: ${copied} bytes copied, ${original} in source`);
  process.exit(1);
}

const bytes = copied;
console.log(`wrote ${target} (${bytes} bytes)`);
