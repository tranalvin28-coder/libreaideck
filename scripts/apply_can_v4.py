#!/usr/bin/env python3
import pathlib, re, subprocess, sys, xml.etree.ElementTree as ET

root = pathlib.Path(".")
layout_path = root / "src/layouts/BaseLayout.astro"

# 1. Patch BaseLayout.astro safely to accept `noindex?: boolean`
if layout_path.exists():
    txt = layout_path.read_text(encoding="utf-8")
    changed = False
    if "noindex" not in txt:
        # Add noindex to Astro.props destructuring
        m_props = re.search(r"const\s*\{([^}]+)\}\s*=\s*Astro\.props", txt)
        if m_props:
            inside = m_props.group(1).strip().rstrip(",")
            replacement = f"const {{ {inside}, noindex = false }} = Astro.props"
            txt = txt[:m_props.start()] + replacement + txt[m_props.end():]
            changed = True
        # Add optional noindex to interface Props if present
        m_iface = re.search(r"(interface\s+Props\s*\{[^}]+)(\})", txt)
        if m_iface and "noindex" not in m_iface.group(1):
            txt = txt[:m_iface.start(2)] + "  noindex?: boolean;\n" + txt[m_iface.start(2):]
            changed = True
        # Inject meta robots right before </head>
        if "</head>" in txt:
            txt = txt.replace(
                "</head>",
                '  {noindex && <meta name="robots" content="noindex, follow" />}\n  </head>',
                1,
            )
            changed = True
        if changed:
            layout_path.write_text(txt, encoding="utf-8")
            print("[OK] Patched src/layouts/BaseLayout.astro to support noindex prop.")
    else:
        print("[OK] BaseLayout.astro already handles noindex.")
else:
    print("[WARN] src/layouts/BaseLayout.astro not found.")

# 2. Run Astro build
print("[RUN] npm run build ...")
res = subprocess.run(["npm", "run", "build"], check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

# 3. Verify noindex counts in dist/can/ & strip noindex URLs from dist/sitemap-*.xml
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

print(f"[CHECK] /can/[slug]/ indexable (Golden): {len(index_can_urls) - 1} pages")
print(f"[CHECK] /can/[slug]/ noindex,follow:     {len(noindex_paths)} pages")

# Clean sitemap XML so Google Search Console gets ZERO 'Submitted URL marked noindex' warnings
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

print(f"[OK] Removed {removed_total} noindex /can/ URLs from dist/sitemap-*.xml.")

# Write golden-can-urls.txt for clean IndexNow submission
(root / "golden-can-urls.txt").write_text("\n".join(index_can_urls) + "\n", encoding="utf-8")
print(f"[OK] Saved {len(index_can_urls)} indexable URLs to golden-can-urls.txt")
