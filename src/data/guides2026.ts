import { ERROR_GUIDES_2026 } from "./guidesErrors2026";
export interface GuideSection {
  heading: string;
  body: string;
  code?: string;
  bullets?: string[];
}

export interface GuideEntry {
  slug: string;
  title: string;
  metaTitle: string;
  metaDesc: string;
  badge: string;
  readTime: string;
  summary: string;
  quickFixCmd: string;
  sections: GuideSection[];
  relatedLinks: { label: string; href: string }[];
  hasModelfileBuilder?: boolean;
}

export const GUIDES_2026: GuideEntry[] = [
  {
    slug: "fix-ollama-using-cpu-instead-of-gpu",
    title: "Fix Ollama Using CPU Instead of GPU (Windows, Linux & WSL2)",
    metaTitle: "Fix Ollama Using CPU Instead of GPU (2026 CUDA & ROCm Guide)",
    metaDesc: "Ollama running at 2 tok/s on CPU? Follow this 2026 checklist to fix NVIDIA CUDA detection, VRAM spill, and Linux permissions in under 3 minutes.",
    badge: "Troubleshooting · NVIDIA & AMD",
    readTime: "4 min read",
    summary: "When Ollama silently falls back to CPU RAM, generation speed collapses from 45 tok/s to 2–4 tok/s. Use `ollama ps` to verify GPU offload percentage and fix the exact driver, VRAM, or environment variable bottleneck.",
    quickFixCmd: "ollama ps",
    sections: [
      {
        heading: "1. Confirm Whether Ollama Is Actually Using Your GPU",
        body: "Start a chat with your model, open a second terminal window, and run `ollama ps`. Look at the PROCESSOR column. If it reads `100% CPU` or `60% CPU / 40% GPU`, your model is either failing CUDA initialization or exceeding your GPU's usable VRAM ceiling.",
        code: "ollama ps\n# Target output: 100% GPU"
      },
      {
        heading: "2. Fix Partial Spill (The #1 Hidden Cause on 8GB & 12GB GPUs)",
        body: "Even if CUDA is working properly, loading a 14B model or setting a 32K context window on an 8GB GPU forces Ollama to push overflow layers into system RAM. Compressing the KV cache to Q8_0 and enabling Flash Attention often brings a spilled model back to 100% GPU.",
        code: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run qwen3.5:9b",
        bullets: [
          "Close Chrome hardware acceleration, Discord, and background games to reclaim 500 MB–1.2 GB of VRAM.",
          "Verify usable VRAM (7.4 GB on 8GB cards, 11.3 GB on 12GB cards) before pulling 12B+ models."
        ]
      },
      {
        heading: "3. Fix Windows & Linux CUDA Driver / Library Detection",
        body: "If `ollama ps` shows `100% CPU` even on a tiny 1B model, Ollama cannot see your NVIDIA CUDA runtime. On Windows, update to the latest Game Ready or Studio driver (560+). On Linux, check that `nvidia-smi` succeeds and your systemd service has access to `/dev/nvidia*`.",
        code: "nvidia-smi\n# Linux systemd check:\njournalctl -u ollama -n 50 --no-pager | grep -iE \"cuda|gpu|vram\""
      },
      {
        heading: "4. Force GPU Selection on Dual-GPU Laptops (iGPU + dGPU)",
        body: "Laptops with integrated Intel/AMD graphics plus a dedicated RTX card occasionally expose the wrong Vulkan/CUDA device. Pin `CUDA_VISIBLE_DEVICES=0` in your environment variables and restart the Ollama daemon.",
        code: "setx CUDA_VISIBLE_DEVICES 0\n# Linux / macOS bash/zsh:\nexport CUDA_VISIBLE_DEVICES=0"
      }
    ],
    relatedLinks: [
      { label: "Check Exact Model VRAM Fit", href: "/vram-calculator/" },
      { label: "Best 8GB VRAM Models (2026)", href: "/vram/8gb/" },
      { label: "Ollama vs LM Studio Benchmark", href: "/compare/ollama-vs-lm-studio/" }
    ]
  },
  {
    slug: "fix-cuda-out-of-memory-comfyui-ollama",
    title: "Fix CUDA Out of Memory (OOM) in ComfyUI & Ollama (8GB / 12GB VRAM)",
    metaTitle: "Fix CUDA Out of Memory (OOM) in ComfyUI & Ollama (2026 Guide)",
    metaDesc: "Stop PyTorch CUDA Out of Memory crashes when running FLUX.1, Wan 2.2, or 14B LLMs on 8GB and 12GB GPUs with proven offload flags and GGUF swaps.",
    badge: "VRAM Recovery · ComfyUI & LLMs",
    readTime: "5 min read",
    summary: "A `torch.cuda.OutOfMemoryError` happens when model weights plus text encoders (T5-XXL) or KV Cache exceed your card's physical VRAM. Here are the exact launch flags and quantization swaps that eliminate OOM crashes on 8GB and 12GB GPUs.",
    quickFixCmd: "python main.py --lowvram --preview-method auto",
    sections: [
      {
        heading: "1. ComfyUI: Use --lowvram and Offload T5-XXL for FLUX.1 & Wan 2.2",
        body: "FLUX.1 Dev and Wan 2.2 load multi-gigabyte text encoders (T5-XXL FP16 is ~9.5 GB alone) alongside the diffusion UNet. On 8GB–12GB cards, switch to `t5xxl_fp8_e4m3fn` or load the text encoder on CPU RAM while keeping the Q4_K_S GGUF diffusion model on GPU.",
        code: "python main.py --lowvram --disable-smart-memory",
        bullets: [
          "Replace FP16 checkpoints with Q4_K_S or Q4_K_M GGUF via ComfyUI-GGUF to cut UNet VRAM from 23 GB down to ~6.8 GB.",
          "Enable tiled VAE decoding (`VAE Decode (Tiled)`) if crashes happen at the final 99% step of 1024x1024 or 720p video renders."
        ]
      },
      {
        heading: "2. Wan 2.2 Video OOM Fix on 8GB–12GB GPUs",
        body: "Video diffusion allocates massive temporal attention buffers. Always pass model offloading and CPU T5 execution flags when generating 480p clips on consumer cards.",
        code: "python generate.py --task t2v-1.3B --offload_model True --t5_cpu"
      },
      {
        heading: "3. Ollama & llama.cpp: Cap Context Length & Quantize KV Cache",
        body: "Many 2026 models advertise 128K context windows, which can allocate 8–16 GB of KV Cache alone if left uncapped. Explicitly cap `num_ctx` to `8192` or `16384` and enable `q8_0` KV Cache.",
        code: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama run gemma4:12b"
      },
      {
        heading: "4. Clear Stuck Zombie Processes Holding VRAM",
        body: "Failed Python scripts frequently leave orphaned CUDA allocations behind. Inspect active GPU PIDs with `nvidia-smi` and terminate stale Python workers before relaunching.",
        code: "nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv"
      }
    ],
    relatedLinks: [
      { label: "ComfyUI vs Automatic1111 (2026)", href: "/compare/comfyui-vs-automatic1111-stable-diffusion-webui/" },
      { label: "Best 12GB VRAM Models", href: "/vram/12gb/" },
      { label: "RTX 4060 8GB + FLUX.1 Schnell", href: "/can/rtx-4060-8gb-run-flux-1-schnell/" }
    ]
  },
  {
    slug: "speed-up-ollama-lm-studio-flash-attention-kv-cache",
    title: "How to Speed Up Ollama & LM Studio (Flash Attention + Q8_0 KV Cache)",
    metaTitle: "Speed Up Ollama & LM Studio in 2026: Flash Attention & KV Cache",
    metaDesc: "Boost local LLM tokens/sec by 20%–45% and cut long-context VRAM usage in half using Flash Attention, Q8_0 KV Cache, and optimal GGUF quantization.",
    badge: "Performance Tuning · +40% Speed",
    readTime: "4 min read",
    summary: "Default local LLM settings leave significant speed and context headroom on the table. Turning on Flash Attention and KV Cache quantization reduces memory bandwidth pressure and prevents slowdowns at 8K–32K context.",
    quickFixCmd: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama serve",
    sections: [
      {
        heading: "1. Enable Flash Attention & Q8_0 KV Cache in Ollama",
        body: "Flash Attention fuses attention matrix reads inside fast GPU SRAM, speeding up prompt processing (time-to-first-token) and unlocking quantized KV caches (`q8_0` and `q4_0`). On 8GB–16GB GPUs, this is the single highest-impact tweak.",
        code: "# macOS / Linux (~/.zshrc or systemd override):\nexport OLLAMA_FLASH_ATTENTION=1\nexport OLLAMA_KV_CACHE_TYPE=q8_0\n\n# Windows PowerShell (Persistent):\nsetx OLLAMA_FLASH_ATTENTION 1\nsetx OLLAMA_KV_CACHE_TYPE q8_0"
      },
      {
        heading: "2. Optimize LM Studio GPU Offload & Context Settings",
        body: "Inside LM Studio's Model Load panel, enable `Flash Attention`, set `K Cache Quant Type` and `V Cache Quant Type` to `Q8_0`, and drag the `GPU Offload` slider to maximum layers. Disable `Keep Model in Memory` only if you switch models frequently on 8GB RAM laptops.",
        bullets: [
          "Avoid Q8_0 model weights on consumer GPUs: Q4_K_M reads ~42% fewer bytes per token, giving nearly 1.7x higher tok/s with minimal perplexity loss.",
          "Set `OLLAMA_NUM_PARALLEL=1` for solo usage so Ollama does not double-allocate KV Cache buffers."
        ]
      },
      {
        heading: "3. Match Quantization to Memory Bandwidth",
        body: "Token generation speed is governed almost entirely by GPU memory bandwidth (GB/s) divided by active model size (GB). Dropping from `Q6_K` to `Q4_K_M` or switching to a Mixture-of-Experts model like `Qwen 3.6 35B-A3B` (only 3B active parameters per token) multiplies generation speed immediately.",
        code: "ollama run qwen3.6:35b-a3b"
      }
    ],
    relatedLinks: [
      { label: "LLM VRAM & Speed Calculator", href: "/vram-calculator/" },
      { label: "vLLM vs Ollama Throughput", href: "/compare/vllm-vs-ollama/" },
      { label: "Best 16GB VRAM Models", href: "/vram/16gb/" }
    ]
  },
  {
    slug: "run-hugging-face-gguf-in-ollama",
    title: "How to Run Any Hugging Face GGUF Model in Ollama (Instant Modelfile)",
    metaTitle: "Run Any Hugging Face GGUF Model in Ollama (2026 CLI & Modelfile)",
    metaDesc: "Pull and run any custom GGUF quantization directly from Hugging Face in Ollama using hf.co syntax or generate a custom Modelfile with 1 click.",
    badge: "Workflow · Hugging Face + Ollama",
    readTime: "3 min read",
    summary: "You don't have to wait for the official Ollama library to add a new 2026 model or IQ4_XS quantization. Run any public Hugging Face GGUF directly via `hf.co/` or package a local `.gguf` file with a custom `Modelfile`.",
    quickFixCmd: "ollama run hf.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF:Q4_K_M",
    hasModelfileBuilder: true,
    sections: [
      {
        heading: "1. Direct 1-Line Pull from Hugging Face (Fastest Method)",
        body: "Modern Ollama natively understands Hugging Face repository URLs prefixed with `hf.co/`. Append a colon and your target quantization tag (such as `:Q4_K_M`, `:IQ4_XS`, or `:Q5_K_M`) to download and run it immediately.",
        code: "ollama run hf.co/<username>/<repo-name>:<QUANT>\n# Example:\nollama run hf.co/bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF:Q4_K_M"
      },
      {
        heading: "2. Import a Local .gguf File Using a Modelfile",
        body: "If you already downloaded a `.gguf` file via LM Studio or browser, create a plain text file named `Modelfile` in the same folder, set your preferred `num_ctx` and `temperature`, then register it with `ollama create`.",
        code: "ollama create my-custom-model -f ./Modelfile\nollama run my-custom-model"
      },
      {
        heading: "3. Avoid Duplicate Storage Between LM Studio and Ollama",
        body: "When pointing a `Modelfile` at an existing `.gguf` inside `~/.cache/lm-studio/models/`, Ollama imports the blob into its own store. Delete the extra copy once verified if you are tight on SSD space (especially on 256GB MacBooks).",
        bullets: [
          "Verify the repo actually contains `.gguf` files (not only `.safetensors` weights).",
          "Always test `num_ctx 8192` first before bumping to `32768` on 8GB–12GB cards."
        ]
      }
    ],
    relatedLinks: [
      { label: "Check GGUF VRAM Fit First", href: "/vram-calculator/" },
      { label: "Ollama vs LM Studio Guide", href: "/compare/ollama-vs-lm-studio/" },
      { label: "Best 24GB VRAM Models", href: "/vram/24gb/" }
    ]
  },
  {
    slug: "fix-slow-local-llm-macbook-apple-silicon-mlx",
    title: "Fix Slow Local LLMs on MacBook Apple Silicon (GGUF vs Native MLX)",
    metaTitle: "Fix Slow Local LLMs on MacBook M1/M2/M3/M4: GGUF vs MLX (2026)",
    metaDesc: "Speed up local AI on 8GB, 16GB, and 32GB MacBooks by switching from GGUF to Apple MLX 4-bit, avoiding macOS SSD swap, and tuning wired memory.",
    badge: "macOS · Apple Silicon M1–M4",
    readTime: "4 min read",
    summary: "Running standard GGUF models on Apple Silicon leaves 30%–100% performance on the table, and exceeding ~70% of Unified Memory triggers macOS SSD swap that tanks speed below 2 tok/s. Switch to native MLX 4-bit to maximize Metal bandwidth.",
    quickFixCmd: "pip install mlx-lm && mlx_lm.generate --model mlx-community/Qwen2.5-7B-Instruct-4bit --prompt 'Hello'",
    sections: [
      {
        heading: "1. Switch from GGUF to Native Apple MLX 4-Bit",
        body: "Apple's MLX framework is engineered directly for Unified Memory and Metal shaders without CPU-to-GPU copy overhead. On M2/M3/M4 chips, MLX 4-bit models consistently run 1.4x–2.2x faster than equivalent llama.cpp GGUF builds and use less peak RAM.",
        code: "# Via LM Studio: Search 'mlx-community' and pick 4-bit\n# Via CLI (mlx-lm):\nmlx_lm.chat --model mlx-community/Qwen2.5-7B-Instruct-4bit"
      },
      {
        heading: "2. Respect the Safe Unified Memory Ceiling (Prevent SSD Swap)",
        body: "macOS reserves roughly 25%–30% of Unified Memory for the OS, WindowServer, and browser tabs. Check Activity Monitor's Memory Pressure graph: the moment it turns yellow/red, SSD swap destroys token speed.",
        bullets: [
          "8GB MacBook Air: Keep total model + KV Cache under ~5.5 GB (stick to 3B–7B 4-bit models).",
          "16GB MacBook: Safe ceiling is ~11.5–12 GB (runs Qwen 3.5 9B and Gemma 4 12B smoothly).",
          "32GB / 36GB MacBook Pro: Safe ceiling is ~24–27 GB (runs 32B dense or 35B MoE models)."
        ]
      },
      {
        heading: "3. Raise macOS Wired GPU Memory Limit (32GB+ Macs Only)",
        body: "If you own a 32GB or 64GB Mac and macOS refuses to allocate more than 66% of RAM to Metal, you can temporarily raise `iogpu.wired_limit_mb` (for example, 26000 MB on a 32GB Mac) to fit larger 32B–70B quantizations.",
        code: "sudo sysctl iogpu.wired_limit_mb=26000"
      }
    ],
    relatedLinks: [
      { label: "MacBook Air 8GB Local AI Guide", href: "/best-offline-ai-for-macbook-air-8gb/" },
      { label: "MacBook 16GB + Gemma 4 12B", href: "/can/macbook-16gb-run-gemma-4-12b/" },
      { label: "VRAM & Unified Memory Calculator", href: "/vram-calculator/" }
    ]
  }
,
  {
    slug: "how-much-disk-space-does-ollama-take",
    title: "How Much Disk Space Does Ollama Take? (App + Model Sizes 2026)",
    metaTitle: "How Much Space Does Ollama Take? Disk & Model Sizes (2026)",
    metaDesc: "Ollama takes ~1.5-4.5 GB for the app plus 2-40 GB per GGUF model. See exact SSD sizes by model, storage folders, and how to move OLLAMA_MODELS.",
    badge: "Storage & Setup · Ollama",
    readTime: "4 min read",
    summary: "The base Ollama application takes ~1.5 GB on Linux, ~1.8 GB on macOS, and ~4.2 GB on Windows (including bundled CUDA/ROCm libraries). However, downloaded GGUF weights add 2 GB to 40+ GB per model—meaning a realistic local AI setup typically needs 30 GB to 100 GB of free NVMe SSD space.",
    quickFixCmd: "ollama list && du -sh ~/.ollama/models",
    sections: [
      {
        heading: "1. Base App Size vs. Downloaded Model Weights",
        body: "Ollama separates its runtime binary from model weights stored as SHA-256 blobs. While the installer itself is relatively small, keeping 3 to 5 models for coding, reasoning, and vision quickly consumes 30-60 GB on your primary OS drive.",
        bullets: [
          "Ollama Runtime Binary: ~1.5 GB (Linux), ~1.8 GB (macOS), ~4.2 GB (Windows with NVIDIA CUDA libraries).",
          "3B-4B Models (Llama 3.2 3B, Qwen 2.5 3B Q4_K_M): ~2.0-2.6 GB per model.",
          "7B-9B Models (Qwen 3.5 9B, Llama 3.1 8B, DeepSeek-R1 8B Q4_K_M): ~4.9-5.8 GB per model.",
          "12B-14B Models (Gemma 4 12B, DeepSeek-R1 14B Q4_K_M): ~8.1-9.5 GB per model.",
          "32B-35B Models (Qwen 3.6 35B-A3B, Qwen 2.5 Coder 32B Q4_K_M): ~19.5-22.0 GB per model.",
          "70B Models (Llama 3.3 70B Q4_K_M): ~40-43 GB per model."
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

GUIDES_2026.push(...ERROR_GUIDES_2026);
