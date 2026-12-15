#!/usr/bin/env python3
import itertools, pathlib, re, subprocess, sys, xml.etree.ElementTree as ET

root = pathlib.Path(".")

# 1. Wire internal nav links cleanly into BaseLayout.astro (no duplicates)
layout_file = root / "src/layouts/BaseLayout.astro"
if layout_file.exists():
    ltxt = layout_file.read_text(encoding="utf-8")
    anchors = [
        '<a href="/guides/" class="hover:text-white transition whitespace-nowrap shrink-0">Guides</a>',
        '<a href="/vram-calculator/" class="hover:text-white transition whitespace-nowrap shrink-0">VRAM Calc</a>',
        '<a href="/vram/12gb/" class="hover:text-white transition whitespace-nowrap shrink-0">12GB VRAM</a>',
        '<a href="/vram/8gb/" class="hover:text-white transition whitespace-nowrap shrink-0">≤8GB VRAM</a>',
    ]
    anchor = next((a for a in anchors if a in ltxt), None)
    if anchor:
        adds = []
        if "/hardware/" not in ltxt:
            adds.append('<a href="/hardware/" class="hover:text-white transition whitespace-nowrap shrink-0">Hardware</a>')
        if "/local-ai-pc-builder/" not in ltxt:
            adds.append('<a href="/local-ai-pc-builder/" class="hover:text-white transition whitespace-nowrap shrink-0">PC Builder</a>')
        if adds:
            ltxt = ltxt.replace(anchor, anchor + "\n          " + "\n          ".join(adds), 1)
            layout_file.write_text(ltxt, encoding="utf-8")
            print("[OK] Added Hardware (/hardware/) & PC Builder (/local-ai-pc-builder/) to BaseLayout.astro nav.")
        else:
            print("[OK] Hardware & PC Builder already present in BaseLayout.astro nav.")
    else:
        print("[WARN] Could not locate nav anchor in BaseLayout.astro; pages remain linked via hub pages.")

# 2. If src/pages/guides/index.astro exists, add featured links to the 2 new flagship guides
guides_idx = root / "src/pages/guides/index.astro"
if guides_idx.exists():
    gtxt = guides_idx.read_text(encoding="utf-8")
    MARKER_G = "<!-- 2026_FLAGSHIP_GUIDES -->"
    if MARKER_G not in gtxt and "</main>" in gtxt:
        flagship_block = """<!-- 2026_FLAGSHIP_GUIDES -->
    <section class="space-y-3">
      <h2 class="text-xl font-extrabold text-white">Featured Late-2026 Playbooks</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <a href="/guides/opencode-ollama-local-coding-agent/" class="rounded-2xl border border-emerald-500/40 bg-slate-900/90 hover:border-emerald-400 p-5 space-y-2 transition">
          <span class="text-[11px] font-mono text-emerald-300">Offline Coding Agent · Interactive Config</span>
          <h3 class="text-lg font-bold text-white">OpenCode + Ollama Local Coding Agent Setup</h3>
          <p class="text-xs text-slate-300 leading-relaxed">Replace $20–$200/mo cloud coding agents with a 100% offline terminal setup + instant opencode.json generator.</p>
        </a>
        <a href="/guides/best-local-llms-december-2026/" class="rounded-2xl border border-sky-500/40 bg-slate-900/90 hover:border-sky-400 p-5 space-y-2 transition">
          <span class="text-[11px] font-mono text-sky-300">Dec 2026 Model Wave · Dense vs MoE</span>
          <h3 class="text-lg font-bold text-white">Best Open-Weight Local LLMs (December 2026)</h3>
          <p class="text-xs text-slate-300 leading-relaxed">VRAM-verified leaderboard for Qwen 3.5/3.6/3.8, Gemma 4 12B/26B MoE, DeepSeek-R1 14B, and GPT-OSS-20B.</p>
        </a>
      </div>
    </section>
"""
        idx = gtxt.rfind("</main>")
        gtxt = gtxt[:idx] + flagship_block + "\n  " + gtxt[idx:]
        guides_idx.write_text(gtxt, encoding="utf-8")
        print("[OK] Linked 2 new flagship guides inside src/pages/guides/index.astro.")

