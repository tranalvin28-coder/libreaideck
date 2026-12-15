import json
import pathlib
import re
import urllib.request

HOST = "libreaideck.com"
KEY_FILE = pathlib.Path("public/feaf625eaa1c411da29dd49933b8eae5.txt")
KEY = KEY_FILE.read_text(encoding="utf-8").strip()
KEY_LOC = f"https://{HOST}/{KEY_FILE.name}"

sm_path = pathlib.Path("dist/sitemap-0.xml")
all_sitemap_urls = set(
    re.findall(r"<loc>(https://libreaideck\.com[^<]+)</loc>", sm_path.read_text(encoding="utf-8"))
)

new_models = [
    "qwen-3-5-4b", "gemma-4-e2b", "gemma-4-e4b", "qwen-3-vl-8b",
    "ornith-1-5-9b", "qwen-image-2-1-turbo", "inkling-2-mini",
    "qwen-3-8-27b", "artemis-31b", "ornith-1-5-35b-a3b", "qwen-3-8-flash-next"
]

targets = [
    f"https://{HOST}/vram-requirements/",
    f"https://{HOST}/vram/8gb/",
    f"https://{HOST}/vram/6gb/",
    f"https://{HOST}/best-offline-ai-for-4gb-vram/",
    f"https://{HOST}/best-offline-ai-for-rtx-3060-12gb/",
]
targets.extend(f"https://{HOST}/vram-requirements/{s}/" for s in new_models)

for u in sorted(all_sitemap_urls):
    if "/can/" in u and any(u.endswith(f"-run-{s}/") for s in new_models):
        targets.append(u)

valid_urls = [u for u in dict.fromkeys(targets) if u in all_sitemap_urls]
print(f"Chuan bi gui {len(valid_urls)} URL hop le qua IndexNow...")

payload = json.dumps({
    "host": HOST,
    "key": KEY,
    "keyLocation": KEY_LOC,
    "urlList": valid_urls,
}).encode("utf-8")

req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=payload,
    headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "Mozilla/5.0 (compatible; LibreAIDeckBot/1.0)"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        print(f"IndexNow HTTP Status: {resp.status} (200/202 = da tiep nhan)")
except Exception as e:
    print(f"Loi IndexNow: {e}")
