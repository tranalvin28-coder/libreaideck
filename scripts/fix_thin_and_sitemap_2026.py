#!/usr/bin/env python3
import json, pathlib, re, subprocess, sys, xml.etree.ElementTree as ET

root = pathlib.Path(".")

# 1. Expand src/pages/guides/opencode-ollama-local-coding-agent.astro (+260w)
oc_file = root / "src/pages/guides/opencode-ollama-local-coding-agent.astro"
if oc_file.exists():
    txt = oc_file.read_text(encoding="utf-8")
    MARKER = "<!-- 2026_OPENCODE_DEEP_EXPANSION -->"
    if MARKER not in txt and "</main>" in txt:
        extra = """<!-- 2026_OPENCODE_DEEP_EXPANSION -->
    <section class="rounded-2xl border border-slate-800 bg-slate-900/65 p-5 md:p-6 space-y-4 text-sm text-slate-300 leading-relaxed">
      <h2 class="text-xl font-bold text-white">Troubleshooting Common OpenCode + Ollama Errors</h2>
      <div class="space-y-3">
        <div>
          <h3 class="text-base font-bold text-emerald-300">1. "Connection Refused" on localhost:11434</h3>
          <p>
            OpenCode communicates with Ollama through its OpenAI-compatible HTTP endpoint (<code class="text-emerald-300">http://localhost:11434/v1</code>). If you run OpenCode inside WSL2 or a Docker container while Ollama runs on the Windows or macOS host, <code class="text-emerald-300">localhost</code> will not route across the VM boundary. Start Ollama with <code class="text-emerald-300">OLLAMA_HOST=0.0.0.0</code> and point <code class="text-sky-300">baseURL</code> to <code class="text-sky-300">http://host.docker.internal:11434/v1</code> or your host LAN IP.
          </p>
        </div>
        <div>
          <h3 class="text-base font-bold text-emerald-300">2. Agent Loops or Repeats the Same File Diff</h3>
          <p>
            Small 7B–9B models occasionally get stuck repeating a patch when temperature is set too high or context overflows. Lower <code class="text-emerald-300">temperature</code> to <code class="text-emerald-300">0.2</code> inside your Ollama Modelfile, clear stale conversation history with <code class="text-emerald-300">/clear</code> between unrelated tasks, and keep only the active directory in scope so the model does not waste 10,000 tokens reading lockfiles or build artifacts.
          </p>
        </div>
        <div>
          <h3 class="text-base font-bold text-emerald-300">3. Slow Time-to-First-Token on Large Repositories</h3>
          <p>
            Every time you switch files, Ollama re-evaluates the prompt prefix unless KV Cache reuse is active. Keep <code class="text-emerald-300">OLLAMA_KEEP_ALIVE=30m</code> enabled during coding sessions so your GPU never unloads the model between terminal prompts, and always verify <code class="text-emerald-300">100% GPU</code> in <code class="text-emerald-300">ollama ps</code>.
          </p>
        </div>
      </div>
    </section>
"""
        idx = txt.rfind("</main>")
        txt = txt[:idx] + extra + "\n  " + txt[idx:]
        oc_file.write_text(txt, encoding="utf-8")
        print("[OK] Expanded opencode-ollama-local-coding-agent.astro")

# 2. Expand src/pages/guides/best-local-llms-december-2026.astro (+220w)
bm_file = root / "src/pages/guides/best-local-llms-december-2026.astro"
if bm_file.exists():
    txt = bm_file.read_text(encoding="utf-8")
    MARKER = "<!-- 2026_BEST_LLMS_DEEP_EXPANSION -->"
    if MARKER not in txt and "</main>" in txt:
        extra = """<!-- 2026_BEST_LLMS_DEEP_EXPANSION -->
    <section class="rounded-2xl border border-slate-800 bg-slate-900/65 p-5 md:p-6 space-y-4 text-sm text-slate-300 leading-relaxed">
      <h2 class="text-xl font-bold text-white">How to Benchmark Any New Model on Your Own GPU in 60 Seconds</h2>
      <p>
        Synthetic leaderboards rarely reflect real-world local performance because prompt-processing speed (prefill) and long-context degradation vary wildly by GPU architecture. Before committing to a 15–20 GB download, run a quick standardized check in Ollama with verbose timing enabled (<code class="text-emerald-300">ollama run &lt;model&gt; --verbose</code>).
      </p>
      <ul class="list-disc list-inside space-y-2">
        <li><strong>Prompt Eval Rate (prefill):</strong> Measures how fast your GPU ingests codebases or PDFs. Expect 300–1,200+ tok/s on modern NVIDIA CUDA cards and 80–250 tok/s on Apple Silicon.</li>
        <li><strong>Eval Rate (generation):</strong> Measures live reading speed. Anything above <strong>20 tok/s</strong> feels comfortable for chat; <strong>45+ tok/s</strong> is ideal for multi-step coding agents like OpenCode or Aider.</li>
        <li><strong>VRAM Headroom Check:</strong> Always leave at least <strong>1.0–1.5 GB</strong> of free VRAM below your card's physical capacity so Windows/Linux display buffers and 16K–32K KV Caches never trigger silent PCIe RAM offloading.</li>
      </ul>
    </section>
"""
        idx = txt.rfind("</main>")
        txt = txt[:idx] + extra + "\n  " + txt[idx:]
        bm_file.write_text(txt, encoding="utf-8")
        print("[OK] Expanded best-local-llms-december-2026.astro")

