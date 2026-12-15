import json
import pathlib
import re
from html.parser import HTMLParser
from urllib.parse import urlparse

DIST = pathlib.Path("dist")
SITE = "https://libreaideck.com"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_skip = 0
        self.in_main = 0
        self.in_ld = False
        self.body_words = []
        self.main_words = []
        self.canonicals = []
        self.robots = []
        self.links = []
        self.ld_blocks = []
        self._ld_buf = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in {"script", "style", "noscript", "svg"}:
            self.in_skip += 1
            if tag == "script" and d.get("type") == "application/ld+json":
                self.in_ld = True
                self._ld_buf = []
        elif tag == "main":
            self.in_main += 1
        elif tag == "link" and d.get("rel") == "canonical" and d.get("href"):
            self.canonicals.append(d["href"])
        elif tag == "meta" and (d.get("name") or "").lower() == "robots":
            self.robots.append(d.get("content", ""))
        elif tag == "a" and d.get("href"):
            self.links.append(d["href"])

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript", "svg"}:
            if self.in_ld:
                self.ld_blocks.append("".join(self._ld_buf))
                self.in_ld = False
            self.in_skip = max(0, self.in_skip - 1)
        elif tag == "main":
            self.in_main = max(0, self.in_main - 1)

    def handle_data(self, data):
        if self.in_ld:
            self._ld_buf.append(data)
            return
        if self.in_skip:
            return
        words = re.findall(r"[a-zA-Z0-9._-]+", data.lower())
        if words:
            self.body_words.extend(words)
            if self.in_main > 0:
                self.main_words.extend(words)


def load_redirect_sources() -> set[str]:
    srcs = set()
    p = pathlib.Path("public/_redirects")
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) >= 2 and ":" not in parts[0]:
                srcs.add(parts[0])
    return srcs


def url_to_dist_file(path: str) -> pathlib.Path | None:
    clean = path.split("#")[0].split("?")[0]
    if clean == "/":
        f = DIST / "index.html"
    elif clean.endswith("/"):
        f = DIST / clean.lstrip("/") / "index.html"
    else:
        f = DIST / clean.lstrip("/")
        if f.is_dir():
            f = f / "index.html"
    return f if f.exists() else None


def six_grams(words: list[str]) -> set[tuple[str, ...]]:
    if len(words) < 6:
        return set()
    return {tuple(words[i : i + 6]) for i in range(len(words) - 5)}


def main():
    sitemap_urls = []
    for sm in sorted(DIST.glob("sitemap-*.xml")):
        txt = sm.read_text(encoding="utf-8", errors="ignore")
        sitemap_urls.extend(re.findall(r"<loc>(https://libreaideck\.com[^<]*)</loc>", txt))

    redirects = load_redirect_sources()
    results = []
    broken_links = []
    no_slash_links = []
    canonical_issues = []
    ld_errors = []
    noindex_in_sitemap = []

    for url in sitemap_urls:
        path = urlparse(url).path
        html_file = url_to_dist_file(path)
        if not html_file:
            canonical_issues.append((url, "MISSING_DIST_FILE"))
            continue

        parser = PageParser()
        parser.feed(html_file.read_text(encoding="utf-8", errors="ignore"))

        if any("noindex" in r.lower() for r in parser.robots):
            noindex_in_sitemap.append(url)

        if len(parser.canonicals) != 1 or parser.canonicals[0] != url:
            canonical_issues.append((url, f"got={parser.canonicals}"))

        for idx, raw_ld in enumerate(parser.ld_blocks):
            try:
                json.loads(raw_ld)
            except Exception as e:
                ld_errors.append((url, idx, str(e)))

        for href in parser.links:
            if href.startswith(("#", "mailto:", "tel:", "javascript:")):
                continue
            if href.startswith("http"):
                if not href.startswith(SITE):
                    continue
                target_path = urlparse(href).path
            elif href.startswith("/"):
                target_path = href.split("#")[0].split("?")[0]
            else:
                continue

            if not target_path:
                continue
            if not target_path.endswith("/") and "." not in target_path.split("/")[-1]:
                no_slash_links.append((path, target_path))
            if target_path not in redirects and not url_to_dist_file(target_path):
                broken_links.append((path, target_path))

        w_main = len(parser.main_words)
        w_body = len(parser.body_words)
        results.append({
            "path": path,
            "words": w_main if w_main > 50 else w_body,
            "ngrams": six_grams(parser.main_words if w_main > 50 else parser.body_words),
        })

    # Do trung lap 6-gram giua 11 model moi
    new_slugs = {
        "qwen-3-5-4b", "gemma-4-e2b", "gemma-4-e4b", "qwen-3-vl-8b",
        "ornith-1-5-9b", "qwen-image-2-1-turbo", "inkling-2-mini",
        "qwen-3-8-27b", "artemis-31b", "ornith-1-5-35b-a3b", "qwen-3-8-flash-next"
    }
    new_pages = [r for r in results if any(f"/vram-requirements/{s}/" == r["path"] for s in new_slugs)]
    max_overlap = 0.0
    max_pair = ("", "")
    for i in range(len(new_pages)):
        for j in range(i + 1, len(new_pages)):
            a, b = new_pages[i], new_pages[j]
            if a["ngrams"] and b["ngrams"]:
                ov = len(a["ngrams"] & b["ngrams"]) / min(len(a["ngrams"]), len(b["ngrams"])) * 100
                if ov > max_overlap:
                    max_overlap = ov
                    max_pair = (a["path"], b["path"])

    bak_files = [str(p) for p in pathlib.Path("src").rglob("*.bak")]
    thin_pages = [r for r in sorted(results, key=lambda x: x["words"]) if r["words"] < 350]

    print(f"=== BAO CAO QA SITEMAP ({len(sitemap_urls)} URL) ===")
    print(f"- Noindex lot vao sitemap: {len(noindex_in_sitemap)}")
    print(f"- Loi Canonical:           {len(canonical_issues)}")
    print(f"- Loi JSON-LD Schema:      {len(ld_errors)}")
    print(f"- Link noi bo bi gay (404):{len(set(broken_links))}")
    print(f"- Link thieu dau '/':      {len(set(no_slash_links))}")
    print(f"- Trang mong (< 350 tu):   {len(thin_pages)}")
    print(f"- Trung lap 6-gram cao nhat (11 model moi): {max_overlap:.1f}% ({max_pair[0]} <-> {max_pair[1]})")
    print(f"- File .bak con trong src/: {len(bak_files)}")

    if broken_links:
        print("\n[!] TOP LINK NOI BO BI GAY:")
        for src_p, dst_p in sorted(set(broken_links))[:15]:
            print(f"  {src_p} -> {dst_p}")

    if canonical_issues:
        print("\n[!] LOI CANONICAL:")
        for u, msg in canonical_issues[:10]:
            print(f"  {u}: {msg}")

    if ld_errors:
        print("\n[!] LOI JSON-LD:")
        for u, idx, err in ld_errors[:10]:
            print(f"  {u} [block {idx}]: {err}")

    print("\n=== TOP 15 TRANG MONG NHAT TRONG SITEMAP ===")
    for r in sorted(results, key=lambda x: x["words"])[:15]:
        print(f"  {r['words']:<5} tu | {r['path']}")

    print("\n=== SO TU CUA 11 TRANG MODEL MOI VUA BOM ===")
    for r in sorted(new_pages, key=lambda x: x["words"]):
        print(f"  {r['words']:<5} tu | {r['path']}")


if __name__ == "__main__":
    main()
