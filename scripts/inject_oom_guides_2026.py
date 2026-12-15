import pathlib
import sys

ERR_FILE = pathlib.Path("src/data/guidesErrors2026.ts")
TPL_FILE = pathlib.Path("src/pages/guides/[slug].astro")

NEW_GUIDES_TS = r'''  {
    slug: "fix-comfyui-cliptextencode-out-of-memory",
    title: "Fix ComfyUI \"CLIPTextEncode: Out of Memory Error\" (T5-XXL & Dual CLIP)",
    metaTitle: "Fix ComfyUI CLIPTextEncode Out of Memory Error (FLUX & Wan 2.2)",
    metaDesc: "Getting torch.OutOfMemoryError inside CLIPTextEncode in ComfyUI? Full FP16 T5-XXL consumes ~9.5 GB VRAM before sampling starts. Switch to FP8/GGUF encoders and fix allocator flags.",
    badge: "Troubleshooting · ComfyUI",
    readTime: "4 min read",
    summary: "When ComfyUI crashes at the CLIPTextEncode node on 8GB or 12GB GPUs, the culprit is almost always an unquantized FP16 T5-XXL text encoder (~9.5 GB alone) colliding with the main diffusion model in VRAM.",
    quickFixCmd: "python main.py --lowvram --preview-method auto --reserve-vram 1.2",
    sections: [
      {
        heading: "1. Replace FP16 T5-XXL with FP8 or Q4_K_M GGUF",
        body: "FLUX.1, SD 3.5, and Wan 2.2 workflows frequently bundle `t5xxl_fp16.safetensors` (9.8 GB). Loading that file alongside a diffusion UNet leaves zero room for latent attention on 8GB–12GB cards. Swap to `t5xxl_fp8_e4m3fn.safetensors` (~4.9 GB) or a Q4_K_M GGUF T5 encoder (~2.9 GB) using the ComfyUI-GGUF DualCLIPLoader node.",
        bullets: [
          "8GB VRAM GPUs (RTX 4060, 3060 Ti, 3070): use `t5xxl-Q4_K_M.gguf` + `clip_l.safetensors`.",
          "12GB VRAM GPUs (RTX 3060 12GB, 4070): `t5xxl_fp8_e4m3fn.safetensors` fits cleanly without quality loss.",
          "Delete unused duplicate CLIP loader nodes in imported workflows so ComfyUI does not keep two encoders resident."
        ]
      },
      {
        heading: "2. Force Text Encoders onto CPU When VRAM Is Tight",
        body: "Text encoding runs once per prompt before the KSampler loop begins, so running CLIP/T5 on system RAM adds less than 1.5 seconds per image while freeing 3 to 9 GB of GPU memory for sampling.",
        code: "# In DualCLIPLoader / CLIPLoaderGGUF node:\n# Set device = cpu (instead of default/cuda)\n\n# Or launch ComfyUI with low-VRAM offloading enabled:\npython main.py --lowvram --reserve-vram 1.5"
      },
      {
        heading: "3. Prevent PyTorch CUDA Fragmentation",
        body: "PyTorch reserves large contiguous blocks during text encoding that remain locked when the UNet loads next. Setting `expandable_segments:True` lets the CUDA allocator reuse fragmented blocks instead of throwing an OOM error.",
        code: "# Linux / macOS\nexport PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True\npython main.py --lowvram\n\n# Windows (PowerShell)\n$env:PYTORCH_CUDA_ALLOC_CONF=\"expandable_segments:True\"\npython main.py --lowvram"
      }
    ],
    relatedLinks: [
      { label: "Fix ComfyUI FLUX KV VRAM OOM", href: "/guides/fix-comfyui-flux-kv-vram-oom/" },
      { label: "Best Offline AI for 8GB VRAM", href: "/vram/8gb/" },
      { label: "ComfyUI VRAM & Specs", href: "/tool/comfyui/" }
    ]
  },
  {
    slug: "fix-comfyui-flux-kv-vram-oom",
    title: "Fix ComfyUI FLUX & DiT \"Allocation on device\" / KV VRAM OOM",
    metaTitle: "Fix ComfyUI FLUX KV VRAM Out of Memory & Allocation Errors (2026)",
    metaDesc: "Resolve ComfyUI OutOfMemoryError during FLUX.1, Flux Klein, and Wan 2.2 DiT sampling. Lower attention peak memory, pick the right GGUF quant, and set --reserve-vram.",
    badge: "Troubleshooting · ComfyUI",
    readTime: "4 min read",
    summary: "FLUX and modern DiT image models spike VRAM during self-attention and VAE decoding—especially above 1024x1024 resolution. Switching from FP8/BF16 checkpoints to Q4_K_S GGUF checkpoints and tiling the VAE stops mid-render crashes.",
    quickFixCmd: "python main.py --lowvram --use-pytorch-cross-attention --reserve-vram 1.5",
    sections: [
      {
        heading: "1. Match the FLUX Checkpoint Quantization to Your Card",
        body: "Full `flux1-dev.safetensors` (BF16) requires ~23.8 GB for weights alone. Even FP8 checkpoints (~11.9 GB) overflow 8GB and 12GB GPUs once the text encoder and latent buffers allocate.",
        bullets: [
          "8GB VRAM: use `flux1-dev-Q4_K_S.gguf` (~6.8 GB) or `flux1-dev-bnb-nf4-v2.safetensors`.",
          "12GB VRAM: use `flux1-dev-Q5_K_S.gguf` (~8.3 GB) or `Q6_K.gguf` (~9.8 GB) with FP8 T5.",
          "16GB–24GB VRAM: `flux1-dev-Q8_0.gguf` (~12.7 GB) or native FP8 runs at full speed without PCIe swaps."
        ]
      },
      {
        heading: "2. Fix OOM at the Final VAEDecode Step",
        body: "If sampling finishes 100% of steps and crashes right at `VAEDecode`, the 16-channel FLUX VAE is spiking memory on the full latent grid. Replace the standard `VAE Decode` node with `VAE Decode (Tiled)` using a 512 tile size.",
        code: "# Add 'VAE Decode (Tiled)' in ComfyUI:\n# tile_size = 512\n# overlap   = 64\n# temporal_size = 64 (for Wan 2.2 / LTX video)"
      },
      {
        heading: "3. Cap Resolution Before Upscaling",
        body: "Attention memory scales quadratically with pixel count. Generating directly at 1536x1536 doubles peak KV/attention allocation compared to 1024x1024. Generate at 1024x1024 first, unload the diffusion model, and run an ESRGAN or SwinIR upscaler in a second pass.",
        code: "# Launch flags for 8GB–12GB cards running DiT workflows:\npython main.py --lowvram --reserve-vram 1.5 --cache-lru 2"
      }
    ],
    relatedLinks: [
      { label: "Best Offline AI for RTX 3060 12GB", href: "/best-offline-ai-for-rtx-3060-12gb/" },
      { label: "VRAM Calculator (GGUF & KV Cache)", href: "/vram-calculator/" },
      { label: "Fix CUDA OOM in ComfyUI & Ollama", href: "/guides/fix-cuda-out-of-memory-comfyui-ollama/" }
    ]
  },
  {
    slug: "fix-comfyui-pinned-memory-gguf-error",
    title: "Fix ComfyUI \"Pinned memory\" & GGUF Offload Crash on Windows/Linux",
    metaTitle: "Fix ComfyUI Pinned Memory Error with GGUF Models (Windows & Linux)",
    metaDesc: "Getting CUDA pinned host memory allocation errors when loading large GGUF checkpoints in ComfyUI? Disable pinned memory caching, check system pagefile size, and tune offload flags.",
    badge: "Troubleshooting · ComfyUI",
    readTime: "4 min read",
    summary: "ComfyUI uses CUDA pinned host memory to stream offloaded GGUF layers across PCIe faster. On Windows systems with 16GB–32GB RAM or strict WDDM memory limits, reserving large pinned buffers triggers immediate allocation failures.",
    quickFixCmd: "python main.py --disable-pinned-memory --lowvram",
    sections: [
      {
        heading: "1. Disable CUDA Pinned Memory Allocation",
        body: "ComfyUI exposes a dedicated flag that forces PyTorch to stage offloaded weights in standard pageable host RAM instead of locked pinned memory. Performance impact on PCIe 4.0 x16 is minor (typically 5–8%), while eliminating host-side allocation crashes.",
        code: "# Run ComfyUI with pinned memory disabled:\npython main.py --disable-pinned-memory --lowvram"
      },
      {
        heading: "2. Increase Windows Virtual Memory (Pagefile) for Multi-Shard GGUF",
        body: "Loading a 14B–32B GGUF model temporarily maps the file into system virtual address space before transferring tensors to VRAM. If your Windows pagefile is capped at 4GB–8GB on a 16GB RAM machine, loading fails even when GPU VRAM is sufficient.",
        bullets: [
          "Open System Properties → Advanced → Performance Settings → Advanced → Virtual Memory.",
          "Set Custom Size on your NVMe SSD to Initial: `16384` MB and Maximum: `32768` MB.",
          "Close Chromium/Electron apps (Chrome, Discord, VS Code) that lock 1–2 GB of hardware-accelerated memory."
        ]
      },
      {
        heading: "3. Prevent Aggressive RAM Caching Across Queue Runs",
        body: "By default, ComfyUI keeps previously loaded GGUF checkpoints cached in system RAM so switching workflows feels instant. On 16GB–32GB RAM PCs, two cached models exhaust physical memory.",
        code: "# Keep at most 1 model in RAM cache, or disable caching completely:\npython main.py --disable-pinned-memory --cache-lru 1\n# Strict minimum RAM footprint:\npython main.py --disable-pinned-memory --cache-none"
      }
    ],
    relatedLinks: [
      { label: "Fix Windows Shared GPU Memory Slowdown", href: "/guides/fix-nvidia-shared-gpu-memory-slowdown/" },
      { label: "Inspect Any Hugging Face GGUF File Size", href: "/vram-calculator/" },
      { label: "Can RTX 3060 12GB Run Wan 2.2?", href: "/can-an-rtx-3060-12gb-run-wan-2-2/" }
    ]
  },
  {
    slug: "fix-comfyui-high-lora-vram-usage",
    title: "Fix ComfyUI High LoRA VRAM Usage & Model Patch Memory Leaks",
    metaTitle: "Fix ComfyUI High LoRA VRAM Usage & Patch Memory Leaks (2026)",
    metaDesc: "VRAM climbing after every generation when stacking LoRAs in ComfyUI? Learn why ModelPatcher clones weight deltas in VRAM and how to cap cache-lru and purge patched weights.",
    badge: "Troubleshooting · ComfyUI",
    readTime: "3 min read",
    summary: "Chaining three or four high-rank LoRAs (rank 64 or 128) in ComfyUI clones patched tensor layers in VRAM. Across consecutive prompts with changing LoRA strengths, stale patch clones accumulate until the GPU hits OutOfMemoryError.",
    quickFixCmd: "python main.py --cache-lru 2 --lowvram",
    sections: [
      {
        heading: "1. Limit ModelPatcher Cache Retention with --cache-lru",
        body: "When LoRA weights or strengths change between runs, ComfyUI builds a fresh patched clone of the base model while holding older clones in its execution cache. Setting `--cache-lru 2` forces older patched graphs to evict immediately.",
        code: "python main.py --cache-lru 2 --lowvram"
      },
      {
        heading: "2. Avoid Applying High-Rank LoRAs to Text Encoders on 8GB Cards",
        body: "Most `LoraLoader` nodes patch both the diffusion UNet (`strength_model`) and the CLIP/T5 text encoder (`strength_clip`). Patching T5-XXL forces ComfyUI to clone multi-gigabyte text encoder tensors in VRAM.",
        bullets: [
          "Use `LoraLoaderModelOnly` whenever the LoRA only targets visual style or motion.",
          "If using standard `LoraLoader`, set `strength_clip = 0` unless the LoRA specifically trains new trigger tokens.",
          "Prefer rank-16 or rank-32 LoRAs over rank-128 checkpoints when running 8GB–12GB GPUs."
        ]
      },
      {
        heading: "3. Force Garbage Collection Between Heavy Workflow Stages",
        body: "In multi-stage workflows (Base Generation → ControlNet → High-Res Fix → Video Interpolation), add a model-unload node or trigger `/free` via API between stages so VRAM resets cleanly.",
        code: "# Purge cached models and CUDA allocator cache via ComfyUI local API:\ncurl -X POST http://127.0.0.1:8188/free \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\"unload_models\": true, \"free_memory\": true}'"
      }
    ],
    relatedLinks: [
      { label: "Fix ComfyUI CLIPTextEncode Out of Memory", href: "/guides/fix-comfyui-cliptextencode-out-of-memory/" },
      { label: "Best Local AI for 8GB VRAM", href: "/vram/8gb/" },
      { label: "Best Local AI for 12GB VRAM", href: "/vram/12gb/" }
    ]
  },
  {
    slug: "fix-llama-cpp-kv-cache-failed-to-allocate",
    title: "Fix llama.cpp \"llama_kv_cache_init: failed to allocate\" Error",
    metaTitle: "Fix llama.cpp \"llama_kv_cache_init: failed to allocate\" (KV Cache OOM)",
    metaDesc: "Getting llama_kv_cache_init: failed to allocate in llama-cli or llama-server? Shrink FP16 KV cache by 48–72% using -fa on -ctk q8_0 -ctv q8_0 and tune context size.",
    badge: "Troubleshooting · llama.cpp",
    readTime: "4 min read",
    summary: "`llama_kv_cache_init: failed to allocate` occurs when model weights fit into GPU memory, but the context window (`-c 32768` or `-c 65536`) requests more FP16 KV cache buffer than the remaining free VRAM can hold.",
    quickFixCmd: "llama-cli -m model.gguf -ngl 99 -c 8192 -fa on -ctk q8_0 -ctv q8_0",
    sections: [
      {
        heading: "1. Enable Flash Attention and Quantize the KV Cache to Q8_0",
        body: "By default, `llama.cpp` stores Key and Value cache tensors in 16-bit floating point (`f16`). On a 27B–32B dense model at 32K context, FP16 KV cache alone consumes 4 to 6 GB of VRAM. Enabling Flash Attention (`-fa on`) with 8-bit KV cache (`-ctk q8_0 -ctv q8_0`) cuts KV memory nearly in half with negligible perplexity impact.",
        code: "# Cut KV cache VRAM by ~48%:\nllama-cli -m qwen3.8-27b-q4_k_m.gguf -ngl 99 -c 16384 -fa on -ctk q8_0 -ctv q8_0\n\n# Extreme 64K–128K context (cuts KV cache by ~72%):\nllama-cli -m qwen3.8-27b-q4_k_m.gguf -ngl 99 -c 65536 -fa on -ctk q4_0 -ctv q4_0"
      },
      {
        heading: "2. Lower Parallel Slot Count in llama-server",
        body: "When running `llama-server` with `-np 4` (4 parallel slots), `llama.cpp` divides `-c` across slots or allocates multi-slot KV buffers upfront. Set `-np 1` for single-user local coding or chat.",
        code: "llama-server -m model.gguf -ngl 99 -c 16384 -np 1 -fa on -ctk q8_0 -ctv q8_0"
      },
      {
        heading: "3. Offload MoE Expert FFN Layers to System RAM",
        body: "For Mixture-of-Experts models like Qwen 3.6 35B-A3B or Qwen4 35B-A3B, keep attention and KV cache inside fast GPU VRAM while routing cold expert feed-forward tensors to CPU RAM using `--override-tensor` (`-ot`).",
        code: "llama-cli -hf unsloth/Qwen4-35B-A3B-GGUF:Q4_K_M \\\n  -ngl 99 -c 32768 -fa on -ctk q8_0 -ctv q8_0 \\\n  -ot \".ffn_.*_exps.=CPU\""
      }
    ],
    relatedLinks: [
      { label: "Calculate Exact KV Cache & GGUF VRAM", href: "/vram-calculator/" },
      { label: "llama.cpp -ngl GPU Offload Guide", href: "/guides/llama-cpp-gpu-layers-ngl/" },
      { label: "Speed Up Ollama & LM Studio with Q8_0 KV", href: "/guides/speed-up-ollama-lm-studio-flash-attention-kv-cache/" }
    ]
  },
  {
    slug: "fix-llama-cpp-cuda-alloc-buffer-oom",
    title: "Fix llama.cpp \"ggml_backend_cuda_buffer_type_alloc_buffer: out of memory\"",
    metaTitle: "Fix llama.cpp \"ggml_backend_cuda_buffer_type_alloc_buffer: out of memory\"",
    metaDesc: "Resolve ggml_backend_cuda_buffer_type_alloc_buffer out of memory in llama.cpp. Calculate exact -ngl GPU layers, pick IQ4_XS/Q4_K_M quants, and leave headroom for CUDA compute buffers.",
    badge: "Troubleshooting · llama.cpp",
    readTime: "4 min read",
    summary: "`ggml_backend_cuda_buffer_type_alloc_buffer: out of memory` means `-ngl 99` tried to load more transformer blocks onto the GPU than physical VRAM allows after subtracting display output and CUDA compute scratch buffers (~0.7–1.0 GB).",
    quickFixCmd: "llama-cli -m model.gguf -ngl 28 -c 8192 -fa on -ctk q8_0 -ctv q8_0",
    sections: [
      {
        heading: "1. Check Exact GGUF Shard Size Before Passing -ngl 99",
        body: "A 14B Q4_K_M GGUF file weighs ~8.5 GiB on disk. On an 8GB GPU (7.4 GB usable VRAM), `-ngl 99` will always fail during CUDA buffer allocation. Inspect the exact byte size of your GGUF shards first and leave at least 1.2 GB free for KV cache and CUDA compute buffers.",
        code: "# Check total GGUF size on disk before launching:\nls -lh *.gguf\n\n# Rule of thumb: Usable VRAM >= GGUF_GiB + KV_Cache_GiB + 0.8 GiB"
      },
      {
        heading: "2. Step Down -ngl to Match Available VRAM",
        body: "Read the startup log line `llm_load_tensors: offloaded X/Y layers to GPU`. If layer 36/40 fails to allocate, lower `-ngl` to 30 so the remaining layers stay in system RAM cleanly without crashing.",
        code: "# Example: 14B Q4_K_M (~8.5 GiB) on an 8GB RTX 4060 (7.4 GB usable):\nllama-cli -m qwen2.5-14b-instruct-q4_k_m.gguf -ngl 28 -c 8192 -fa on -ctk q8_0 -ctv q8_0"
      },
      {
        heading: "3. Drop One Quantization Step Instead of Splitting Layers",
        body: "Splitting 25% of layers onto CPU RAM slows token generation by 3x–4x over PCIe. Dropping from `Q5_K_M` to `Q4_K_M` or `IQ4_XS` keeps 100% of layers inside GPU VRAM at full memory bandwidth.",
        bullets: [
          "8GB GPUs: choose `Q4_K_M` for 7B–9B models (~5.0–5.6 GiB) or `IQ4_XS` for 12B models (~6.4 GiB).",
          "12GB GPUs: choose `Q6_K` for 8B–9B models or `Q4_K_M` for 14B models (~8.5 GiB).",
          "24GB GPUs: choose `Q4_K_M` for 27B–32B dense models (~16.5–19.8 GiB)."
        ]
      }
    ],
    relatedLinks: [
      { label: "Live Hugging Face GGUF VRAM Inspector", href: "/vram-calculator/" },
      { label: "Can RTX 4060 8GB Run Local LLMs?", href: "/what-can-an-rtx-4060-8gb-run-locally/" },
      { label: "llama.cpp GPU Offload (-ngl) Reference", href: "/guides/llama-cpp-gpu-layers-ngl/" }
    ]
  },
  {
    slug: "fix-ollama-cuda-error-out-of-memory",
    title: "Fix Ollama \"CUDA error: out of memory\" & \"llama runner process terminated\"",
    metaTitle: "Fix Ollama \"CUDA error: out of memory\" & Runner Crashes (2026)",
    metaDesc: "Fix Ollama CUDA error: out of memory and unexpected runner termination on 8GB–16GB GPUs. Disable multi-slot parallel KV bloat and enable q8_0 KV cache.",
    badge: "Troubleshooting · Ollama",
    readTime: "4 min read",
    summary: "Ollama frequently crashes mid-prompt with `CUDA error: out of memory` or `llama runner process has terminated: exit status 2` because parallel request slots (`OLLAMA_NUM_PARALLEL`) multiply KV cache allocation across every slot.",
    quickFixCmd: "OLLAMA_NUM_PARALLEL=1 OLLAMA_MAX_LOADED_MODELS=1 OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 ollama serve",
    sections: [
      {
        heading: "1. Disable Multi-Slot Parallel KV Cache Multiplication",
        body: "When Ollama auto-scales `OLLAMA_NUM_PARALLEL` to 2 or 4 on systems with plenty of system RAM, it multiplies the context KV cache buffer by the slot count inside GPU VRAM. Pinning `OLLAMA_NUM_PARALLEL=1` and `OLLAMA_MAX_LOADED_MODELS=1` prevents silent VRAM spikes.",
        code: "# Linux (systemd override):\nsudo systemctl edit ollama\n\n[Service]\nEnvironment=\"OLLAMA_NUM_PARALLEL=1\"\nEnvironment=\"OLLAMA_MAX_LOADED_MODELS=1\"\nEnvironment=\"OLLAMA_FLASH_ATTENTION=1\"\nEnvironment=\"OLLAMA_KV_CACHE_TYPE=q8_0\"\n\nsudo systemctl daemon-reload && sudo systemctl restart ollama"
      },
      {
        heading: "2. Set Environment Variables on Windows & macOS",
        body: "Desktop installs read system environment variables only after a full restart of the Ollama tray/menu-bar process.",
        code: "# Windows (PowerShell - User Environment):\n[Environment]::SetEnvironmentVariable(\"OLLAMA_NUM_PARALLEL\", \"1\", \"User\")\n[Environment]::SetEnvironmentVariable(\"OLLAMA_MAX_LOADED_MODELS\", \"1\", \"User\")\n[Environment]::SetEnvironmentVariable(\"OLLAMA_FLASH_ATTENTION\", \"1\", \"User\")\n[Environment]::SetEnvironmentVariable(\"OLLAMA_KV_CACHE_TYPE\", \"q8_0\", \"User\")\n# Quit Ollama from the system tray and relaunch."
      },
      {
        heading: "3. Cap num_ctx in Your Modelfile or API Payload",
        body: "Coding agents (OpenCode, Cline, Continue) often send `num_ctx: 32768` in API requests, expanding KV cache past 8GB–12GB VRAM limits. Check `ollama ps` while generating to see exact VRAM vs. CPU split.",
        code: "# Inspect live VRAM / CPU percentage while a model is loaded:\nollama ps\n\n# Cap context to 8192 in an interactive session:\n/set parameter num_ctx 8192"
      }
    ],
    relatedLinks: [
      { label: "Fix Ollama \"requires more system memory\"", href: "/guides/fix-ollama-model-requires-more-system-memory/" },
      { label: "Fix Ollama Using CPU Instead of GPU", href: "/guides/fix-ollama-using-cpu-instead-of-gpu/" },
      { label: "Check Your GPU vs Model VRAM Budget", href: "/vram-calculator/" }
    ]
  },
  {
    slug: "fix-nvidia-shared-gpu-memory-slowdown",
    title: "Fix Slow Local AI When Windows Spills VRAM into Shared GPU Memory",
    metaTitle: "Fix Slow Local AI on Windows: Disable NVIDIA Shared GPU Memory Fallback",
    metaDesc: "Local LLM or ComfyUI suddenly dropped from 45 tok/s to 2 tok/s without an OOM error? Windows WDDM Shared GPU Memory fallback is paging VRAM over PCIe. Here is how to fix it.",
    badge: "Troubleshooting · Windows & CUDA",
    readTime: "4 min read",
    summary: "Modern NVIDIA drivers on Windows allow CUDA apps to overflow physical VRAM into 'Shared GPU Memory' (system RAM) instead of throwing an OutOfMemoryError. Even a 400 MB overflow forces every token pass across PCIe, cutting speed by 10x–20x.",
    quickFixCmd: "nvidia-smi --query-gpu=name,memory.total,memory.used,memory.free --format=csv",
    sections: [
      {
        heading: "1. Confirm Shared GPU Memory Spill in Task Manager",
        body: "Open Windows Task Manager → Performance → GPU while generating text or images. If `Dedicated GPU Memory` is pinned at 7.9/8.0 GB (or 11.9/12.0 GB) and `Shared GPU Memory` climbs above 0.5 GB, your workload is paging over PCIe.",
        code: "# Check exact dedicated VRAM usage in terminal:\nnvidia-smi -l 1"
      },
      {
        heading: "2. Change CUDA Sysmem Fallback Policy in NVIDIA Control Panel",
        body: "Disabling automatic Sysmem fallback makes ComfyUI, Ollama, and llama.cpp respect true physical VRAM boundaries and trigger proper `--lowvram` or partial layer offloading instead of stalling the entire desktop.",
        bullets: [
          "Right-click desktop → open **NVIDIA Control Panel** → **Manage 3D Settings**.",
          "Scroll to **CUDA - Sysmem Fallback Policy**.",
          "Change from *Driver Default* to **Prefer No Sysmem Fallback** and click **Apply**.",
          "Restart ComfyUI or Ollama so the new CUDA context policy takes effect."
        ]
      },
      {
        heading: "3. Reclaim 600–900 MB of Windows Desktop VRAM",
        body: "Windows DWM, Chrome, Discord, and OBS routinely hold 800 MB to 1.4 GB of Dedicated GPU Memory on your primary display adapter, shrinking an 8GB card down to ~6.6 GB usable.",
        bullets: [
          "Disable Hardware Acceleration in Discord and Slack settings.",
          "Close unused browser tabs or switch Chromium flags to ANGLE D3D9/WARP on dedicated AI workstations.",
          "Pick `Q4_K_M` or `IQ4_XS` checkpoints sized at least 1.0 GB below total card VRAM."
        ]
      }
    ],
    relatedLinks: [
      { label: "Is 8GB VRAM Enough for Local AI in 2026?", href: "/is-8gb-vram-enough-for-local-ai-in-2026/" },
      { label: "Best Offline AI for 8GB VRAM", href: "/vram/8gb/" },
      { label: "Calculate Exact VRAM Before Loading", href: "/vram-calculator/" }
    ]
  },
'''

