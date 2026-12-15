#!/usr/bin/env python3
import itertools, pathlib, re, subprocess, sys

root = pathlib.Path(".")
slug_file = root / "src/pages/tool/[slug].astro"

if not slug_file.exists():
    print("[ERR] src/pages/tool/[slug].astro not found!")
    sys.exit(1)

txt = slug_file.read_text(encoding="utf-8")

# 1. Inject import of getToolWorkflowProfile in frontmatter
import_line = 'import { getToolWorkflowProfile } from "../../data/toolUseCases";'
if "getToolWorkflowProfile" not in txt:
    # Insert right after first import line in frontmatter
    m_imp = re.search(r'^(---\s*\n(?:import[^\n]*\n)+)', txt)
    if m_imp:
        txt = txt[:m_imp.end()] + import_line + "\n" + txt[m_imp.end():]
        print("[OK] Added getToolWorkflowProfile import to src/pages/tool/[slug].astro")
    else:
        print("[ERR] Could not locate frontmatter imports in src/pages/tool/[slug].astro")
        sys.exit(1)

# 2. Compute workflowProfile in frontmatter (right before closing ---)
if "const workflowProfile =" not in txt:
    # Find end of frontmatter (second ---)
    first_dash = txt.find("---")
    second_dash = txt.find("\n---", first_dash + 3)
    if second_dash != -1:
        assign_code = """
const workflowProfile = getToolWorkflowProfile({
  slug: tool.slug || Astro.params.slug || "",
  name: tool.name,
  category: tool.category,
  license: tool.license,
  min_vram_gb: tool.min_vram_gb,
  min_ram_gb: tool.min_ram_gb,
  runs_offline: tool.runs_offline,
  requires_signup: tool.requires_signup,
  platforms: tool.platforms || [],
  alternatives: tool.alternatives || [],
  tags: tool.tags || [],
  short_description: tool.short_description || tool.description || "",
});
"""
        txt = txt[:second_dash] + assign_code + txt[second_dash:]
        print("[OK] Added workflowProfile computation to frontmatter")

# 3. Replace <!-- LIBREAIDECK_HIGH_INTENT_BLOCK --> ... </section>
block_re = re.compile(
    r'<!--\s*LIBREAIDECK_HIGH_INTENT_BLOCK\s*-->\s*<section[\s\S]*?</section>',
    re.MULTILINE
)
new_block = """<!-- LIBREAIDECK_HIGH_INTENT_BLOCK -->
    <section class="space-y-4 pt-6 border-t border-slate-800">
      <h2 class="text-xl font-bold text-white">{workflowProfile.sectionTitle}</h2>
      <p class="text-sm text-slate-300 leading-relaxed">
        {workflowProfile.intro}
      </p>
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-sm">
        {workflowProfile.cards.map((card) => (
          <div class="rounded-xl border border-slate-800 bg-slate-950/60 p-4 space-y-1.5">
            <h3 class="font-semibold text-emerald-400">{card.heading}</h3>
            <p class="text-xs text-slate-300 leading-relaxed">{card.body}</p>
          </div>
        ))}
      </div>
    </section>"""

if block_re.search(txt):
    txt = block_re.sub(new_block, txt, count=1)
    slug_file.write_text(txt, encoding="utf-8")
    print("[OK] Replaced boilerplate LIBREAIDECK_HIGH_INTENT_BLOCK with dynamic tool-specific workflow cards")
else:
    print("[WARN] LIBREAIDECK_HIGH_INTENT_BLOCK not matched; check src/pages/tool/[slug].astro")

# 4. Run npm run build (includes clean_sitemap_noindex.py)
print("[BUILD] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

# 5. Audit 6-gram overlap on dist/tool/*/index.html
dist = root / "dist"
def clean_main(html):
    html = re.sub(r"<(script|style|nav|header|footer|noscript)[^>]*>[\s\S]*?</\1>", " ", html, flags=re.I)
    m = re.search(r"<main[^>]*>([\s\S]*?)</main>", html, flags=re.I)
    body = m.group(1) if m else html
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip().lower()

items = []
for f in sorted((dist / "tool").glob("*/index.html")):
    words = re.findall(r"[a-z0-9]+", clean_main(f.read_text(encoding="utf-8", errors="ignore")))
    g = set(tuple(words[i:i+6]) for i in range(max(0, len(words)-5)))
    items.append((f.parent.name, len(words), g))

sample = items[:25]
ovs = [len(a[2] & b[2]) / min(len(a[2]), len(b[2])) for a, b in itertools.combinations(sample, 2) if a[2] and b[2]]
avg_ov = (sum(ovs) / len(ovs) * 100) if ovs else 0.0
avg_w = int(sum(x[1] for x in items) / max(1, len(items)))
thin = sum(1 for x in items if x[1] < 450)
print(f"\n[STEP 1 AUDIT — /tool/] Pages: {len(items)} | Avg Words: {avg_w} | <450w: {thin} | 6-gram Overlap: {avg_ov:.1f}% (was 42.4%)")
