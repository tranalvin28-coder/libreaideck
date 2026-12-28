#!/usr/bin/env python3
import pathlib, xml.etree.ElementTree as ET

dist = pathlib.Path("dist")
if not dist.exists():
    print("[SITEMAP] dist/ not found, skipping.")
    raise SystemExit(0)

import re
noindex_paths = set()
google_only = set()  # <meta name="googlebot" content="noindex"> : hidden from Google, still indexable by Bing
for html_file in dist.rglob("index.html"):
    content = html_file.read_text(encoding="utf-8", errors="ignore")
    low = content.lower()
    if 'content="noindex' in low:
        rel = "/" + str(html_file.parent.relative_to(dist)).replace("\\", "/") + "/"
        rel = rel.replace("/./", "/")
        noindex_paths.add(rel)
        if not re.search(r'<meta name="robots" content="noindex', low):
            google_only.add(rel)

ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
removed = 0
kept = 0
bing_urls = []
for sm in dist.glob("sitemap-*.xml"):
    if sm.name == "sitemap-index.xml":
        continue
    tree = ET.parse(sm)
    sm_root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    to_rm = []
    for url_el in sm_root.findall(f"{ns}url"):
        loc_el0 = url_el.find(f"{ns}loc")
        if loc_el0 is not None and loc_el0.text and not any(loc_el0.text.strip().endswith(p) for p in noindex_paths - google_only):
            bing_urls.append(loc_el0.text.strip())
        loc_el = url_el.find(f"{ns}loc")
        if loc_el is not None and loc_el.text:
            loc = loc_el.text.strip()
            if any(loc.endswith(p) for p in noindex_paths):
                to_rm.append(url_el)
    for el in to_rm:
        sm_root.remove(el)
        removed += 1
    kept += len(sm_root.findall(f"{ns}url"))
    tree.write(sm, encoding="utf-8", xml_declaration=True)

print(f"[SITEMAP CLEANER] Noindex pages found: {len(noindex_paths)} | Removed from sitemap: {removed} | Clean sitemap URLs: {kept}")

# Bing-only sitemap: everything Google sees plus the pages hidden from Google with a googlebot-only noindex.
# Not listed in robots.txt (Google reads that); submit it in Bing Webmaster Tools only.
bing = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
bing += [f"  <url><loc>{u}</loc></url>" for u in sorted(set(bing_urls))]
bing.append("</urlset>")
(dist / "sitemap-bing.xml").write_text("\n".join(bing) + "\n", encoding="utf-8")
print(f"[SITEMAP CLEANER] Google-only noindex: {len(google_only)} | Bing sitemap URLs: {len(set(bing_urls))}")