err_text = ERR_FILE.read_text(encoding="utf-8")
if "fix-comfyui-cliptextencode-out-of-memory" in err_text:
    print("Da co san 8 bai sua loi moi trong guidesErrors2026.ts")
else:
    idx = err_text.rfind("];")
    if idx == -1:
        print("Khong tim thay dau dong ]; trong guidesErrors2026.ts")
        sys.exit(1)
    updated_err = err_text[:idx] + NEW_GUIDES_TS + err_text[idx:]
    ERR_FILE.write_text(updated_err, encoding="utf-8")
    print("Da bom thanh cong 8 trang sua loi moi vao guidesErrors2026.ts")

tpl_text = TPL_FILE.read_text(encoding="utf-8")
cta_anchor = '    <section class="rounded-2xl border border-slate-800 bg-slate-900/60 p-5 space-y-4">\n      <h2 class="text-base font-bold text-white">Related Tools &amp; Benchmarks</h2>'
cta_block = '''    <section class="rounded-2xl border border-indigo-500/35 bg-gradient-to-br from-slate-900 via-slate-900 to-indigo-950/30 p-5 md:p-6 space-y-3">
      <div class="flex flex-wrap items-center justify-between gap-2">
        <span class="text-xs font-bold uppercase tracking-wider text-indigo-300">Still Hitting VRAM Limits?</span>
        <span class="text-xs font-mono text-slate-400">24GB–80GB Cloud GPU or Local Upgrade</span>
      </div>
      <h2 class="text-lg font-bold text-white">Run Heavy Models Without OOM Crashes</h2>
      <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
        If your workflow still exceeds local GPU memory after enabling <code class="text-emerald-300">q8_0</code> KV cache and <code class="text-emerald-300">--lowvram</code>, spin up an on-demand 24GB RTX 4090 or 48GB L40S container by the minute—or compare 16GB–24GB local GPU upgrades.
      </p>
      <div class="flex flex-wrap gap-2.5 pt-1">
        <a href="https://runpod.io?ref=xhjwok0s" target="_blank" rel="nofollow sponsored noopener" class="px-4 py-2 rounded-lg text-xs font-bold bg-indigo-600 hover:bg-indigo-500 text-white transition">
          Launch 24GB–80GB GPU on RunPod →
        </a>
        <a href="https://www.amazon.com/s?k=RTX+4060+Ti+16GB+GPU&tag=libreaideck-20" target="_blank" rel="nofollow sponsored noopener" class="px-4 py-2 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-amber-300 border border-slate-700 transition">
          Compare 16GB / 24GB GPUs on Amazon →
        </a>
        <a href="/vram-calculator/" class="px-4 py-2 rounded-lg text-xs font-semibold bg-slate-950 hover:bg-slate-800 text-emerald-300 border border-slate-700 transition">
          Check Exact GGUF VRAM →
        </a>
      </div>
    </section>

'''

if "runpod.io?ref=xhjwok0s" not in tpl_text and cta_anchor in tpl_text:
    tpl_text = tpl_text.replace(cta_anchor, cta_block + cta_anchor, 1)
    TPL_FILE.write_text(tpl_text, encoding="utf-8")
    print("Da gan khoi CTA RunPod/Amazon vao src/pages/guides/[slug].astro")
