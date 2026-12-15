import datetime
import json
import pathlib
import re
import time
import urllib.parse
import urllib.request

OUT_JSON = pathlib.Path("src/data/trendingRadar.json")
CAN_MATRIX = pathlib.Path("src/data/canMatrix.ts")

TRUSTED_ORGS = {
    "unsloth",
    "bartowski",
    "ggml-org",
    "qwen",
    "google",
    "deepseek-ai",
    "mistralai",
    "meta-llama",
    "black-forest-labs",
    "zai-org",
    "moonshotai",
    "minimaxai",
    "liquidai",
    "ibm-granite",
    "microsoft",
    "allenai",
    "nvidia",
}


def fetch_json(url: str) -> dict | list:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "LibreAIDeck-AutoRadar/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def canonical_family(repo_id: str) -> str:
    name = repo_id.split("/")[-1].lower()
    name = re.sub(r"-(?:gguf|ud-gguf|imatrix|qx|mlx|fp8|nf4|bnb)$", "", name)
    name = re.sub(r"([a-z])(\d)", r"\1-\2", name)
    name = re.sub(r"[^a-z0-9]+", "-", name).strip("-")
    return name


def extract_quant_tag(filename: str) -> str:
    m = re.search(
        r"((?:UD-)?(?:IQ[1-4]_[A-Z0-9]+|Q[2-8]_[0-9A-Z_]+|BF16|F16|MXFP4_MOE))",
        filename,
        re.I,
    )
    return m.group(1).upper() if m else "GGUF"


def classify_vram_tier(q4_gib: float) -> tuple[str, str]:
    total_needed = q4_gib + 1.3
    if total_needed <= 3.7:
        return "4gb", "4GB+ VRAM"
    if total_needed <= 5.5:
        return "6gb", "6GB+ VRAM"
    if total_needed <= 7.5:
        return "8gb", "8GB+ VRAM"
    if total_needed <= 11.4:
        return "12gb", "12GB+ VRAM"
    if total_needed <= 15.3:
        return "16gb", "16GB+ VRAM"
    if total_needed <= 23.2:
        return "24gb", "24GB+ VRAM"
    return "48gb", "48GB+ / Multi-GPU"


