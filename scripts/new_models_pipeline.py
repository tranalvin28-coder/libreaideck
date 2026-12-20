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

ORGS = ["Qwen", "google", "meta-llama", "deepseek-ai", "mistralai", "openai", "microsoft",
        "nvidia", "ibm-granite", "zai-org", "moonshotai", "MiniMaxAI", "allenai", "LiquidAI"]
PIPELINES = {"text-generation", "image-text-to-text"}
SKIP_NAME = re.compile(r"(gguf|awq|gptq|fp8|fp4|nvfp4|int4|int8|w4a16|mlx|onnx|exl2|bnb|-base$|-pt$|reward|guard|embedding|eagle|draft)", re.I)
MAX_AGE_DAYS = 21
MIN_LIKES = 30
MAX_PARAMS_B = 80
MAX_NEW = 3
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
        slugs |= {m["slug"] for m in json.loads(AUTO.read_text(encoding="utf-8")).get("models", [])}
    return slugs


def golden_for(total_q4: float) -> list[str]:
    hw = ["rtx-3060-12gb", "rtx-4060-ti-16gb", "rtx-3090-24gb", "macbook-pro-24gb"]
    if total_q4 <= 9:
        hw.insert(0, "rtx-4060-8gb")
    if total_q4 > 22:
        hw.append("rtx-5090-32gb")
    return hw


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
    added = []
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
        if e and e["slug"] not in have:
            data["models"].append(e)
            have.add(e["slug"])
            added.append(e)
            print(f"[add] {e['slug']} ({e['paramsB']}B, kv {e['kvPer1kGB']} GB/1k) from {it['id']}")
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
    if not added and not backfilled:
        print("No new models.")
        return 0
    if backfilled:
        print(f"[card] added model-card summaries to {backfilled} entries")
    data["updatedAt"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    AUTO.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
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