# 3. Expand the 9 thin error guides in src/data/guidesErrors2026.ts
err_file = root / "src/data/guidesErrors2026.ts"
if err_file.exists():
    etxt = err_file.read_text(encoding="utf-8")

    EXTRA_SECTIONS = {
        "fix-wsl2-nvidia-gpu-not-detected": {
            "heading": "4. Verify CUDA Libraries & Prevent Future WSL2 Driver Conflicts",
            "body": "The most common mistake in WSL2 is installing a full Linux NVIDIA display driver inside Ubuntu, which overwrites Microsoft's libcuda.so stub and breaks GPU passthrough completely. Always install the Game Ready or Studio driver exclusively on the Windows host, then verify that /usr/lib/wsl/lib/libcuda.so.1 exists inside WSL2. If you run Ollama inside Docker on WSL2, confirm the NVIDIA Container Toolkit is active and pass --gpus all when starting containers.",
            "code": "ls -la /usr/lib/wsl/lib/libcuda.so*\n# Test inside Docker on WSL2:\ndocker run --rm --gpus all nvidia/cuda:12.4.0-base-ubuntu22.04 nvidia-smi"
        },
        "ollama-keep-model-loaded-keep-alive": {
            "heading": "4. Balancing Multi-Model Switching vs. Instant Warm Responses",
            "body": "Keeping a 14B or 32B model pinned indefinitely with OLLAMA_KEEP_ALIVE=-1 eliminates 5–15 second cold-start delays from NVMe SSDs, making terminal coding agents and local voice pipelines feel instantaneous. However, if you also run ComfyUI, video games, or a second LLM on the same 8GB–16GB GPU, a permanently resident model will cause immediate CUDA Out of Memory crashes. Use 30m for focused work sessions and run ollama stop <model> whenever you switch to image or video generation.",
            "code": "# Unload immediately to reclaim 100% VRAM for ComfyUI or gaming:\nollama stop qwen3.5:9b\nollama ps"
        },
        "fix-ollama-address-already-in-use": {
            "heading": "4. Run Multiple Isolated Ollama Instances on Custom Ports",
            "body": "When port 11434 is already bound, it almost always means the background desktop tray app (Windows/macOS) or systemd daemon (Linux) is already serving requests—you do not need to run ollama serve again in a terminal. If you intentionally want a second isolated instance (for example, one GPU pinned to an embeddings model and another GPU serving a 32B coding model), assign a distinct OLLAMA_HOST port and CUDA_VISIBLE_DEVICES index so both daemons coexist cleanly without socket collisions.",
            "code": "CUDA_VISIBLE_DEVICES=1 OLLAMA_HOST=127.0.0.1:11435 ollama serve\n# Query the second instance:\nOLLAMA_HOST=127.0.0.1:11435 ollama run nomic-embed-text"
        },
        "move-ollama-models-to-another-drive": {
            "heading": "4. Verify Disk Space, Permissions & Fast NVMe Load Times",
            "body": "After updating OLLAMA_MODELS to a secondary D: drive or external USB4 NVMe enclosure, restart the Ollama service completely (quit the system tray icon on Windows/macOS or run systemctl restart ollama on Linux) so the daemon picks up the new path. On Linux, ensure the ollama system user owns the destination directory via chown -R ollama:ollama; otherwise pulls fail with permission denied. Avoid slow 5400 RPM mechanical HDDs for 14B–32B models, as loading a 20 GB GGUF from a spinning disk takes over 2 minutes compared to 4 seconds on Gen4 NVMe.",
            "code": "# Linux permission fix for custom drive mount:\nsudo chown -R ollama:ollama /mnt/nvme2/ollama-models\nsudo systemctl restart ollama"
        },
        "fix-lm-studio-failed-to-load-model": {
            "heading": "4. Diagnose Corrupted GGUF Downloads & Backend Runtime Mismatches",
            "body": "When LM Studio throws a generic Failed to Load Model error despite sufficient VRAM, check the Developer Logs panel for two specific signatures: an unexpected EOF (meaning the GGUF download was interrupted and needs to be re-downloaded) or an unsupported model architecture (meaning your llama.cpp runtime inside LM Studio is older than a newly released 2026 model like Gemma 4 or Qwen 3.8). Update the llama.cpp or MLX runtime inside LM Studio's Discover -> Runtime tab, and temporarily disable mmap if loading from a network share or exFAT external drive.",
            "code": "# Quick sanity check: verify file size matches Hugging Face LFS size\nls -lh ~/.cache/lm-studio/models/"
        },
        "ollama-increase-context-length": {
            "heading": "4. Exact VRAM Cost of Raising Context from 4K to 32K",
            "body": "Every doubling of num_ctx doubles your KV Cache memory footprint. On a 14B model with default FP16 KV Cache, jumping from 4K to 32K context can add over 3.5 GB of VRAM—pushing an 8GB or 12GB GPU into slow CPU RAM offloading. Always pair larger context windows with OLLAMA_FLASH_ATTENTION=1 and OLLAMA_KV_CACHE_TYPE=q8_0 to cut KV memory nearly in half while keeping long-document recall sharp, and confirm 100% GPU usage with ollama ps after sending a long prompt.",
            "code": "OLLAMA_FLASH_ATTENTION=1 OLLAMA_KV_CACHE_TYPE=q8_0 OLLAMA_CONTEXT_LENGTH=16384 ollama serve"
        },
        "fix-ollama-model-requires-more-system-memory": {
            "heading": "4. Choose the Right Quantization Step-Down Instead of Swapping",
            "body": "Ollama checks free physical RAM before allocating CPU-offloaded layers to prevent OS freezes. If a 32B Q4_K_M model (~20 GB) refuses to load on a 16GB RAM machine, closing heavy Electron apps (Chrome, Slack, VS Code) only buys 2–4 GB. Instead of forcing Linux/Windows swap—which drops speed below 0.5 tok/s—step down to an importance-matrix quantization like IQ4_XS or Q3_K_M, or switch to a 14B Q4_K_M model that fits completely inside your GPU's VRAM at 10x higher speed.",
            "code": "# Pull a lighter quantization directly from Hugging Face:\nollama run hf.co/bartowski/DeepSeek-R1-Distill-Qwen-14B-GGUF:IQ4_XS"
        },
        "llama-cpp-gpu-layers-ngl": {
            "heading": "4. Tune Split-Mode & Tensor Splits for Partial Offload or Dual GPUs",
            "body": "Setting -ngl 999 offloads every transformer layer to VRAM when the model fits cleanly. When a 32B or 70B model exceeds a single card's memory, reduce -ngl in steps of 4 layers until nvidia-smi shows ~500 MB of free headroom—leaving too little headroom causes sudden OOM crashes as conversation context grows. On multi-GPU rigs (such as dual RTX 3090s or RTX 4060 Ti + RTX 3060), combine -ngl 999 with --tensor-split to balance weights proportionally across both cards.",
            "code": "llama-server -m model-q4_k_m.gguf -ngl 999 -c 16384 -fa --cache-type-k q8_0 --cache-type-v q8_0"
        },
        "run-ollama-on-amd-gpu-rocm": {
            "heading": "4. Troubleshoot HSA_OVERRIDE_GFX_VERSION & Verify ROCm Offload",
            "body": "Consumer Radeon cards like the RX 6700 XT, RX 7800 XT, or RX 9070 XT sometimes fall back to CPU because their exact gfx architecture ID is not whitelisted in the bundled ROCm build. Setting HSA_OVERRIDE_GFX_VERSION (for example, 10.3.0 for RDNA2 or 11.0.0 for RDNA3) inside your systemd override or shell environment unlocks full HIP acceleration immediately. Confirm the GPU is active by watching VRAM utilization climb in rocm-smi while running a prompt, and verify 100% GPU in ollama ps.",
            "code": "export HSA_OVERRIDE_GFX_VERSION=11.0.0\nrocm-smi --showmeminfo vram"
        }
    }

    patched_count = 0
    for slug, sec in EXTRA_SECTIONS.items():
        if sec["heading"] in etxt:
            continue
        m_slug = re.search(r"slug:\s*['\"]" + re.escape(slug) + r"['\"]" , etxt)
        if not m_slug:
            print(f"[WARN] Slug not found in guidesErrors2026.ts: {slug}")
            continue
        m_rel = re.search(r'\n\s*relatedLinks:\s*\[', etxt[m_slug.start():])
        if not m_rel:
            print(f"[WARN] relatedLinks anchor not found for: {slug}")
            continue
        rel_pos = m_slug.start() + m_rel.start()
        sec_close = etxt.rfind("]", m_slug.start(), rel_pos)
        if sec_close == -1:
            continue

        new_obj = (
            ",\n      {\n"
            f"        heading: {json.dumps(sec['heading'])},\n"
            f"        body: {json.dumps(sec['body'])},\n"
            f"        code: {json.dumps(sec['code'])}\n"
            "      }\n    "
        )
        before = etxt[:sec_close].rstrip()
        if before.endswith(","):
            new_obj = new_obj.lstrip(",")
        etxt = before + new_obj + etxt[sec_close:]
        patched_count += 1

    if patched_count:
        err_file.write_text(etxt, encoding="utf-8")
        print(f"[OK] Expanded {patched_count} error guides inside src/data/guidesErrors2026.ts")
    else:
        print("[OK] All 9 error guides in guidesErrors2026.ts already expanded.")