# 3. Build Astro site
print("[BUILD] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

# 4. Strip ALL noindex URLs from dist/sitemap-*.xml
dist = root / "dist"
noindex_paths = set()
for html_file in dist.rglob("index.html"):
    content = html_file.read_text(encoding="utf-8", errors="ignore")
    if 'content="noindex' in content.lower():
        rel = "/" + str(html_file.parent.relative_to(dist)).replace("\\", "/") + "/"
        rel = rel.replace("/./", "/")
        noindex_paths.add(rel)

ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
removed = 0
total_sitemap_urls = 0
for sm in dist.glob("sitemap-*.xml"):
    if sm.name == "sitemap-index.xml":
        continue
    tree = ET.parse(sm)
    sm_root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    to_rm = []
    for url_el in sm_root.findall(f"{ns}url"):
        loc_el = url_el.find(f"{ns}loc")
        if loc_el is not None and loc_el.text:
            loc = loc_el.text.strip()
            if any(loc.endswith(p) for p in noindex_paths):
                to_rm.append(url_el)
    for el in to_rm:
        sm_root.remove(el)
        removed += 1
    total_sitemap_urls += len(sm_root.findall(f"{ns}url"))
    tree.write(sm, encoding="utf-8", xml_declaration=True)

print(f"[SITEMAP] Stripped {removed} noindex URLs | Total clean indexable sitemap URLs: {total_sitemap_urls}")

# 5. Anti-Thin & Anti-Scaled Quality Audit on all newly added pages
def clean_text(html):
    html = re.sub(r"<(script|style|nav|header|footer)[^>]*>[\s\S]*?</\1>", " ", html, flags=re.I)
    m = re.search(r"<main[^>]*>([\s\S]*?)</main>", html, flags=re.I)
    body = m.group(1) if m else html
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip().lower()

new_routes = [
    "local-ai-pc-builder",
    "hardware",
    "hardware/rtx-5060-ti-16gb-vs-rtx-4060-ti-16gb",
    "hardware/rtx-3090-24gb-vs-rtx-5070-ti-16gb",
    "hardware/mac-mini-m4-16gb-vs-24gb-local-ai",
    "hardware/rtx-5070-ti-vs-rtx-5080-local-ai",
    "guides/opencode-ollama-local-coding-agent",
    "guides/best-local-llms-december-2026",
]

print("\n[QUALITY AUDIT — NEW AUTHORITY PAGES]")
print(f"{'ROUTE':<52} {'WORDS':>6} {'STATUS':>12}")
print("-" * 74)
hw_grams = []
thin_count = 0
for r in new_routes:
    f = dist / r / "index.html"
    if not f.exists():
        print(f"/{r:<51} {'MISS':>6} {'ERROR':>12}")
        continue
    words = re.findall(r"[a-z0-9]+", clean_text(f.read_text(encoding="utf-8", errors="ignore")))
    wc = len(words)
    status = "STRONG" if wc >= 500 else ("HUB-OK" if r == "hardware" and wc >= 250 else "THIN!")
    if status == "THIN!":
        thin_count += 1
    print(f"/{r:<51} {wc:>6} {status:>12}")
    if r.startswith("hardware/"):
        hw_grams.append(set(tuple(words[i:i+6]) for i in range(max(0, len(words)-5))))

ovs = [len(a & b) / min(len(a), len(b)) for a, b in itertools.combinations(hw_grams, 2) if a and b]
avg_ov = (sum(ovs) / len(ovs) * 100) if ovs else 0.0
print(f"\n[ANTI-SCALED CHECK] /hardware/* 6-gram overlap: {avg_ov:.1f}% (Safe threshold < 20%) | Thin pages: {thin_count}")
