#!/usr/bin/env python3
import pathlib, xml.etree.ElementTree as ET

dist = pathlib.Path("dist")
if not dist.exists():
    print("[SITEMAP] dist/ not found, skipping.")
    raise SystemExit(0)

noindex_paths = set()
for html_file in dist.rglob("index.html"):
    content = html_file.read_text(encoding="utf-8", errors="ignore")
    if 'content="noindex' in content.lower():
        rel = "/" + str(html_file.parent.relative_to(dist)).replace("\\", "/") + "/"
        rel = rel.replace("/./", "/")
        noindex_paths.add(rel)

ET.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
removed = 0
kept = 0
for sm in dist.glob("sitemap-*.xml"):
    if sm.name == "sitemap-index.xml":
        continue
    tree = ET.parse(sm)
    sm_root = tree.getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    to_rm = []
    for url_el in sm_root.findall(f"{ns}url"):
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