# 4. Permanently hook scripts/clean_sitemap_noindex.py into package.json build
pkg_file = root / "package.json"
if pkg_file.exists():
    pkg = json.loads(pkg_file.read_text(encoding="utf-8"))
    build_cmd = pkg.get("scripts", {}).get("build", "")
    if "clean_sitemap_noindex.py" not in build_cmd:
        pkg.setdefault("scripts", {})["build"] = f"{build_cmd} && python3 scripts/clean_sitemap_noindex.py".strip(" &")
        pkg_file.write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")
        print(f"[OK] Hooked clean_sitemap_noindex.py into package.json build script: {pkg['scripts']['build']}")
    else:
        print("[OK] clean_sitemap_noindex.py already hooked into package.json")

# 5. Run npm run build & verify 0 thin guides + 0 noindex leaked in sitemap
print("[BUILD] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

dist = root / "dist"
def clean_main(html):
    html = re.sub(r"<(script|style|nav|header|footer|noscript)[^>]*>[\s\S]*?</\1>", " ", html, flags=re.I)
    m = re.search(r"<main[^>]*>([\s\S]*?)</main>", html, flags=re.I)
    body = m.group(1) if m else html
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip().lower()

print("\n[VERIFICATION — ALL /guides/ PAGES]")
thin_guides = 0
for f in sorted((dist / "guides").glob("*/index.html")):
    wc = len(re.findall(r"[a-z0-9]+", clean_main(f.read_text(encoding="utf-8", errors="ignore"))))
    flag = "OK" if wc >= 450 else "THIN"
    if wc < 450:
        thin_guides += 1
    print(f"  {wc:>4} words  [{flag}]  /guides/{f.parent.name}/")

noindex_paths = set()
for hf in dist.rglob("index.html"):
    if 'content="noindex' in hf.read_text(encoding="utf-8", errors="ignore").lower():
        rel = "/" + str(hf.parent.relative_to(dist)).replace("\\", "/") + "/"
        noindex_paths.add(rel.replace("/./", "/"))

leaked = 0
for sm in dist.glob("sitemap-*.xml"):
    if sm.name == "sitemap-index.xml": continue
    tree = ET.parse(sm)
    for loc in tree.getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
        if loc.text and any(loc.text.strip().endswith(p) for p in noindex_paths):
            leaked += 1

print(f"\n[FINAL CHECK] Thin /guides/ (<450w): {thin_guides} | Noindex Leaked in Sitemap: {leaked}")
