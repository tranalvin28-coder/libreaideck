import pathlib

hw_file = pathlib.Path("src/data/hardwareComparisons2026.ts")
hw_code = hw_file.read_text(encoding="utf-8")

assert "rtx-3060-12gb-vs-rtx-4060-8gb" not in hw_code, "Da co bai so sanh nay roi"
assert hw_code.rstrip().endswith("];"), "Khong tim thay diem ket mang HARDWARE_COMPARISONS_2026"

new_entries = ''',
  {
    slug: "rtx-3060-12gb-vs-rtx-4060-8gb",
    category: "nvidia",
    title: "RTX 3060 12GB vs RTX 4060 8GB for Local AI (2026 Benchmark)",
    metaTitle: "RTX 3060 12GB vs RTX 4060 8GB for Local AI (2026)",
    metaDesc: "12GB VRAM (360 GB/s) vs 8GB VRAM (272 GB/s): See why the RTX 3060 12GB runs 14B LLMs & FLUX without OOM while the RTX 4060 8GB hits a 7.4 GB memory wall.",
    leftName: "RTX 3060 12GB",
    rightName: "RTX 4060 8GB",
    verdictBadge: "Local AI Winner: RTX 3060 12GB (+4GB VRAM & +32% Bandwidth)",
    verdictText: "For gaming, the RTX 4060 8GB is newer and more power-efficient. For local AI, the older RTX 3060 12GB wins decisively: it pairs 50% more VRAM (~11.1 GB vs ~7.4 GB usable) with a wider 192-bit bus (360 GB/s vs 272 GB/s), letting you run 12B–14B LLMs and quantized FLUX.1 Dev completely inside VRAM without PCIe offload lag.",
    specs: [
      { metric: "VRAM Capacity & Bus", left: "12 GB GDDR6 (192-bit)", right: "8 GB GDDR6 (128-bit)", edge: "left" },
      { metric: "Memory Bandwidth", left: "360 GB/s (+32.4%)", right: "272 GB/s", edge: "left" },
      { metric: "Usable VRAM Ceiling", left: "~11.1 GB", right: "~7.4 GB", edge: "left" },
      { metric: "Qwen 3.5 9B (Q4_K_M, 8K ctx)", left: "~46–54 tok/s (32K ctx fits)", right: "~38–44 tok/s (tight at 16K)", edge: "left" },
      { metric: "DeepSeek-R1 14B (Q4_K_M)", left: "~26–31 tok/s (100% GPU)", right: "~6–9 tok/s (RAM spill)", edge: "left" },
      { metric: "FLUX.1 Dev (Q4 / NF4 1024px)", left: "~28–35 sec (fits in VRAM)", right: "~65–95 sec (heavy offload)", edge: "left" },
      { metric: "Typical TDP / Power Draw", left: "170W (550W PSU)", right: "115W (450W PSU)", edge: "right" },
      { metric: "Typical Street Price (2026)", left: "~$260–$290", right: "~$285–$310", edge: "left" }
    ],
    scenarios: [
      {
        label: "Running 12B–14B Coding & Reasoning LLMs",
        winner: "RTX 3060 12GB",
        summary: "DeepSeek-R1 14B and Qwen 2.5 14B require ~9.2–10.2 GB at Q4_K_M. They load cleanly into the 3060 12GB at full speed, whereas the 4060 8GB spills layers over PCIe and drops by 4x.",
        command: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run deepseek-r1:14b"
      },
      {
        label: "ComfyUI Image & Short Local Video (Wan 2.2)",
        winner: "RTX 3060 12GB",
        summary: "12GB holds SDXL + ControlNet or quantized FLUX.1 checkpoints without aggressive T5 CPU offloading, and cuts out-of-memory crashes during Wan 2.1/2.2 480p clips.",
        command: "python main.py --normalvram --preview-method auto"
      },
      {
        label: "Small Form Factor / Low-Wattage 8B Build",
        winner: "RTX 4060 8GB",
        summary: "If your workstation has a 400W–450W PSU or single-fan ITX chassis and you only run 7B–9B models plus Whisper STT, the 115W RTX 4060 runs cooler and quieter.",
        command: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b"
      }
    ],
    deepDiveSections: [
      {
        heading: "Why Memory Bandwidth & 12GB Capacity Beat Ada Architecture Under $300",
        paragraphs: [
          "Autoregressive LLM generation is bottlenecked by how fast the GPU reads model weights from VRAM into compute cores, not raw FP32 gaming shaders. Because NVIDIA narrowed the RTX 4060 to a 128-bit memory bus (272 GB/s), the wider 192-bit RTX 3060 12GB (360 GB/s) actually generates tokens faster on identical 8B–9B models.",
          "More importantly, the 4 GB capacity gap separates two completely different model tiers: 8GB stops at 9B models, while 12GB unlocks 14B reasoning models, 32K context windows, and reliable ComfyUI multi-node workflows."
        ]
      },
      {
        heading: "When You Should Skip Both Cards",
        paragraphs: [
          "If your budget stretches to ~$380–$430, stepping up to an RTX 5060 Ti 16GB or used RTX 4060 Ti 16GB removes the 12GB ceiling and lets you run 20B–24B models and faster FP4/FP8 diffusion workflows."
        ]
      }
    ],
    faqs: [
      {
        q: "Is the RTX 3060 12GB still worth buying for local AI in 2026?",
        a: "Yes—under $300, the RTX 3060 12GB remains the highest VRAM-per-dollar CUDA GPU available new. Its 12GB buffer and 360 GB/s bandwidth outperform 8GB cards across 14B LLMs, FLUX.1, and local video tools."
      },
      {
        q: "Does the RTX 4060 8GB have any advantage for AI?",
        a: "The RTX 4060 supports native FP8 hardware acceleration and draws only 115W, which helps in compact SFF PCs running 7B–9B models, though 8GB VRAM remains its hard ceiling."
      }
    ],
    amazonLeft: "https://www.amazon.com/s?k=RTX+3060+12GB+graphics+card&tag=libreaideck-20",
    amazonRight: "https://www.amazon.com/s?k=RTX+4060+8GB+graphics+card&tag=libreaideck-20",
    relatedLinks: [
      { label: "Best Offline AI for RTX 3060 12GB", href: "/best-offline-ai-for-rtx-3060-12gb/" },
      { label: "Best 8GB VRAM AI Tools (2026)", href: "/vram/8gb/" },
      { label: "Live GGUF VRAM Calculator", href: "/vram-calculator/" }
    ]
  },
  {
    slug: "rtx-4060-ti-16gb-vs-rtx-4070-12gb",
    category: "nvidia",
    title: "RTX 4060 Ti 16GB vs RTX 4070 12GB for Local AI & FLUX (2026)",
    metaTitle: "RTX 4060 Ti 16GB vs RTX 4070 12GB for Local AI (2026)",
    metaDesc: "16GB VRAM (288 GB/s) vs 12GB GDDR6X (504 GB/s): Compare 14B–20B LLM fit, FLUX.1 Dev render speed, and local video workflows before buying in 2026.",
    leftName: "RTX 4060 Ti 16GB",
    rightName: "RTX 4070 12GB",
    verdictBadge: "Split Decision: 16GB Fits Bigger Models · 4070 Runs 75% Faster",
    verdictText: "This matchup is a pure capacity-versus-speed trade-off. The RTX 4070 12GB packs 504 GB/s GDDR6X bandwidth (+75% faster than the 4060 Ti's 288 GB/s), making 8B–14B LLMs and SDXL feel noticeably snappier. However, once a model crosses ~11.2 GB—such as 20B–24B LLMs, full FLUX.1 Dev + ControlNet, or Wan 2.2 video—the 12GB card hits OOM while the 4060 Ti 16GB keeps running.",
    specs: [
      { metric: "VRAM Capacity & Type", left: "16 GB GDDR6 (128-bit)", right: "12 GB GDDR6X (192-bit)", edge: "left" },
      { metric: "Memory Bandwidth", left: "288 GB/s", right: "504 GB/s (+75.0%)", edge: "right" },
      { metric: "Usable VRAM Ceiling", left: "~15.2 GB", right: "~11.2 GB", edge: "left" },
      { metric: "DeepSeek-R1 14B (Q4_K_M)", left: "~24–28 tok/s", right: "~42–48 tok/s", edge: "right" },
      { metric: "GPT-OSS-20B / 22B–24B (Q4)", left: "~17–21 tok/s (100% VRAM)", right: "~4–6 tok/s (CPU offload)", edge: "left" },
      { metric: "FLUX.1 Dev (1024px, 20 steps)", left: "~24–30 sec (fits cleanly)", right: "~15–19 sec (tight headroom)", edge: "right" },
      { metric: "Typical TDP / Power Draw", left: "165W (550W PSU)", right: "200W (650W PSU)", edge: "left" },
      { metric: "Typical Street Price (2026)", left: "~$360–$420", right: "~$450–$510", edge: "left" }
    ],
    scenarios: [
      {
        label: "20B+ LLMs, Long RAG Context & Local Video",
        winner: "RTX 4060 Ti 16GB",
        summary: "Models like GPT-OSS-20B, Gemma 4 26B (Q3/IQ4), and Wan 2.2 video pipelines require 12.5–14.8 GB. The 16GB frame buffer avoids PCIe bottlenecks completely.",
        command: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run gpt-oss:20b"
      },
      {
        label: "Fast 14B Coding Agent (OpenCode / Cline) & SDXL",
        winner: "RTX 4070 12GB",
        summary: "If your daily stack stays under 11 GB (Qwen 2.5 Coder 14B, DeepSeek-R1 14B, SDXL), the 4070's 504 GB/s GDDR6X cuts prompt latency and token wait times nearly in half.",
        command: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen2.5-coder:14b"
      },
      {
        label: "Buying New at ~$429–$549 in 2026",
        winner: "Consider RTX 5060 Ti 16GB or 5070 Ti 16GB",
        summary: "Check current pricing on the RTX 5060 Ti 16GB (448 GB/s GDDR7): it gives you both 16GB capacity and near-4070 bandwidth in one card.",
        command: "nvidia-smi"
      }
    ],
    deepDiveSections: [
      {
        heading: "How the 12GB vs 16GB Threshold Plays Out in Real Workflows",
        paragraphs: [
          "In 2026, 12GB is the comfortable sweet spot for 14B quantized LLMs at 8K context, whereas 16GB is the entry ticket for 20B–24B models, 32K coding contexts, and multi-adapter ComfyUI graphs without constant model unloading.",
          "If you hate waiting on slow token streams and stick to 8B–14B models, the RTX 4070 12GB feels dramatically faster. If you experiment with newly released 20B+ open-weight checkpoints or video diffusion, 16GB saves you from daily out-of-memory troubleshooting."
        ]
      }
    ],
    faqs: [
      {
        q: "Which is better for ComfyUI and FLUX.1: RTX 4060 Ti 16GB or RTX 4070 12GB?",
        a: "The RTX 4070 12GB renders each step ~40% faster using quantized NF4/FP8 checkpoints, while the RTX 4060 Ti 16GB handles heavier ControlNet + LoRA + upscaler chains without running out of memory."
      },
      {
        q: "Can either card run 32B LLMs without offloading?",
        a: "Not at standard Q4_K_M (~19–20 GB). Both cards require aggressive IQ3 quantization or partial CPU RAM offloading for 32B models; full 32B Q4 performance starts at 24GB VRAM (such as a used RTX 3090)."
      }
    ],
    amazonLeft: "https://www.amazon.com/s?k=RTX+4060+Ti+16GB&tag=libreaideck-20",
    amazonRight: "https://www.amazon.com/s?k=RTX+4070+12GB&tag=libreaideck-20",
    relatedLinks: [
      { label: "RTX 5060 Ti 16GB vs RTX 4060 Ti 16GB", href: "/hardware/rtx-5060-ti-16gb-vs-rtx-4060-ti-16gb/" },
      { label: "Best 16GB VRAM AI Models (2026)", href: "/vram/16gb/" },
      { label: "Fix CUDA OOM in ComfyUI & Ollama", href: "/guides/fix-cuda-out-of-memory-comfyui-ollama/" }
    ]
  }
];'''

