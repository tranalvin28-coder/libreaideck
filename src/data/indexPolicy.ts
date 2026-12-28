// Which auto-generated pages may be indexed (Dec 28 2026).
// After the sitewide drop on 2026-12-20 (GSC impressions 1,034 -> ~15/day, 307 pages still indexed, no manual
// action), template pages under /vram-requirements/, /gpu/ and /errors/ are indexable only if Google already showed
// them (GSC 2026-09-20..12-26). Every other page in these groups gets <meta name="googlebot" content="noindex, follow">
// (Google only: Bing still indexes them, since Bing shows some of them) and is left out of the sitemap until it is
// rewritten by hand (then add its path here). New pipeline pages start Google-noindex by default.
export const AUTO_INDEX_KEEP = new Set<string>([
  "/errors/",
  "/errors/key-not-found-deepseek41/",
  "/errors/key-not-found-gemma4/",
  "/errors/key-not-found-inkling2-loop/",
  "/gpu/",
  "/gpu/macbook-pro-24gb/",
  "/gpu/rtx-3060-12gb/",
  "/gpu/rtx-4070-12gb/",
  "/gpu/rtx-4090-24gb/",
  "/gpu/rtx-5060-8gb/",
  "/vram-requirements/",
  "/vram-requirements/artemis-31b/",
  "/vram-requirements/cogvideox-5b/",
  "/vram-requirements/gemma-3-27b/",
  "/vram-requirements/gpt-oss-20b/",
  "/vram-requirements/hunyuan-video-13b/",
  "/vram-requirements/qwen-2-5-32b/",
  "/vram-requirements/qwen-3-6-35b-a3b/",
  "/vram-requirements/qwen-3-8-flash-next/",
  "/vram-requirements/qwen-3-vl-8b/",
  "/vram-requirements/qwen-4-35b-a3b/",
  "/vram-requirements/sd-3-5-large/"
]);

export const AUTO_GROUPS = ["/vram-requirements/", "/gpu/", "/errors/"];

export function autoIndexable(path: string): boolean {
  const p = path.endsWith("/") ? path : path + "/";
  if (!AUTO_GROUPS.some((g) => p.startsWith(g)) || AUTO_GROUPS.includes(p)) return true; // hubs stay indexable
  return AUTO_INDEX_KEEP.has(p);
}
