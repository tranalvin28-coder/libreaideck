import pathlib

g_file = pathlib.Path("src/data/guides2026.ts")
g_code = g_file.read_text(encoding="utf-8")

assert "how-much-disk-space-does-ollama-take" not in g_code, "Da co bai huong dan nay roi"
anchor = "];\n\nGUIDES_2026.push(...ERROR_GUIDES_2026);"
assert anchor in g_code, "Khong tim thay diem ket mang GUIDES_2026"

new_guide = ''',
  {
    slug: "how-much-disk-space-does-ollama-take",
    title: "How Much Disk Space Does Ollama Take? (App + Model Sizes 2026)",
    metaTitle: "How Much Space Does Ollama Take? Disk & Model Sizes (2026)",
    metaDesc: "Ollama takes ~1.5–4.5 GB for the app plus 2–40 GB per GGUF model. See exact SSD sizes by model, storage folders, and how to move OLLAMA_MODELS.",
    badge: "Storage & Setup · Ollama",
    readTime: "4 min read",
    summary: "The base Ollama application takes ~1.5 GB on Linux, ~1.8 GB on macOS, and ~4.2 GB on Windows (including bundled CUDA/ROCm libraries). However, downloaded GGUF weights add 2 GB to 40+ GB per model—meaning a realistic local AI setup needs 30 GB to 100 GB of free NVMe SSD space.",
    quickFixCmd: "ollama list && du -sh ~/.ollama/models",
    sections: [
      {
        heading: "1. Base App Size vs. Downloaded Model Weights",
        body: "Ollama separates its runtime binary from model weights stored as SHA-256 blobs. While the installer itself is relatively small, keeping 3 to 5 models for coding, reasoning, and vision quickly consumes 30–60 GB on your primary OS drive.",
        bullets: [
          "Ollama Runtime Binary: ~1.5 GB (Linux), ~1.8 GB (macOS), ~4.2 GB (Windows with NVIDIA CUDA libraries).",
          "3B–4B Models (Llama 3.2 3B, Qwen 2.5 3B Q4_K_M): ~2.0–2.6 GB per model.",
          "7B–9B Models (Qwen 3.5 9B, Llama 3.1 8B, DeepSeek-R1 8B Q4_K_M): ~4.9–5.8 GB per model.",
          "12B–14B Models (Gemma 4 12B, DeepSeek-R1 14B Q4_K_M): ~8.1–9.5 GB per model.",
          "32B–35B Models (Qwen 3.6 35B-A3B, Qwen 2.5 Coder 32B Q4_K_M): ~19.5–22.0 GB per model.",
          "70B Models (Llama 3.3 70B Q4_K_M): ~40–43 GB per model."
        ]
      },
      {
        heading: "2. Default Ollama Model Storage Folders by OS",
        body: "If your C: drive or MacBook internal SSD is filling up, check these default directories where Ollama stores downloaded GGUF blobs and manifests:",
        bullets: [
          "Windows: C:\\Users\\<username>\\.ollama\\models",
          "macOS: ~/.ollama/models (inside your user Home folder)",
          "Linux (systemd service): /usr/share/ollama/.ollama/models (or ~/.ollama/models for manual user runs)"
        ]
      },
      {
        heading: "3. Move Ollama Models to a Secondary SSD (OLLAMA_MODELS)",
        body: "You do not need to reinstall Ollama to free up space on your boot drive. Move the existing models folder to a secondary NVMe drive and set the OLLAMA_MODELS environment variable, then restart Ollama.",
        code: "# Windows (PowerShell - set permanent user variable):\n[System.Environment]::SetEnvironmentVariable('OLLAMA_MODELS', 'D:\\OllamaModels', 'User')\n\n# macOS / Linux (add to ~/.zshrc or ~/.bashrc):\nexport OLLAMA_MODELS=\"/Volumes/ExternalSSD/ollama-models\""
      },
      {
        heading: "4. Clean Up Unused Models & Half-Downloaded Blobs",
        body: "Interrupted `ollama pull` downloads can leave partial files inside `~/.ollama/models/blobs/`, and old quantizations stay on disk until explicitly removed. Always use `ollama rm` instead of deleting individual blob files manually.",
        code: "# List installed models with exact GB sizes:\nollama list\n\n# Remove an unused model cleanly:\nollama rm deepseek-r1:14b"
      }
    ],
    relatedLinks: [
      { label: "Live Hugging Face GGUF Size & VRAM Calculator", href: "/vram-calculator/" },
      { label: "Run Any Hugging Face GGUF in Ollama", href: "/guides/run-hugging-face-gguf-in-ollama/" },
      { label: "Does Ollama Work Offline? RAM & Setup Guide", href: "/tool/ollama/" }
    ]
  }
];

GUIDES_2026.push(...ERROR_GUIDES_2026);'''

g_file.write_text(g_code.replace(anchor, new_guide, 1), encoding="utf-8")

# Gan link tu trang chu index.astro
idx_file = pathlib.Path("src/pages/index.astro")
idx_code = idx_file.read_text(encoding="utf-8")
old_link = '''      <a href="/what-ai-can-an-rtx-5060-run-locally/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        RTX 5060 8GB Guide
      </a>'''
new_link = '''      <a href="/what-ai-can-an-rtx-5060-run-locally/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        RTX 5060 8GB Guide
      </a>
      <a href="/guides/how-much-disk-space-does-ollama-take/" class="px-2.5 py-1 rounded-md bg-slate-900/80 border border-slate-800 hover:border-slate-600 text-slate-200 transition">
        Ollama Disk Space Guide
      </a>'''
assert old_link in idx_code, "Khong tim thay diem chen tren index.astro"
idx_file.write_text(idx_code.replace(old_link, new_link, 1), encoding="utf-8")
print("Da them bai Ollama Disk Space vao guides2026.ts va gan link trang chu.")
