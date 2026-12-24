"""Daily new-model pages for LibreAIDeck (runs in GitHub Actions, no AI tokens).

Finds open-weight LLMs that official model makers published on Hugging Face in the last
21 days, reads their parameter count (safetensors) and attention config (config.json) to
estimate KV cache, and appends up to MAX_NEW of them to src/data/autoModels.json.
canMatrix.ts merges that file into MODEL_LIST, so each model gets a /vram-requirements/
page and /can/ pages automatically. A few high-intent GPU pairs per model are added to
golden-can-urls.txt (indexable + in the sitemap); the rest stay noindex.

Numbers are estimates from the same formula the site already uses. Nothing here says
"verified".
"""
from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTO = ROOT / "src" / "data" / "autoModels.json"
CAN_MATRIX = ROOT / "src" / "data" / "canMatrix.ts"
GOLDEN_TXT = ROOT / "golden-can-urls.txt"
REDIRECTS = ROOT / "public" / "_redirects"

ORGS = ["Qwen", "google", "meta-llama", "deepseek-ai", "mistralai", "openai", "microsoft",
        "nvidia", "ibm-granite", "zai-org", "moonshotai", "MiniMaxAI", "allenai", "LiquidAI"]
PIPELINES = {"text-generation", "image-text-to-text"}
SKIP_NAME = re.compile(r"(gguf|awq|gptq|fp8|fp4|nvfp4|int4|int8|w4a16|mlx|onnx|exl2|bnb|-base$|-pt$|reward|guard|embedding|eagle|draft)", re.I)
MAX_AGE_DAYS = 21
MIN_LIKES = 30
MAX_PARAMS_B = 80
MAX_NEW = 1            # at most ONE new model per day, from either source
MAX_AUTO_MODELS = 40   # hard cap on auto-added models; past it nothing new is added
GOLDEN_PER_MODEL = 0   # Dec 24, 2026: no new /can/ pages (near-duplicate template); new models get their VRAM page only
MIN_SUMMARY_CHARS = 120  # model-card summary needed, so the page has text of its own (not thin)
UA = {"User-Agent": "LibreAIDeck-NewModels/1.0 (+https://libreaideck.com)", "Accept": "application/json"}


def get_json(url: str):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))


def exists(repo_id: str) -> bool:
    try:
        get_json(f"https://huggingface.co/api/models/{urllib.parse.quote(repo_id, safe='/')}")
        return True
    except Exception:
        return False


def summarize_readme(text: str) -> str | None:
    """First real prose paragraph of a model card, cleaned of markdown, max ~320 chars."""
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    for para in re.split(r"\n\s*\n", text):
        p = para.strip()
        if not p or p[0] in "#<!|[>-*0123456789" or p.startswith(("http", "**Note", "Note:", "Warning")):
            continue
        p = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", p)
        p = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", p)
        p = re.sub(r"<[^>]+>", "", p)
        p = re.sub(r"[*_`]+", "", p)
        p = re.sub(r"\s+", " ", p).strip()
        if len(p) < 80 or p.lower().startswith(("license", "citation", "this model card", "this repository contains")):
            continue
        if len(p) > 320:
            cut = p[:320]
            end = max(cut.rfind(". "), cut.rfind("! "))
            p = cut[: end + 1] if end > 120 else cut.rsplit(" ", 1)[0] + "…"
        return p
    return None


def card_summary(repo: str) -> str | None:
    try:
        req = urllib.request.Request(f"https://huggingface.co/{repo}/raw/main/README.md", headers=UA)
        with urllib.request.urlopen(req, timeout=25) as r:
            return summarize_readme(r.read().decode("utf-8", "replace"))
    except Exception:
        return None


