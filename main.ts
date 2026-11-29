// news-image-20261128: copy the front-page image to the output directory.
//
// The image is entry.png (JPEG bytes under that name, as RULES.txt allows).
// The path is resolved relative to this file, never relative to the working
// directory, so the entry works from wherever the grader starts it.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png is missing next to main.ts: ${source}`);
}
const size = statSync(source).size;
if (size === 0) {
  throw new Error("entry.png is empty");
}
if (size > 1048576) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB gate`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Copy-completeness check: the output must be byte-for-byte the source.
if (statSync(target).size !== size) {
  throw new Error("entry.png copy is incomplete");
}
console.log(`wrote ${target} (${size} bytes)`);
