// Checks the built site: pages containing NaN, internal links to missing pages,
// and internal links without a trailing slash (each one costs a redirect).
import { readdirSync, readFileSync, existsSync, statSync } from "node:fs";
import { join } from "node:path";
const root = "dist";
const files = [];
(function walk(d) { for (const f of readdirSync(d)) { const p = join(d, f); statSync(p).isDirectory() ? walk(p) : p.endsWith(".html") && files.push(p); } })(root);
let nan = 0; const broken = new Map(); const noSlash = new Map();
for (const f of files) {
  const html = readFileSync(f, "utf8");
  if (/\$NaN|NaN(k|\/| )|>NaN</.test(html)) nan++;
  for (const m of html.matchAll(/href="(\/[^"#?]*)"/g)) {
    const u = m[1];
    if (u.startsWith("/_astro/") || u.includes("${") || u.includes("'")) continue; // skip JS template strings
    const isFile = /\.[a-z0-9]+$/i.test(u);
    if (!isFile && !u.endsWith("/")) noSlash.set(u, (noSlash.get(u) || 0) + 1);
    const target = u.endsWith("/") ? join(root, u, "index.html") : (isFile ? join(root, u) : join(root, u, "index.html"));
    if (!existsSync(target)) broken.set(u, (broken.get(u) || 0) + 1);
  }
}
console.log("Pages checked:", files.length);
console.log("Pages with NaN:", nan);
console.log("Broken internal links:", broken.size);
for (const [u, n] of [...broken].slice(0, 15)) console.log("  ", u, "x" + n);
console.log("Links missing trailing slash:", noSlash.size);
for (const [u, n] of [...noSlash].slice(0, 15)) console.log("  ", u, "x" + n);
process.exit(nan || broken.size || noSlash.size ? 1 : 0);
