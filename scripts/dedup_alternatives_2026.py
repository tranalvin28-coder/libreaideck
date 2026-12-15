#!/usr/bin/env python3
import itertools, pathlib, re, subprocess, sys, xml.etree.ElementTree as ET

root = pathlib.Path(".")
alt_file = root / "src/pages/alternatives/[paid_tool].astro"
if not alt_file.exists():
    print("[ERR] src/pages/alternatives/[paid_tool].astro not found!")
    sys.exit(1)

txt = alt_file.read_text(encoding="utf-8")

# ---------------------------------------------------------------------------
# 1. Inject GOLDEN_ALT_SLUGS + Category-Specific Unique Technical Data
# ---------------------------------------------------------------------------
MARKER_LOGIC = "// 2026_ANTI_SCALED_ALT_LOGIC"
if MARKER_LOGIC not in txt:
    logic_code = r'''
// 2026_ANTI_SCALED_ALT_LOGIC
const GOLDEN_ALT_SLUGS = new Set([
  "chatgpt", "claude", "cursor", "midjourney", "elevenlabs", "runway",
  "sora", "suno", "udio", "perplexity", "zapier", "make", "notion-ai",
  "character-ai", "chatpdf", "otter-ai", "poe", "openai-api",
  "adobe-firefly", "dall-e-3", "kling-ai", "meshy", "tripo-ai"
]);
const currentAltSlug = String(Astro.params.paid_tool || "").toLowerCase();
const isGoldenAlt = GOLDEN_ALT_SLUGS.has(currentAltSlug);

const ALT_CAT_CONTENT: Record<string, { badge: string; heading: string; bullets: string[]; tip: string }> = {
  chat: {
    badge: "Local LLM & Private Chat",
    heading: "VRAM, Context Window & Privacy Trade-offs",
    bullets: [
      "Token speed scales directly with memory bandwidth: 7B–9B Q4_K_M models (Qwen 3.5 9B, DeepSeek-R1 7B) hit 35–60 tok/s on RTX 4060/5060 8GB.",
      "Zero prompt logging: financial spreadsheets, legal drafts, and personal journals never leave your local SSD or RAM.",
      "Use Q8_0 KV Cache + Flash Attention in Ollama to push 12B–14B models to 16K context on 12GB GPUs or 16GB Apple Silicon Macs."
    ],
    tip: "Start with Ollama + Open WebUI for a ChatGPT-like browser interface with built-in document RAG."
  },
  coding: {
    badge: "Offline IDE & Coding Agents",
    heading: "Autocomplete Latency & Repo Context Benchmarks",
    bullets: [
      "Local FIM (Fill-in-the-Middle) autocomplete needs sub-200ms latency: pair Qwen 2.5 Coder 7B (5.7 GB VRAM) with Continue.dev or Tabby.",
      "For multi-file refactoring and terminal agents (Aider / Cline), step up to 14B–32B models on 12GB–24GB VRAM or Qwen 3.6 35B-A3B MoE.",
      "Eliminates rate limits during heavy debugging sprints and keeps proprietary enterprise codebases 100% air-gapped."
    ],
    tip: "Expose Ollama on http://localhost:11434/v1 and point Continue.dev or Aider directly at your local endpoint."
  },
  image: {
    badge: "Local Diffusion & Image Synthesis",
    heading: "FLUX.1 / SDXL Quantization & ComfyUI Memory Tips",
    bullets: [
      "Uncensored local generation with full LoRA, ControlNet, and IP-Adapter pipelines—no monthly credit burn or queue throttling.",
      "On 8GB VRAM GPUs, run FLUX.1 Schnell/Dev in Q4_K_S GGUF format inside ComfyUI with T5-XXL offloaded to system RAM.",
      "On 12GB–16GB GPUs (RTX 3060 12GB / 4060 Ti 16GB), FLUX.1 Dev renders high-detail 1024x1024 images natively in ~12–25 seconds."
    ],
    tip: "Use ComfyUI with --lowvram for 8GB cards; switch to Fooocus if you prefer a zero-node Midjourney-style prompt box."
  },
  video: {
    badge: "Local Text-to-Video & Motion",
    heading: "Temporal VRAM Spikes & Offload Flags",
    bullets: [
      "Video diffusion is memory-bandwidth and activation heavy: Wan 2.2 1.3B runs 480p clips on 8GB NVIDIA GPUs using --offload_model True.",
      "For 14B cinema-grade video (Wan 2.2 14B), offload the T5 text encoder to CPU RAM (--t5_cpu) on 12GB–16GB cards or run natively on 24GB.",
      "No watermarks, no per-second credit charges, and full control over seed locking and frame interpolation."
    ],
    tip: "Always generate 480p drafts first to lock camera motion before upscaling to 720p/1080p."
  },
  audio: {
    badge: "Offline Voice, TTS, ASR & Music",
    heading: "Real-Time Factor (RTF) & CPU-Friendly Execution",
    bullets: [
      "Modern open-weight speech models (Kokoro-82M, Piper, Faster-Whisper) run faster than real-time even on CPU-only laptops (0 GB VRAM).",
      "Voice cloning (F5-TTS / Chatterbox) fits comfortably inside 4GB–6GB VRAM with zero per-character API billing.",
      "Ideal for batch podcast transcription, YouTube Shorts voiceovers, and private meeting notes without uploading audio to cloud servers."
    ],
    tip: "Pair Faster-Whisper (INT8) for transcription with Kokoro TTS for near-zero-cost local audio pipelines."
  },
  auto3d: {
    badge: "Self-Hosted Agents, OCR & 3D",
    heading: "Zero Per-Task Fees & Local Pipeline Ownership",
    bullets: [
      "Self-hosted workflow engines (n8n, Activepieces, Dify) remove per-zap / per-operation pricing walls when running high-frequency automations.",
      "Local 3D mesh generation (Hunyuan3D 2.1) and PDF-to-Markdown OCR (Docling, Marker) process sensitive assets offline in bulk.",
      "Deploy via a single Docker Compose stack on a home server, Mac Mini, or $5/mo VPS with full webhook and API control."
    ],
    tip: "Connect n8n or Dify directly to your local Ollama container over Docker networking for $0/month AI workflows."
  }
};

function getAltCategory(slug: string): string {
  if (["cursor", "openai-api", "claude-computer-use", "openai-operator", "multion"].includes(slug)) return "coding";
  if (["midjourney", "dall-e-3", "dall-e", "adobe-firefly", "magnific-ai", "topaz-photo-ai"].includes(slug)) return "image";
  if (["runway", "sora", "kling-ai", "kling"].includes(slug)) return "video";
  if (["elevenlabs", "suno", "udio", "otter-ai", "assemblyai", "descript-overdub", "resemble-ai"].includes(slug)) return "audio";
  if (["zapier", "make", "meshy", "tripo-ai", "tripo", "adobe-acrobat-ocr", "relevance-ai"].includes(slug)) return "auto3d";
  return "chat";
}
const altCat = ALT_CAT_CONTENT[getAltCategory(currentAltSlug)];
'''
    # Insert right before the closing frontmatter '---'
    parts = txt.split("---", 2)
    if len(parts) < 3:
        print("[ERR] Unexpected Astro frontmatter structure in [paid_tool].astro")
        sys.exit(1)
    txt = parts[0] + "---" + parts[1] + "\n" + logic_code + "\n---" + parts[2]

    # Add noindex={!isGoldenAlt} to <BaseLayout ...>
    txt = re.sub(r"<BaseLayout(\s[^>]*?)>", lambda m: m.group(0) if "noindex=" in m.group(1) else f"<BaseLayout{m.group(1)} noindex={{!isGoldenAlt}}>", txt, count=1)

    # Inject unique category section right before ROI calculator (or </main>)
    cat_html = r'''
  <section class="my-8 rounded-2xl border border-slate-800 bg-slate-900/75 p-5 md:p-6 space-y-3">
    <span class="inline-block px-2.5 py-0.5 rounded-full bg-sky-500/15 border border-sky-500/30 text-[11px] font-mono text-sky-300">
      {altCat.badge}
    </span>
    <h2 class="text-xl font-bold text-white">{paidToolName} → Local Setup: {altCat.heading}</h2>
    <ul class="list-disc list-inside space-y-2 text-sm text-slate-300 leading-relaxed">
      {altCat.bullets.map((b) => <li>{b}</li>)}
    </ul>
    <p class="text-xs text-emerald-300 bg-emerald-950/30 border border-emerald-500/30 rounded-lg px-3 py-2">
      <strong>Pro Tip:</strong> {altCat.tip}
    </p>
  </section>
'''
    if "<!-- 2026_ALT_SAVINGS_CALCULATOR -->" in txt:
        txt = txt.replace("<!-- 2026_ALT_SAVINGS_CALCULATOR -->", cat_html + "\n  <!-- 2026_ALT_SAVINGS_CALCULATOR -->", 1)
    elif "</main>" in txt:
        idx = txt.rfind("</main>")
        txt = txt[:idx] + cat_html + "\n  " + txt[idx:]

    alt_file.write_text(txt, encoding="utf-8")
    print("[OK] Patched src/pages/alternatives/[paid_tool].astro with Golden split (23 index / 17 noindex) + 6 unique category playbooks.")
