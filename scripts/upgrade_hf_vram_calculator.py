import pathlib

TARGET = pathlib.Path("src/pages/vram-calculator.astro")

NEW_PAGE = """---
import BaseLayout from "../layouts/BaseLayout.astro";

const title = "Hugging Face GGUF & LLM VRAM Calculator (2026) | LibreAIDeck";
const description = "Paste any Hugging Face GGUF repo URL or select a 1B–200B model to inspect exact file sizes, calculate GPU VRAM + KV Cache, and get copy-paste llama.cpp / Ollama commands.";
---

<BaseLayout title={title} description={description}>
  <main class="max-w-5xl mx-auto px-4 py-10 text-slate-200 space-y-10">
    <header class="space-y-3">
      <div class="flex flex-wrap items-center gap-2 text-xs font-mono">
        <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-emerald-300">Live Hugging Face GGUF Inspector</span>
        <span class="px-2.5 py-0.5 rounded-full bg-slate-800 border border-slate-700 text-slate-300">GGUF · MLX · KV Cache Q8_0/Q4_0</span>
      </div>
      <h1 class="text-3xl md:text-4xl font-extrabold text-white tracking-tight">
        Hugging Face GGUF &amp; LLM VRAM Calculator
      </h1>
      <p class="text-slate-300 text-base max-w-3xl leading-relaxed">
        Paste any <strong>Hugging Face GGUF repository URL</strong> to read real shard sizes and MoE metadata directly, or adjust parameters below to check GPU fit, KV Cache overhead, and estimated <strong>tokens/sec</strong>.
      </p>
    </header>

    <section class="rounded-2xl border border-sky-500/40 bg-slate-900/90 p-5 md:p-6 shadow-xl space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-2">
        <label for="hf-repo-input" class="text-xs uppercase tracking-wider text-sky-300 font-bold">
          Inspect Any Hugging Face GGUF Repo (Live API)
        </label>
        <div class="flex flex-wrap items-center gap-1.5 text-[11px] text-slate-400">
          <span>Try:</span>
          <button type="button" class="hf-sample px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-sky-300 font-mono cursor-pointer" data-repo="unsloth/Qwen3.8-27B-GGUF">Qwen3.8-27B</button>
          <button type="button" class="hf-sample px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-sky-300 font-mono cursor-pointer" data-repo="unsloth/Qwen4-35B-A3B-GGUF">Qwen4-35B-A3B</button>
          <button type="button" class="hf-sample px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-sky-300 font-mono cursor-pointer" data-repo="unsloth/Qwen3.5-4B-GGUF">Qwen3.5-4B</button>
        </div>
      </div>

      <div class="flex flex-col sm:flex-row gap-2.5">
        <input
          id="hf-repo-input"
          type="text"
          placeholder="https://huggingface.co/unsloth/Qwen3.8-27B-GGUF or owner/repo"
          class="flex-1 bg-slate-950 border border-slate-700 focus:border-sky-400 focus:outline-none rounded-xl px-3.5 py-2.5 text-sm font-mono text-white placeholder:text-slate-500"
        />
        <button
          type="button"
          id="hf-fetch-btn"
          class="px-5 py-2.5 rounded-xl bg-sky-500 hover:bg-sky-400 text-slate-950 font-bold text-sm transition cursor-pointer shrink-0"
        >
          Inspect GGUF Repo
        </button>
      </div>

      <div id="hf-status" class="hidden text-xs font-mono"></div>

      <div id="hf-result-box" class="hidden rounded-xl border border-slate-800 bg-slate-950/90 p-4 space-y-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div>
            <div class="text-xs text-slate-400">Loaded Hugging Face Repository</div>
            <a id="hf-repo-link" href="https://huggingface.co" target="_blank" rel="noopener" class="text-sm font-bold font-mono text-sky-300 hover:underline"></a>
          </div>
          <div id="hf-meta-badges" class="flex flex-wrap gap-1.5 text-[11px] font-mono"></div>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 items-center">
          <label class="block">
            <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1">Select Exact GGUF Quantization File from Repo</span>
            <select id="hf-quant-select" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-xs font-mono text-white"></select>
          </label>
          <div class="text-xs text-slate-400 leading-relaxed">
            Using <strong class="text-emerald-300">exact GGUF byte size</strong> from Hugging Face (multi-part shards summed automatically) instead of parameter estimates.
          </div>
        </div>
      </div>
    </section>

    <section class="space-y-2">
      <div class="text-xs uppercase tracking-wider text-slate-400 font-semibold">Or Quick-Select 2026 Model Presets:</div>
      <div class="flex flex-wrap gap-2" id="vc-presets">
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="4" data-active="4" data-kv="0.045" data-cmd="qwen3.5:4b">Qwen 3.5 4B</button>
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="9" data-active="9" data-kv="0.055" data-cmd="qwen3.5:9b">Qwen 3.5 9B</button>
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="12" data-active="12" data-kv="0.075" data-cmd="gemma4:12b">Gemma 4 12B</button>
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="27" data-active="27" data-kv="0.10" data-cmd="qwen3.8:27b">Qwen 3.8 27B</button>
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="35" data-active="3" data-kv="0.065" data-cmd="qwen3.6:35b-a3b">Qwen 3.6 35B-A3B (MoE)</button>
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="57" data-active="3" data-kv="0.025" data-cmd="qwen4:35b-a3b">Qwen4 35B-A3B (MoE)</button>
        <button type="button" class="vc-preset px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 border border-slate-700 hover:border-emerald-400 text-slate-200 cursor-pointer" data-params="70" data-active="70" data-kv="0.16" data-cmd="llama3.3:70b">Llama 3.3 70B</button>
      </div>
    </section>

    <section class="rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-xl space-y-6">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
          <span class="flex items-center justify-between text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">
            <span>Total Parameters (B)</span>
            <span id="vc-params-lbl" class="text-emerald-300 font-mono">9B</span>
          </span>
          <input id="vc-params" type="range" min="1" max="200" step="1" value="9" class="w-full accent-emerald-500" />
          <div class="flex justify-between text-[10px] text-slate-500 font-mono mt-1"><span>1B</span><span>35B</span><span>70B</span><span>200B</span></div>
        </label>

        <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
          <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">Weight Quantization (GGUF/MLX)</span>
          <select id="vc-quant" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white">
            <option value="0.35">IQ2_XS / Q2_K (~2.8 bpw · Lossy)</option>
            <option value="0.46">IQ3_M / Q3_K_M (~3.7 bpw · Tight)</option>
            <option value="0.54">IQ4_XS (~4.3 bpw · Budget Sweet Spot)</option>
            <option value="0.61" selected>Q4_K_M (~4.85 bpw · Recommended)</option>
            <option value="0.72">Q5_K_M (~5.7 bpw · High Accuracy)</option>
            <option value="0.83">Q6_K (~6.6 bpw · Near Lossless)</option>
            <option value="1.07">Q8_0 (~8.5 bpw · Reference)</option>
            <option value="2.00">FP16 / BF16 (16 bpw · Full Precision)</option>
          </select>
        </label>

        <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
          <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">Context Length (Tokens)</span>
          <select id="vc-ctx" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white">
            <option value="4">4,096 (4K · Short Chat)</option>
            <option value="8" selected>8,192 (8K · Standard)</option>
            <option value="16">16,384 (16K · Coding / Docs)</option>
            <option value="32">32,768 (32K · Long Repo / RAG)</option>
            <option value="64">65,536 (64K · Heavy Context)</option>
            <option value="128">131,072 (128K · Extreme)</option>
          </select>
        </label>

        <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
          <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">KV Cache Precision</span>
          <select id="vc-kvtype" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white">
            <option value="1.0">FP16 (Default · Highest VRAM)</option>
            <option value="0.52" selected>Q8_0 (Flash Attention · ~48% Smaller)</option>
            <option value="0.28">Q4_0 (Ultra-Long Context · ~72% Smaller)</option>
          </select>
        </label>

        <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5 md:col-span-2">
          <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">Your Target GPU / Apple Silicon Mac</span>
          <select id="vc-gpu" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white">
            <option value="3.6|192|cuda|RTX+3060+12GB+GPU">4GB Laptop GPU (GTX 1650 / RTX 3050 · 3.6 GB usable · 192 GB/s)</option>
            <option value="5.4|224|cuda|RTX+3060+12GB+GPU">6GB GPU (RTX 3060 Laptop / RTX 2060 · 5.4 GB usable · 224 GB/s)</option>
            <option value="7.4|272|cuda|RTX+3060+12GB+GPU" selected>RTX 4060 8GB (7.4 GB usable · 272 GB/s)</option>
            <option value="7.4|448|cuda|RTX+5060+Ti+16GB+GPU">RTX 5060 8GB GDDR7 (7.4 GB usable · 448 GB/s)</option>
            <option value="11.3|360|cuda|RTX+4060+Ti+16GB+GPU">RTX 3060 12GB (11.3 GB usable · 360 GB/s)</option>
            <option value="11.3|504|cuda|RTX+4070+12GB+GPU">RTX 4070 12GB (11.3 GB usable · 504 GB/s)</option>
            <option value="15.2|288|cuda|RTX+4060+Ti+16GB+GPU">RTX 4060 Ti 16GB (15.2 GB usable · 288 GB/s)</option>
            <option value="15.2|672|cuda|RTX+5070+Ti+16GB+GPU">RTX 5070 Ti / 4080 16GB (15.2 GB usable · 672 GB/s)</option>
            <option value="23.0|936|cuda|RTX+3090+24GB+GPU">RTX 3090 24GB (23.0 GB usable · 936 GB/s)</option>
            <option value="23.0|1008|cuda|RTX+4090+24GB+GPU">RTX 4090 24GB (23.0 GB usable · 1,008 GB/s)</option>
            <option value="31.0|1792|cuda|RTX+5090+32GB+GPU">RTX 5090 32GB (31.0 GB usable · 1,792 GB/s)</option>
            <option value="5.5|100|mlx|MacBook+Air+16GB+M3">MacBook Air 8GB Unified (5.5 GB usable · 100 GB/s)</option>
            <option value="12.0|150|mlx|MacBook+Pro+24GB+M4">MacBook 16GB M2/M3/M4 (12.0 GB usable · 150 GB/s)</option>
            <option value="24.0|273|mlx|MacBook+Pro+M4+Pro+24GB">MacBook Pro 32GB M-Pro (24.0 GB usable · 273 GB/s)</option>
            <option value="48.0|400|mlx|Mac+Studio+64GB">Mac Studio 64GB M-Max (48.0 GB usable · 400 GB/s)</option>
          </select>
        </label>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div class="rounded-xl border border-slate-800 bg-slate-950/90 p-4">
          <div class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Total VRAM Needed</div>
          <div id="vc-total" class="text-2xl font-extrabold text-white mt-1">6.5 GB</div>
          <div id="vc-breakdown" class="text-[11px] text-slate-400 mt-1 font-mono">Weights 5.5 + KV 0.2 + OS 0.8</div>
        </div>
        <div class="rounded-xl border border-slate-800 bg-slate-950/90 p-4">
          <div class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Fit Verdict</div>
          <div id="vc-verdict" class="text-xl font-extrabold text-emerald-400 mt-1">100% GPU Fit</div>
          <div id="vc-headroom" class="text-[11px] text-slate-400 mt-1">+0.9 GB headroom</div>
        </div>
        <div class="rounded-xl border border-slate-800 bg-slate-950/90 p-4">
          <div class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Est. Generation Speed</div>
          <div id="vc-speed" class="text-2xl font-extrabold text-sky-300 mt-1">~37 tok/s</div>
          <div id="vc-speed-note" class="text-[11px] text-slate-400 mt-1">Memory-bandwidth bound</div>
        </div>
        <div class="rounded-xl border border-slate-800 bg-slate-950/90 p-4">
          <div class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Recommended GGUF</div>
          <div id="vc-gguf" class="text-xl font-extrabold text-emerald-300 mt-1">Q4_K_M</div>
          <div id="vc-gguf-note" class="text-[11px] text-slate-400 mt-1">Fits without CPU offload</div>
        </div>
      </div>

      <div class="rounded-xl border border-slate-800 bg-slate-950/90 p-4 space-y-2">
        <div class="flex items-center justify-between gap-2">
          <span class="text-xs font-semibold text-slate-300">Optimized Launch Command for Your Selection:</span>
          <button type="button" id="vc-copy" class="text-xs font-mono px-3 py-1 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-bold cursor-pointer">Copy Command</button>
        </div>
        <code id="vc-cmd" class="block bg-slate-900 border border-slate-800 rounded-lg px-3 py-2.5 text-xs font-mono text-emerald-300 overflow-x-auto">
          OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b
        </code>
      </div>

      <div id="vc-action-bar" class="rounded-xl border border-indigo-500/30 bg-indigo-950/20 p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="space-y-1">
          <div id="vc-action-title" class="text-sm font-bold text-white">Need More VRAM or Faster Batch Inference?</div>
          <p id="vc-action-desc" class="text-xs text-slate-300">Spin up a pre-configured cloud GPU by the minute on RunPod or compare local GPU upgrades.</p>
        </div>
        <div class="flex flex-wrap gap-2 shrink-0">
          <a id="vc-runpod-btn" href="https://runpod.io?ref=xhjwok0s" target="_blank" rel="nofollow sponsored noopener" class="px-4 py-2 rounded-lg text-xs font-bold bg-indigo-600 hover:bg-indigo-500 text-white transition">
            Rent RTX 4090 on RunPod →
          </a>
          <a id="vc-amazon-btn" href="https://www.amazon.com/s?k=RTX+4060+Ti+16GB+GPU&tag=libreaideck-20" target="_blank" rel="nofollow sponsored noopener" class="px-4 py-2 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-amber-300 border border-slate-700 transition">
            Check Upgrade Prices on Amazon →
          </a>
        </div>
      </div>
    </section>

    <section class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div class="rounded-2xl border border-slate-800 bg-slate-900/60 p-5 space-y-3">
        <h2 class="text-lg font-bold text-white">How Local LLM VRAM Is Calculated</h2>
        <p class="text-sm text-slate-300 leading-relaxed">
          Total GPU memory is never just the file size on Hugging Face. A realistic 2026 budget adds three components:
        </p>
        <ul class="list-disc list-inside text-sm text-slate-300 space-y-1.5">
          <li><strong>Model Weights:</strong> Exact GGUF file size (or Parameters × bits-per-weight ÷ 8; Q4_K_M averages ~4.85 bpw).</li>
          <li><strong>KV Cache:</strong> Grows linearly with context length. Enabling <code class="text-emerald-300">OLLAMA_KV_CACHE_TYPE=q8_0</code> cuts KV memory nearly in half with negligible quality loss.</li>
          <li><strong>Runtime Overhead:</strong> ~0.5–0.8 GB for CUDA/Metal compute buffers and display output.</li>
        </ul>
      </div>

      <div class="rounded-2xl border border-slate-800 bg-slate-900/60 p-5 space-y-3">
        <h2 class="text-lg font-bold text-white">Browse Verified GPU Guides &amp; Fixes</h2>
        <div class="grid grid-cols-2 gap-2.5 text-xs">
          <a href="/vram/8gb/" class="rounded-lg border border-slate-800 bg-slate-950/70 hover:border-emerald-500/50 p-3 text-emerald-300 font-semibold">8GB VRAM Models →</a>
          <a href="/vram/12gb/" class="rounded-lg border border-slate-800 bg-slate-950/70 hover:border-emerald-500/50 p-3 text-emerald-300 font-semibold">12GB VRAM Models →</a>
          <a href="/vram/16gb/" class="rounded-lg border border-slate-800 bg-slate-950/70 hover:border-emerald-500/50 p-3 text-emerald-300 font-semibold">16GB VRAM Models →</a>
          <a href="/vram/24gb/" class="rounded-lg border border-slate-800 bg-slate-950/70 hover:border-emerald-500/50 p-3 text-emerald-300 font-semibold">24GB VRAM Models →</a>
          <a href="/can/" class="rounded-lg border border-slate-800 bg-slate-950/70 hover:border-sky-500/50 p-3 text-sky-300 font-semibold">GPU × Model Matrix →</a>
          <a href="/guides/" class="rounded-lg border border-slate-800 bg-slate-950/70 hover:border-sky-500/50 p-3 text-sky-300 font-semibold">OOM &amp; Speed Guides →</a>
        </div>
      </div>
    </section>

    <script is:inline>
      (function () {
        const hfInput = document.getElementById("hf-repo-input");
        const hfBtn = document.getElementById("hf-fetch-btn");
        const hfStatus = document.getElementById("hf-status");
        const hfResultBox = document.getElementById("hf-result-box");
        const hfRepoLink = document.getElementById("hf-repo-link");
        const hfMetaBadges = document.getElementById("hf-meta-badges");
        const hfQuantSelect = document.getElementById("hf-quant-select");

        const elParams = document.getElementById("vc-params");
        const elParamsLbl = document.getElementById("vc-params-lbl");
        const elQuant = document.getElementById("vc-quant");
        const elCtx = document.getElementById("vc-ctx");
        const elKvType = document.getElementById("vc-kvtype");
        const elGpu = document.getElementById("vc-gpu");

        const outTotal = document.getElementById("vc-total");
        const outBreak = document.getElementById("vc-breakdown");
        const outVerdict = document.getElementById("vc-verdict");
        const outHeadroom = document.getElementById("vc-headroom");
        const outSpeed = document.getElementById("vc-speed");
        const outSpeedNote = document.getElementById("vc-speed-note");
        const outGguf = document.getElementById("vc-gguf");
        const outGgufNote = document.getElementById("vc-gguf-note");
        const outCmd = document.getElementById("vc-cmd");
        const btnCopy = document.getElementById("vc-copy");

        const actTitle = document.getElementById("vc-action-title");
        const actDesc = document.getElementById("vc-action-desc");
        const runpodBtn = document.getElementById("vc-runpod-btn");
        const amazonBtn = document.getElementById("vc-amazon-btn");

        let activeParams = 9;
        let kvPer1k = 0.055;
        let modelTag = "qwen3.5:9b";
        let hfRepoId = null;
        let hfQuants = [];
        let exactWeightsGb = null;
        let selectedHfQuantLabel = null;

        function parseRepoId(raw) {
          let s = (raw || "").trim();
          s = s.replace(/^https?:\/\/(www\.)?huggingface\.co\//i, "");
          s = s.split("?")[0].split("#")[0];
          const parts = s.split("/").filter(Boolean);
          if (parts.length >= 2) return parts[0] + "/" + parts[1];
          return null;
        }

        function extractQuantLabel(baseName) {
          const m = baseName.match(/((?:UD-)?(?:IQ[1-4]_[A-Z0-9]+|Q[2-8]_[0-9A-Z_]+|BF16|F16|F32|MXFP4_MOE))/i);
          return m ? m[1].toUpperCase() : baseName.replace(/\.gguf$/i, "");
        }

        function clearHfMode() {
          hfRepoId = null;
          hfQuants = [];
          exactWeightsGb = null;
          selectedHfQuantLabel = null;
          if (hfResultBox) hfResultBox.classList.add("hidden");
        }

        async function inspectHfRepo(rawInput) {
          const repoId = parseRepoId(rawInput);
          if (!repoId) {
            hfStatus.textContent = "Enter a valid Hugging Face URL or owner/repo (e.g. unsloth/Qwen3.8-27B-GGUF).";
            hfStatus.className = "text-xs font-mono text-rose-400";
            hfStatus.classList.remove("hidden");
            return;
          }

          hfBtn.disabled = true;
          hfBtn.textContent = "Fetching HF API...";
          hfStatus.textContent = `Querying huggingface.co/api/models/${repoId}...`;
          hfStatus.className = "text-xs font-mono text-sky-300";
          hfStatus.classList.remove("hidden");

          try {
            const res = await fetch(`https://huggingface.co/api/models/${repoId}?blobs=true`);
            if (!res.ok) throw new Error(`HTTP ${res.status} — repository not found or gated.`);
            const data = await res.json();

            const siblings = Array.isArray(data.siblings) ? data.siblings : [];
            const grouped = new Map();
            for (const f of siblings) {
              const fn = f.rfilename || "";
              if (!fn.toLowerCase().endsWith(".gguf")) continue;
              if (/mmproj/i.test(fn)) continue;
              const size = Number(f.size || 0);
              if (size <= 0) continue;
              const base = fn.split("/").pop().replace(/-\d{5}-of-\d{5}(?=\.gguf$)/i, "");
              const label = extractQuantLabel(base);
              const prev = grouped.get(label) || { label, bytes: 0, shards: 0 };
              prev.bytes += size;
              prev.shards += 1;
              grouped.set(label, prev);
            }

            const list = Array.from(grouped.values())
              .map((x) => ({ ...x, gib: +(x.bytes / (1024 ** 3)).toFixed(2) }))
              .sort((a, b) => a.gib - b.gib);

            if (list.length === 0) {
              throw new Error("No .gguf files found in this repo. Try a *-GGUF repository (e.g. unsloth/...-GGUF).");
            }

            const gguf = data.gguf || {};
            let totalB = gguf.total ? Number(gguf.total) / 1e9 : 0;
            if (!totalB && data.safetensors && data.safetensors.total) {
              totalB = Number(data.safetensors.total) / 1e9;
            }
            if (!totalB) {
              const mParam = repoId.match(/(\d+(?:\.\d+)?)\s*[bB](?![a-zA-Z])/);
              totalB = mParam ? parseFloat(mParam[1]) : Math.max(1, Math.round(list[0].gib / 0.58));
            }
            totalB = Math.max(1, Math.round(totalB * 10) / 10);

            let actB = totalB;
            const expCount = Number(gguf.expert_count || 0);
            const expUsed = Number(gguf.expert_used_count || 0);
            const moeMatch = repoId.match(/-A(\d+(?:\.\d+)?)B/i);
            if (expCount > 1 && expUsed >= 1) {
              actB = Math.max(1.5, Math.round(totalB * (expUsed / expCount) * 1.25 * 10) / 10);
            } else if (moeMatch) {
              actB = parseFloat(moeMatch[1]);
            }

            const ctxLen = Number(gguf.context_length || 32768);
            const archName = gguf.architecture || "gguf";

            hfRepoId = repoId;
            hfQuants = list;
            activeParams = actB;
            kvPer1k = actB < totalB ? 0.045 : Math.max(0.03, Math.min(0.18, totalB * 0.0042));
            elParams.value = String(Math.min(200, Math.round(totalB)));

            hfRepoLink.textContent = repoId;
            hfRepoLink.href = `https://huggingface.co/${repoId}`;
            hfMetaBadges.innerHTML = [
              `<span class="px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-emerald-300">${totalB}B total</span>`,
              actB < totalB ? `<span class="px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-amber-300">MoE · ~${actB}B active</span>` : "",
              `<span class="px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-300">${Math.round(ctxLen / 1024)}K native ctx</span>`,
              `<span class="px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-slate-400">${archName}</span>`,
            ].filter(Boolean).join("");

            hfQuantSelect.innerHTML = list
              .map((q, idx) => `<option value="${idx}">${q.label} — ${q.gib} GiB${q.shards > 1 ? ` (${q.shards} shards)` : ""}</option>`)
              .join("");

            const defaultIdx = list.findIndex((q) => q.label.includes("Q4_K_M"));
            const pickIdx = defaultIdx >= 0 ? defaultIdx : Math.floor(list.length / 2);
            hfQuantSelect.value = String(pickIdx);
            exactWeightsGb = list[pickIdx].gib;
            selectedHfQuantLabel = list[pickIdx].label;

            hfStatus.classList.add("hidden");
            hfResultBox.classList.remove("hidden");
            compute();
          } catch (err) {
            hfStatus.textContent = `Could not inspect repo: ${err.message || err}`;
            hfStatus.className = "text-xs font-mono text-rose-400";
            hfStatus.classList.remove("hidden");
          } finally {
            hfBtn.disabled = false;
            hfBtn.textContent = "Inspect GGUF Repo";
          }
        }

        function compute() {
          const totalP = parseFloat(elParams.value || "9");
          if (elParamsLbl) elParamsLbl.textContent = totalP + "B";
          const bpwFactor = parseFloat(elQuant.value || "0.61");
          const ctxK = parseFloat(elCtx.value || "8");
          const kvMult = parseFloat(elKvType.value || "0.52");
          const [usableStr, bwStr, arch, upgradeQuery] = (elGpu.value || "7.4|272|cuda|RTX+3060+12GB+GPU").split("|");
          const usable = parseFloat(usableStr);
          const bw = parseFloat(bwStr);

          const weightsGb = exactWeightsGb !== null ? exactWeightsGb : totalP * bpwFactor;
          const kvGb = ctxK * kvPer1k * kvMult;
          const overheadGb = arch === "mlx" ? 0.5 : 0.8;
          const totalGb = weightsGb + kvGb + overheadGb;
          const diff = usable - totalGb;

          const effectiveBpw = exactWeightsGb !== null ? Math.max(0.25, exactWeightsGb / Math.max(1, totalP)) : bpwFactor;
          const activeReadGb = Math.max(0.5, activeParams * effectiveBpw);
          let tps = (bw * 0.72) / activeReadGb;

          let verdict = "100% GPU Fit";
          let vCls = "text-xl font-extrabold text-emerald-400 mt-1";
          let headTxt = "+" + diff.toFixed(1) + " GB headroom";
          let speedNote = arch === "mlx" ? "Apple Unified Memory (MLX)" : "100% GPU bandwidth";

          if (diff < 0 && diff >= -2.5) {
            verdict = "Tight / Partial Offload";
            vCls = "text-xl font-extrabold text-amber-400 mt-1";
            headTxt = diff.toFixed(1) + " GB over usable VRAM";
            tps = tps * 0.32;
            speedNote = "PCIe / RAM offload penalty";
          } else if (diff < -2.5) {
            verdict = "OOM (Needs Smaller Quant)";
            vCls = "text-xl font-extrabold text-rose-400 mt-1";
            headTxt = diff.toFixed(1) + " GB short of usable VRAM";
            tps = Math.max(1.5, tps * 0.12);
            speedNote = "Heavy CPU/RAM spill";
          }

          let rec = "Too Large";
          let recNote = "Drop quant size or rent cloud GPU";
          if (hfQuants.length > 0) {
            for (let i = hfQuants.length - 1; i >= 0; i--) {
              if (hfQuants[i].gib + kvGb + overheadGb <= usable) {
                rec = hfQuants[i].label;
                recNote = `${hfQuants[i].gib} GiB fits 100% in VRAM`;
                break;
              }
            }
          } else {
            const quants = [
              { name: "Q8_0", f: 1.07 },
              { name: "Q6_K", f: 0.83 },
              { name: "Q5_K_M", f: 0.72 },
              { name: "Q4_K_M", f: 0.61 },
              { name: "IQ4_XS", f: 0.54 },
              { name: "IQ3_M", f: 0.46 },
              { name: "IQ2_XS", f: 0.35 }
            ];
            for (const q of quants) {
              if (totalP * q.f + kvGb + overheadGb <= usable) {
                rec = q.name;
                recNote = "Best quality that stays 100% in VRAM";
                break;
              }
            }
          }

          if (outTotal) outTotal.textContent = totalGb.toFixed(1) + " GB";
          if (outBreak) outBreak.textContent = `${exactWeightsGb !== null ? "Exact GGUF" : "Weights"} ${weightsGb.toFixed(1)} + KV ${kvGb.toFixed(1)} + OS ${overheadGb.toFixed(1)}`;
          if (outVerdict) { outVerdict.textContent = verdict; outVerdict.className = vCls; }
          if (outHeadroom) outHeadroom.textContent = headTxt;
          if (outSpeed) outSpeed.textContent = "~" + Math.max(1, Math.round(tps)) + " tok/s";
          if (outSpeedNote) outSpeedNote.textContent = speedNote;
          if (outGguf) outGguf.textContent = rec;
          if (outGgufNote) outGgufNote.textContent = recNote;

          const kvFlag = kvMult <= 0.3 ? "q4_0" : kvMult <= 0.6 ? "q8_0" : "f16";
          const ctxTokens = Math.round(ctxK * 1024);
          let cmd = `OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=${kvFlag} ollama run ${modelTag}`;
          if (hfRepoId && selectedHfQuantLabel) {
            cmd = `llama-cli -hf ${hfRepoId}:${selectedHfQuantLabel} -c ${ctxTokens} -ngl 99 -fa on -ctk ${kvFlag} -ctv ${kvFlag}`;
          }
          if (outCmd) outCmd.textContent = cmd;

          const cloudTier = totalGb <= 22 ? "RTX 4090 (24GB)" : totalGb <= 44 ? "RTX A6000 / L40S (48GB)" : "NVIDIA A100 (80GB)";
          if (runpodBtn) runpodBtn.textContent = `Rent ${cloudTier} on RunPod →`;
          if (amazonBtn) {
            const amzQ = totalGb > 22 ? "RTX+4090+24GB+GPU" : (upgradeQuery || "RTX+4060+Ti+16GB+GPU");
            amazonBtn.href = `https://www.amazon.com/s?k=${amzQ}&tag=libreaideck-20`;
          }
          if (actTitle && actDesc) {
            if (diff < 0) {
              actTitle.textContent = `Exceeds Your GPU by ${Math.abs(diff).toFixed(1)} GB — Avoid Slow RAM Offload`;
              actDesc.textContent = `Rent a ${cloudTier} on RunPod by the minute for instant full-speed inference, or check higher-VRAM GPU prices.`;
            } else {
              actTitle.textContent = `Fits Your GPU Cleanly (+${diff.toFixed(1)} GB Headroom)`;
              actDesc.textContent = `Run locally with zero API fees, or launch a ${cloudTier} cloud instance on RunPod when you need heavy batch throughput.`;
            }
          }
        }

        if (hfBtn && hfInput) {
          hfBtn.addEventListener("click", () => inspectHfRepo(hfInput.value));
          hfInput.addEventListener("keydown", (e) => {
            if (e.key === "Enter") {
              e.preventDefault();
              inspectHfRepo(hfInput.value);
            }
          });
        }

        document.querySelectorAll(".hf-sample").forEach((btn) => {
          btn.addEventListener("click", () => {
            const repo = btn.getAttribute("data-repo") || "";
            if (hfInput) hfInput.value = `https://huggingface.co/${repo}`;
            inspectHfRepo(repo);
          });
        });

        if (hfQuantSelect) {
          hfQuantSelect.addEventListener("change", () => {
            const idx = parseInt(hfQuantSelect.value || "0", 10);
            if (hfQuants[idx]) {
              exactWeightsGb = hfQuants[idx].gib;
              selectedHfQuantLabel = hfQuants[idx].label;
              compute();
            }
          });
        }

        elParams.addEventListener("input", () => {
          clearHfMode();
          const v = parseFloat(elParams.value || "9");
          activeParams = v;
          kvPer1k = Math.max(0.03, v * 0.006);
          modelTag = `custom-${v}b:q4_k_m`;
          compute();
        });

        elQuant.addEventListener("change", () => {
          if (exactWeightsGb !== null) clearHfMode();
          compute();
        });

        [elCtx, elKvType, elGpu].forEach((el) => el.addEventListener("change", compute));

        document.querySelectorAll(".vc-preset").forEach((btn) => {
          btn.addEventListener("click", () => {
            clearHfMode();
            const p = parseFloat(btn.getAttribute("data-params") || "9");
            activeParams = parseFloat(btn.getAttribute("data-active") || String(p));
            kvPer1k = parseFloat(btn.getAttribute("data-kv") || "0.06");
            modelTag = btn.getAttribute("data-cmd") || "qwen3.5:9b";
            elParams.value = String(p);
            compute();
          });
        });

        if (btnCopy) {
          btnCopy.addEventListener("click", async () => {
            try {
              await navigator.clipboard.writeText(outCmd?.textContent?.trim() || "");
              btnCopy.textContent = "Copied ✓";
              setTimeout(() => { btnCopy.textContent = "Copy Command"; }, 1500);
            } catch {}
          });
        }

        compute();
      })();
    </script>
  </main>
</BaseLayout>
"""

TARGET.write_text(NEW_PAGE, encoding="utf-8")
print("Da nang cap /vram-calculator/ voi tinh nang Live Hugging Face GGUF Inspector")
