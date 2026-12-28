import type { GuideEntry } from "./guides2026";

// Error-message troubleshooting guides (Dec 2026). Each targets the exact error text people paste into Google.
export const ERROR_GUIDES_2026: GuideEntry[] = [
  {
    slug: "fix-ollama-connection-refused-11434",
    title: "Fix Ollama \"connection refused\" on 127.0.0.1:11434",
    metaTitle: "Fix Ollama Connection Refused on Port 11434 (2026)",
    metaDesc: "Getting \"dial tcp 127.0.0.1:11434: connect: connection refused\"? Check that the Ollama server is running, on the right host and port, and reachable from Docker or other PCs.",
    badge: "Troubleshooting · Ollama",
    readTime: "4 min read",
    summary: "\"Connection refused\" on port 11434 almost always means the Ollama server is not running, is listening on a different address, or your app is inside Docker and looking at its own localhost instead of your PC.",
    quickFixCmd: "curl http://127.0.0.1:11434",
    sections: [
      {
        heading: "1. Check that the server is actually running",
        body: "The `ollama` command is only a client: it talks to a background server on port 11434. If you see the error from `ollama run` or `ollama list`, the server is not up. A healthy server answers `Ollama is running`.",
        code: "curl http://127.0.0.1:11434\n# Expected: Ollama is running\n\n# Start it manually if needed:\nollama serve",
        bullets: [
          "Windows / macOS: open the Ollama app; the server lives in the tray / menu bar icon.",
          "Linux: `sudo systemctl start ollama` and `sudo systemctl enable ollama` so it starts at boot."
        ]
      },
      {
        heading: "2. Read the server log if it keeps stopping",
        body: "If the server starts and then dies, the log tells you why (a broken GPU driver, a full disk, a bad environment variable).",
        code: "# Linux\njournalctl -u ollama -n 100 --no-pager\n# macOS\ncat ~/.ollama/logs/server.log\n# Windows (PowerShell)\nGet-Content $env:LOCALAPPDATA\\Ollama\\server.log -Tail 100"
      },
      {
        heading: "3. Calling Ollama from Docker (Open WebUI, n8n, Dify, AnythingLLM)",
        body: "Inside a container, `localhost` means the container itself, not your PC. Point the app at `host.docker.internal` and, on Linux, add the host-gateway mapping.",
        code: "docker run -d -p 3000:8080 \\\n  --add-host=host.docker.internal:host-gateway \\\n  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 \\\n  ghcr.io/open-webui/open-webui:main"
      },
      {
        heading: "4. Calling Ollama from another computer on your network",
        body: "By default Ollama listens only on 127.0.0.1. Set `OLLAMA_HOST=0.0.0.0` so it accepts LAN connections, restart it, and allow port 11434 in your firewall. Only do this on a network you trust: the API has no password.",
        code: "# Linux (systemd)\nsudo systemctl edit ollama\n# add:\n[Service]\nEnvironment=\"OLLAMA_HOST=0.0.0.0\"\n# then\nsudo systemctl daemon-reload && sudo systemctl restart ollama\n\n# macOS\nlaunchctl setenv OLLAMA_HOST \"0.0.0.0\"   # then quit and reopen Ollama"
      }
    ],
    relatedLinks: [
      { label: "Fix \"address already in use\" on 11434", href: "/guides/fix-ollama-address-already-in-use/" },
      { label: "Open WebUI vs other ChatGPT alternatives", href: "/alternatives/chatgpt/" },
      { label: "Ollama tool page", href: "/tool/ollama/" }
    ]
  },
  {
    slug: "fix-ollama-address-already-in-use",
    title: "Fix Ollama \"bind: address already in use\" (Port 11434)",
    metaTitle: "Fix Ollama \"listen tcp 127.0.0.1:11434: bind: address already in use\"",
    metaDesc: "Running ollama serve and getting \"bind: address already in use\"? Ollama is usually already running. Here is how to find what holds port 11434 and fix it.",
    badge: "Troubleshooting · Ollama",
    readTime: "3 min read",
    summary: "This error means something is already listening on port 11434, and nine times out of ten it is Ollama itself, started by the desktop app or the Linux service. You usually do not need `ollama serve` at all.",
    quickFixCmd: "ollama list",
    sections: [
      {
        heading: "1. Check if Ollama is already running",
        body: "If `ollama list` works, the server is up and you can skip `ollama serve`. Just use `ollama run <model>`.",
        code: "ollama list\ncurl http://127.0.0.1:11434"
      },
      {
        heading: "2. Find what is holding the port",
        body: "If you want to run `ollama serve` yourself (for example with custom environment variables), first stop the copy that is already running.",
        code: "# macOS / Linux\nlsof -i :11434\n# Windows\nnetstat -ano | findstr 11434\ntasklist /FI \"PID eq <pid>\""
      },
      {
        heading: "3. Stop the running copy",
        body: "Stop it the same way it was started, otherwise it will restart by itself.",
        bullets: [
          "Linux service: `sudo systemctl stop ollama` (and `disable` if you never want it at boot).",
          "macOS / Windows: quit Ollama from the menu bar or tray icon.",
          "Better option: keep the service and put your environment variables in it (see the connection-refused guide) instead of running a second server."
        ]
      },
      {
        heading: "4. Or run a second server on another port",
        body: "If you really need two servers, give the second one its own port and point clients at it.",
        code: "OLLAMA_HOST=127.0.0.1:11435 ollama serve\n# in another terminal\nOLLAMA_HOST=127.0.0.1:11435 ollama run qwen3.5:9b"
      },
      {
        heading: "4. Run Multiple Isolated Ollama Instances on Custom Ports",
        body: "When port 11434 is already bound, it almost always means the background desktop tray app (Windows/macOS) or systemd daemon (Linux) is already serving requests\u2014you do not need to run ollama serve again in a terminal. If you intentionally want a second isolated instance (for example, one GPU pinned to an embeddings model and another GPU serving a 32B coding model), assign a distinct OLLAMA_HOST port and CUDA_VISIBLE_DEVICES index so both daemons coexist cleanly without socket collisions.",
        code: "CUDA_VISIBLE_DEVICES=1 OLLAMA_HOST=127.0.0.1:11435 ollama serve\n# Query the second instance:\nOLLAMA_HOST=127.0.0.1:11435 ollama run nomic-embed-text"
      }
    ],
    relatedLinks: [
      { label: "Fix Ollama connection refused", href: "/guides/fix-ollama-connection-refused-11434/" },
      { label: "Ollama tool page", href: "/tool/ollama/" }
    ]
  },
  {
    slug: "fix-ollama-model-requires-more-system-memory",
    title: "Fix Ollama \"model requires more system memory than is available\"",
    metaTitle: "Fix Ollama \"model requires more system memory than is available\" (2026)",
    metaDesc: "Ollama refuses to load a model because it needs more RAM than you have free? Pick a smaller quant, shrink the context, free RAM, or raise the WSL2 memory limit.",
    badge: "Troubleshooting · RAM",
    readTime: "4 min read",
    summary: "Ollama checks total memory (VRAM + free system RAM) before loading. If the model plus its context does not fit, it stops with this error instead of freezing your PC. The fix is to make the model smaller or give Ollama more memory.",
    quickFixCmd: "ollama run qwen3.5:9b",
    sections: [
      {
        heading: "1. Use a smaller model or a smaller quant",
        body: "The fastest fix. A 14B model at Q4 needs about 10 GB; a 7B–9B model needs about 6 GB. Check the tags on the Ollama library page and pick a lower one, or a smaller parameter size.",
        code: "# instead of a big default tag\nollama run deepseek-r1:7b\n# or an explicit lower quant if the library offers it\nollama run qwen2.5:14b-instruct-q4_K_M"
      },
      {
        heading: "2. Shrink the context window",
        body: "The KV cache grows with context. A 32K context can add several GB. Lower it before loading.",
        code: "ollama run llama3.1:8b\n>>> /set parameter num_ctx 4096"
      },
      {
        heading: "3. Free RAM before loading",
        bullets: [
          "Close browsers, Docker containers and games; each can hold several GB.",
          "Unload other models: `ollama ps` shows what is loaded, `ollama stop <model>` unloads it.",
          "On Windows, make sure the page file is system-managed and not disabled."
        ],
        body: "Ollama only counts memory that is free right now."
      },
      {
        heading: "4. WSL2: raise the memory limit",
        body: "WSL2 only gets part of your RAM by default. Raise it in `.wslconfig` in your Windows user folder, then restart WSL.",
        code: "# C:\\Users\\<you>\\.wslconfig\n[wsl2]\nmemory=24GB\nswap=16GB\n\n# PowerShell\nwsl --shutdown"
      },
      {
        heading: "4. Choose the Right Quantization Step-Down Instead of Swapping",
        body: "Ollama checks free physical RAM before allocating CPU-offloaded layers to prevent OS freezes. If a 32B Q4_K_M model (~20 GB) refuses to load on a 16GB RAM machine, closing heavy Electron apps (Chrome, Slack, VS Code) only buys 2\u20134 GB. Instead of forcing Linux/Windows swap\u2014which drops speed below 0.5 tok/s\u2014step down to an importance-matrix quantization like IQ4_XS or Q3_K_M, or switch to a 14B Q4_K_M model that fits completely inside your GPU's VRAM at 10x higher speed.",
        code: "# Pull a lighter quantization directly from Hugging Face:\nollama run hf.co/bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF:IQ4_XS"
      }
    ],
    relatedLinks: [
      { label: "Model VRAM requirements", href: "/vram-requirements/" },
      { label: "VRAM & KV cache calculator", href: "/vram-calculator/" },
      { label: "Fix CUDA out of memory", href: "/guides/fix-cuda-out-of-memory-comfyui-ollama/" }
    ]
  },
  {
    slug: "ollama-increase-context-length",
    title: "How to Increase Ollama Context Length (num_ctx)",
    metaTitle: "How to Increase Ollama Context Length (num_ctx) in 2026",
    metaDesc: "Ollama forgetting the start of long chats or cutting off documents? Raise num_ctx per session, in a Modelfile, through the API, or globally with OLLAMA_CONTEXT_LENGTH.",
    badge: "How-to · Ollama",
    readTime: "4 min read",
    summary: "Ollama loads models with a fairly small context window by default (the exact default depends on your version), so long prompts get silently truncated. You can raise it in four places; each costs extra VRAM.",
    quickFixCmd: "/set parameter num_ctx 16384",
    sections: [
      {
        heading: "1. For one chat session",
        body: "Inside `ollama run`, set the parameter before you paste a long document.",
        code: "ollama run qwen3.5:9b\n>>> /set parameter num_ctx 16384"
      },
      {
        heading: "2. Permanently for one model (Modelfile)",
        body: "Create a variant of the model with a bigger default context.",
        code: "# Modelfile\nFROM qwen3.5:9b\nPARAMETER num_ctx 16384\n\nollama create qwen3.5-16k -f Modelfile\nollama run qwen3.5-16k"
      },
      {
        heading: "3. Through the API (Open WebUI, scripts, agents)",
        body: "Pass `num_ctx` in `options`. Many front-ends also have a context-length setting per model that sends this for you.",
        code: "curl http://127.0.0.1:11434/api/generate -d '{\n  \"model\": \"qwen3.5:9b\",\n  \"prompt\": \"Summarize this...\",\n  \"options\": { \"num_ctx\": 16384 }\n}'"
      },
      {
        heading: "4. Globally for every model",
        body: "Set `OLLAMA_CONTEXT_LENGTH` for the server and restart it.",
        code: "OLLAMA_CONTEXT_LENGTH=16384 ollama serve",
        bullets: [
          "Every doubling of context roughly doubles the KV cache. Check `ollama ps`: if it drops below 100% GPU, the context is too big for your card.",
          "Turn on `OLLAMA_FLASH_ATTENTION=1` and `OLLAMA_KV_CACHE_TYPE=q8_0` to fit about twice the context in the same VRAM."
        ]
      },
      {
        heading: "4. Exact VRAM Cost of Raising Context from 4K to 32K",
        body: "Every doubling of num_ctx doubles your KV Cache memory footprint. On a 14B model with default FP16 KV Cache, jumping from 4K to 32K context can add over 3.5 GB of VRAM\u2014pushing an 8GB or 12GB GPU into slow CPU RAM offloading. Always pair larger context windows with OLLAMA_FLASH_ATTENTION=1 and OLLAMA_KV_CACHE_TYPE=q8_0 to cut KV memory nearly in half while keeping long-document recall sharp, and confirm 100% GPU usage with ollama ps after sending a long prompt.",
        code: "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 OLLAMA_CONTEXT_LENGTH=16384 ollama serve"
      }
    ],
    relatedLinks: [
      { label: "Speed up Ollama with Flash Attention + Q8 KV cache", href: "/guides/speed-up-ollama-lm-studio-flash-attention-kv-cache/" },
      { label: "VRAM by context length per model", href: "/vram-requirements/" }
    ]
  },
  {
    slug: "move-ollama-models-to-another-drive",
    title: "Move Ollama Models to Another Drive (OLLAMA_MODELS)",
    metaTitle: "Change Ollama Model Location: Move Models to Another Drive (2026)",
    metaDesc: "Ollama filling your C: drive or home folder? Set OLLAMA_MODELS to move models to another disk on Windows, macOS and Linux, without re-downloading.",
    badge: "How-to · Ollama",
    readTime: "3 min read",
    summary: "Models live in `~/.ollama/models` (Windows: `C:\\Users\\<you>\\.ollama\\models`) and quickly reach 50–200 GB. Point the `OLLAMA_MODELS` variable at a bigger drive and copy the existing folder over.",
    quickFixCmd: "OLLAMA_MODELS=/mnt/bigdisk/ollama",
    sections: [
      {
        heading: "1. Windows",
        body: "Quit Ollama from the tray, move the folder, set a user environment variable, then start Ollama again.",
        code: "robocopy \"%USERPROFILE%\\.ollama\\models\" \"D:\\ollama\\models\" /E /MOVE\nsetx OLLAMA_MODELS \"D:\\ollama\\models\"\n# reopen Ollama, then check:\nollama list"
      },
      {
        heading: "2. macOS",
        body: "Quit Ollama, move the folder, set the variable for GUI apps, and reopen Ollama.",
        code: "mv ~/.ollama/models /Volumes/External/ollama-models\nlaunchctl setenv OLLAMA_MODELS /Volumes/External/ollama-models"
      },
      {
        heading: "3. Linux (systemd service)",
        body: "The service runs as the `ollama` user, so that user must own the new folder.",
        code: "sudo systemctl stop ollama\nsudo mkdir -p /mnt/bigdisk/ollama\nsudo rsync -a /usr/share/ollama/.ollama/models/ /mnt/bigdisk/ollama/\nsudo chown -R ollama:ollama /mnt/bigdisk/ollama\nsudo systemctl edit ollama\n# [Service]\n# Environment=\"OLLAMA_MODELS=/mnt/bigdisk/ollama\"\nsudo systemctl daemon-reload && sudo systemctl start ollama"
      },
      {
        heading: "4. If `ollama list` is empty afterwards",
        body: "The server is still reading the old path or cannot read the new one.",
        bullets: [
          "Make sure you restarted the server, not just the terminal.",
          "The folder you point at must contain `blobs` and `manifests` directly.",
          "On Linux, check permissions and the log: `journalctl -u ollama -n 50`."
        ]
      },
      {
        heading: "4. Verify Disk Space, Permissions & Fast NVMe Load Times",
        body: "After updating OLLAMA_MODELS to a secondary D: drive or external USB4 NVMe enclosure, restart the Ollama service completely (quit the system tray icon on Windows/macOS or run systemctl restart ollama on Linux) so the daemon picks up the new path. On Linux, ensure the ollama system user owns the destination directory via chown -R ollama:ollama; otherwise pulls fail with permission denied. Avoid slow 5400 RPM mechanical HDDs for 14B\u201332B models, as loading a 20 GB GGUF from a spinning disk takes over 2 minutes compared to 4 seconds on Gen4 NVMe.",
        code: "# Linux permission fix for custom drive mount:\nsudo chown -R ollama:ollama /mnt/nvme2/ollama-models\nsudo systemctl restart ollama"
      }
    ],
    relatedLinks: [
      { label: "Run any Hugging Face GGUF in Ollama", href: "/guides/run-hugging-face-gguf-in-ollama/" },
      { label: "Ollama tool page", href: "/tool/ollama/" }
    ]
  },
  {
    slug: "ollama-keep-model-loaded-keep-alive",
    title: "Keep Ollama Models Loaded in Memory (OLLAMA_KEEP_ALIVE)",
    metaTitle: "Ollama Slow First Response? Keep Models Loaded with keep_alive (2026)",
    metaDesc: "Ollama unloads models after 5 minutes, so the next prompt waits while it reloads. Use OLLAMA_KEEP_ALIVE or the keep_alive API option to keep models in VRAM.",
    badge: "How-to · Speed",
    readTime: "3 min read",
    summary: "By default Ollama unloads a model 5 minutes after the last request. The next prompt then waits several seconds (or much longer from a slow disk) while the model loads again. You can keep it loaded longer or forever.",
    quickFixCmd: "OLLAMA_KEEP_ALIVE=-1 ollama serve",
    sections: [
      {
        heading: "1. Keep models loaded for the whole server",
        body: "Set the variable on the server. Use a duration like `1h`, or `-1` to never unload.",
        code: "OLLAMA_KEEP_ALIVE=1h ollama serve\n# never unload\nOLLAMA_KEEP_ALIVE=-1 ollama serve"
      },
      {
        heading: "2. Per request through the API",
        body: "Front-ends and scripts can set `keep_alive` on each call. `0` unloads right away, which is handy to free VRAM.",
        code: "curl http://127.0.0.1:11434/api/generate -d '{\"model\":\"qwen3.5:9b\",\"keep_alive\":-1}'\n# unload now\ncurl http://127.0.0.1:11434/api/generate -d '{\"model\":\"qwen3.5:9b\",\"keep_alive\":0}'"
      },
      {
        heading: "3. Check what is loaded",
        body: "`ollama ps` lists loaded models and when they will unload. `ollama stop <model>` frees the memory immediately.",
        code: "ollama ps\nollama stop qwen3.5:9b",
        bullets: [
          "Keeping a model loaded holds its VRAM. On 8GB–12GB cards that blocks ComfyUI or games until you stop it.",
          "Loading is mostly disk speed: keep models on an NVMe SSD, not a USB drive."
        ]
      },
      {
        heading: "4. Balancing Multi-Model Switching vs. Instant Warm Responses",
        body: "Keeping a 14B or 32B model pinned indefinitely with OLLAMA_KEEP_ALIVE=-1 eliminates 5\u201315 second cold-start delays from NVMe SSDs, making terminal coding agents and local voice pipelines feel instantaneous. However, if you also run ComfyUI, video games, or a second LLM on the same 8GB\u201316GB GPU, a permanently resident model will cause immediate CUDA Out of Memory crashes. Use 30m for focused work sessions and run ollama stop <model> whenever you switch to image or video generation.",
        code: "# Unload immediately to reclaim 100% VRAM for ComfyUI or gaming:\nollama stop qwen3.5:9b\nollama ps"
      }
    ],
    relatedLinks: [
      { label: "Speed up Ollama & LM Studio", href: "/guides/speed-up-ollama-lm-studio-flash-attention-kv-cache/" },
      { label: "Move Ollama models to an SSD", href: "/guides/move-ollama-models-to-another-drive/" }
    ]
  },
  {
    slug: "fix-torch-not-compiled-with-cuda-enabled",
    title: "Fix \"AssertionError: Torch not compiled with CUDA enabled\"",
    metaTitle: "Fix \"Torch not compiled with CUDA enabled\" in ComfyUI & Python (2026)",
    metaDesc: "ComfyUI, Stable Diffusion or Whisper crashing with \"Torch not compiled with CUDA enabled\"? You have a CPU-only PyTorch. Reinstall the CUDA build (cu128 for RTX 50-series).",
    badge: "Troubleshooting · PyTorch",
    readTime: "4 min read",
    summary: "This error means the PyTorch installed in your environment is the CPU-only build, usually because a plain `pip install torch` or another package pulled it in. Replace it with the CUDA build from the PyTorch index.",
    quickFixCmd: "python -c \"import torch; print(torch.cuda.is_available())\"",
    sections: [
      {
        heading: "1. Confirm the problem",
        body: "Run this with the same Python your app uses (the venv, or ComfyUI portable's embedded Python). A version ending in `+cpu` or `False` confirms it.",
        code: "python -c \"import torch; print(torch.__version__, torch.cuda.is_available())\"\n# ComfyUI portable (Windows):\npython_embeded\\python.exe -c \"import torch; print(torch.__version__, torch.cuda.is_available())\""
      },
      {
        heading: "2. Reinstall PyTorch with CUDA",
        body: "Uninstall, then install from the CUDA index. RTX 50-series (Blackwell) cards need a CUDA 12.8+ build (`cu128`); older RTX cards work with `cu124` or `cu128`.",
        code: "pip uninstall -y torch torchvision torchaudio\npip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128\n\n# ComfyUI portable:\npython_embeded\\python.exe -m pip uninstall -y torch torchvision torchaudio\npython_embeded\\python.exe -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128"
      },
      {
        heading: "3. Stop it from coming back",
        bullets: [
          "Install custom nodes and requirements after PyTorch, and watch for any line that downloads `torch` again.",
          "Use one venv per app so a CPU-only install from another tool cannot overwrite it.",
          "Update the NVIDIA driver: the driver must support the CUDA version of the wheel (`nvidia-smi` shows the maximum)."
        ],
        body: "The CPU build usually comes back when a custom node's requirements file lists `torch` without the CUDA index."
      },
      {
        heading: "4. On a Mac this error is expected",
        body: "Apple Silicon has no CUDA. Start ComfyUI normally (it uses Metal/MPS) and remove any `--cuda` flags or CUDA-only nodes from the workflow.",
        code: "python -c \"import torch; print(torch.backends.mps.is_available())\""
      }
    ],
    relatedLinks: [
      { label: "ComfyUI VRAM requirements", href: "/tool/comfyui/" },
      { label: "Fix CUDA out of memory in ComfyUI", href: "/guides/fix-cuda-out-of-memory-comfyui-ollama/" },
      { label: "FLUX.1 Dev VRAM requirements", href: "/vram-requirements/flux-1-dev/" }
    ]
  },
  {
    slug: "fix-lm-studio-failed-to-load-model",
    title: "Fix LM Studio \"Failed to load model\"",
    metaTitle: "Fix LM Studio \"Failed to Load Model\" Error (2026 Checklist)",
    metaDesc: "Fix LM Studio \"Failed to load model\": out of memory, key not found in model (qwen4exp, gemma4), or check_tensor_dims. Update the runtime, lower GPU offload and context.",
    badge: "Troubleshooting · LM Studio",
    readTime: "4 min read",
    summary: "LM Studio fails to load a model for three main reasons: it does not fit in memory with your current GPU offload and context settings, the runtime is too old for a new model architecture, or the download is broken.",
    quickFixCmd: "GPU Offload ↓ · Context Length ↓",
    sections: [
      {
        heading: "1. The model does not fit: lower offload and context",
        body: "In the load settings, reduce GPU Offload (layers on the GPU) and Context Length, then load again. A 14B Q4 model with a 32K context will not fit on an 8GB card even if the weights alone would.",
        bullets: [
          "Start with context 4096, then raise it once the model loads.",
          "Turn on Flash Attention and set the K/V cache to Q8_0 if your version shows those options.",
          "Check the model's size against your card on our VRAM requirements pages."
        ]
      },
      {
        heading: "2. New model, old runtime",
        body: "Brand-new architectures (a new Qwen, Gemma or GPT-OSS release) need a newer llama.cpp / MLX engine. Update LM Studio, then update the runtime in its runtime settings, and load again."
      },
      {
        heading: "3. Broken or incomplete download",
        body: "If the file size is smaller than listed on Hugging Face, or the error mentions a bad magic number or tensor count, delete the model from My Models and download it again."
      },
      {
        heading: "4. Loading guardrails are blocking it",
        body: "LM Studio can refuse to load models it thinks will overload your RAM. Lowering context usually solves it; only relax the guardrail setting if you know the model fits, otherwise your system may freeze."
      },
      {
        heading: "4. Diagnose Corrupted GGUF Downloads & Backend Runtime Mismatches",
        body: "When LM Studio throws a generic Failed to Load Model error despite sufficient VRAM, check the Developer Logs panel for two specific signatures: an unexpected EOF (meaning the GGUF download was interrupted and needs to be re-downloaded) or an unsupported model architecture (meaning your llama.cpp runtime inside LM Studio is older than a newly released 2026 model like Gemma 4 or Qwen 3.8). Update the llama.cpp or MLX runtime inside LM Studio's Discover -> Runtime tab, and temporarily disable mmap if loading from a network share or exFAT external drive.",
        code: "# Quick sanity check: verify file size matches Hugging Face LFS size\nls -lh ~/.cache/lm-studio/models/"
      }
    ],
    relatedLinks: [
      { label: "Error says \"key not found in model\"? (qwen4exp, gemma4, deepseek41)", href: "/guides/fix-ollama-key-not-found-in-model/" },
      { label: "Fix qwen4exp.context_length (Qwen4)", href: "/guides/fix-key-not-found-qwen4exp-context-length/" },
      { label: "LM Studio tool page", href: "/tool/lm-studio/" },
      { label: "Model VRAM requirements", href: "/vram-requirements/" },
      { label: "Ollama vs LM Studio speed tuning", href: "/guides/speed-up-ollama-lm-studio-flash-attention-kv-cache/" }
    ]
  },
  {
    slug: "llama-cpp-gpu-layers-ngl",
    title: "llama.cpp GPU Offload: How to Set -ngl and Fix Out of Memory",
    metaTitle: "llama.cpp -ngl Explained: GPU Layers, Offload & CUDA OOM Fix (2026)",
    metaDesc: "How many layers should you put on the GPU in llama.cpp? Use -ngl 99 when the model fits, lower it when it does not, and use -fa with a Q8 KV cache for longer context.",
    badge: "How-to · llama.cpp",
    readTime: "5 min read",
    summary: "`-ngl` (`--n-gpu-layers`) sets how many model layers run on the GPU. All layers on the GPU is fastest; every layer left on the CPU slows generation. If you hit CUDA out of memory, lower `-ngl` or the context until it fits.",
    quickFixCmd: "llama-server -m model.gguf -ngl 99 -c 8192",
    sections: [
      {
        heading: "1. Start with everything on the GPU",
        body: "`-ngl 99` means \"as many layers as the model has\". If the model plus context fits in VRAM, this is all you need.",
        code: "llama-server -m qwen3.5-9b-Q4_K_M.gguf -ngl 99 -c 8192 --port 8080"
      },
      {
        heading: "2. Out of memory? Lower -ngl step by step",
        body: "Check the startup log for the layer count (for example `offloaded 40/41 layers`). Lower `-ngl` by a few layers until it loads. Each layer on the CPU costs speed, so try shrinking the context first.",
        code: "llama-server -m model.gguf -ngl 30 -c 8192"
      },
      {
        heading: "3. Fit more context in the same VRAM",
        body: "Flash attention plus a quantized KV cache roughly halves context memory.",
        code: "llama-server -m model.gguf -ngl 99 -c 16384 -fa -ctk q8_0 -ctv q8_0",
        bullets: [
          "Older builds use `-fa` as an on/off switch; newer ones accept `-fa on`. Run `llama-server --help` to check yours.",
          "On MoE models, keeping experts on the CPU (`--n-cpu-moe`, or `-ot` rules in newer builds) is often faster than lowering `-ngl`."
        ]
      },
      {
        heading: "4. Check the GPU is used at all",
        body: "If the log never mentions CUDA, Metal or Vulkan, you are running a CPU-only build. Download the release matching your GPU (CUDA, Vulkan, or Metal on Mac) or rebuild with the right flag.",
        code: "nvidia-smi   # VRAM use should jump when the model loads"
      },
      {
        heading: "4. Tune Split-Mode & Tensor Splits for Partial Offload or Dual GPUs",
        body: "Setting -ngl 999 offloads every transformer layer to VRAM when the model fits cleanly. When a 32B or 70B model exceeds a single card's memory, reduce -ngl in steps of 4 layers until nvidia-smi shows ~500 MB of free headroom\u2014leaving too little headroom causes sudden OOM crashes as conversation context grows. On multi-GPU rigs (such as dual RTX 3090s or RTX 4060 Ti + RTX 3060), combine -ngl 999 with --tensor-split to balance weights proportionally across both cards.",
        code: "llama-server -m model-q4_k_m.gguf -ngl 999 -c 16384 -fa --cache-type-k q8_0 --cache-type-v q8_0"
      }
    ],
    relatedLinks: [
      { label: "llama.cpp tool page", href: "/tool/llama-cpp/" },
      { label: "VRAM & KV cache calculator", href: "/vram-calculator/" },
      { label: "Model VRAM requirements", href: "/vram-requirements/" }
    ]
  },
  {
    slug: "fix-wsl2-nvidia-gpu-not-detected",
    title: "Fix NVIDIA GPU Not Detected in WSL2 (nvidia-smi not found)",
    metaTitle: "Fix NVIDIA GPU Not Detected in WSL2 for Ollama & PyTorch (2026)",
    metaDesc: "nvidia-smi missing or CUDA not available in WSL2? Install the Windows NVIDIA driver only, update WSL, and never install a Linux display driver inside WSL.",
    badge: "Troubleshooting · WSL2",
    readTime: "4 min read",
    summary: "In WSL2 the GPU comes from the Windows NVIDIA driver. The most common mistake is installing a Linux NVIDIA driver inside WSL, which breaks it. Install the driver on Windows only and update WSL.",
    quickFixCmd: "wsl --update",
    sections: [
      {
        heading: "1. Install or update the driver on Windows",
        body: "Install the current NVIDIA Game Ready or Studio driver in Windows. Do not install any `nvidia-driver-*` package inside Ubuntu.",
        code: "# PowerShell (Windows)\nwsl --update\nwsl --shutdown"
      },
      {
        heading: "2. Check from inside WSL",
        body: "The WSL copy of nvidia-smi lives in `/usr/lib/wsl/lib`. If it runs there but not by name, your PATH is the problem.",
        code: "/usr/lib/wsl/lib/nvidia-smi\nls /usr/lib/wsl/lib | grep -i cuda"
      },
      {
        heading: "3. If you installed a Linux driver by mistake",
        body: "Remove it, then restart WSL.",
        code: "sudo apt remove --purge '^nvidia-.*'\nsudo apt autoremove\n# PowerShell\nwsl --shutdown",
        bullets: [
          "If you need the CUDA toolkit (to compile), use NVIDIA's WSL-Ubuntu toolkit package, which has no driver.",
          "Ollama, PyTorch wheels and llama.cpp CUDA builds do not need the toolkit, only the Windows driver."
        ]
      },
      {
        heading: "4. Make sure you are on WSL 2, not WSL 1",
        body: "GPU access only works in WSL 2.",
        code: "wsl -l -v\n# convert if needed\nwsl --set-version Ubuntu 2"
      },
      {
        heading: "4. Verify CUDA Libraries & Prevent Future WSL2 Driver Conflicts",
        body: "The most common mistake in WSL2 is installing a full Linux NVIDIA display driver inside Ubuntu, which overwrites Microsoft's libcuda.so stub and breaks GPU passthrough completely. Always install the Game Ready or Studio driver exclusively on the Windows host, then verify that /usr/lib/wsl/lib/libcuda.so.1 exists inside WSL2. If you run Ollama inside Docker on WSL2, confirm the NVIDIA Container Toolkit is active and pass --gpus all when starting containers.",
        code: "ls -la /usr/lib/wsl/lib/libcuda.so*\n# Test inside Docker on WSL2:\ndocker run --rm --gpus all nvidia/cuda:12.4.0-base-ubuntu22.04 nvidia-smi"
      }
    ],
    relatedLinks: [
      { label: "Fix Ollama using CPU instead of GPU", href: "/guides/fix-ollama-using-cpu-instead-of-gpu/" },
      { label: "Fix \"Torch not compiled with CUDA\"", href: "/guides/fix-torch-not-compiled-with-cuda-enabled/" }
    ]
  },
  {
    slug: "run-ollama-on-amd-gpu-rocm",
    title: "Run Ollama on an AMD GPU (ROCm and HSA_OVERRIDE_GFX_VERSION)",
    metaTitle: "Run Ollama on AMD Radeon GPUs with ROCm (2026 Setup & Fixes)",
    metaDesc: "Ollama ignoring your Radeon card? Use the ROCm build or Docker image, and set HSA_OVERRIDE_GFX_VERSION for RDNA2/RDNA3 cards that ROCm does not officially list.",
    badge: "How-to · AMD",
    readTime: "5 min read",
    summary: "Ollama supports many Radeon cards through ROCm. Officially supported cards work out of the box; many others work if you tell ROCm to treat them as a close supported chip with `HSA_OVERRIDE_GFX_VERSION`.",
    quickFixCmd: "HSA_OVERRIDE_GFX_VERSION=10.3.0 ollama serve",
    sections: [
      {
        heading: "1. Linux: install and check detection",
        body: "The standard install script sets up the ROCm libraries when it finds an AMD GPU. Check the server log for the detected GPU.",
        code: "curl -fsSL https://ollama.com/install.sh | sh\njournalctl -u ollama -n 100 --no-pager | grep -iE \"amdgpu|rocm|gfx\""
      },
      {
        heading: "2. Card not supported? Override the GFX version",
        body: "If the log says your gfx target is unsupported, set the override to the nearest supported family and restart the service.",
        code: "sudo systemctl edit ollama\n# [Service]\n# Environment=\"HSA_OVERRIDE_GFX_VERSION=10.3.0\"   # RDNA2, e.g. RX 6600/6700\n# Environment=\"HSA_OVERRIDE_GFX_VERSION=11.0.0\"   # RDNA3, e.g. RX 7600\nsudo systemctl daemon-reload && sudo systemctl restart ollama",
        bullets: [
          "Pick the value from the same generation as your card; a wrong value usually crashes on load.",
          "Systems with an AMD iGPU plus a Radeon card may need `ROCR_VISIBLE_DEVICES=0` to pick the right one."
        ]
      },
      {
        heading: "3. Docker",
        body: "Use the `rocm` image and pass the GPU devices through.",
        code: "docker run -d --device /dev/kfd --device /dev/dri \\\n  -v ollama:/root/.ollama -p 11434:11434 \\\n  --name ollama ollama/ollama:rocm"
      },
      {
        heading: "4. Windows",
        body: "The Windows app supports a set of recent Radeon cards directly. If yours is not detected, check the server log, update the AMD driver, and check Ollama's GPU support docs for your exact model."
      },
      {
        heading: "4. Troubleshoot HSA_OVERRIDE_GFX_VERSION & Verify ROCm Offload",
        body: "Consumer Radeon cards like the RX 6700 XT, RX 7800 XT, or RX 9070 XT sometimes fall back to CPU because their exact gfx architecture ID is not whitelisted in the bundled ROCm build. Setting HSA_OVERRIDE_GFX_VERSION (for example, 10.3.0 for RDNA2 or 11.0.0 for RDNA3) inside your systemd override or shell environment unlocks full HIP acceleration immediately. Confirm the GPU is active by watching VRAM utilization climb in rocm-smi while running a prompt, and verify 100% GPU in ollama ps.",
        code: "export HSA_OVERRIDE_GFX_VERSION=11.0.0\nrocm-smi --showmeminfo vram"
      }
    ],
    relatedLinks: [
      { label: "Fix Ollama using CPU instead of GPU", href: "/guides/fix-ollama-using-cpu-instead-of-gpu/" },
      { label: "Best 16GB VRAM local AI", href: "/best-offline-ai-for-16gb-vram/" }
    ]
  },
  {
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
    "slug": "fix-comfyui-pinned-memory-gguf-error",
    "title": "Fix ComfyUI Pinned Memory Errors with GGUF Models (--disable-pinned-memory)",
    "metaTitle": "ComfyUI --disable-pinned-memory & --disable-async-offload Fix",
    "metaDesc": "ComfyUI crashing on pinned memory with GGUF models or low RAM? When to use --disable-pinned-memory, --disable-async-offload and the cache flags.",
    "badge": "Troubleshooting · ComfyUI",
    "readTime": "5 min read",
    "summary": "Pinned (page-locked) host memory lets ComfyUI copy offloaded weights to the GPU faster, but it has to come out of real RAM. On PCs with 16-32 GB of RAM, or when a big GGUF model is offloading, that allocation can fail. Start ComfyUI with --disable-pinned-memory; if it still fails while weights are being streamed, add --disable-async-offload. Then cut RAM use with --cache-none.",
    "quickFixCmd": "python main.py --disable-pinned-memory --disable-async-offload",
    "sections": [
      {
        "heading": "1. The two flags, and what each one turns off",
        "body": "Both flags are in ComfyUI's comfy/cli_args.py. Try them one at a time so you know which one fixed it, because each one costs some speed.",
        "bullets": [
          "--disable-pinned-memory: stops ComfyUI from using pinned memory. Use this first when the error mentions pinned memory, cudaHostAlloc or a host allocation failure.",
          "--disable-async-offload: turns off async weight offloading, which is on by default for NVIDIA GPUs. Use it when crashes or stalls happen while weights move between RAM and VRAM.",
          "--async-offload 1: a middle option that keeps async offload but with one stream instead of the default."
        ]
      },
      {
        "heading": "2. Where to add them",
        "body": "Windows portable: edit run_nvidia_gpu.bat and add the flags to the end of the line that starts ComfyUI. Manual install: add them to your python main.py command. Restart ComfyUI after changing them.",
        "code": ".\\python_embeded\\python.exe -s ComfyUI\\main.py --windows-standalone-build --disable-pinned-memory --disable-async-offload\n\n# manual install\npython main.py --disable-pinned-memory --disable-async-offload"
      },
      {
        "heading": "3. Lower RAM use with the cache flags",
        "body": "Current ComfyUI caches by RAM pressure by default (--cache-ram). Only one cache mode can be used at a time. On a low-RAM PC, --cache-none uses the least memory but re-runs every node each time. --cache-lru N keeps the results of N nodes, which is not the same as N models and may use more memory.",
        "code": "# lowest RAM use (slower: every node runs again each time)\npython main.py --disable-pinned-memory --cache-none\n\n# keep a small number of cached node results\npython main.py --disable-pinned-memory --cache-lru 10"
      },
      {
        "heading": "4. Give Windows enough virtual memory",
        "body": "Large GGUF files and offloaded weights need committed memory. If the Windows page file is very small or turned off, loads can fail even when the GPU has room. Let Windows manage the page file size on an SSD with plenty of free space, close RAM-heavy apps (browsers, Discord, game launchers), then try again."
      },
      {
        "heading": "5. ComfyUI-GGUF says already_installed",
        "body": "ComfyUI Manager reports already_installed when the ComfyUI-GGUF folder is already in custom_nodes. Reinstalling will not fix a loading error. Restart ComfyUI and read the start-up log: if the node failed to import, the log names the missing package. Update the node through Manager or with git pull in custom_nodes/ComfyUI-GGUF, then install its requirements with the same Python that runs ComfyUI.",
        "code": "cd ComfyUI/custom_nodes/ComfyUI-GGUF\ngit pull\n# portable build: run from the ComfyUI_windows_portable folder\n.\\python_embeded\\python.exe -m pip install -r ComfyUI\\custom_nodes\\ComfyUI-GGUF\\requirements.txt"
      },
      {
        "heading": "6. GGUF node needs Dynamic VRAM",
        "body": "Newer ComfyUI-GGUF loaders can require Dynamic VRAM, which ComfyUI turns on by default for NVIDIA on Windows and Linux. If you see an error saying Dynamic VRAM is not enabled, remove --disable-dynamic-vram from your launch line. Note that --lowvram does nothing while Dynamic VRAM is on; see the ComfyUI GPU limit guide below."
      }
    ],
    "relatedLinks": [
      {
        "label": "Limit ComfyUI VRAM (--reserve-vram, Dynamic VRAM)",
        "href": "/guides/comfyui-limit-vram-reserve-vram/"
      },
      {
        "label": "Fix Windows shared GPU memory slowdown",
        "href": "/guides/fix-nvidia-shared-gpu-memory-slowdown/"
      },
      {
        "label": "Check a GGUF file size before downloading",
        "href": "/vram-calculator/"
      }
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
    "slug": "fix-nvidia-shared-gpu-memory-slowdown",
    "title": "Fix Slow Local AI When Windows Spills VRAM into Shared GPU Memory",
    "metaTitle": "Shared GPU Memory Slowdown: NVIDIA Sysmem Fallback Fix",
    "metaDesc": "Local LLM or ComfyUI suddenly crawling on Windows with no out-of-memory error? The NVIDIA driver is spilling VRAM into shared GPU memory. Turn it off per app.",
    "badge": "Troubleshooting · Windows & CUDA",
    "readTime": "5 min read",
    "summary": "Since driver 536.40, NVIDIA on Windows can put CUDA memory in system RAM when VRAM is full instead of returning an out-of-memory error. Windows (WDDM) then pages that memory over PCIe, so the job keeps running but becomes far slower. Driver 546.01 and later let you turn this off per program: NVIDIA Control Panel, Manage 3D settings, Program Settings, add the python.exe or app, set CUDA - Sysmem Fallback Policy to Prefer No Sysmem Fallback.",
    "quickFixCmd": "nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv -l 1",
    "sections": [
      {
        "heading": "1. Check that this is your problem",
        "body": "Open Task Manager, Performance, GPU while the job is running. If Dedicated GPU memory is at or near the card's total and Shared GPU memory keeps rising, the driver is spilling into system RAM. The same symptom shows up as tokens per second dropping sharply in Ollama or LM Studio, or ComfyUI steps taking many times longer, with no error.",
        "code": "# watch dedicated VRAM use once per second\nnvidia-smi --query-gpu=name,memory.total,memory.used --format=csv -l 1"
      },
      {
        "heading": "2. Why there is no out-of-memory error",
        "body": "On Windows, CUDA asks the WDDM driver model for memory and WDDM manages GPU memory with system memory as a fallback, a bit like virtual memory. NVIDIA added that fallback for CUDA in driver 536.40. The allocation succeeds, so the app never sees an error; the cost shows up as speed instead. The fallback is part of the Windows driver; on Linux the same job usually stops with a normal out-of-memory error instead."
      },
      {
        "heading": "3. Turn the fallback off for one program (driver 546.01+)",
        "body": "NVIDIA's own instructions set it per program, not globally. Use the exact executable that runs your AI app, for example the python.exe inside ComfyUI's python_embeded folder, not a system-wide Python.",
        "bullets": [
          "Start the app, open Task Manager, right-click its python.exe (or ollama.exe / the LM Studio process) and choose Open file location to get the exact path.",
          "Right-click the desktop, open NVIDIA Control Panel, then 3D Settings, Manage 3D settings, Program Settings.",
          "Click Add, Browse, and select that executable.",
          "Set CUDA - Sysmem Fallback Policy to Prefer No Sysmem Fallback and click Apply.",
          "Restart the app. The change does not apply to a process that is already running.",
          "To undo it, select the same program and set the policy back to Driver Default."
        ]
      },
      {
        "heading": "4. What happens after you turn it off",
        "body": "The app will now get a real out-of-memory error when it runs out of VRAM. That is the point: the app can then use its own offloading, which is much faster than driver paging. In Ollama and llama.cpp that means fewer GPU layers or a smaller quantization; in ComfyUI the built-in offloading takes over. If you get OOM right away, pick a smaller model or quantization rather than switching the fallback back on."
      },
      {
        "heading": "5. Free VRAM the desktop is using",
        "body": "Windows, browsers and chat apps can hold a gigabyte or more of VRAM on the card that drives your monitor, and that comes straight out of what your model can use.",
        "bullets": [
          "Check the per-app numbers in Task Manager, Details tab, with the Dedicated GPU memory column turned on.",
          "Turn off hardware acceleration in apps you keep open, such as Discord or Slack, and close browser tabs you do not need.",
          "If your CPU has integrated graphics, plugging the monitor into the motherboard frees the NVIDIA card's VRAM for AI work.",
          "In ComfyUI, leave room with --reserve-vram; in Ollama, check ollama ps to see whether the model is fully on the GPU."
        ]
      }
    ],
    "relatedLinks": [
      {
        "label": "Limit ComfyUI VRAM (--reserve-vram, Dynamic VRAM)",
        "href": "/guides/comfyui-limit-vram-reserve-vram/"
      },
      {
        "label": "What runs on an 8GB GPU",
        "href": "/vram/8gb/"
      },
      {
        "label": "Fix Ollama using CPU instead of GPU",
        "href": "/guides/fix-ollama-using-cpu-instead-of-gpu/"
      }
    ]
  },
  {
    slug: "fix-key-not-found-qwen4exp-context-length",
    title: "Fix \"key not found in model: qwen4exp.context_length\"",
    metaTitle: "Fix key not found in model: qwen4exp.context_length",
    metaDesc: "LM Studio or llama.cpp says \"key not found in model: qwen4exp.context_length\" or \"unknown pre-tokenizer type: 'qwen4'\"? You need llama.cpp b12969 (Dec 3, 2026) or newer. Steps inside.",
    badge: "Troubleshooting · Qwen4 · LM Studio & llama.cpp",
    readTime: "3 min read",
    summary: "This error means the GGUF file uses the `qwen4exp` architecture, shared by Qwen4 (e.g. Qwen4-35B-A3B) and Qwen3.8 Flash Next, but your LM Studio runtime, Ollama or llama.cpp build does not know that architecture yet, so it cannot find the keys it expects. The file is usually fine: update the runtime and load it again.",
    quickFixCmd: "llama-cli --version",
    sections: [
      {
        heading: "1. What the error actually means",
        body: "Every GGUF stores its settings under the architecture name, for example `qwen4exp.context_length` or `qwen4exp.block_count`. When the loader does not support `qwen4exp`, it looks up keys that do not exist and stops with `error loading model hyperparameters: key not found in model`. Redownloading the same file will not help.",
        bullets: [
          "Full LM Studio message: `Failed to load model. error loading model: error loading model hyperparameters: key not found in model: qwen4exp.context_length`.",
          "The same pattern appears with any brand-new architecture: only the name before `.context_length` changes."
        ]
      },
      {
        heading: "Which version you actually need: b12969 or newer",
        body: "llama.cpp added the `qwen4exp` architecture in build b10660 (Aug 27, 2026), but the matching `qwen4` tokenizer only in build b12969 (Dec 3, 2026). A runtime between those two gets past this error and then stops with `error loading model vocabulary: unknown pre-tokenizer type: 'qwen4'`. So the real minimum for Qwen4 and Qwen3.8 Flash Next GGUFs is b12969, or an LM Studio / Ollama release from after Dec 3, 2026.",
        code: "llama-cli --version\n# needs: version b12969 or higher"
      },
      {
        heading: "2. LM Studio: update the llama.cpp runtime",
        body: "LM Studio ships its inference engine separately from the app. Updating the app alone is not always enough.",
        bullets: [
          "Open **Developer / Power User** mode, then go to the **Runtime** (Mission Control → Runtime) page.",
          "Update the **llama.cpp** runtime that matches your hardware (CUDA, Vulkan or Metal) to the newest version, and select it as active.",
          "If no runtime with Qwen4 support is out yet, switch to the **Beta** update channel or wait a few days after the model's release.",
          "Restart LM Studio and load the model again."
        ]
      },
      {
        heading: "3. llama.cpp: pull and rebuild",
        body: "Support for a new architecture lands in llama.cpp first. Use a build from after the model's release date.",
        code: "cd llama.cpp\ngit pull\ncmake -B build -DGGML_CUDA=ON   # or -DGGML_METAL=ON on Mac\ncmake --build build --config Release -j\n./build/bin/llama-cli --version"
      },
      {
        heading: "4. Ollama: update the app or use the official tag",
        body: "Ollama bundles its own engine. Update to the latest release, then pull the model from the Ollama library instead of importing a third-party GGUF.",
        code: "ollama --version\n# update from ollama.com, then:\nollama run qwen4:35b-a3b"
      },
      {
        heading: "5. Still failing? Check the file and your memory",
        body: "After updating, a different error usually means a different problem.",
        bullets: [
          "Experimental GGUFs uploaded before official support can have a broken header. Use a build from Unsloth, bartowski or the official Qwen repo.",
          "Qwen4 35B-A3B needs about 36–37 GB at 4-bit. On 24–32 GB cards it loads only with expert layers offloaded to system RAM."
        ]
      }
    ],
    relatedLinks: [
      { label: "Qwen4 35B-A3B VRAM Requirements", href: "/vram-requirements/qwen-4-35b-a3b/" },
      { label: "Fix \"key not found in model\" (all models)", href: "/guides/fix-ollama-key-not-found-in-model/" },
      { label: "Fix LM Studio \"Failed to load model\"", href: "/guides/fix-lm-studio-failed-to-load-model/" }
    ]
  },
];