else:
    print("[OK] Anti-scaled logic already present in src/pages/alternatives/[paid_tool].astro.")

# ---------------------------------------------------------------------------
# 2. Add 301 redirects for exact duplicate /alternatives/ slugs in public/_redirects
# ---------------------------------------------------------------------------
redir_file = root / "public/_redirects"
existing_redir = redir_file.read_text(encoding="utf-8") if redir_file.exists() else ""
new_rules = [
    "/alternatives/dall-e/ /alternatives/dall-e-3/ 301",
    "/alternatives/kling/ /alternatives/kling-ai/ 301",
    "/alternatives/tripo/ /alternatives/tripo-ai/ 301",
]
added = 0
for rule in new_rules:
    if rule.split()[0] not in existing_redir:
        existing_redir = existing_redir.rstrip() + "\n" + rule + "\n"
        added += 1
if added:
    redir_file.write_text(existing_redir.lstrip("\n"), encoding="utf-8")
    print(f"[OK] Added {added} duplicate 301 redirect(s) to public/_redirects.")

# ---------------------------------------------------------------------------
# 3. Build & strip ALL noindex URLs (from /can/ AND /alternatives/) out of dist/sitemap-*.xml
# ---------------------------------------------------------------------------
print("[BUILD] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

dist = root / "dist"
noindex_paths = set()
for html_file in dist.rglob("index.html"):
    content = html_file.read_text(encoding="utf-8", errors="ignore")
    if 'content="noindex' in content.lower():
        rel = "/" + str(html_file.parent.relative_to(dist)).replace("\\", "/") + "/"
        rel = rel.replace("/./", "/")
        noindex_paths.add(rel)

ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
removed = 0
for sm in dist.glob("sitemap-*.xml"):
    if sm.name == "sitemap-index.xml":
        continue
    tree = ET.parse(sm)
    sm_root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    to_rm = []
    for url_el in sm_root.findall(f"{ns}url"):
        loc_el = url_el.find(f"{ns}loc")
        if loc_el is not None and loc_el.text:
            loc = loc_el.text.strip()
            if any(loc.endswith(p) for p in noindex_paths):
                to_rm.append(url_el)
    for el in to_rm:
        sm_root.remove(el)
        removed += 1
    tree.write(sm, encoding="utf-8", xml_declaration=True)

print(f"[SITEMAP] Total noindex pages: {len(noindex_paths)} | Removed {removed} noindex URLs from dist/sitemap-*.xml.")

# ---------------------------------------------------------------------------
# 4. Re-measure /alternatives/ 6-gram overlap after fix
# ---------------------------------------------------------------------------
def clean_text(html):
    html = re.sub(r"<(script|style|nav|header|footer)[^>]*>[\s\S]*?</\1>", " ", html, flags=re.I)
    m = re.search(r"<main[^>]*>([\s\S]*?)</main>", html, flags=re.I)
    body = m.group(1) if m else html
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip().lower()

alt_items = []
for f in sorted((dist / "alternatives").glob("*/index.html")):
    h = f.read_text(encoding="utf-8", errors="ignore")
    if 'content="noindex' in h.lower():
        continue
    words = re.findall(r"[a-z0-9]+", clean_text(h))
    g = set(tuple(words[i:i+6]) for i in range(max(0, len(words)-5)))
    alt_items.append((f.parent.name, len(words), g))

ovs = [len(a[2] & b[2]) / min(len(a[2]), len(b[2])) for a, b in itertools.combinations(alt_items, 2) if a[2] and b[2]]
avg_ov = (sum(ovs) / len(ovs) * 100) if ovs else 0.0
avg_w = int(sum(x[1] for x in alt_items) / max(1, len(alt_items)))
print(f"[AUDIT /alternatives/] Golden Indexed: {len(alt_items)} | Avg Words: {avg_w} | New 6-gram Overlap: {avg_ov:.1f}%")
