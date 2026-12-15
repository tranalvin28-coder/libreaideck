import concurrent.futures
import json
import pathlib
import re
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "LibreAIDeck-Radar/1.0"}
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
SPLIT_RE = re.compile(r"-\d{5}-of-\d{5}(?=\.gguf$)", re.IGNORECASE)


def fetch_text(url: str, timeout: int = 12) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def fetch_json(url: str, timeout: int = 12):
    return json.loads(fetch_text(url, timeout=timeout))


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


def normalize_model_key(repo_id: str) -> str:
    name = repo_id.split("/")[-1].lower()
    name = re.sub(r"[-_.]?(gguf|instruct|it|chat|hf|fp16|bf16|q4|v0\.1|v0\.2)$", "", name)
    name = re.sub(r"-gguf$", "", name)
    name = re.sub(r"[^a-z0-9]+", "-", name).strip("-")
    return name


def fetch_ollama_models() -> set[str]:
    found = set()
    for url in [
        "https://ollama.com/search?o=popular",
        "https://ollama.com/search?o=newest",
        "https://ollama.com/library",
    ]:
        try:
            html = fetch_text(url, timeout=10)
            for slug in re.findall(r'href="/library/([a-z0-9._-]+)"', html):
                found.add(slug.lower())
        except Exception:
            pass
    return found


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
        if "imatrix" in fl or "draft" in fl:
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
        if not m:
            continue
        q = m.group(1).upper()
        gib = round(total_b / (1024 ** 3), 2)
        if q not in quants or gib < quants[q]:
            quants[q] = gib

    q4 = (
        quants.get("Q4_K_M")
        or quants.get("UD-Q4_K_M")
        or quants.get("MXFP4_MOE")
        or quants.get("MXFP4")
        or quants.get("IQ4_XS")
        or quants.get("UD-IQ4_XS")
        or quants.get("Q4_K_S")
        or quants.get("Q4_0")
    )
    if not q4:
        q4 = min(quants.values()) if quants else None
    if not q4:
        return None

    gguf = data.get("gguf") or {}
    params_total = gguf.get("total")
    params_b = round(params_total / 1e9, 1) if isinstance(params_total, (int, float)) and params_total > 0 else None
    arch = gguf.get("architecture") or ""
    ctx = gguf.get("context_length")

    is_moe = bool(
        "moe" in arch.lower()
        or re.search(r"(a\d+b|\d+x\d+b|moe)", repo_id, re.IGNORECASE)
    )

    # Uoc tinh VRAM toi thieu Q4 + ~0.55 GiB CUDA + ~0.8 GiB KV cache 8K
    est_vram = round(q4 + 0.55 + (0.6 if q4 < 6 else 1.1), 1)
    if est_vram <= 4:
        tier = "4GB"
    elif est_vram <= 6:
        tier = "6GB"
    elif est_vram <= 8:
        tier = "8GB"
    elif est_vram <= 12:
        tier = "12GB"
    elif est_vram <= 16:
        tier = "16GB"
    elif est_vram <= 24:
        tier = "24GB"
    elif est_vram <= 32:
        tier = "32GB"
    else:
        tier = "Cloud/Mac 64GB+"

    return {
        "repo_id": repo_id,
        "key": normalize_model_key(repo_id),
        "downloads_30d": item.get("downloads", 0),
        "likes": item.get("likes", 0),
        "trending_score": item.get("trendingScore", 0),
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
    print("[1/4] Dang quet danh sach model hien co trong src/ & Ollama Library...")
    existing = get_existing_slugs()
    ollama_slugs = fetch_ollama_models()

    print("[2/4] Dang keo Top Trending & Top Downloads GGUF tu Hugging Face API...")
    candidates: dict[str, dict] = {}
    urls = [
        "https://huggingface.co/api/models?filter=gguf&sort=trendingScore&direction=-1&limit=80",
        "https://huggingface.co/api/models?filter=gguf&sort=downloads&direction=-1&limit=80",
    ]
    for u in urls:
        try:
            for item in fetch_json(u, timeout=15):
                rid = item.get("id", "")
                org = rid.split("/")[0].lower() if "/" in rid else ""
                dl = item.get("downloads", 0)
                tr = item.get("trendingScore", 0)
                if org in TRUSTED_ORGS or dl >= 5000 or tr >= 10:
                    if rid not in candidates:
                        candidates[rid] = item
                    else:
                        candidates[rid]["trendingScore"] = max(
                            candidates[rid].get("trendingScore", 0), tr
                        )
        except Exception as e:
            print(f"  Loi goi API {u}: {e}")

    sorted_cands = sorted(
        candidates.values(),
        key=lambda x: (x.get("trendingScore", 0) * 1000 + x.get("downloads", 0)),
        reverse=True,
    )[:75]

    print(f"[3/4] Dang doc metadata GGUF & file size cua {len(sorted_cands)} repo (8 luong song song)...")
    inspected = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(inspect_repo, sorted_cands):
            if res:
                inspected.append(res)

    # Gop trung lap cung model tu nhieu nguoi quant khac nhau (giu ban diem cao nhat)
    dedup: dict[str, dict] = {}
    for r in inspected:
        k = r["key"]
        score = r["trending_score"] * 2000 + r["downloads_30d"]
        if k not in dedup or score > dedup[k]["_score"]:
            r["_score"] = score
            r["on_ollama"] = any(
                o in k or k.startswith(o) for o in ollama_slugs if len(o) >= 4
            )
            r["already_on_site"] = any(
                k == e or k in e or (len(e) >= 6 and e in k) for e in existing
            )
            dedup[k] = r

    all_models = sorted(dedup.values(), key=lambda x: x["_score"], reverse=True)
    missing = [m for m in all_models if not m["already_on_site"]]

    out_path = pathlib.Path("scripts/radar_2026_report.json")
    clean_out = [{k: v for k, v in m.items() if k != "_score"} for m in all_models]
    out_path.write_text(json.dumps({
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "existing_slugs_detected": len(existing),
        "ollama_library_detected": len(ollama_slugs),
        "total_unique_hot_models": len(all_models),
        "missing_from_site": len(missing),
        "models": clean_out,
    }, indent=2), encoding="utf-8")

    print(f"\n[4/4] HOAN TAT trong {time.time() - t0:.1f}s!")
    print(f"Da phat hien {len(existing)} slug trong src/ | {len(ollama_slugs)} model Ollama | {len(missing)} model HOT dang THIEU tren site.")
    print(f"File chi tiet: {out_path}\n")

    header = f"{'#':<3} {'MODEL KEY':<34} {'PARAMS':<7} {'Q4(GiB)':<8} {'VRAM8K':<7} {'GPU TIER':<15} {'FLAGS':<8} {'DL/30d':<9} {'TREND'}"
    print(header)
    print("-" * len(header))
    for i, m in enumerate(missing[:35], 1):
        p = f"{m['params_b']}B" if m["params_b"] else "?"
        flags = ("M" if m["is_moe"] else "D") + ("+V" if m["has_vision"] else "") + ("+O" if m["on_ollama"] else "")
        print(
            f"{i:<3} {m['key'][:33]:<34} {p:<7} {m['q4_gib']:<8} {m['est_vram_8k_gib']:<7} "
            f"{m['gpu_tier']:<15} {flags:<8} {m['downloads_30d']:<9} {m['trending_score']}"
        )


if __name__ == "__main__":
    main()
