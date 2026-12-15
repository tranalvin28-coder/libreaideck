#!/usr/bin/env python3
import pathlib, re, subprocess, sys

root = pathlib.Path(".")

# ---------------------------------------------------------------------------
# 1. Patch src/pages/alternatives/[paid_tool].astro
# ---------------------------------------------------------------------------
detail_file = root / "src/pages/alternatives/[paid_tool].astro"
if not detail_file.exists():
    print("[ERR] src/pages/alternatives/[paid_tool].astro not found!")
    sys.exit(1)

txt = detail_file.read_text(encoding="utf-8")
MARKER_DETAIL = "<!-- 2026_ALT_SAVINGS_CALCULATOR -->"

if MARKER_DETAIL in txt:
    print("[OK] 2026 Savings Calculator already present in [paid_tool].astro.")
else:
    detail_block = r'''<!-- 2026_ALT_SAVINGS_CALCULATOR -->
  <section
    id="alt-savings-calc"
    data-tool={paidToolName}
    class="my-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-5"
  >
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div>
        <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
          Updated Dec 2026 · Interactive ROI &amp; Savings Calculator
        </span>
        <h2 class="text-xl md:text-2xl font-extrabold text-white">
          How Much Do You Save Switching from {paidToolName} to Local AI?
        </h2>
        <p class="text-sm text-slate-300 mt-1">
          Adjust your current monthly subscription, seats, and GPU budget to calculate exact 1-year and 3-year savings.
        </p>
      </div>
      <a href="/can-i-run-it/" class="text-xs font-semibold px-3 py-2 rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition whitespace-nowrap">
        Check Your GPU Compatibility →
      </a>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
        <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">
          {paidToolName} Cost ($/month per seat)
        </span>
        <input id="alt-price" type="number" min="5" max="500" step="1" value="20" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white focus:outline-none focus:border-emerald-400" />
      </label>

      <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
        <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">
          Team Seats / Accounts
        </span>
        <input id="alt-seats" type="number" min="1" max="50" step="1" value="1" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white focus:outline-none focus:border-emerald-400" />
      </label>

      <label class="block bg-slate-950/80 border border-slate-800 rounded-xl p-3.5">
        <span class="block text-[11px] uppercase tracking-wider text-slate-400 font-semibold mb-1.5">
          Hardware Upgrade Cost
        </span>
        <select id="alt-hw" class="w-full bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 text-sm font-mono text-white focus:outline-none focus:border-emerald-400">
          <option value="0">$0 (Use Existing PC / Mac)</option>
          <option value="280">$280 (RTX 3060 12GB)</option>
          <option value="300">$300 (RTX 4060 8GB)</option>
          <option value="450">$450 (RTX 4060 Ti 16GB)</option>
          <option value="550">$550 (RTX 4070 12GB)</option>
        </select>
      </label>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
      <div class="rounded-xl border border-emerald-500/30 bg-emerald-950/20 p-4">
        <div class="text-[11px] uppercase tracking-wider text-emerald-300 font-semibold">1-Year Net Savings</div>
        <div id="alt-save-1y" class="text-2xl font-extrabold text-white mt-1">$240</div>
        <div class="text-[11px] text-slate-400 mt-0.5">After hardware cost (if any)</div>
      </div>
      <div class="rounded-xl border border-sky-500/30 bg-sky-950/20 p-4">
        <div class="text-[11px] uppercase tracking-wider text-sky-300 font-semibold">3-Year Net Savings</div>
        <div id="alt-save-3y" class="text-2xl font-extrabold text-white mt-1">$720</div>
        <div class="text-[11px] text-slate-400 mt-0.5">100% private · Zero per-token fees</div>
      </div>
      <div class="rounded-xl border border-slate-800 bg-slate-950/80 p-4">
        <div class="text-[11px] uppercase tracking-wider text-slate-400 font-semibold">Hardware Break-Even</div>
        <div id="alt-breakeven" class="text-2xl font-extrabold text-emerald-400 mt-1">Instant</div>
        <div class="text-[11px] text-slate-400 mt-0.5">Months until local setup pays for itself</div>
      </div>
    </div>

    <div class="pt-3 border-t border-slate-800 flex flex-wrap items-center justify-between gap-3 text-xs">
      <span class="text-slate-400 font-semibold">Verify 2026 local models on your GPU before canceling {paidToolName}:</span>
      <div class="flex flex-wrap gap-3">
        <a href="/vram/8gb/" class="text-emerald-400 hover:underline">Best 8GB VRAM Models →</a>
        <a href="/vram/12gb/" class="text-emerald-400 hover:underline">Best 12GB VRAM Models →</a>
        <a href="/can/rtx-4060-8gb-run-qwen-3-5-9b/" class="text-sky-400 hover:underline">Qwen 3.5 9B on 8GB →</a>
        <a href="/can/rtx-3060-12gb-run-gemma-4-12b/" class="text-sky-400 hover:underline">Gemma 4 12B on 12GB →</a>
      </div>
    </div>

    <script is:inline>
      (function () {
        const rootEl = document.getElementById("alt-savings-calc");
        if (!rootEl) return;
        const toolName = (rootEl.getAttribute("data-tool") || "").toLowerCase();
        const priceEl = document.getElementById("alt-price");
        const seatsEl = document.getElementById("alt-seats");
        const hwEl = document.getElementById("alt-hw");
        const out1y = document.getElementById("alt-save-1y");
        const out3y = document.getElementById("alt-save-3y");
        const outBe = document.getElementById("alt-breakeven");

        // Pre-fill realistic monthly pricing by tool category
        let defaultPrice = 20;
        if (toolName.includes("midjourney") || toolName.includes("runway") || toolName.includes("sora") || toolName.includes("kling")) {
          defaultPrice = 30;
        } else if (toolName.includes("elevenlabs") || toolName.includes("heygen")) {
          defaultPrice = 22;
        } else if (toolName.includes("copilot")) {
          defaultPrice = 10;
        }
        if (priceEl) priceEl.value = String(defaultPrice);

        function recalc() {
          const p = Math.max(0, parseFloat(priceEl?.value || "20") || 0);
          const s = Math.max(1, parseInt(seatsEl?.value || "1", 10) || 1);
          const hw = Math.max(0, parseFloat(hwEl?.value || "0") || 0);
          const monthly = p * s;
          const net1y = Math.round(monthly * 12 - hw);
          const net3y = Math.round(monthly * 36 - hw);

          if (out1y) {
            out1y.textContent = (net1y < 0 ? "-$" : "$") + Math.abs(net1y).toLocaleString();
            out1y.className = "text-2xl font-extrabold mt-1 " + (net1y >= 0 ? "text-emerald-300" : "text-amber-300");
          }
          if (out3y) {
            out3y.textContent = (net3y < 0 ? "-$" : "$") + Math.abs(net3y).toLocaleString();
          }
          if (outBe) {
            if (hw === 0) outBe.textContent = "Instant";
            else if (monthly <= 0) outBe.textContent = "N/A";
            else outBe.textContent = (hw / monthly).toFixed(1) + " mos";
          }
        }

        [priceEl, seatsEl, hwEl].forEach((el) => {
          if (el) el.addEventListener("input", recalc);
          if (el) el.addEventListener("change", recalc);
        });
        recalc();
      })();
    </script>
  </section>
'''

    # Prefer placing right before the "Common Reasons to Replace" section; fallback to </main>
    m = re.search(r'<section[^>]*>\s*<h2[^>]*>Common Reasons to Replace', txt)
    if m:
        txt = txt[:m.start()] + detail_block + "\n  " + txt[m.start():]
        print("[OK] Injected 2026 Savings Calculator above 'Common Reasons' in [paid_tool].astro.")
    elif "</main>" in txt:
        idx = txt.rfind("</main>")
        txt = txt[:idx] + detail_block + "\n  " + txt[idx:]
        print("[OK] Injected 2026 Savings Calculator before </main> in [paid_tool].astro.")
    else:
        print("[ERR] Could not find safe insertion anchor in [paid_tool].astro.")
        sys.exit(1)

    detail_file.write_text(txt, encoding="utf-8")

