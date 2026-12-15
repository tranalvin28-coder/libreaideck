#!/usr/bin/env python3
import pathlib, subprocess, sys

target = pathlib.Path("src/pages/compare/[slug].astro")
if not target.exists():
    print("[ERR] src/pages/compare/[slug].astro not found!")
    sys.exit(1)

txt = target.read_text(encoding="utf-8")

MARKER = "<!-- 2026_OLLAMA_VS_LMSTUDIO_INTERACTIVE -->"
if MARKER in txt:
    print("[OK] 2026 Ollama vs LM Studio Interactive Block already present.")
else:
    anchor = "</main>"
    if anchor not in txt:
        print(f"[ERR] Could not find anchor: {anchor}")
        sys.exit(1)

    block = r'''<!-- 2026_OLLAMA_VS_LMSTUDIO_INTERACTIVE -->
  {pair.slug === "ollama-vs-lm-studio" && (
    <section class="mt-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-6">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
            Updated Dec 2026 · Interactive Decision Tool
          </span>
          <h2 class="text-xl md:text-2xl font-extrabold text-white">
            Ollama vs LM Studio: Which One Fits Your Hardware &amp; Workflow?
          </h2>
          <p class="text-sm text-slate-300 mt-1">
            Select your primary setup below to get an instant recommendation, RAM overhead breakdown, and copy-paste API config.
          </p>
        </div>
        <a href="/can-i-run-it/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
          Check Your VRAM Limit →
        </a>
      </div>

      <!-- INTERACTIVE WORKFLOW PICKER -->
      <div class="space-y-3">
        <div class="flex flex-wrap gap-2" id="ovl-tabs">
          <button type="button" data-mode="coding" class="ovl-tab px-3 py-1.5 rounded-lg text-xs font-bold bg-emerald-500 text-slate-950 cursor-pointer">
            VS Code / Aider / API
          </button>
          <button type="button" data-mode="vram8" class="ovl-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">
            8GB VRAM / Tight RAM
          </button>
          <button type="button" data-mode="mac" class="ovl-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">
            MacBook (Apple Silicon MLX)
          </button>
          <button type="button" data-mode="gui" class="ovl-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer">
            Zero-CLI / Visual Chat GUI
          </button>
        </div>

        <div id="ovl-result" class="rounded-xl border border-slate-800 bg-slate-950/90 p-4 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span id="ovl-winner" class="px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950">
              Winner: Ollama (CLI &amp; Daemon)
            </span>
            <span id="ovl-overhead" class="text-xs font-mono text-slate-400">
              Idle RAM: ~100 MB · Port: 11434
            </span>
          </div>
          <p id="ovl-reason" class="text-sm text-slate-300 leading-relaxed">
            Ollama runs as a lightweight background service (~100 MB idle RAM) with native OpenAI-compatible APIs, Docker support, and seamless integration with Aider, Continue.dev, and Open WebUI.
          </p>
          <div>
            <div class="flex items-center justify-between mb-1">
              <span class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Quickstart / API Command:</span>
              <button type="button" id="ovl-copy-btn" class="text-[11px] font-mono px-2.5 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 border border-slate-700 cursor-pointer" data-copy="OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b">
                Copy
              </button>
            </div>
            <code id="ovl-cmd" class="block bg-slate-900 border border-slate-800 rounded-lg px-3 py-2 text-xs font-mono text-emerald-300 overflow-x-auto">
              OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b
            </code>
          </div>
        </div>
      </div>

      <!-- 2026 HARD-DATA COMPARISON TABLE -->
      <div>
        <h3 class="text-lg font-bold text-white mb-3">2026 Technical Benchmark: Ollama vs LM Studio</h3>
        <div class="overflow-x-auto rounded-xl border border-slate-800 bg-slate-950/70">
          <table class="w-full text-left text-xs sm:text-sm">
            <thead class="bg-slate-900 text-xs uppercase text-slate-400 border-b border-slate-800">
              <tr>
                <th class="px-4 py-3">Metric</th>
                <th class="px-4 py-3 text-emerald-300">Ollama</th>
                <th class="px-4 py-3 text-sky-300">LM Studio</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/80 text-slate-200">
              <tr>
                <td class="px-4 py-3 font-semibold">Idle RAM Overhead</td>
                <td class="px-4 py-3 text-emerald-300 font-mono">~90–120 MB (Daemon)</td>
                <td class="px-4 py-3 text-amber-300 font-mono">~450–650 MB (Electron UI)</td>
              </tr>
              <tr>
                <td class="px-4 py-3 font-semibold">Inference Engine</td>
                <td class="px-4 py-3">llama.cpp (GGUF) + MLX tags</td>
                <td class="px-4 py-3">llama.cpp (GGUF) + Native MLX GUI</td>
              </tr>
              <tr>
                <td class="px-4 py-3 font-semibold">OpenAI-Compatible API</td>
                <td class="px-4 py-3 font-mono text-xs">http://localhost:11434/v1</td>
                <td class="px-4 py-3 font-mono text-xs">http://localhost:1234/v1</td>
              </tr>
              <tr>
                <td class="px-4 py-3 font-semibold">Headless / Linux / Docker</td>
                <td class="px-4 py-3 text-emerald-300">Native (Best for servers)</td>
                <td class="px-4 py-3 text-slate-400">Limited (via lms CLI)</td>
              </tr>
              <tr>
                <td class="px-4 py-3 font-semibold">Quantization &amp; Layer Control</td>
                <td class="px-4 py-3">Modelfile / Env vars</td>
                <td class="px-4 py-3 text-sky-300">Visual GPU offload sliders</td>
              </tr>
              <tr>
                <td class="px-4 py-3 font-semibold">License</td>
                <td class="px-4 py-3 text-emerald-300">MIT Open Source</td>
                <td class="px-4 py-3 text-slate-400">Proprietary (Free for personal/work)</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- INTERNAL LINKS TO 2026 GOLDEN MATRIX -->
      <div class="pt-2 border-t border-slate-800 flex flex-wrap items-center justify-between gap-3 text-xs">
        <span class="text-slate-400 font-semibold">Test 2026 models before downloading:</span>
        <div class="flex flex-wrap gap-3">
          <a href="/can/rtx-4060-8gb-run-qwen-3-5-9b/" class="text-emerald-400 hover:underline">RTX 4060 8GB + Qwen 3.5 9B →</a>
          <a href="/can/macbook-16gb-run-gemma-4-12b/" class="text-emerald-400 hover:underline">MacBook 16GB + Gemma 4 12B →</a>
          <a href="/can/rtx-3090-24gb-run-qwen-3-6-35b-a3b/" class="text-emerald-400 hover:underline">RTX 3090 + Qwen 3.6 35B MoE →</a>
          <a href="/vram/8gb/" class="text-sky-400 hover:underline">Best 8GB VRAM Models →</a>
        </div>
      </div>

      <script is:inline>
        const ovlData = {
          coding: {
            winner: "Winner: Ollama (CLI & Daemon)",
            cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
            overhead: "Idle RAM: ~100 MB · Port: 11434",
            reason: "Ollama runs as a lightweight background service (~100 MB idle RAM) with native OpenAI-compatible APIs, Docker support, and seamless integration with Aider, Continue.dev, and Open WebUI.",
            cmd: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b"
          },
          vram8: {
            winner: "Winner: Ollama (Lower Overhead)",
            cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
            overhead: "Saves ~400–500 MB RAM/VRAM vs Electron GUI",
            reason: "On 8GB GPUs or 8GB MacBooks, every 500 MB counts. Skipping LM Studio's Electron UI prevents unnecessary memory pressure and keeps 7B–9B Q4_K_M models safely out of PCIe/SSD swap.",
            cmd: "OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:7b"
          },
          mac: {
            winner: "Tie: LM Studio (MLX GUI) or mlx-lm",
            cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-sky-400 text-slate-950",
            overhead: "Apple Silicon MLX: 1.5x–2.5x faster than GGUF",
            reason: "LM Studio makes searching and running Apple MLX 4-bit models effortless via GUI, while Ollama now supports :mlx tags. For maximum raw speed on MacBook 8GB/16GB, native MLX beats standard GGUF.",
            cmd: "ollama run gemma4:12b-mlx"
          },
          gui: {
            winner: "Winner: LM Studio (All-in-One Desktop App)",
            cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-sky-400 text-slate-950",
            overhead: "Visual GGUF/MLX Search · Port: 1234",
            reason: "LM Studio gives you a polished desktop chat UI, Hugging Face model search with instant compatibility badges, and visual sliders for GPU layer offloading and context length without touching a terminal.",
            cmd: "lms server start --port 1234 # OpenAI API at http://localhost:1234/v1"
          }
        };

        const tabs = document.querySelectorAll(".ovl-tab");
        const elW = document.getElementById("ovl-winner");
        const elO = document.getElementById("ovl-overhead");
        const elR = document.getElementById("ovl-reason");
        const elC = document.getElementById("ovl-cmd");
        const elBtn = document.getElementById("ovl-copy-btn");

        tabs.forEach((t) => {
          t.addEventListener("click", () => {
            const key = t.getAttribute("data-mode");
            const d = ovlData[key];
            if (!d) return;
            tabs.forEach((x) => {
              x.classList.remove("bg-emerald-500", "text-slate-950", "font-bold");
              x.classList.add("bg-slate-800", "text-slate-300", "font-semibold");
            });
            t.classList.remove("bg-slate-800", "text-slate-300", "font-semibold");
            t.classList.add("bg-emerald-500", "text-slate-950", "font-bold");
            if (elW) { elW.textContent = d.winner; elW.className = d.cls; }
            if (elO) elO.textContent = d.overhead;
            if (elR) elR.textContent = d.reason;
            if (elC) elC.textContent = d.cmd;
            if (elBtn) elBtn.setAttribute("data-copy", d.cmd);
          });
        });

        if (elBtn) {
          elBtn.addEventListener("click", async () => {
            try {
              await navigator.clipboard.writeText(elBtn.getAttribute("data-copy") || "");
              elBtn.textContent = "Copied ✓";
              setTimeout(() => { elBtn.textContent = "Copy"; }, 1500);
            } catch {}
          });
        }
      </script>
    </section>
  )}
'''
    idx = txt.rfind(anchor)
    txt = txt[:idx] + block + "\n  " + txt[idx:]
    target.write_text(txt, encoding="utf-8")
    print("[OK] Injected 2026 Interactive Ollama vs LM Studio Block into src/pages/compare/[slug].astro.")

apply_v5 = pathlib.Path("scripts/apply_can_v5.py")
if apply_v5.exists():
    res = subprocess.run(["python3", str(apply_v5)], check=False)
    sys.exit(res.returncode)
else:
    res = subprocess.run(["npm", "run", "build"], check=False)
    sys.exit(res.returncode)
