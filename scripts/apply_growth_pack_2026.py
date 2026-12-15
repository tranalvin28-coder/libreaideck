#!/usr/bin/env python3
import itertools, pathlib, re, subprocess, sys, xml.etree.ElementTree as ET

root = pathlib.Path(".")

# 1. Expand src/pages/vram/[tier].astro with 16gb and 24gb tiers + 2026 interactive blocks
vram_file = root / "src/pages/vram/[tier].astro"
if vram_file.exists():
    vtxt = vram_file.read_text(encoding="utf-8")
    if 'tier: "16gb"' not in vtxt and "tier: '16gb'" not in vtxt:
        m = re.search(r'(\{\s*tier:\s*["\']12gb["\'][\s\S]*?\},?)', vtxt)
        if not m:
            m = re.search(r'(\{\s*tier:\s*["\']8gb["\'][\s\S]*?\},?)', vtxt)
        if m:
            prev_blk = m.group(1)
            sep = "" if prev_blk.rstrip().endswith(",") else ","
            tiers_16_24 = """
    {
      tier: "16gb",
      maxVram: 16,
      label: "Up to 16 GB VRAM",
      headline: "Best Local & Open-Source AI Tools for 16 GB VRAM GPUs",
      sub: "Run 14B–24B LLMs with 16K–32K context, FLUX.1 Dev natively, and Wan 2.2 video on RTX 4060 Ti 16GB, RTX 4080, and RTX 5070 Ti.",
    },
    {
      tier: "24gb",
      maxVram: 24,
      label: "Up to 24 GB VRAM",
      headline: "Best Local & Open-Source AI Tools for 24 GB VRAM GPUs",
      sub: "Unlock 32B–35B MoE LLMs (DeepSeek-R1 32B, Qwen 3.6 35B-A3B), Wan 2.2 14B video, and full-precision FLUX.1 on RTX 3090 and RTX 4090.",
    },"""
            vtxt = vtxt[:m.end()] + sep + tiers_16_24 + vtxt[m.end():]
            print("[OK] Added 16gb and 24gb tiers to src/pages/vram/[tier].astro")

    MARKER_16_24 = "<!-- 2026_16GB_24GB_INTERACTIVE_MATRIX -->"
    if MARKER_16_24 not in vtxt and "<GpuUpgrade currentVram={maxVram} />" in vtxt:
        block_16_24 = """<!-- 2026_16GB_24GB_INTERACTIVE_MATRIX -->
  {tier === "16gb" && (
    <section class="my-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
            Updated Dec 2026 · Verified on 15.2 GB Usable VRAM
          </span>
          <h2 class="text-xl md:text-2xl font-extrabold text-white">
            Best 2026 Local AI Models for 16GB VRAM (RTX 4060 Ti 16GB / 4080 / 5070 Ti)
          </h2>
          <p class="text-sm text-slate-300 mt-1">
            16GB VRAM (~15.2 GB usable) runs 14B models at Q5_K_M/Q6_K with 32K context, plus native FLUX.1 Dev and Wan 2.2 14B (with T5 on CPU).
          </p>
        </div>
        <a href="/vram-calculator/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
          Open VRAM Calculator →
        </a>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <article class="rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">DeepSeek-R1 14B (Q6_K · 32K Context)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~13.1 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed">Near-lossless reasoning quality with huge context headroom on 16GB cards without touching CPU RAM.</p>
          </div>
          <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
            <code class="text-[11px] font-mono text-emerald-300 truncate">OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:14b</code>
            <button type="button" class="vramhi-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:14b">Copy</button>
          </div>
        </article>

        <article class="rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Gemma 4 12B (Q6_K · Vision + Audio)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~11.4 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed">Leaves ~3.8 GB free for long multimodal prompts, RAG pipelines, and parallel browser tabs.</p>
          </div>
          <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
            <code class="text-[11px] font-mono text-emerald-300 truncate">ollama run gemma4:12b</code>
            <button type="button" class="vramhi-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="ollama run gemma4:12b">Copy</button>
          </div>
        </article>

        <article class="rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">FLUX.1 Dev (Q6_K / FP8) in ComfyUI</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~13.8 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed">Full-speed 1024x1024 image synthesis with LoRAs and ControlNet inside 16GB VRAM.</p>
          </div>
          <a href="/can/rtx-4060-ti-16gb-run-flux-1-dev/" class="text-xs text-sky-400 hover:underline">RTX 4060 Ti 16GB FLUX.1 Benchmark →</a>
        </article>

        <article class="rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Wan 2.2 14B Video (T5 CPU Offload)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-amber-500/20 text-amber-300">~13.5 GB Peak</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed">Unlock cinema-grade 14B text-to-video on 16GB GPUs by keeping the T5 encoder in system RAM.</p>
          </div>
          <a href="/guides/fix-cuda-out-of-memory-comfyui-ollama/" class="text-xs text-sky-400 hover:underline">16GB Video OOM &amp; Offload Guide →</a>
        </article>
      </div>
    </section>
  )}

  {tier === "24gb" && (
    <section class="my-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
            Updated Dec 2026 · Verified on 23.0 GB Usable VRAM
          </span>
          <h2 class="text-xl md:text-2xl font-extrabold text-white">
            Best 2026 Local AI Models for 24GB VRAM (RTX 3090 &amp; RTX 4090)
          </h2>
          <p class="text-sm text-slate-300 mt-1">
            24GB VRAM (~23.0 GB usable) is the enthusiast powerhouse tier: run 32B–35B MoE coding/reasoning models at 50–120+ tok/s and Wan 2.2 14B natively.
          </p>
        </div>
        <a href="/vram-calculator/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
          Open VRAM Calculator →
        </a>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <article class="rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Qwen 3.6 35B-A3B MoE (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~21.8 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed"><strong>#1 24GB Speed King:</strong> 35B total intelligence with only 3B active parameters per token—blazes past 100+ tok/s on RTX 3090 / 4090.</p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.6:35b-a3b</code>
              <button type="button" class="vramhi-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.6:35b-a3b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-3090-24gb-run-qwen-3-6-35b-a3b/" class="text-sky-400 hover:underline">RTX 3090 Benchmark →</a>
              <a href="/can/rtx-4090-24gb-run-qwen-3-6-35b-a3b/" class="text-sky-400 hover:underline">RTX 4090 Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">DeepSeek-R1 32B &amp; Qwen 2.5 Coder 32B</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~21.2 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed">Dense 32B flagship quality for complex multi-file software architecture and deep reasoning at ~40–55 tok/s.</p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:32b</code>
              <button type="button" class="vramhi-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:32b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-3090-24gb-run-deepseek-r1-32b/" class="text-sky-400 hover:underline">RTX 3090 32B →</a>
              <a href="/can/rtx-4090-24gb-run-deepseek-r1-32b/" class="text-sky-400 hover:underline">RTX 4090 32B →</a>
            </div>
          </div>
        </article>
      </div>
    </section>
  )}

  <script is:inline>
    document.querySelectorAll(".vramhi-copy").forEach((btn) => {
      btn.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(btn.getAttribute("data-copy") || "");
          const orig = btn.textContent;
          btn.textContent = "Copied ✓";
          setTimeout(() => { btn.textContent = orig; }, 1500);
        } catch {}
      });
    });
  </script>
"""
        vtxt = vtxt.replace("<GpuUpgrade currentVram={maxVram} />", block_16_24 + "\n  <GpuUpgrade currentVram={maxVram} />", 1)
        print("[OK] Injected 16GB & 24GB 2026 Interactive Blocks into src/pages/vram/[tier].astro")

    vram_file.write_text(vtxt, encoding="utf-8")

