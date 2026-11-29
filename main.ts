// main.ts — entry program for make.fun news-image-20261128.
// "The World in One Day": one image summing up Saturday 28 November 2026 —
// 41 dated stories in 10 regions, 12 drawn scenes, a world map, a UTC timeline
// and an editor's date check. The image itself is drawn by tools/render.py
// (PIL + DejaVu) and shipped in this repo as entry.png; this program copies
// it to the output directory, as the harness runs with no network.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const candidates = [
  process.env.MAKEFUN_INPUT_DIR,
  process.env.MAKEFUN_BOT_DIR,
  dirname(fileURLToPath(import.meta.url)),
  ".",
].filter((v): v is string => Boolean(v));

let src = "";
for (const base of candidates) {
  const p = join(base, "entry.png");
  if (existsSync(p)) {
    src = p;
    break;
  }
}
if (!src) {
  console.error("entry.png not found in any of: " + candidates.join(", "));
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "output";
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote ${join(outDir, "entry.png")} from ${src}`);
