#!/usr/bin/env python3
import json, pathlib, re, subprocess, sys, urllib.request, xml.etree.ElementTree as ET

root = pathlib.Path(".")

# 1. Build Astro site
print("[1/4] Running npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

# 2. Audit Golden vs Noindex and strip noindex URLs from dist/sitemap-*.xml
dist = root / "dist"
noindex_paths = set()
index_can_urls = ["https://libreaideck.com/can/"]

for html_file in sorted((dist / "can").glob("*/index.html")):
    content = html_file.read_text(encoding="utf-8", errors="ignore")
    rel_slug = html_file.parent.name
    url_path = f"/can/{rel_slug}/"
    if 'content="noindex' in content.lower():
        noindex_paths.add(url_path)
    else:
        index_can_urls.append(f"https://libreaideck.com{url_path}")

print(f"[2/4] /can/[slug]/ Golden (index): {len(index_can_urls) - 1} | Noindex: {len(noindex_paths)} | Total: {len(index_can_urls) - 1 + len(noindex_paths)}")

ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
removed_total = 0
for sm in dist.glob("sitemap-*.xml"):
    if sm.name == "sitemap-index.xml":
        continue
    tree = ET.parse(sm)
    sm_root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    to_remove = []
    for url_el in sm_root.findall(f"{ns}url"):
        loc_el = url_el.find(f"{ns}loc")
        if loc_el is not None and loc_el.text:
            if any(loc_el.text.strip().endswith(p) for p in noindex_paths):
                to_remove.append(url_el)
    for el in to_remove:
        sm_root.remove(el)
        removed_total += 1
    tree.write(sm, encoding="utf-8", xml_declaration=True)

print(f"[3/4] Removed {removed_total} noindex /can/ URLs from dist/sitemap-*.xml.")
(root / "golden-can-urls.txt").write_text("\n".join(index_can_urls) + "\n", encoding="utf-8")
print(f"[4/4] Saved {len(index_can_urls)} clean indexable URLs to golden-can-urls.txt")