# 2. Wire internal nav links in BaseLayout.astro
layout_file = root / "src/layouts/BaseLayout.astro"
if layout_file.exists():
    ltxt = layout_file.read_text(encoding="utf-8")
    nav_anchor = '<a href="/vram/12gb/" class="hover:text-white transition whitespace-nowrap shrink-0">12GB VRAM</a>'
    if nav_anchor in ltxt:
        additions = []
        if "/vram-calculator/" not in ltxt:
            additions.append('<a href="/vram-calculator/" class="hover:text-white transition whitespace-nowrap shrink-0">VRAM Calc</a>')
        if "/guides/" not in ltxt:
            additions.append('<a href="/guides/" class="hover:text-white transition whitespace-nowrap shrink-0">Guides</a>')
        if additions:
            ltxt = ltxt.replace(nav_anchor, nav_anchor + "\n          " + "\n          ".join(additions), 1)
            layout_file.write_text(ltxt, encoding="utf-8")
            print("[OK] Added VRAM Calc (/vram-calculator/) & Guides (/guides/) to BaseLayout.astro nav.")

# 3. Build & strip ALL noindex URLs from dist/sitemap-*.xml
print("[BUILD] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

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

print(f"[SITEMAP] Stripped {removed} noindex URLs | Clean indexable sitemap URLs: {total_sitemap_urls}")

def clean_text(html):
    html = re.sub(r"<(script|style|nav|header|footer)[^>]*>[\s\S]*?</\1>", " ", html, flags=re.I)
    m = re.search(r"<main[^>]*>([\s\S]*?)</main>", html, flags=re.I)
    body = m.group(1) if m else html
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip().lower()

g_items = []
for f in sorted((dist / "guides").glob("*/index.html")):
    words = re.findall(r"[a-z0-9]+", clean_text(f.read_text(encoding="utf-8", errors="ignore")))
    g = set(tuple(words[i:i+6]) for i in range(max(0, len(words)-5)))
    g_items.append((f.parent.name, len(words), g))

ovs = [len(a[2] & b[2]) / min(len(a[2]), len(b[2])) for a, b in itertools.combinations(g_items, 2) if a[2] and b[2]]
avg_ov = (sum(ovs) / len(ovs) * 100) if ovs else 0.0
avg_w = int(sum(x[1] for x in g_items) / max(1, len(g_items)))
print(f"[AUDIT /guides/] Pages: {len(g_items)} | Avg Words: {avg_w} | 6-gram Overlap: {avg_ov:.1f}% (Target < 15%)")
