import concurrent.futures
import json
import pathlib
import re
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "LibreAIDeck-Radar/2.0"}
TRUSTED_ORGS = {
    "unsloth", "bartowski", "ggml-org", "lmstudio-community",
    "qwen", "google", "mistralai", "deepseek-ai", "nvidia",
    "openai", "meta-llama", "microsoft", "maziyarpanahi", "mradermacher"
}
QUANT_RE = re.compile(
    r"(UD-Q\d+_K_(?:XL|M|S)|UD-IQ\d+_[A-Z]+(?:_XL)?|MXFP4_MOE|MXFP4|"
    r"Q\d+_K_[MSL]|Q\d+_0|IQ\d+_[A-Z]+|BF16|F16)",
    re.IGNORECASE,
)
SPLIT_RE = re.compile(r"-\d{2,5}-of-\d{2,5}(?=\.gguf$)", re.IGNORECASE)
IGNORE_FILE_RE = re.compile(
    r"(mmproj|imatrix|draft|projector|vision|clip|vae|lora|adapter|vocab|tokenizer|mtp)",
    re.IGNORECASE,
)
NOISE_PREFIX_RE = re.compile(
    r"^(huihui|swift-\d+-\d+|thedrummer|bartowski|unsloth|mradermacher)-+",
    re.IGNORECASE,
)
NOISE_SUFFIX_RE = re.compile(
    r"-(uncensored|abliterated|heretic|gsq-rco|gsq|rco|gyro|strata|mtp|artemis|ud|"
    r"cold-fusion|fable|maya|instruct|it|chat|gguf|hf|fp16|bf16|v\d+-\d+)$",
    re.IGNORECASE,
)


def fetch_json(url: str, timeout: int = 12):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="ignore"))


def get_existing_slugs() -> set[str]:
    slugs = set()
    src = pathlib.Path("src")
    if not src.exists():
        return slugs
    for p in src.rglob("*"):
        if p.suffix in {".ts", ".js", ".json", ".astro", ".mdx", ".md"}:
            txt = p.read_text(encoding="utf-8", errors="ignore").lower()
            for m in re.findall(r"(?:slug|id)\s*[:=]\s*['\"]([a-z0-9._-]+)['\"]", txt):
                slugs.add(m.replace("_", "-"))
            for m in re.findall(r"/vram-requirements/([a-z0-9._-]+)/", txt):
                slugs.add(m.replace("_", "-"))
    return slugs


def canonical_key(repo_id: str) -> str:
    name = repo_id.split("/")[-1].lower()
    name = re.sub(r"[^a-z0-9]+", "-", name).strip("-")
    name = NOISE_PREFIX_RE.sub("", name)
    # Cat lap cac hau to fine-tune / quant nhieu lan
    for _ in range(5):
        new_name = NOISE_SUFFIX_RE.sub("", name)
        if new_name == name:
            break
        name = new_name
    name = re.sub(r"-turbo-fable.*$", "", name)
    name = re.sub(r"-gsq-rco.*$", "", name)
    name = re.sub(r"-abliterated.*$", "", name)
    name = re.sub(r"-heretic.*$", "", name)
    return name.strip("-")


