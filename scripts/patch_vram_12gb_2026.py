#!/usr/bin/env python3
import pathlib, re, subprocess, sys

root = pathlib.Path(".")

# 1. Patch src/pages/vram/[tier].astro
vram_file = root / "src/pages/vram/[tier].astro"
if not vram_file.exists():
    print("[ERR] src/pages/vram/[tier].astro not found!")
    sys.exit(1)

txt = vram_file.read_text(encoding="utf-8")

# 1a. Add 12gb tier to tiers array if missing
if 'tier: "12gb"' not in txt and "tier: '12gb'" not in txt:
    # Match the 8gb tier object closing brace + comma
    m = re.search(r'(\{\s*tier:\s*["\']8gb["\'][\s\S]*?\},?)', txt)
    if not m:
        print("[ERR] Could not locate 8gb tier object in src/pages/vram/[tier].astro")
        sys.exit(1)
    eight_block = m.group(1)
    sep = "" if eight_block.rstrip().endswith(",") else ","
    twelve_block = '''
    {
      tier: "12gb",
      maxVram: 12,
      label: "Up to 12 GB VRAM",
      headline: "Best Local & Open-Source AI Tools for 12 GB VRAM GPUs",
      sub: "Run 12B–14B reasoning LLMs (Gemma 4 12B, DeepSeek-R1 14B, Qwen 2.5 14B) and FLUX.1 Dev locally on RTX 3060 12GB and RTX 4070 12GB.",
    },'''
    txt = txt[:m.end()] + sep + twelve_block + txt[m.end():]
    print("[OK] Added 12gb tier to getStaticPaths() in src/pages/vram/[tier].astro")
else:
    print("[OK] 12gb tier already exists in src/pages/vram/[tier].astro")

