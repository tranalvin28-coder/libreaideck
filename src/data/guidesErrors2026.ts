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
    metaDesc: "LM Studio says \"Failed to load model\" or \"Error loading model\"? Lower GPU offload and context, update the runtime, and check the model architecture is supported.",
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
  }
];
