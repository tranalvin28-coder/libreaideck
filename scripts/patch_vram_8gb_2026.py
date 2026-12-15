#!/usr/bin/env python3
import pathlib, subprocess, sys

target = pathlib.Path("src/pages/vram/[tier].astro")
if not target.exists():
    print("[ERR] src/pages/vram/[tier].astro not found!")
    sys.exit(1)

txt = target.read_text(encoding="utf-8")

MARKER = "<!-- 2026_8GB_INTERACTIVE_MATRIX -->"
if MARKER in txt:
    print("[OK] 2026 8GB Interactive Block already present in src/pages/vram/[tier].astro.")
else:
    anchor = "<GpuUpgrade currentVram={maxVram} />"
    if anchor not in txt:
        print(f"[ERR] Could not find anchor: {anchor}")
        sys.exit(1)

    block = r'''<!-- 2026_8GB_INTERACTIVE_MATRIX -->
  {tier === "8gb" && (
    <section class="my-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg">
      <div class="flex flex-wrap items-center justify-between gap-3 mb-4">
        <div>
          <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
            Updated Dec 2026 · Verified on 7.4 GB Usable VRAM
          </span>
          <h2 class="text-xl md:text-2xl font-extrabold text-white">
            Best 2026 Local AI Models for 8GB VRAM (Interactive Filter)
          </h2>
          <p class="text-sm text-slate-300 mt-1">
            Filter verified 2026 models that stay 100% inside 8GB VRAM (RTX 4060, RTX 5060, RTX 3070) without PCIe offload lag.
          </p>
        </div>
        <a href="/can-i-run-it/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
          Open VRAM &amp; KV Calculator →
        </a>
      </div>

      <div class="flex flex-wrap gap-2 mb-5" id="vram8-tabs">
        <button type="button" data-cat="all" class="vram8-tab px-3 py-1.5 rounded-lg text-xs font-bold bg-emerald-500 text-slate-950 cursor-pointer">All 2026 Picks</button>
        <button type="button" data-cat="llm" class="vram8-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">Coding &amp; Reasoning LLMs</button>
        <button type="button" data-cat="media" class="vram8-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">Image &amp; Video</button>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4" id="vram8-grid">
        <article class="vram8-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="llm">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Qwen 3.5 9B (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~6.6 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>#1 All-Round 2026 Pick:</strong> Native vision, tool calling, and thinking mode. Runs at ~35–58 tok/s on RTX 4060 / 5060 8GB with 8K context.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">ollama run qwen3.5:9b</code>
              <button type="button" class="vram8-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="ollama run qwen3.5:9b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-4060-8gb-run-qwen-3-5-9b/" class="text-sky-400 hover:underline">RTX 4060 8GB Benchmark →</a>
              <a href="/can/rtx-5060-8gb-run-qwen-3-5-9b/" class="text-sky-400 hover:underline">RTX 5060 8GB Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="vram8-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="llm">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">DeepSeek-R1 Distill 7B (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~5.7 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>Best Pure Reasoning:</strong> Leaves ~1.7 GB headroom for 16K context on 8GB cards. Ideal for offline math and step-by-step logic.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">ollama run deepseek-r1:7b</code>
              <button type="button" class="vram8-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="ollama run deepseek-r1:7b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-4060-8gb-run-deepseek-r1-7b/" class="text-sky-400 hover:underline">RTX 4060 8GB Benchmark →</a>
              <a href="/can/rtx-5060-8gb-run-deepseek-r1-7b/" class="text-sky-400 hover:underline">RTX 5060 8GB Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="vram8-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="llm">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Qwen 2.5 Coder 7B (Q4_K_M)</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300">~5.7 GB Total</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>Fastest IDE Autocomplete:</strong> Tiny GQA KV Cache (~0.44 GB at 8K) makes it the smoothest local coding copilot for Continue.dev / Aider.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">ollama run qwen2.5-coder:7b</code>
              <button type="button" class="vram8-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="ollama run qwen2.5-coder:7b">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-4060-8gb-run-qwen-2-5-7b/" class="text-sky-400 hover:underline">RTX 4060 8GB Benchmark →</a>
              <a href="/can/rtx-5060-8gb-run-qwen-2-5-7b/" class="text-sky-400 hover:underline">RTX 5060 8GB Benchmark →</a>
            </div>
          </div>
        </article>

        <article class="vram8-card rounded-xl border border-slate-800 bg-slate-950/80 p-4 flex flex-col justify-between gap-3" data-cat="media">
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <h3 class="font-bold text-white text-base">Wan 2.2 1.3B &amp; FLUX.1 Schnell</h3>
              <span class="text-[11px] font-mono px-2 py-0.5 rounded bg-amber-500/20 text-amber-300">6.4–7.4 GB (Offload T5)</span>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed mb-2">
              <strong>Best 8GB Visual AI:</strong> Generate 480p video clips with Wan 2.2 1.3B (<code class="text-slate-200">--offload_model True</code>) or 4-step FLUX.1 images by keeping T5-XXL in system RAM.
            </p>
          </div>
          <div class="space-y-2">
            <div class="flex items-center justify-between bg-slate-900 border border-slate-800 rounded-lg px-2.5 py-1.5">
              <code class="text-[11px] font-mono text-emerald-300 truncate">python generate.py --task t2v-1.3B --offload_model True</code>
              <button type="button" class="vram8-copy text-[11px] font-mono px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 cursor-pointer shrink-0 ml-2" data-copy="python generate.py --task t2v-1.3B --offload_model True">Copy</button>
            </div>
            <div class="flex flex-wrap gap-3 text-[11px]">
              <a href="/can/rtx-4060-8gb-run-wan-2-2-1-3b/" class="text-sky-400 hover:underline">Wan 2.2 1.3B on 8GB →</a>
              <a href="/can/rtx-4060-8gb-run-flux-1-schnell/" class="text-sky-400 hover:underline">FLUX.1 Schnell on 8GB →</a>
            </div>
          </div>
        </article>
      </div>

      <div class="mt-5 rounded-xl border border-rose-500/30 bg-rose-950/20 p-4">
        <h3 class="text-sm font-bold text-rose-300 mb-1.5">OOM Traps on 8GB VRAM (Avoid Without Partial Offload)</h3>
        <p class="text-xs text-slate-300 leading-relaxed mb-2">
          These popular 2026 models exceed the 7.4 GB usable ceiling on 8GB GPUs and will spill over PCIe into system RAM (dropping speed by 4x–6x):
        </p>
        <div class="flex flex-wrap gap-3 text-xs">
          <a href="/can/rtx-4060-8gb-run-gemma-4-12b/" class="text-rose-300 hover:underline font-medium">Gemma 4 12B (~8.5 GB · Tight/Offload Fix) →</a>
          <a href="/can/rtx-4060-8gb-run-deepseek-r1-14b/" class="text-rose-300 hover:underline font-medium">DeepSeek-R1 14B (~10.2 GB · OOM Fix) →</a>
          <a href="/can/rtx-4060-8gb-run-flux-1-dev/" class="text-rose-300 hover:underline font-medium">FLUX.1 Dev (~10.7 GB · LowVRAM Guide) →</a>
        </div>
      </div>

      <script is:inline>
        document.querySelectorAll(".vram8-tab").forEach((tab) => {
          tab.addEventListener("click", () => {
            const cat = tab.getAttribute("data-cat");
            document.querySelectorAll(".vram8-tab").forEach((t) => {
              t.classList.remove("bg-emerald-500", "text-slate-950", "font-bold");
              t.classList.add("bg-slate-800", "text-slate-300", "font-semibold");
            });
            tab.classList.remove("bg-slate-800", "text-slate-300", "font-semibold");
            tab.classList.add("bg-emerald-500", "text-slate-950", "font-bold");
            document.querySelectorAll(".vram8-card").forEach((card) => {
              const c = card.getAttribute("data-cat");
              card.style.display = (cat === "all" || c === cat) ? "" : "none";
            });
          });
        });
        document.querySelectorAll(".vram8-copy").forEach((btn) => {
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
    target.write_text(txt, encoding="utf-8")
    print("[OK] Injected 2026 Interactive 8GB Block into src/pages/vram/[tier].astro.")

# Rebuild with apply_can_v5.py so sitemap stays 100% clean
apply_v5 = pathlib.Path("scripts/apply_can_v5.py")
if apply_v5.exists():
    res = subprocess.run(["python3", str(apply_v5)], check=False)
    sys.exit(res.returncode)
else:
    res = subprocess.run(["npm", "run", "build"], check=False)
    sys.exit(res.returncode)