def inspect_repo_details(repo_id: str) -> dict | None:
    encoded = urllib.parse.quote(repo_id, safe="/")
    data = fetch_json(f"https://huggingface.co/api/models/{encoded}?blobs=true")
    siblings = data.get("siblings") or []
    grouped: dict[str, dict] = {}

    for f in siblings:
        fn = f.get("rfilename") or ""
        if not fn.lower().endswith(".gguf") or "mmproj" in fn.lower():
            continue
        size = int(f.get("size") or 0)
        if size <= 0:
            continue
        base = re.sub(r"-\d{5}-of-\d{5}(?=\.gguf$)", "", fn.split("/")[-1], flags=re.I)
        tag = extract_quant_tag(base)
        entry = grouped.setdefault(tag, {"quant": tag, "bytes": 0, "shards": 0})
        entry["bytes"] += size
        entry["shards"] += 1

    if not grouped:
        return None

    gguf_meta = data.get("gguf") or {}
    est_b = round(float(gguf_meta.get("total", 0)) / 1e9, 1) if gguf_meta.get("total") else 0.0
    if est_b <= 0:
        m_est = re.search(r"(\d+(?:\.\d+)?)\s*[bB](?![a-zA-Z])", repo_id)
        est_b = float(m_est.group(1)) if m_est else 1.0
    min_valid_gib = max(0.35, est_b * 0.24)

    quants = sorted(
        [
            {
                "quant": v["quant"],
                "gib": round(v["bytes"] / (1024**3), 2),
                "shards": v["shards"],
            }
            for v in grouped.values()
            if (v["bytes"] / (1024**3)) >= min_valid_gib
        ],
        key=lambda x: x["gib"],
    )
    if not quants:
        return None

    q4_pick = next(
        (q for q in quants if "Q4_K_M" in q["quant"]),
        next(
            (q for q in quants if "IQ4_XS" in q["quant"] or "Q4_K_S" in q["quant"]),
            quants[len(quants) // 2],
        ),
    )
    q8_pick = next((q for q in quants if "Q8_0" in q["quant"]), None)

    gguf_meta = data.get("gguf") or {}
    total_b = round(float(gguf_meta.get("total", 0)) / 1e9, 1) if gguf_meta.get("total") else 0.0
    if total_b <= 0:
        m_param = re.search(r"(\d+(?:\.\d+)?)\s*[bB](?![a-zA-Z])", repo_id)
        total_b = float(m_param.group(1)) if m_param else round(q4_pick["gib"] / 0.58, 1)

    act_b = total_b
    exp_count = int(gguf_meta.get("expert_count") or 0)
    exp_used = int(gguf_meta.get("expert_used_count") or 0)
    moe_match = re.search(r"-A(\d+(?:\.\d+)?)B", repo_id, re.I)
    if exp_count > 1 and exp_used >= 1:
        act_b = max(1.5, round(total_b * (exp_used / exp_count) * 1.25, 1))
    elif moe_match:
        act_b = float(moe_match.group(1))

    tier_slug, tier_label = classify_vram_tier(q4_pick["gib"])
    return {
        "totalParamsB": total_b,
        "activeParamsB": act_b,
        "isMoE": act_b < total_b,
        "architecture": gguf_meta.get("architecture") or "gguf",
        "contextLength": int(gguf_meta.get("context_length") or 32768),
        "recommendedQuant": q4_pick["quant"],
        "q4Gib": q4_pick["gib"],
        "q8Gib": q8_pick["gib"] if q8_pick else None,
        "vramTier": tier_slug,
        "vramTierLabel": tier_label,
        "cliCmd": f"llama-cli -hf {repo_id}:{q4_pick['quant']} -c 8192 -ngl 99 -fa on -ctk q8_0 -ctv q8_0",
    }


def main():
    existing_text = CAN_MATRIX.read_text(encoding="utf-8") if CAN_MATRIX.exists() else ""
    existing_slugs = set(re.findall(r'slug:\s*"([^"]+)"', existing_text))

    url = "https://huggingface.co/api/models?filter=gguf&sort=trendingScore&direction=-1&limit=90"
    raw_models = fetch_json(url)

    dedup: dict[str, dict] = {}
    for m in raw_models:
        repo_id = m.get("id") or ""
        if "/" not in repo_id:
            continue
        org = repo_id.split("/")[0].lower()
        if org not in TRUSTED_ORGS:
            continue
        fam = canonical_family(repo_id)
        score = float(m.get("trendingScore") or 0)
        downloads = int(m.get("downloads") or 0)
        likes = int(m.get("likes") or 0)
        priority = (1 if org in {"unsloth", "bartowski", "ggml-org"} else 0, score, downloads)

        prev = dedup.get(fam)
        if not prev or priority > prev["_priority"]:
            dedup[fam] = {
                "slug": fam,
                "repoId": repo_id,
                "publisher": repo_id.split("/")[0],
                "displayName": repo_id.split("/")[-1].replace("-GGUF", "").replace("-gguf", ""),
                "trendingScore": score,
                "downloads": downloads,
                "likes": likes,
                "lastModified": (m.get("lastModified") or "")[:10],
                "inCatalog": fam in existing_slugs,
                "_priority": priority,
            }

    ranked = sorted(dedup.values(), key=lambda x: (x["trendingScore"], x["downloads"]), reverse=True)[:16]
    enriched = []
    for item in ranked:
        time.sleep(0.25)
        try:
            details = inspect_repo_details(item["repoId"])
            if not details:
                continue
            item.pop("_priority", None)
            item.update(details)
            enriched.append(item)
        except Exception as e:
            print(f"[!] Bo qua {item['repoId']}: {e}")

    payload = {
        "updatedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "Hugging Face GGUF Trending Radar (Trusted Publishers)",
        "count": len(enriched),
        "models": enriched,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Da xuat {len(enriched)} model trending vao {OUT_JSON}:")
    for idx, m in enumerate(enriched, 1):
        status = "DA CO" if m["inCatalog"] else "MOI"
        print(
            f"  {idx:2d}. [{status:<5}] {m['repoId']:<38} | {m['recommendedQuant']}={m['q4Gib']} GiB ({m['vramTier']}) | trend={m['trendingScore']} dl={m['downloads']}"
        )


if __name__ == "__main__":
    main()