idx = hw_code.rfind("];")
hw_code = hw_code[:idx].rstrip() + new_entries + "\n"
hw_file.write_text(hw_code, encoding="utf-8")
print("Da them 2 bai so sanh GPU vao src/data/hardwareComparisons2026.ts")

# 2. Gan internal link tu trang chu src/pages/index.astro
index_file = pathlib.Path("src/pages/index.astro")
index_code = index_file.read_text(encoding="utf-8")

anchor = '''    {paidTools.length > 0 && (
      <div class="mt-3 flex flex-wrap items-center gap-2 text-xs">
        <span class="text-slate-400 font-medium mr-1">Replace paid apps:</span>
        {paidTools.slice(0, 12).map((app) => (
          <a href={"/alternatives/" + toSlug(app) + "/"} class="px-2.5 py-1 rounded-md bg-slate-900/70 border border-slate-800/80 hover:border-slate-600 text-slate-300 transition">
            {app}
          </a>
        ))}
      </div>
    )}'''

hub_links = '''    {paidTools.length > 0 && (
      <div class="mt-3 flex flex-wrap items-center gap-2 text-xs">
        <span class="text-slate-400 font-medium mr-1">Replace paid apps:</span>
        {paidTools.slice(0, 12).map((app) => (
          <a href={"/alternatives/" + toSlug(app) + "/"} class="px-2.5 py-1 rounded-md bg-slate-900/70 border border-slate-800/80 hover:border-slate-600 text-slate-300 transition">
            {app}
          </a>
        ))}
        <a href="/alternatives/" class="px-2.5 py-1 rounded-md bg-slate-900 border border-slate-700 hover:border-emerald-500/50 text-emerald-300 font-medium transition">
          All Alternatives →
        </a>
      </div>
    )}

    <div class="mt-3 flex flex-wrap items-center gap-2 text-xs">
      <span class="text-slate-400 font-medium mr-1">Calculators &amp; buying guides:</span>
      <a href="/vram-calculator/" class="px-2.5 py-1 rounded-md bg-emerald-500/10 border border-emerald-500/35 hover:border-emerald-400 text-emerald-300 font-semibold transition">
        HF GGUF VRAM Calculator
      </a>
      <a href="/hardware/rtx-3060-12gb-vs-rtx-4060-8gb/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        RTX 3060 12GB vs 4060 8GB
      </a>
      <a href="/hardware/rtx-4060-ti-16gb-vs-rtx-4070-12gb/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        RTX 4060 Ti 16GB vs 4070 12GB
      </a>
      <a href="/hardware/mac-mini-m4-16gb-vs-24gb-local-ai/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        Mac Mini M4 16GB vs 24GB
      </a>
      <a href="/hardware/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-sky-300 transition">
        All GPU Comparisons
      </a>
      <a href="/guides/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        OOM &amp; Speed Fix Guides
      </a>
      <a href="/local-ai-pc-builder/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        Local AI PC Builder
      </a>
    </div>'''

assert anchor in index_code, "Khong tim thay diem chen tren src/pages/index.astro"
assert "/hardware/rtx-3060-12gb-vs-rtx-4060-8gb/" not in index_code, "Da gan internal link tren index.astro roi"
index_file.write_text(index_code.replace(anchor, hub_links, 1), encoding="utf-8")
print("Da gan internal link tu trang chu src/pages/index.astro")
