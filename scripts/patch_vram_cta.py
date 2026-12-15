import pathlib
import shutil
import sys

TARGET = pathlib.Path("src/pages/vram-requirements/[model].astro")
shutil.copy2(TARGET, "src/pages/vram-requirements/[model].astro.bak")
text = TARGET.read_text(encoding="utf-8")

if "runpod.io?ref=xhjwok0s" in text:
    print("Da co san khoi CTA trong [model].astro")
    sys.exit(0)

old_related = "const related = MODEL_LIST.filter((m) => m.slug !== model.slug && m.type === model.type).slice(0, 8);"
new_related = """const cloudGpuLabel = q4.totalGB <= 22 ? "RTX 4090 (24GB)" : q4.totalGB <= 44 ? "RTX A6000 / L40S (48GB)" : "NVIDIA A100 (80GB)";
const cloudHourlyEst = q4.totalGB <= 22 ? "~$0.34–$0.59/hr" : q4.totalGB <= 44 ? "~$0.69–$0.99/hr" : "~$1.19–$1.64/hr";
const buyHardwareName = cheapestSmooth ? cheapestSmooth.hw.name : "Mac Studio 64GB / RTX 5090 32GB";
const buyAmazonQuery = cheapestSmooth ? cheapestSmooth.hw.amazonQuery : "Mac+Studio+64GB";

const related = MODEL_LIST.filter((m) => m.slug !== model.slug && m.type === model.type)
  .sort((a, b) => Math.abs(a.paramsB - model.paramsB) - Math.abs(b.paramsB - model.paramsB))
  .slice(0, 8);"""

if old_related not in text:
    print("Khong tim thay dong related de chen bien")
    sys.exit(1)
text = text.replace(old_related, new_related, 1)

anchor_html = """    <section class="bg-slate-900/70 border border-slate-800 rounded-2xl p-5 mb-8">
      <h2 class="text-xl font-bold text-white mb-3">Run it locally</h2>"""

cta_html = """    <section class="bg-slate-900/70 border border-slate-800 rounded-2xl p-5 mb-8">
      <h2 class="text-xl font-bold text-white mb-1">Run {model.shortName}: Local Upgrade vs. Cloud GPU</h2>
      <p class="text-xs text-slate-400 mb-4">
        {cheapestSmooth
          ? `Needs ~${q4.totalGB} GB VRAM at Q4_K_M. Buy a local card if you run models daily, or rent by the hour for short tests.`
          : `At ~${q4.totalGB} GB VRAM (Q4_K_M), ${model.shortName} exceeds single 24GB consumer GPUs—renting cloud VRAM avoids $2,500+ workstation upfront costs.`}
      </p>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class={`rounded-xl border p-4 flex flex-col justify-between ${!cheapestSmooth ? "bg-indigo-950/30 border-indigo-500/50" : "bg-slate-950/80 border-slate-800"}`}>
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <span class="text-xs font-bold uppercase tracking-wider text-indigo-400">Instant Cloud GPU</span>
              <span class="text-xs font-mono text-slate-300">{cloudHourlyEst}</span>
            </div>
            <h3 class="text-base font-bold text-white mb-1">Rent {cloudGpuLabel} on RunPod</h3>
            <p class="text-xs text-slate-300 leading-relaxed mb-4">
              Spin up a pre-configured PyTorch / Ollama / llama.cpp container in under 60 seconds with full {q4.totalGB} GB+ VRAM headroom and pay only by the minute.
            </p>
          </div>
          <a href="https://runpod.io?ref=xhjwok0s" target="_blank" rel="nofollow sponsored noopener" class="block w-full text-center px-4 py-2.5 rounded-lg text-xs font-bold bg-indigo-600 hover:bg-indigo-500 text-white transition">
            Launch {cloudGpuLabel} on RunPod →
          </a>
        </div>

        <div class={`rounded-xl border p-4 flex flex-col justify-between ${cheapestSmooth ? "bg-emerald-950/20 border-emerald-500/40" : "bg-slate-950/80 border-slate-800"}`}>
          <div>
            <div class="flex items-center justify-between gap-2 mb-1">
              <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Local Hardware</span>
              <span class="text-xs font-mono text-slate-300">Zero API fees</span>
            </div>
            <h3 class="text-base font-bold text-white mb-1">{cheapestSmooth ? `Minimum Fit: ${buyHardwareName}` : `Workstation Option: ${buyHardwareName}`}</h3>
            <p class="text-xs text-slate-300 leading-relaxed mb-4">
              {cheapestSmooth
                ? `Keeps ${model.shortName} fully inside ${cheapestSmooth.hw.usableGB} GB usable memory at Q4_K_M without slow system RAM swapping.`
                : `High unified memory or multi-GPU setups let you run ${model.shortName} offline with full privacy and zero recurring hourly bills.`}
            </p>
          </div>
          <a href={`https://www.amazon.com/s?k=${buyAmazonQuery}&tag=libreaideck-20`} target="_blank" rel="nofollow sponsored noopener" class="block w-full text-center px-4 py-2.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-amber-300 border border-slate-700 transition">
            Check {buyHardwareName} Prices on Amazon →
          </a>
        </div>
      </div>
    </section>

"""

if anchor_html not in text:
    print("Khong tim thay section Run it locally")
    sys.exit(1)

text = text.replace(anchor_html, cta_html + anchor_html, 1)
TARGET.write_text(text, encoding="utf-8")
print("Da chen khoi CTA RunPod/Amazon + internal link vao [model].astro")
