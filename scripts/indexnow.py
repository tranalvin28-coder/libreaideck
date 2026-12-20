"""Ping IndexNow (Bing, Yandex, Seznam, Naver) with changed URLs.

Usage:
  python3 scripts/indexnow.py --new        # URLs added in this run (git diff)
  python3 scripts/indexnow.py --sitemap    # every URL in dist/sitemap-*.xml
"""
import json, pathlib, re, subprocess, sys, urllib.request

HOST = "libreaideck.com"
KEY = "feaf625eaa1c411da29dd49933b8eae5"


def _diff(path):
    return subprocess.run(["git", "diff", "-U0", "--", path], capture_output=True, text=True).stdout


def new_urls():
    urls = set(re.findall(r"^\+(https://libreaideck\.com/\S+)$", _diff("golden-can-urls.txt"), re.M))
    models = re.findall(r'^\+\s*"slug":\s*"([^"]+)"', _diff("src/data/autoModels.json"), re.M)
    for slug in models:
        urls.add(f"https://{HOST}/vram-requirements/{slug}/")
    if models:
        urls.add(f"https://{HOST}/vram-requirements/")
    errs = re.findall(r'^\+\s*"slug":\s*"(key-not-found-[^"]+)"', _diff("src/data/archErrors.json"), re.M)
    for slug in errs:
        urls.add(f"https://{HOST}/errors/{slug}/")
    if errs:
        urls.add(f"https://{HOST}/errors/")
    return sorted(urls)


def sitemap_urls():
    urls = []
    for sm in pathlib.Path("dist").glob("sitemap-*.xml"):
        urls += re.findall(r"<loc>([^<]+)</loc>", sm.read_text())
    return sorted(set(urls))


def main():
    urls = sitemap_urls() if "--sitemap" in sys.argv else new_urls()
    if not urls:
        print("IndexNow: nothing to submit")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt",
                       "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: submitted {len(urls)} URLs, HTTP {r.status}")
    except Exception as e:  # never fail the deploy over a ping
        print(f"IndexNow: ping failed ({e})")


if __name__ == "__main__":
    main()
