// Keep titles and meta descriptions inside what Google shows in results.
export const TITLE_MAX = 60;
export const DESC_MAX = 155;

export function clip(s: string, max: number): string {
  if (s.length <= max) return s;
  const cut = s.slice(0, max - 1);
  const i = cut.lastIndexOf(" ");
  return (i > max * 0.6 ? cut.slice(0, i) : cut).replace(/[\s,;:(—–-]+$/, "") + "…";
}

// First candidate that fits; otherwise the last one, clipped.
export function fit(candidates: string[], max: number): string {
  const list = candidates.filter(Boolean);
  for (const c of list) if (c.length <= max) return c;
  return clip(list[list.length - 1], max);
}