# ---------------------------------------------------------------------------
# 2. Patch src/pages/alternatives/index.astro (Bundle Savings Estimator)
# ---------------------------------------------------------------------------
hub_file = root / "src/pages/alternatives/index.astro"
if hub_file.exists():
    htxt = hub_file.read_text(encoding="utf-8")
    MARKER_HUB = "<!-- 2026_ALT_HUB_BUNDLE_CALC -->"
    if MARKER_HUB in htxt:
        print("[OK] Bundle Savings Estimator already present in alternatives/index.astro.")
    elif "</main>" in htxt:
        hub_block = r'''<!-- 2026_ALT_HUB_BUNDLE_CALC -->
  <section class="mt-10 rounded-2xl border border-emerald-500/40 bg-slate-900/90 p-5 md:p-6 shadow-lg space-y-5">
    <div class="flex flex-wrap items-center justify-between gap-3">
      <div>
        <span class="inline-block px-2.5 py-0.5 rounded-full bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300 mb-2">
          2026 AI Subscription Audit
        </span>
        <h2 class="text-xl font-extrabold text-white">
          Calculate Your Total Annual AI Subscription Savings
        </h2>
        <p class="text-sm text-slate-300 mt-1">
          Check the paid AI subscriptions you currently pay for to see how much running open-source models locally saves per year.
        </p>
      </div>
      <div class="rounded-xl border border-emerald-500/40 bg-emerald-950/30 px-4 py-2.5 text-right">
        <div class="text-[11px] uppercase text-emerald-300 font-semibold">Annual Savings</div>
        <div id="hub-total-save" class="text-2xl font-extrabold text-white">$840 / yr</div>
      </div>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
      <label class="flex items-center gap-2.5 bg-slate-950/80 border border-slate-800 rounded-xl p-3 cursor-pointer hover:border-emerald-500/50">
        <input type="checkbox" class="hub-sub accent-emerald-500" data-mo="20" checked />
        <span><strong class="text-white block">ChatGPT Plus / Claude</strong><span class="text-slate-400">$20/mo → Qwen 3.5 / DeepSeek</span></span>
      </label>
      <label class="flex items-center gap-2.5 bg-slate-950/80 border border-slate-800 rounded-xl p-3 cursor-pointer hover:border-emerald-500/50">
        <input type="checkbox" class="hub-sub accent-emerald-500" data-mo="20" checked />
        <span><strong class="text-white block">Cursor Pro / Copilot</strong><span class="text-slate-400">$20/mo → Aider + Qwen Coder</span></span>
      </label>
      <label class="flex items-center gap-2.5 bg-slate-950/80 border border-slate-800 rounded-xl p-3 cursor-pointer hover:border-emerald-500/50">
        <input type="checkbox" class="hub-sub accent-emerald-500" data-mo="30" checked />
        <span><strong class="text-white block">Midjourney / Runway</strong><span class="text-slate-400">$30/mo → FLUX.1 / Wan 2.2</span></span>
      </label>
      <label class="flex items-center gap-2.5 bg-slate-950/80 border border-slate-800 rounded-xl p-3 cursor-pointer hover:border-emerald-500/50">
        <input type="checkbox" class="hub-sub accent-emerald-500" data-mo="22" />
        <span><strong class="text-white block">ElevenLabs Creator</strong><span class="text-slate-400">$22/mo → Kokoro / Chatterbox</span></span>
      </label>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-3 pt-2 border-t border-slate-800 text-xs">
      <span class="text-slate-400">Not sure if your PC or MacBook can run these locally?</span>
      <div class="flex flex-wrap gap-3">
        <a href="/can/" class="text-emerald-400 hover:underline font-semibold">Open Hardware × Model Matrix →</a>
        <a href="/vram/8gb/" class="text-sky-400 hover:underline">8GB VRAM Guide →</a>
        <a href="/vram/12gb/" class="text-sky-400 hover:underline">12GB VRAM Guide →</a>
      </div>
    </div>

    <script is:inline>
      (function () {
        const boxes = document.querySelectorAll(".hub-sub");
        const out = document.getElementById("hub-total-save");
        function updateHub() {
          let mo = 0;
          boxes.forEach((b) => { if (b.checked) mo += parseFloat(b.getAttribute("data-mo") || "0"); });
          if (out) out.textContent = "$" + (mo * 12).toLocaleString() + " / yr";
        }
        boxes.forEach((b) => b.addEventListener("change", updateHub));
        updateHub();
      })();
    </script>
  </section>
'''
        idx = htxt.rfind("</main>")
        htxt = htxt[:idx] + hub_block + "\n  " + htxt[idx:]
        hub_file.write_text(htxt, encoding="utf-8")
        print("[OK] Injected Bundle Savings Estimator into src/pages/alternatives/index.astro.")

# ---------------------------------------------------------------------------
# 3. Rebuild via apply_can_v5.py so sitemap stays 100% clean
# ---------------------------------------------------------------------------
apply_v5 = root / "scripts/apply_can_v5.py"
if apply_v5.exists():
    res = subprocess.run(["python3", str(apply_v5)], check=False)
    sys.exit(res.returncode)
else:
    res = subprocess.run(["npm", "run", "build"], check=False)
    sys.exit(res.returncode)
