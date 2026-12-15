import pathlib
import shutil

# 1. Nang cap /best-offline-ai-for-4gb-vram/
p4 = pathlib.Path("src/pages/best-offline-ai-for-4gb-vram.astro")
shutil.copy2(p4, str(p4) + ".bak")
t4 = p4.read_text(encoding="utf-8")

t4 = t4.replace(
    'title="Best Offline AI for 4GB VRAM (2026): LLMs & Image Tools"',
    'title="Best Offline AI for 4GB VRAM (2026): Qwen 3.5, Gemma 4 & Local Models"',
)
t4 = t4.replace(
    'description="Curated open-source LLMs, image generators, speech-to-text engines, and coding copilots that run locally on 0GB to 4GB VRAM without cloud subscriptions."',
    'description="Tested 2026 local AI models for 4GB VRAM GPUs and 8GB Macs: Qwen 3.5 4B (2.55 GB), Gemma 4 E2B, Whisper.cpp, and quantized tools that run without OOM."',
)

block_4gb = """    </header>

    <section class="mb-10 rounded-2xl border border-emerald-800/50 bg-slate-900/80 p-5">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <h2 class="text-base sm:text-lg font-bold text-white">Verified 2026 GGUF Models for 4GB VRAM &amp; 8GB Macs</h2>
        <a href="/vram-requirements/" class="text-xs text-emerald-400 hover:underline">Full 42-model VRAM matrix →</a>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
        <a href="/vram-requirements/qwen-3-5-4b/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3.5 transition">
          <div class="font-bold text-white text-sm mb-1">Qwen 3.5 4B Instruct</div>
          <div class="text-emerald-400 font-mono mb-1">2.55 GiB (Q4_K_M) • 256K ctx</div>
          <div class="text-slate-400">Fits 4GB GPUs and 8GB MacBook Air cleanly for chat &amp; coding.</div>
        </a>
        <a href="/vram-requirements/gemma-4-e2b/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3.5 transition">
          <div class="font-bold text-white text-sm mb-1">Gemma 4 E2B Multimodal</div>
          <div class="text-emerald-400 font-mono mb-1">~2.1 GiB GGUF • 2.3B active</div>
          <div class="text-slate-400">Edge multimodal assistant built for entry-level 4GB laptop GPUs.</div>
        </a>
        <a href="/can/macbook-air-8gb-run-qwen-3-5-4b/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3.5 transition">
          <div class="font-bold text-white text-sm mb-1">8GB Mac &amp; CPU Benchmark</div>
          <div class="text-cyan-400 font-mono mb-1">~35–48 tok/s on Apple Silicon</div>
          <div class="text-slate-400">Check exact context limits and MLX commands for 8GB machines.</div>
        </a>
      </div>
    </section>"""

if "Verified 2026 GGUF Models for 4GB VRAM" not in t4:
    t4 = t4.replace("    </header>", block_4gb, 1)
p4.write_text(t4, encoding="utf-8")

# 2. Nang cap /best-offline-ai-for-rtx-3060-12gb/
p3060 = pathlib.Path("src/pages/best-offline-ai-for-rtx-3060-12gb.astro")
shutil.copy2(p3060, str(p3060) + ".bak")
t3060 = p3060.read_text(encoding="utf-8")

t3060 = t3060.replace(
    "const title = 'Best Offline AI Tools for RTX 3060 12GB (2026 Guide)';",
    "const title = 'Best Offline AI for RTX 3060 12GB (2026): Qwen 3.5, Gemma 4 & FLUX';",
)
t3060 = t3060.replace(
    "const description = `${compatibleTools.length} offline, open-source AI tools that fit the RTX 3060 12GB: 12GB-only models, SDXL/FLUX image pipelines and quantized LLMs.`;",
    "const description = `${compatibleTools.length} tested offline AI tools & 2026 GGUF models for RTX 3060 12GB: Qwen 3.5 9B, Qwen3-VL 8B, Gemma 4 12B, FLUX.1 & Wan 2.2 with exact VRAM budgets.`;",
)

anchor_3060 = "down to zero-VRAM CPU utilities.\n    </p>"
block_3060 = """down to zero-VRAM CPU utilities.
    </p>

    <div class="mt-6 rounded-2xl border border-emerald-800/50 bg-slate-900/80 p-5">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <h2 class="text-base sm:text-lg font-bold text-white">2026 GGUF &amp; Image Models Tested on RTX 3060 12GB</h2>
        <a href="/gpu/rtx-3060-12gb/" class="text-xs text-emerald-400 hover:underline">Full RTX 3060 12GB compatibility matrix →</a>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
        <a href="/can/rtx-3060-12gb-run-qwen-3-5-9b/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3 transition">
          <div class="font-bold text-white mb-1">Qwen 3.5 9B (Q4/Q8)</div>
          <div class="text-emerald-400 font-mono">~6.4 GB • ~52 tok/s</div>
          <div class="text-slate-400 mt-1">Runs at Q8_0 or 32K context inside 12GB VRAM.</div>
        </a>
        <a href="/vram-requirements/qwen-3-vl-8b/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3 transition">
          <div class="font-bold text-white mb-1">Qwen3-VL 8B Vision</div>
          <div class="text-emerald-400 font-mono">4.68 GiB + mmproj</div>
          <div class="text-slate-400 mt-1">Native OCR &amp; screenshot reasoning without offload.</div>
        </a>
        <a href="/vram-requirements/ornith-1-5-9b/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3 transition">
          <div class="font-bold text-white mb-1">Ornith 1.5 9B</div>
          <div class="text-emerald-400 font-mono">5.38 GiB (Q4_K_M)</div>
          <div class="text-slate-400 mt-1">Fits Q5_K_M + 16K context cleanly on 12GB.</div>
        </a>
        <a href="/vram-requirements/qwen-image-2-1-turbo/" class="rounded-xl bg-slate-950/90 border border-slate-800 hover:border-emerald-500/60 p-3 transition">
          <div class="font-bold text-white mb-1">Qwen-Image 2.1 Turbo</div>
          <div class="text-emerald-400 font-mono">3.91 GiB DiT Q4</div>
          <div class="text-slate-400 mt-1">Fast local image generation with text encoder headroom.</div>
        </a>
      </div>
    </div>"""

if "2026 GGUF &amp; Image Models Tested on RTX 3060 12GB" not in t3060 and anchor_3060 in t3060:
    t3060 = t3060.replace(anchor_3060, block_3060, 1)
p3060.write_text(t3060, encoding="utf-8")
print("Da cap nhat Title + Internal Links cho 4gb-vram va rtx-3060-12gb")