def describe(org: str, params_b: float, moe: str, created: str, summary: str | None) -> str:
    base = f"Open-weight model from {org} ({params_b:g}B parameters{moe}), published {created}."
    return f"{summary} {base}" if summary else f"New {base[0].lower()}{base[1:]}"


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"-(instruct|it|chat|thinking|hf)$", "", s)
    s = re.sub(r"([a-z])(\d)", r"\1-\2", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    s = re.sub(r"-a-(\d+(?:-\d+)?)b\b", r"-a\1b", s)  # MoE "A3B" stays "a3b", as in qwen-3-6-35b-a3b
    return s


def short_name(name: str) -> str:
    n = re.sub(r"-(Instruct|it|Chat|HF)$", "", name)
    return n.replace("-", " ").replace("_", " ")


def kv_per_1k_gb(cfg: dict) -> float | None:
    c = cfg.get("text_config") or cfg
    layers = c.get("num_hidden_layers")
    heads = c.get("num_attention_heads")
    kvh = c.get("num_key_value_heads") or heads
    hd = c.get("head_dim") or (c.get("hidden_size") // heads if c.get("hidden_size") and heads else None)
    if not (layers and kvh and hd):
        return None
    per_token = 2 * layers * kvh * hd * 2  # K and V, fp16 bytes
    v = round(per_token * 1000 / 1e9, 3)
    return v if 0.005 <= v <= 1.5 else None


def existing_slugs() -> set[str]:
    txt = CAN_MATRIX.read_text(encoding="utf-8")
    slugs = set(re.findall(r'slug: "([a-z0-9-]+)"', txt))
    if AUTO.exists():
        data = json.loads(AUTO.read_text(encoding="utf-8"))
        slugs |= {m["slug"] for m in data.get("models", [])}
        slugs |= set(data.get("removed", []))  # retired models are never added again
    return slugs


def hardware_slugs() -> list[str]:
    txt = CAN_MATRIX.read_text(encoding="utf-8")
    i = txt.index("export const HARDWARE_LIST")
    return re.findall(r'slug: "([a-z0-9-]+)"', txt[i:txt.index("];", i)])


def retire(data: dict, slugs: set[str], why: str) -> set[str]:
    """Delete models whose pages are not worth indexing: drop them from autoModels.json, remember them in
    "removed" so they are never re-added, drop their golden URLs, and 301 their old URLs to the hub pages."""
    slugs = {e["slug"] for e in data["models"] if e["slug"] in slugs}
    if not slugs:
        return set()
    data["models"] = [e for e in data["models"] if e["slug"] not in slugs]
    data["removed"] = sorted(set(data.get("removed", [])) | slugs)
    hw = hardware_slugs()
    lines = []
    for sl in sorted(slugs):
        lines += [f"/vram-requirements/{sl}/ /vram-requirements/ 301", f"/vram-requirements/{sl} /vram-requirements/ 301"]
        for h in hw:
            lines += [f"/can/{h}-run-{sl}/ /can/ 301", f"/can/{h}-run-{sl} /can/ 301"]
    old = REDIRECTS.read_text(encoding="utf-8") if REDIRECTS.exists() else ""
    have = set(old.splitlines())
    new = [l for l in lines if l not in have]
    if new:
        block = f"# retired models ({why})\n" + "\n".join(new) + "\n"
        marker = "# Dynamic rules (placeholders) last"
        if marker in old:  # static rules must stay above the dynamic block (Cloudflare 100 dynamic-rule limit)
            i = old.index(marker)
            REDIRECTS.write_text(old[:i].rstrip("\n") + "\n" + block + "\n" + old[i:], encoding="utf-8")
        else:
            REDIRECTS.write_text(old.rstrip("\n") + "\n" + block, encoding="utf-8")
    if GOLDEN_TXT.exists():
        keep = [u for u in GOLDEN_TXT.read_text(encoding="utf-8").split()
                if not any(u.endswith(f"-run-{sl}/") or u.endswith(f"/{sl}/") for sl in slugs)]
        GOLDEN_TXT.write_text("\n".join(keep) + "\n", encoding="utf-8")
    print(f"[retire] {sorted(slugs)}: {why}")
    return slugs


def golden_for(total_q4: float) -> list[str]:
    return _golden_all(total_q4)[:GOLDEN_PER_MODEL]


def _golden_all(total_q4: float) -> list[str]:
    if total_q4 > 120:
        return ["mac-studio-512gb", "mac-studio-128gb", "rtx-4090-24gb"]
    if total_q4 > 40:
        return ["dual-rtx-3090-48gb", "mac-studio-64gb", "mac-studio-128gb", "dgx-spark-128gb", "rtx-3090-24gb"]
    hw = ["rtx-3060-12gb", "macbook-pro-24gb", "rtx-4060-ti-16gb", "rtx-3090-24gb"]
    if total_q4 <= 9:
        hw = ["rtx-4060-8gb", "rtx-3060-12gb", "macbook-pro-24gb", "rtx-3090-24gb"]
    elif total_q4 > 16:
        hw = ["rtx-3090-24gb", "macbook-pro-24gb", "rtx-4090-24gb"]
    if total_q4 > 22:
        hw.append("rtx-5090-32gb")
    return hw


def base_key(slug: str) -> str:
    """Slug with release suffixes removed, so 'qwen-3-4b-instruct-2507' and 'qwen-3-4b' count as the same model."""
    k = re.sub(r"-(instruct|it|chat|thinking|hf|preview|exp|base|latest)\b", "", slug)
    k = re.sub(r"-(\d{4}|\d{6})$", "", k)          # date stamps like -2507, -1214
    k = re.sub(r"-v-?\d+(-\d+)?$", "", k)           # trailing version tags
    return k.strip("-")


def is_duplicate(slug: str, have: set[str]) -> bool:
    k = base_key(slug)
    for h in have:
        hk = base_key(h)
        if k == hk or (len(hk) > 8 and (k.startswith(hk + "-") or hk.startswith(k + "-"))):
            return True
    return False


def quality_ok(e: dict, reason: list[str]) -> bool:
    """SEO gate: a new model only gets pages if they will have real, model-specific content."""
    src = e.get("source") or {}
    use = e.get("useCase", "")
    summary = use.split(" Open-weight model from ")[0] if " Open-weight model from " in use else ""
    if len(summary) < MIN_SUMMARY_CHARS:
        reason.append("no model-card summary (page would be thin)")
    if not src.get("gguf"):
        reason.append("no GGUF build from a trusted quantizer yet (few people can run it locally)")
    if not e.get("kvPer1kGB") or not e.get("paramsB"):
        reason.append("missing size data")
    return not reason


def build_entry(info: dict) -> dict | None:
    repo = info["id"]
    org, name = repo.split("/", 1)
    total = ((info.get("safetensors") or {}).get("total")) or 0
    params_b = round(total / 1e9, 1)
    if not (0.3 <= params_b <= MAX_PARAMS_B):
        return None
    try:
        cfg = get_json(f"https://huggingface.co/{repo}/resolve/main/config.json")
    except Exception:
        return None
    kv = kv_per_1k_gb(cfg)
    if kv is None:
        return None
    m = re.search(r"[-_]A(\d+(?:\.\d+)?)B", name, re.I)
    active = float(m.group(1)) if m else None
    q4 = round(params_b * 0.59 + kv * 8.192 + 0.8, 1)
    created = (info.get("createdAt") or "")[:10]

    gguf = None
    for cand in (f"unsloth/{name}-GGUF", f"bartowski/{org}_{name}-GGUF", f"ggml-org/{name}-GGUF"):
        if exists(cand):
            gguf = cand
            break
    ollama_cmd = (f"ollama run hf.co/{gguf}:Q4_K_M" if gguf
                  else f"# No GGUF build found yet. Search \"{name} GGUF\" on Hugging Face, then:\nllama-server -m {name}-Q4_K_M.gguf -ngl 99 -c 8192")
    mlx = f"mlx-community/{name}-4bit"
    mlx_cmd = f"mlx_lm.generate --model {mlx} --prompt 'Hello'" if exists(mlx) else None

    moe = f", Mixture-of-Experts with about {active:g}B active per token" if active else ""
    e = {
        "slug": slugify(name),
        "name": f"{short_name(name)} ({params_b:g}B{' MoE' if active else ''})",
        "shortName": short_name(name),
        "paramsB": params_b,
        "kvPer1kGB": kv,
        "type": "llm",
        "cudaOnly": False,
        "ollamaCmd": ollama_cmd,
        "family": org,
        "useCase": describe(org, params_b, moe, created, card_summary(repo)),
        "quantNote": (f"Estimated at about {q4} GB at Q4_K_M with an 8K context (weights + KV cache + runtime overhead). "
                      f"{'All weights must fit in memory even though only part is active per token. ' if active else ''}"
                      f"Figures are estimates from the model's published size and config."),
        "source": {"repo": f"https://huggingface.co/{repo}", "createdAt": created, "gguf": gguf},
        "golden": golden_for(q4),
        "addedAt": dt.date.today().isoformat(),
        "cardChecked": True,
    }
    if active:
        e["activeParamsB"] = active
    if mlx_cmd:
        e["mlxCmd"] = mlx_cmd
    return e


# --- Source 2: the GGUFs people actually download (demand-ranked, any lab) ---
GGUF_TRUSTED = {"unsloth", "ggml-org", "bartowski", "lmstudio-community", "qwen", "google", "openbmb", "liquidai",
                "nvidia", "mistralai", "ibm-granite", "tencent", "zai-org", "deepseek-ai", "moonshotai", "allenai",
                "microsoft", "openai", "meta-models", "minimaxai", "inclusionai", "aleph-alpha"}
GGUF_NOISE = re.compile(r"(uncensored|abliterat|heretic|steering|merge|distill|lora|test|tiny-random|mtp|"
                        r"gsq|rco|strata|nvfp4|imatrix|qat-mobile)", re.I)
NON_LLM_ARCH = re.compile(r"(wan|flux|image|lumina|ltxv|audio|parakeet|whisper|t5|bert|clip|tts|asr|vad|encoder|"
                          r"controlvector|hyvid|pig|krea|seedvr|sortformer|voxtral|canary|deberta|dflash|eagle|"
                          r"omnivoice|acestep|mert|yue|sanotts|birefnet|xtts|voxcpm|moss)", re.I)
GGUF_MIN_DOWNLOADS = 300_000
GGUF_MAX_NEW = 1


def clean_gguf_name(repo_id: str) -> str:
    org, n = repo_id.split("/", 1)
    if org.lower() == "bartowski" and "_" in n:  # bartowski names repos "<author>_<model>-GGUF"
        n = n.split("_", 1)[1]
    n = re.sub(r"^(LiquidAI|Qwen|google|nvidia|mistralai|ibm-granite|allenai)_", "", n)
    n = re.sub(r"[-_.]?(i1-)?gguf$", "", n, flags=re.I)
    n = re.sub(r"[-_](UD-)?(I?Q\d\w*|F16|BF16|MXFP4\w*|qat(-q4_0)?(-unquantized)?)$", "", n, flags=re.I)
    return n


def gguf_candidates(have: set[str]) -> list[dict]:
    seen: dict[str, dict] = {}
    for sort in ("trendingScore", "downloads"):
        try:
            items = get_json(f"https://huggingface.co/api/models?filter=gguf&sort={sort}&direction=-1&limit=400"
                             "&expand[]=gguf&expand[]=downloads&expand[]=createdAt")
        except Exception as ex:
            print(f"[gguf skip] {sort}: {ex}")
            continue
        for it in items:
            g = it.get("gguf") or {}
            org = it["id"].split("/")[0].lower()
            arch = g.get("architecture") or ""
            total = g.get("total") or 0
            if org not in GGUF_TRUSTED or GGUF_NOISE.search(it["id"]) or not arch or NON_LLM_ARCH.search(arch):
                continue
            if (it.get("downloads") or 0) < GGUF_MIN_DOWNLOADS or not (0.5e9 <= total <= 1.2e12):
                continue
            name = clean_gguf_name(it["id"])
            slug = re.sub(r"(^|-)v-(\d)", r"\1v\2", slugify(name))  # "deepseek-v4-1-flash", not "deepseek-v-4-1"
            if slug in have or any(slug.startswith(h) and len(h) > 8 for h in have):
                continue
            prev = seen.get(slug)
            if not prev or it["downloads"] > prev["downloads"]:
                seen[slug] = {"repo": it["id"], "name": name, "slug": slug, "arch": arch, "total": total,
                              "ctx": g.get("context_length"), "downloads": it["downloads"],
                              "createdAt": (it.get("createdAt") or "")[:10]}
    return sorted(seen.values(), key=lambda c: -c["downloads"])


def gguf_entry(c: dict) -> dict:
    params_b = round(c["total"] / 1e9, 1)
    m = re.search(r"[-_]A(\d+(?:\.\d+)?)B", c["name"], re.I)
    active = float(m.group(1)) if m else None
    # GGUF metadata has no attention layout in the API: rough KV estimate, labelled as an estimate on the page.
    kv = 0.05 if active else (0.07 if params_b > 100 else round(min(0.3, max(0.04, params_b * 0.009)), 3))
    q4 = round(params_b * 0.59 + kv * 8.192 + 0.8, 1)
    org = c["repo"].split("/")[0]
    moe = f", Mixture-of-Experts with about {active:g}B active per token" if active else ""
    e = {
        "slug": c["slug"],
        "name": f"{short_name(c['name'])} ({params_b:g}B{' MoE' if active else ''})",
        "shortName": short_name(c["name"]),
        "paramsB": params_b,
        "kvPer1kGB": kv,
        "type": "llm",
        "cudaOnly": False,
        "ollamaCmd": f"ollama run hf.co/{c['repo']}:Q4_K_M",
        "family": org,
        "useCase": describe(org, params_b, moe, c["createdAt"], card_summary(c["repo"])),
        "quantNote": (f"Estimated at about {q4} GB at Q4_K_M with an 8K context (weights + KV cache + runtime overhead). "
                      f"{'All weights must fit in memory even though only part is active per token. ' if active else ''}"
                      f"One of the most-downloaded GGUFs on Hugging Face ({c['downloads']:,} downloads in 30 days); "
                      f"KV cache is estimated from model size."),
        "source": {"repo": f"https://huggingface.co/{c['repo']}", "createdAt": c["createdAt"], "gguf": c["repo"],
                   "architecture": c["arch"], "contextLength": c["ctx"]},
        "golden": golden_for(q4),
        "addedAt": dt.date.today().isoformat(),
        "cardChecked": True,
        "sourceType": "gguf-demand",
    }
    if active:
        e["activeParamsB"] = active
    return e


def enforce_existing(data: dict) -> set[str]:
    """Re-check every auto-added model against the SEO gate on each run.
    Failing models keep their /vram-requirements/ page but get no indexable /can/ pairs;
    passing models are trimmed to GOLDEN_PER_MODEL pairs. Returns the golden URLs to drop."""
    drop: set[str] = set()
    failing = set()
    for e in data["models"]:
        if not quality_ok(e, []):
            failing.add(e["slug"])
    if failing:
        retire(data, failing, "failed the SEO gate: no model-card text or no trusted GGUF build")
        drop.add("retired")
    for e in data["models"]:
        old = list(e.get("golden") or [])
        why: list[str] = []
        if quality_ok(e, why):
            q4 = round(e["paramsB"] * 0.59 + e["kvPer1kGB"] * 8.192 + 0.8, 1)
            new = golden_for(q4)
            e.pop("seoHold", None)
        else:
            new = []
            e["seoHold"] = "; ".join(why)
        if new != old:
            e["golden"] = new
            drop |= {f"https://libreaideck.com/can/{hw}-run-{e['slug']}/" for hw in old if hw not in new}
            print(f"[seo gate] {e['slug']}: indexed pairs {len(old)} -> {len(new)}" + (f" ({e['seoHold']})" if e.get("seoHold") else ""))
    return drop


def main() -> int:
    now = dt.datetime.now(dt.timezone.utc)
    have = existing_slugs()
    cands = []
    for org in ORGS:
        try:
            items = get_json(f"https://huggingface.co/api/models?author={org}&sort=createdAt&direction=-1&limit=30")
        except Exception as ex:
            print(f"[skip org] {org}: {ex}")
            continue
        for it in items:
            name = it["id"].split("/", 1)[1]
            created = it.get("createdAt") or ""
            try:
                age = (now - dt.datetime.fromisoformat(created.replace("Z", "+00:00"))).days
            except Exception:
                continue
            if age > MAX_AGE_DAYS or SKIP_NAME.search(name) or it.get("pipeline_tag") not in PIPELINES:
                continue
            if int(it.get("likes") or 0) < MIN_LIKES or slugify(name) in have:
                continue
            cands.append(it)
    cands.sort(key=lambda x: -int(x.get("likes") or 0))
    data = json.loads(AUTO.read_text(encoding="utf-8")) if AUTO.exists() else {"models": []}
    gated_drop = enforce_existing(data)
    added = []
    if len(data["models"]) >= MAX_AUTO_MODELS:
        print(f"[cap] {len(data['models'])} auto models already (cap {MAX_AUTO_MODELS}); adding nothing.")
        cands = []
    for it in cands:
        if len(added) >= MAX_NEW:
            break
        try:
            info = get_json(f"https://huggingface.co/api/models/{it['id']}?expand[]=safetensors&expand[]=createdAt")
        except Exception as ex:
            print(f"[skip] {it['id']}: {ex}")
            continue
        info.setdefault("id", it["id"])
        e = build_entry(info)
        why: list[str] = []
        if not e or is_duplicate(e["slug"], have):
            print(f"[skip dup/invalid] {it['id']}")
            continue
        if not quality_ok(e, why):
            print(f"[skip quality] {it['id']}: {'; '.join(why)}")
            continue
        if e["slug"] not in have:
            data["models"].append(e)
            have.add(e["slug"])
            added.append(e)
            print(f"[add] {e['slug']} ({e['paramsB']}B, kv {e['kvPer1kGB']} GB/1k) from {it['id']}")
    # Self-heal: drop GGUF-demand entries that duplicate a hand-written model (e.g. "artemis-31b-v1-2" vs "artemis-31b")
    manual = set(re.findall(r'slug: "([a-z0-9-]+)"', CAN_MATRIX.read_text(encoding="utf-8")))
    dupes = [e for e in data["models"] if e.get("sourceType") == "gguf-demand"
             and any(e["slug"] != h and len(h) > 8 and re.sub(r"^[a-z]+-", "", e["slug"]).startswith(h) or e["slug"].startswith(h + "-") for h in manual)]
    removed_slugs = {e["slug"] for e in dupes}
    if dupes:
        data["models"] = [e for e in data["models"] if e["slug"] not in removed_slugs]
        print(f"[dedupe] removed {sorted(removed_slugs)}")

    # Source 2: popular GGUFs that still have no page
    n_gguf = 0
    for c in ([] if added or len(data["models"]) >= MAX_AUTO_MODELS else gguf_candidates(have)):
        if n_gguf >= GGUF_MAX_NEW:
            break
        e = gguf_entry(c)
        why = []
        if is_duplicate(e["slug"], have):
            print(f"[skip dup] {c['repo']}")
            continue
        if not quality_ok(e, why):
            print(f"[skip quality] {c['repo']}: {'; '.join(why)}")
            continue
        data["models"].append(e)
        have.add(e["slug"])
        added.append(e)
        n_gguf += 1
        print(f"[add gguf] {e['slug']} ({e['paramsB']}B, {c['downloads']:,} downloads) from {c['repo']}")

    # Backfill model-card summaries for earlier entries that only have the generic line
    backfilled = 0
    for e in data["models"]:
        if e.get("cardChecked"):
            continue
        repo = (e.get("source") or {}).get("repo", "").replace("https://huggingface.co/", "")
        summ = card_summary(repo) if repo else None
        if summ:
            moe = (f", Mixture-of-Experts with about {e['activeParamsB']:g}B active per token"
                   if e.get("activeParamsB") else "")
            e["useCase"] = describe(e.get("family", ""), e["paramsB"], moe,
                                    (e.get("source") or {}).get("createdAt", ""), summ)
            backfilled += 1
        e["cardChecked"] = True
    if not added and not backfilled and not removed_slugs and not gated_drop:
        print("No new models.")
        return 0
    if backfilled:
        print(f"[card] added model-card summaries to {backfilled} entries")
    data["updatedAt"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    AUTO.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if removed_slugs and GOLDEN_TXT.exists():
        keep = [u for u in GOLDEN_TXT.read_text(encoding="utf-8").split()
                if not any(u.endswith(f"-run-{sl}/") or u.endswith(f"/{sl}/") for sl in removed_slugs)]
        GOLDEN_TXT.write_text("\n".join(keep) + "\n", encoding="utf-8")
    if gated_drop and GOLDEN_TXT.exists():
        keep = [u for u in GOLDEN_TXT.read_text(encoding="utf-8").split() if u not in gated_drop]
        GOLDEN_TXT.write_text("\n".join(keep) + "\n", encoding="utf-8")
    golden = set(GOLDEN_TXT.read_text(encoding="utf-8").split()) if GOLDEN_TXT.exists() else set()
    new_urls = [f"https://libreaideck.com/can/{hw}-run-{e['slug']}/" for e in added for hw in e["golden"]]
    new_urls += [f"https://libreaideck.com/vram-requirements/{e['slug']}/" for e in added]
    with GOLDEN_TXT.open("a", encoding="utf-8") as f:
        for u in new_urls:
            if u not in golden:
                f.write(u + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