def inspect_repo(item: dict) -> dict | None:
    repo_id = item.get("id")
    if not repo_id:
        return None
    url = f"https://huggingface.co/api/models/{urllib.parse.quote(repo_id, safe='/')}?blobs=true"
    try:
        data = fetch_json(url, timeout=12)
    except Exception:
        return None

    siblings = data.get("siblings") or []
    grouped_bytes: dict[str, int] = {}
    has_vision = False

    for s in siblings:
        fname = s.get("rfilename") or ""
        fl = fname.lower()
        if not fl.endswith(".gguf"):
            continue
        if "mmproj" in fl:
            has_vision = True
            continue
        if IGNORE_FILE_RE.search(fl):
            continue
        size = s.get("size") or (s.get("lfs") or {}).get("size") or 0
        if not size:
            continue
        base_file = SPLIT_RE.sub("", fname)
        grouped_bytes[base_file] = grouped_bytes.get(base_file, 0) + int(size)

    if not grouped_bytes:
        return None

    quants: dict[str, float] = {}
    for fname, total_b in grouped_bytes.items():
        m = QUANT_RE.search(fname)
        q = m.group(1).upper() if m else "DEFAULT"
        gib = round(total_b / (1024 ** 3), 2)
        # Giu ban LON NHAT de tranh boc nham file phu
        if q not in quants or gib > quants[q]:
            quants[q] = gib

    gguf = data.get("gguf") or {}
    params_total = gguf.get("total")
    params_b = round(params_total / 1e9, 1) if isinstance(params_total, (int, float)) and params_total > 0 else None
    arch = gguf.get("architecture") or ""
    ctx = gguf.get("context_length")

    preferred = ["Q4_K_M", "UD-Q4_K_M", "MXFP4_MOE", "MXFP4", "IQ4_XS", "UD-IQ4_XS", "Q4_K_S", "Q4_0", "DEFAULT"]
    q4 = next((quants[k] for k in preferred if k in quants), None)
    if not q4 and quants:
        q4 = sorted(quants.values())[len(quants) // 2]

    # Sanity check: Q4 khong bao gio nho hon 0.28 * params_b (tru ternary 1.58-bit)
    is_ternary = "ternary" in repo_id.lower() or "bitnet" in repo_id.lower()
    if params_b and q4 and not is_ternary and q4 < params_b * 0.25:
        valid_vals = [v for v in quants.values() if params_b * 0.35 <= v <= params_b * 0.9]
        if valid_vals:
            q4 = min(valid_vals)
        else:
            return None  # Bo qua repo loi file / thieu shard

    if not q4 or q4 < 0.15:
        return None

    is_moe = bool("moe" in arch.lower() or re.search(r"(a\d+b|\d+x\d+b|moe)", repo_id, re.IGNORECASE))
    kv_overhead = 0.6 if q4 < 6 else (1.2 if q4 < 20 else 2.2)
    est_vram = round(q4 + 0.55 + kv_overhead + (0.9 if has_vision else 0.0), 1)

    for limit, label in [(4, "4GB"), (6, "6GB"), (8, "8GB"), (12, "12GB"), (16, "16GB"), (24, "24GB"), (32, "32GB")]:
        if est_vram <= limit:
            tier = label
            break
    else:
        tier = "Cloud/Mac 64GB+"

    return {
        "repo_id": repo_id,
        "base_key": canonical_key(repo_id),
        "downloads_30d": item.get("downloads", 0),
        "trending_score": round(item.get("trendingScore", 0), 1),
        "params_b": params_b,
        "arch": arch,
        "is_moe": is_moe,
        "has_vision": has_vision,
        "context_length": ctx,
        "q4_gib": q4,
        "q8_gib": quants.get("Q8_0") or quants.get("UD-Q8_K_XL"),
        "est_vram_8k_gib": est_vram,
        "gpu_tier": tier,
        "quants": quants,
    }


def main():
    t0 = time.time()
    existing = get_existing_slugs()
    candidates: dict[str, dict] = {}
    for u in [
        "https://huggingface.co/api/models?filter=gguf&sort=trendingScore&direction=-1&limit=80",
        "https://huggingface.co/api/models?filter=gguf&sort=downloads&direction=-1&limit=80",
    ]:
        for item in fetch_json(u, timeout=15):
            rid = item.get("id", "")
            org = rid.split("/")[0].lower() if "/" in rid else ""
            if org in TRUSTED_ORGS or item.get("downloads", 0) >= 10000 or item.get("trendingScore", 0) >= 15:
                candidates[rid] = item

    sorted_cands = sorted(
        candidates.values(),
        key=lambda x: (x.get("trendingScore", 0) * 2000 + x.get("downloads", 0)),
        reverse=True,
    )[:80]

    inspected = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(inspect_repo, sorted_cands):
            if res:
                inspected.append(res)

    # Gop nhom theo base_key va cong don tong luot tai
    grouped: dict[str, dict] = {}
    for r in inspected:
        k = r["base_key"]
        if len(k) < 4 or k in {"audio-cpp"}:
            continue
        is_variant = any(w in r["repo_id"].lower() for w in ["uncensored", "abliterated", "heretic", "fable"])
        if k not in grouped:
            r["total_family_dl"] = r["downloads_30d"]
            r["variants_merged"] = 1
            r["_is_variant"] = is_variant
            grouped[k] = r
        else:
            prev = grouped[k]
            prev["total_family_dl"] += r["downloads_30d"]
            prev["variants_merged"] += 1
            prev["trending_score"] = max(prev["trending_score"], r["trending_score"])
            # Uu tien giu thong so tu ban goc thay vi ban uncensored/abliterated
            if prev["_is_variant"] and not is_variant:
                r["total_family_dl"] = prev["total_family_dl"]
                r["variants_merged"] = prev["variants_merged"]
                r["trending_score"] = prev["trending_score"]
                r["_is_variant"] = False
                grouped[k] = r

    clean_list = []
    for k, m in grouped.items():
        if any(k == e or k in e or (len(e) >= 7 and e in k) for e in existing):
            continue
        m.pop("_is_variant", None)
        clean_list.append(m)

    clean_list.sort(key=lambda x: (x["trending_score"] * 5000 + x["total_family_dl"]), reverse=True)

    out = pathlib.Path("scripts/radar_2026_clean.json")
    out.write_text(json.dumps(clean_list, indent=2), encoding="utf-8")

    print(f"XONG trong {time.time() - t0:.1f}s | Loc gon con {len(clean_list)} MODEL GOC SACH (da gop bien the & bo loi dung luong)\n")
    hdr = f"{'#':<3} {'CANONICAL SLUG':<28} {'PARAMS':<7} {'Q4(GiB)':<8} {'VRAM8K':<7} {'GPU TIER':<15} {'MERGED':<6} {'FAMILY DL':<11} {'TREND'}"
    print(hdr)
    print("-" * len(hdr))
    for i, m in enumerate(clean_list[:25], 1):
        p = f"{m['params_b']}B" if m["params_b"] else "?"
        print(
            f"{i:<3} {m['base_key'][:27]:<28} {p:<7} {m['q4_gib']:<8} {m['est_vram_8k_gib']:<7} "
            f"{m['gpu_tier']:<15} x{m['variants_merged']:<5} {m['total_family_dl']:<11} {m['trending_score']}"
        )


if __name__ == "__main__":
    main()