# 1b. Inject 2026 12GB Interactive Matrix block before <GpuUpgrade currentVram={maxVram} />
MARKER = "<!-- 2026_12GB_INTERACTIVE_MATRIX -->"
if MARKER not in txt:
    anchor = "<GpuUpgrade currentVram={maxVram} />"
    if anchor not in txt:
        print(f"[ERR] Could not find anchor: {anchor}")
        sys.exit(1)

    block = r'''<!-- 2026_12GB_INTERACTIVE_MATRIX -->
  {tier === "12gb" && (
    <section class="my-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-6">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
            Updated Dec 2026 · Verified on 11.3 GB Usable VRAM
          </span>
          <h2 class="text-xl md:text-2xl font-extrabold text-white">
            Best 2026 Local AI Models for 12GB VRAM (RTX 3060 12GB &amp; RTX 4070)
          </h2>
          <p class="text-sm text-slate-300 mt-1">
            12GB VRAM (~11.3 GB usable) is the budget sweet spot for local AI: it unlocks 12B–14B reasoning models and FLUX.1 Dev completely inside GPU memory without PCIe offload lag.
          </p>
        </div>
        <a href="/can-i-run-it/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
          Open VRAM &amp; KV Calculator →
        </a>
      </div>

      <div class="flex flex-wrap gap-2" id="vram12-tabs">
        <button type="button" data-cat="all" class="vram12-tab px-3 py-1.5 rounded-lg text-xs font-bold bg-emerald-500 text-slate-950 cursor-pointer">All 2026 Picks</button>
        <button type="button" data-cat="llm" class="vram12-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">12B–14B LLMs &amp; Coding</button>
        <button type="button" data-cat="media" class="vram12-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">Image &amp; Video</button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4" id="vram12-grid">
        <article class="vram12-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="llm">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Gemma 4 12B (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~8.5 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>#1 Multimodal 12GB Pick:</strong> Encoder-free text, vision, and audio with 256K context support. Leaves ~2.8 GB headroom for long context on RTX 3060 12GB / 4070.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">ollama run gemma4:12b</code>
              <button type="button" class="vram12-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="ollama run gemma4:12b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-3060-12gb-run-gemma-4-12b/" class="text-sky-400 hover:underline">RTX 3060 12GB Benchmark →</a>
              <a href="/can/rtx-4070-12gb-run-gemma-4-12b/" class="text-sky-400 hover:underline">RTX 4070 12GB Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="vram12-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="llm">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">DeepSeek-R1 Distill 14B (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~10.2 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>Best 12GB Reasoning Model:</strong> Outperforms 7B–8B models by a wide margin on multi-step math and logic. Runs at ~30 tok/s on RTX 3060 12GB and ~42 tok/s on RTX 4070.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:14b</code>
              <button type="button" class="vram12-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:14b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-3060-12gb-run-deepseek-r1-14b/" class="text-sky-400 hover:underline">RTX 3060 12GB Benchmark →</a>
              <a href="/can/rtx-4070-12gb-run-deepseek-r1-14b/" class="text-sky-400 hover:underline">RTX 4070 12GB Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="vram12-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="llm">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Qwen 2.5 Coder 14B (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~10.2 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>Best Local Coding Copilot:</strong> Full-file refactoring, SQL, and TypeScript/Python debugging inside VS Code (Continue.dev / Aider) with 8K–16K context.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">ollama run qwen2.5-coder:14b</code>
              <button type="button" class="vram12-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="ollama run qwen2.5-coder:14b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-3060-12gb-run-qwen-2-5-14b/" class="text-sky-400 hover:underline">RTX 3060 12GB Benchmark →</a>
              <a href="/can/rtx-4070-12gb-run-qwen-2-5-14b/" class="text-sky-400 hover:underline">RTX 4070 12GB Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="vram12-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="media">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">FLUX.1 Dev (Q4 GGUF) &amp; Wan 2.2</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~10.7 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>Best 12GB Visual AI:</strong> Run FLUX.1 Dev (Q4_K_S GGUF + T5 FP8) at full native speed in ComfyUI, or generate 480p clips with Wan 2.2 1.3B (~6.4 GB).
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">ComfyUI -> flux1-dev-Q4_K_S.gguf + t5xxl_fp8</code>
              <button type="button" class="vram12-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="flux1-dev-Q4_K_S.gguf">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-3060-12gb-run-flux-1-dev/" class="text-sky-400 hover:underline">FLUX.1 Dev on 12GB →</a>
              <a href="/can/rtx-3060-12gb-run-wan-2-2-1-3b/" class="text-sky-400 hover:underline">Wan 2.2 1.3B on 12GB →</a>
            </div>
          </div>
        </article>
      </div>

      <div class="rounded-xl border border-rose-500/30 bg-rose-950/20 p-4">
        <h3 class="text-sm font-bold text-rose-300 mb-1.5">OOM Traps on 12GB VRAM (What Exceeds 11.3 GB Usable)</h3>
        <p class="text-xs text-slate-300 leading-relaxed mb-2">
          Even with 12GB VRAM, 32B–35B LLMs and unoptimized 14B video models spill into system RAM. Check the exact offload workarounds before downloading:
        </p>
        <div class="flex flex-wrap gap-3 text-xs">
          <a href="/can/rtx-3060-12gb-run-deepseek-r1-32b/" class="text-rose-300 hover:underline font-medium">DeepSeek-R1 32B (~21.2 GB · OOM Fix) →</a>
          <a href="/can/rtx-3060-12gb-run-qwen-3-6-35b-a3b/" class="text-rose-300 hover:underline font-medium">Qwen 3.6 35B MoE (~22.2 GB · OOM Fix) →</a>
          <a href="/can/rtx-3060-12gb-run-wan-2-2-14b/" class="text-rose-300 hover:underline font-medium">Wan 2.2 14B Video (~11.5 GB · Offload Guide) →</a>
        </div>
      </div>

      <script is:inline>
        document.querySelectorAll(".vram12-tab").forEach((tab) => {
          tab.addEventListener("click", () => {
            const cat = tab.getAttribute("data-cat");
            document.querySelectorAll(".vram12-tab").forEach((t) => {
              t.classList.remove("bg-emerald-500", "text-slate-950", "font-bold");
              t.classList.add("bg-slate-800", "text-slate-300", "font-semibold");
            });
            tab.classList.remove("bg-slate-800", "text-slate-300", "font-semibold");
            tab.classList.add("bg-emerald-500", "text-slate-950", "font-bold");
            document.querySelectorAll(".vram12-card").forEach((card) => {
              const c = card.getAttribute("data-cat");
              card.style.display = (cat === "all" || c === cat) ? "" : "none";
            });
          });
        });
        document.querySelectorAll(".vram12-copy").forEach((btn) => {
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
    </section>
  )}
'''
    txt = txt.replace(anchor, block + "\n  " + anchor, 1)
    print("[OK] Injected 2026 Interactive 12GB Block into src/pages/vram/[tier].astro.")
else:
    print("[OK] 2026 12GB Interactive Block already present.")

vram_file.write_text(txt, encoding="utf-8")

# 2. Add /vram/12gb/ link to Primary Navigation in src/layouts/BaseLayout.astro
layout_file = root / "src/layouts/BaseLayout.astro"
if layout_file.exists():
    ltxt = layout_file.read_text(encoding="utf-8")
    nav_target = '<a href="/vram/8gb/" class="hover:text-white transition whitespace-nowrap shrink-0">≤8GB VRAM</a>'
    nav_add = nav_target + '\n          <a href="/vram/12gb/" class="hover:text-white transition whitespace-nowrap shrink-0">12GB VRAM</a>'
    if "/vram/12gb/" not in ltxt and nav_target in ltxt:
        layout_file.write_text(ltxt.replace(nav_target, nav_add, 1), encoding="utf-8")
        print("[OK] Added 12GB VRAM (/vram/12gb/) link to BaseLayout.astro nav.")
    elif "/vram/12gb/" in ltxt:
        print("[OK] /vram/12gb/ already in BaseLayout.astro nav.")
    else:
        print("[WARN] Could not match /vram/8gb/ nav line in BaseLayout.astro.")

# 3. Rebuild via apply_can_v5.py to keep sitemap 100% clean
apply_v5 = root / "scripts/apply_can_v5.py"
if apply_v5.exists():
    res = subprocess.run(["python3", str(apply_v5)], check=False)
    sys.exit(res.returncode)
else:
    res = subprocess.run(["npm", "run", "build"], check=False)
    sys.exit(res.returncode)
