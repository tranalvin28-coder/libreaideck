#!/usr/bin/env python3
import itertools, json, pathlib, re, subprocess, sys

print("[BUILD] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

dist = pathlib.Path("dist")
gpu_dir = dist / "gpu"
if not gpu_dir.exists():
    print("[ERR] dist/gpu/ not generated!")
    sys.exit(1)

def clean_main(html):
    h = re.sub(r"<(script|style|nav|header|footer|noscript)[^>]*>[\s\S]*?</\1>", " ", html, flags=re.I)
    m = re.search(r"<main[^>]*>([\s\S]*?)</main>", h, flags=re.I)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1) if m else h)).strip().lower()

existing = {("/" + str(f.parent.relative_to(dist)).replace("\\", "/") + "/").replace("/./", "/") for f in dist.rglob("index.html")}
existing |= {"/" + str(f.relative_to(dist)).replace("\\", "/") for f in dist.rglob("*") if f.is_file()}

pages = sorted(gpu_dir.rglob("index.html"))
grams = []
words_list = []
thin = []
broken = []
bad_json = []

for f in pages:
    rel = ("/" + str(f.parent.relative_to(dist)).replace("\\", "/") + "/").replace("/./", "/")
    html = f.read_text(encoding="utf-8", errors="ignore")
    w = re.findall(r"[a-z0-9]+", clean_main(html))
    words_list.append(len(w))
    if len(w) < 450:
        thin.append(f"{rel} ({len(w)}w)")
    if rel != "/gpu/":
        grams.append(set(tuple(w[i:i+6]) for i in range(max(0, len(w)-5))))
    for j in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>([\s\S]*?)</script>', html, flags=re.I):
        try: json.loads(j)
        except Exception as e: bad_json.append(f"{rel}: {e}")
    html_no_js = re.sub(r"<script[^>]*>[\s\S]*?</script>", " ", html, flags=re.I)
    for href in re.findall(r'href=["\'](/[^"\'#?]*)["\']', html_no_js):
        norm = href if (href.endswith("/") or "." in href.split("/")[-1]) else href + "/"
        if norm not in existing and href not in existing:
            broken.append(f"{rel} -> {href}")

ovs = [len(a & b) / min(len(a), len(b)) for a, b in itertools.combinations(grams, 2) if a and b]
avg_ov = (sum(ovs) / len(ovs) * 100) if ovs else 0.0
avg_w = int(sum(words_list) / max(1, len(words_list)))

print(f"\n[STEP 2 AUDIT — /gpu/] Pages: {len(pages)} | Avg Words: {avg_w} | <450w: {len(thin)} | 6-gram Overlap: {avg_ov:.1f}%")
print(f"Broken Links: {len(broken)} | JSON-LD Errors: {len(bad_json)}")
for x in thin[:5]: print("  THIN:", x)
for x in broken[:5]: print("  BROKEN:", x)
for x in bad_json[:5]: print("  JSONLD:", x)
