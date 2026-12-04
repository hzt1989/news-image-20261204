// Copy the rendered front page (entry.png) into the folder make.fun
// expects. Only the Node standard library is used.
//
// The destination is $MAKEFUN_OUTPUT_DIR when set, otherwise ./out
// next to this file. The file is copied byte for byte, so the output
// is identical on every run.
import { copyFile, mkdir, stat } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const source = path.join(scriptDir, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? path.join(scriptDir, "out");
const target = path.join(outDir, "entry.png");

async function main(): Promise<void> {
  await mkdir(outDir, { recursive: true });
  await copyFile(source, target);
  const info = await stat(target);
  console.log(`copied entry.png -> ${target} (${info.size} bytes)`);
}

main().catch((error: unknown) => {
  console.error(error);
  process.exit(1);
});
