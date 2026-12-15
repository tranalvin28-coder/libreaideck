#!/usr/bin/env python3
import pathlib, subprocess, sys

target = pathlib.Path("src/pages/compare/[slug].astro")
if not target.exists():
    print("[ERR] src/pages/compare/[slug].astro not found!")
    sys.exit(1)

txt = target.read_text(encoding="utf-8")

MARKER = "<!-- 2026_COMPARE_TOP3_INTERACTIVE -->"
if MARKER in txt:
    print("[OK] 2026 Top-3 Compare Interactive Block already present in src/pages/compare/[slug].astro.")
else:
    anchor = "</main>"
    if anchor not in txt:
        print(f"[ERR] Could not find anchor: {anchor}")
        sys.exit(1)

    block = r'''<!-- 2026_COMPARE_TOP3_INTERACTIVE -->
  {["comfyui-vs-automatic1111-stable-diffusion-webui", "vllm-vs-ollama", "open-webui-vs-librechat"].includes(pair.slug) && (
    <section
      id="cmp-top3-box"
      data-slug={pair.slug}
      class="mt-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-6"
    >
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
            Updated Dec 2026 · Interactive Decision Tool
          </span>
          <h2 class="text-xl md:text-2xl font-extrabold text-white">
            {pair.slug === "comfyui-vs-automatic1111-stable-diffusion-webui"
              ? "ComfyUI vs Automatic1111: Which One Fits Your GPU & Workflow?"
              : pair.slug === "vllm-vs-ollama"
                ? "vLLM vs Ollama: Local Dev vs Production Throughput Picker"
                : "Open WebUI vs LibreChat: Best Self-Hosted AI Frontend Picker"}
          </h2>
          <p class="text-sm text-slate-300 mt-1">
            Select your hardware or deployment goal below for an instant verdict, VRAM/RAM overhead comparison, and copy-paste launch command.
          </p>
        </div>
        <a href="/can-i-run-it/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
          Check Your VRAM Limit →
        </a>
      </div>

      <!-- INTERACTIVE WORKFLOW PICKER -->
      <div class="space-y-3">
        <div class="flex flex-wrap gap-2" id="cmp3-tabs"></div>

        <div class="rounded-xl border border-slate-800 bg-slate-950/90 p-4 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span id="cmp3-winner" class="px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950"></span>
            <span id="cmp3-meta" class="text-xs font-mono text-slate-400"></span>
          </div>
          <p id="cmp3-reason" class="text-sm text-slate-300 leading-relaxed"></p>
          <div>
            <div class="flex items-center justify-between mb-1">
              <span class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Recommended Launch / Setup Command:</span>
              <button type="button" id="cmp3-copy-btn" class="text-[11px] font-mono px-2.5 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-emerald-300 border border-slate-700 cursor-pointer" data-copy="">
                Copy
              </button>
            </div>
            <code id="cmp3-cmd" class="block bg-slate-900 border border-slate-800 rounded-lg px-3 py-2 text-xs font-mono text-emerald-300 overflow-x-auto"></code>
          </div>
        </div>
      </div>

      <!-- 2026 TECHNICAL BENCHMARK TABLE -->
      <div>
        <h3 class="text-lg font-bold text-white mb-3">2026 Technical Benchmark Comparison</h3>
        <div class="overflow-x-auto rounded-xl border border-slate-800 bg-slate-950/70">
          <table class="w-full text-left text-xs sm:text-sm">
            <thead class="bg-slate-900 text-xs uppercase text-slate-400 border-b border-slate-800">
              <tr id="cmp3-thead"></tr>
            </thead>
            <tbody id="cmp3-tbody" class="divide-y divide-slate-800/80 text-slate-200"></tbody>
          </table>
        </div>
      </div>

      <!-- INTERNAL LINKS TO 2026 GOLDEN MATRIX -->
      <div class="pt-2 border-t border-slate-800 flex flex-wrap items-center justify-between gap-3 text-xs">
        <span class="text-slate-400 font-semibold">Test 2026 models on your hardware before installing:</span>
        <div class="flex flex-wrap gap-3">
          <a href="/vram/8gb/" class="text-emerald-400 hover:underline">Best 8GB VRAM Models →</a>
          <a href="/vram/12gb/" class="text-emerald-400 hover:underline">Best 12GB VRAM Models →</a>
          <a href="/can/rtx-3060-12gb-run-flux-1-dev/" class="text-sky-400 hover:underline">RTX 3060 12GB + FLUX.1 Dev →</a>
          <a href="/can/rtx-4060-8gb-run-qwen-3-5-9b/" class="text-sky-400 hover:underline">RTX 4060 8GB + Qwen 3.5 9B →</a>
        </div>
      </div>

      <script is:inline>
        (function () {
          const box = document.getElementById("cmp-top3-box");
          if (!box) return;
          const slug = box.getAttribute("data-slug");

          const CONFIGS = {
            "comfyui-vs-automatic1111-stable-diffusion-webui": {
              cols: ["Metric", "ComfyUI", "Automatic1111"],
              rows: [
                ["2026 Model Support (FLUX.1 / Wan 2.2)", "Day-0 Native Support", "Legacy / Slow Updates"],
                ["8GB VRAM Efficiency", "Excellent (Smart Offload)", "Heavy (Frequent OOM on FLUX)"],
                ["Speed on RTX 3060 / 4060", "15%–35% Faster Graph", "Baseline PyTorch"],
                ["Learning Curve", "Node Graph (Steeper)", "Form UI (Beginner-Friendly)"],
                ["Reproducibility & Pipelines", "JSON Workflow in PNG", "Manual Prompt/Extension Copy"]
              ],
              tabs: [
                {
                  label: "8GB–12GB VRAM (FLUX.1 / Wan 2.2)",
                  winner: "Winner: ComfyUI",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
                  meta: "Saves 1.5–3 GB VRAM via smart offloading",
                  reason: "ComfyUI is mandatory for 2026 models like FLUX.1 GGUF and Wan 2.2 video on 8GB–12GB GPUs. Its lazy memory manager automatically offloads T5-XXL encoders to system RAM without crashing.",
                  cmd: "python main.py --lowvram --preview-method auto"
                },
                {
                  label: "SD 1.5 / SDXL Classic Prompting",
                  winner: "Winner: Automatic1111 (or Forge)",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-sky-400 text-slate-950",
                  meta: "Zero node wiring · Familiar sliders",
                  reason: "If you only generate SD 1.5 or SDXL images with LoRAs and ControlNet and hate node graphs, Automatic1111's classic form layout is faster to pick up on day one.",
                  cmd: "./webui.sh --xformers --medvram-sdxl"
                },
                {
                  label: "Batch Production & Automation",
                  winner: "Winner: ComfyUI (API + Workflows)",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
                  meta: "Headless JSON API · Zero UI overhead",
                  reason: "ComfyUI executes only changed nodes in a pipeline and exports clean JSON workflows that can be triggered headlessly from Python, n8n, or batch scripts.",
                  cmd: "python main.py --listen 0.0.0.0 --port 8188"
                }
              ]
            },
            "vllm-vs-ollama": {
              cols: ["Metric", "vLLM", "Ollama"],
              rows: [
                ["Primary Use Case", "Multi-User Production API", "Single-User Local Dev / Desktop"],
                ["Concurrent Throughput (10+ reqs)", "5x–15x Higher (PagedAttention)", "Sequential / Limited Batching"],
                ["OS & Apple Silicon Support", "Linux + NVIDIA CUDA Focus", "macOS (Metal/MLX), Windows, Linux"],
                ["Quantization Format", "AWQ / GPTQ / FP8 / FP16", "GGUF (Q4_K_M) + MLX"],
                ["Setup Time", "10–15 mins (Python/Docker)", "30 seconds (1-line CLI)"]
              ],
              tabs: [
                {
                  label: "Single-User Laptop / Desktop (8GB–24GB)",
                  winner: "Winner: Ollama",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
                  meta: "~100 MB idle RAM · Works on Mac & Windows",
                  reason: "For solo coding, chat, and testing 2026 models like Qwen 3.5 9B or Gemma 4 12B, Ollama installs in seconds, handles GGUF/MLX automatically, and unloads models from VRAM when idle.",
                  cmd: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b"
                },
                {
                  label: "Team / Production API (Multi-User)",
                  winner: "Winner: vLLM (PagedAttention)",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-sky-400 text-slate-950",
                  meta: "Continuous Batching · High tok/s under load",
                  reason: "When serving 5–50+ concurrent users on Linux with RTX 3090/4090 or A100/H100 GPUs, vLLM's PagedAttention and continuous batching crush Ollama's throughput.",
                  cmd: "vllm serve Qwen/Qwen3.5-9B-Instruct --enable-prefix-caching --port 8000"
                },
                {
                  label: "8GB–12GB Consumer GPU (Tight VRAM)",
                  winner: "Winner: Ollama (GGUF Q4_K_M)",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
                  meta: "Graceful CPU/RAM offload if OOM",
                  reason: "vLLM pre-allocates ~90% of GPU VRAM upfront and crashes if a model exceeds VRAM. Ollama supports partial CPU offloading so you can still test larger models safely.",
                  cmd: "ollama run gemma4:12b"
                }
              ]
            },
            "open-webui-vs-librechat": {
              cols: ["Metric", "Open WebUI", "LibreChat"],
              rows: [
                ["Best Backend Pairing", "Ollama / Local OpenAI APIs", "Multi-Provider (OpenAI, Claude, Local)"],
                ["Built-in RAG & Docs", "Native (Zero-Config Vector DB)", "Requires RAG API Container"],
                ["Database Stack", "SQLite (Lightweight, 1 Container)", "MongoDB + Meilisearch (Heavier)"],
                ["Multi-User & Enterprise Auth", "RBAC, LDAP, OAuth", "Strong Multi-User + Token Budgets"],
                ["Resource Footprint", "~250–400 MB RAM", "~600 MB–1.2 GB RAM (Full Stack)"]
              ],
              tabs: [
                {
                  label: "100% Local Ollama Homelab",
                  winner: "Winner: Open WebUI",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-emerald-500 text-slate-950",
                  meta: "1 Docker container · Auto-detects Ollama",
                  reason: "Open WebUI is built specifically for Ollama: it pulls models from the UI, includes built-in document RAG without extra databases, and runs cleanly on low-RAM machines.",
                  cmd: "docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main"
                },
                {
                  label: "Hybrid Cloud + Local Team Portal",
                  winner: "Winner: LibreChat",
                  cls: "px-2.5 py-1 rounded-full text-xs font-extrabold uppercase bg-sky-400 text-slate-950",
                  meta: "Unified billing/presets for OpenAI, Claude & Ollama",
                  reason: "If your team mixes cloud APIs (Claude, GPT, Gemini) with local Ollama/vLLM endpoints and needs per-user token limits, presets, and search via Meilisearch, LibreChat excels.",
                  cmd: "git clone https://github.com/danny-avila/LibreChat.git && cd LibreChat && docker compose up -d"
                }
              ]
            }
          };

          const cfg = CONFIGS[slug];
          if (!cfg) return;

          const thead = document.getElementById("cmp3-thead");
          const tbody = document.getElementById("cmp3-tbody");
          if (thead) {
            thead.innerHTML = cfg.cols.map((c, i) => `<th class="px-4 py-3 ${i === 1 ? 'text-emerald-300' : i === 2 ? 'text-sky-300' : ''}">${c}</th>`).join("");
          }
          if (tbody) {
            tbody.innerHTML = cfg.rows.map((r) => `<tr><td class="px-4 py-3 font-semibold">${r[0]}</td><td class="px-4 py-3">${r[1]}</td><td class="px-4 py-3">${r[2]}</td></tr>`).join("");
          }

          const tabsWrap = document.getElementById("cmp3-tabs");
          const elW = document.getElementById("cmp3-winner");
          const elM = document.getElementById("cmp3-meta");
          const elR = document.getElementById("cmp3-reason");
          const elC = document.getElementById("cmp3-cmd");
          const elBtn = document.getElementById("cmp3-copy-btn");

          function selectTab(idx) {
            const t = cfg.tabs[idx];
            if (!t) return;
            document.querySelectorAll(".cmp3-tab").forEach((b, i) => {
              if (i === idx) {
                b.className = "cmp3-tab px-3 py-1.5 rounded-lg text-xs font-bold bg-emerald-500 text-slate-950 cursor-pointer";
              } else {
                b.className = "cmp3-tab px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-300 hover:text-white cursor-pointer";
              }
            });
            if (elW) { elW.textContent = t.winner; elW.className = t.cls; }
            if (elM) elM.textContent = t.meta;
            if (elR) elR.textContent = t.reason;
            if (elC) elC.textContent = t.cmd;
            if (elBtn) elBtn.setAttribute("data-copy", t.cmd);
          }

          if (tabsWrap) {
            tabsWrap.innerHTML = cfg.tabs.map((t, i) => `<button type="button" class="cmp3-tab" data-idx="${i}">${t.label}</button>`).join("");
            tabsWrap.querySelectorAll(".cmp3-tab").forEach((b) => {
              b.addEventListener("click", () => selectTab(parseInt(b.getAttribute("data-idx") || "0", 10)));
            });
            selectTab(0);
          }

          if (elBtn) {
            elBtn.addEventListener("click", async () => {
              try {
                await navigator.clipboard.writeText(elBtn.getAttribute("data-copy") || "");
                elBtn.textContent = "Copied ✓";
                setTimeout(() => { elBtn.textContent = "Copy"; }, 1500);
              } catch {}
            });
          }
        })();
      </script>
    </section>
  )}
'''
    idx = txt.rfind(anchor)
    txt = txt[:idx] + block + "\n  " + txt[idx:]
    target.write_text(txt, encoding="utf-8")
    print("[OK] Injected 2026 Top-3 Compare Interactive Block into src/pages/compare/[slug].astro.")

apply_v5 = pathlib.Path("scripts/apply_can_v5.py")
if apply_v5.exists():
    res = subprocess.run(["python3", str(apply_v5)], check=False)
    sys.exit(res.returncode)
else:
    res = subprocess.run(["npm", "run", "build"], check=False)
    sys.exit(res.returncode)
