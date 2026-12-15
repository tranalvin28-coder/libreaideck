import pathlib

p = pathlib.Path("scripts/auto_radar_pipeline.py")
code = p.read_text(encoding="utf-8")

old_norm = '''def canonical_family(repo_id: str) -> str:
    name = repo_id.split("/")[-1].lower()
    name = re.sub(r"-(?:gguf|ud-gguf|imatrix|qx|mlx|fp8|nf4|bnb)$", "", name)
    name = re.sub(r"[^a-z0-9]+", "-", name).strip("-")
    return name'''

new_norm = '''def canonical_family(repo_id: str) -> str:
    name = repo_id.split("/")[-1].lower()
    name = re.sub(r"-(?:gguf|ud-gguf|imatrix|qx|mlx|fp8|nf4|bnb)$", "", name)
    name = re.sub(r"([a-z])(\\d)", r"\\1-\\2", name)
    name = re.sub(r"[^a-z0-9]+", "-", name).strip("-")
    return name'''

old_filter = '''    quants = sorted(
        [
            {
                "quant": v["quant"],
                "gib": round(v["bytes"] / (1024**3), 2),
                "shards": v["shards"],
            }
            for v in grouped.values()
        ],
        key=lambda x: x["gib"],
    )'''

new_filter = '''    gguf_meta = data.get("gguf") or {}
    est_b = round(float(gguf_meta.get("total", 0)) / 1e9, 1) if gguf_meta.get("total") else 0.0
    if est_b <= 0:
        m_est = re.search(r"(\\d+(?:\\.\\d+)?)\\s*[bB](?![a-zA-Z])", repo_id)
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
        return None'''

assert old_norm in code and old_filter in code, "Khong tim thay doan ma can va"
code = code.replace(old_norm, new_norm, 1).replace(old_filter, new_filter, 1)
p.write_text(code, encoding="utf-8")
print("Da cap nhat bo loc dung luong chuan cho auto_radar_pipeline.py")
