import json
import os
import pathlib
import re
import time
import urllib.parse
import urllib.request

OUT_FILE = pathlib.Path("scripts/github_oom_issues_2026.json")

QUERIES = [
    {
        "tool": "ComfyUI",
        "repo": "Comfy-Org/ComfyUI",
        "q": 'repo:Comfy-Org/ComfyUI is:issue ("OutOfMemoryError" OR "CUDA out of memory" OR "Allocation on device")',
    },
    {
        "tool": "Ollama",
        "repo": "ollama/ollama",
        "q": 'repo:ollama/ollama is:issue ("out of memory" OR "kv_cache" OR "offload" OR "CUDA error")',
    },
    {
        "tool": "llama.cpp",
        "repo": "ggml-org/llama.cpp",
        "q": 'repo:ggml-org/llama.cpp is:issue ("llama_kv_cache" OR "failed to allocate" OR "out of memory" OR "n-gpu-layers")',
    },
]


def fetch_issues(query_str: str, per_page: int = 12) -> list[dict]:
    encoded = urllib.parse.quote(query_str)
    url = f"https://api.github.com/search/issues?q={encoded}&sort=reactions-%2B1&order=desc&per_page={per_page}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "LibreAIDeck-OOM-Scraper/1.0",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data.get("items", [])


def extract_error_lines(body: str) -> list[str]:
    if not body:
        return []
    patterns = [
        r"(?:torch\.OutOfMemoryError|RuntimeError|CUDA error|llama_kv_cache[^\n]*|ggml_backend[^\n]*|Error:[^\n]*out of memory[^\n]*|failed to allocate[^\n]*)",
    ]
    found = []
    for line in body.splitlines():
        clean = line.strip("` \t\r")
        if not clean or len(clean) > 180:
            continue
        if any(re.search(p, clean, re.I) for p in patterns):
            if clean not in found:
                found.append(clean)
        if len(found) >= 3:
            break
    return found


def main():
    results = []
    for idx, item in enumerate(QUERIES):
        if idx > 0:
            time.sleep(2.5)  # Giu nhip duoi gioi han 10 req/phut cua GitHub Search API
        print(f"Dang cao GitHub Issues tu {item['repo']}...")
        try:
            raw_items = fetch_issues(item["q"], per_page=12)
        except Exception as e:
            print(f"  [!] Loi khi goi {item['repo']}: {e}")
            continue

        for iss in raw_items:
            if "pull_request" in iss:
                continue
            body = iss.get("body") or ""
            reactions = (iss.get("reactions") or {}).get("total_count", 0)
            results.append({
                "tool": item["tool"],
                "repo": item["repo"],
                "number": iss.get("number"),
                "title": (iss.get("title") or "").strip(),
                "url": iss.get("html_url"),
                "state": iss.get("state"),
                "reactions": reactions,
                "comments": iss.get("comments", 0),
                "updated_at": (iss.get("updated_at") or "")[:10],
                "error_lines": extract_error_lines(body),
                "snippet": re.sub(r"\s+", " ", body)[:320].strip(),
            })

    OUT_FILE.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nDa luu {len(results)} issues vao {OUT_FILE}")
    for r in results[:18]:
        print(f"  [{r['tool']:<9} | +{r['reactions']:<3} react] #{r['number']} {r['title'][:72]}")


if __name__ == "__main__":
    main()
