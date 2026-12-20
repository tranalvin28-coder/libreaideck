#!/usr/bin/env python3
"""Daily: one troubleshooting page per new llama.cpp model architecture that people actually download.

When a model ships with a new GGUF architecture (qwen4exp, gemma4, deepseek41, ...), everyone on an older
LM Studio / Ollama / llama.cpp build hits the same error:
    error loading model hyperparameters: key not found in model: <arch>.context_length
    unknown model architecture: '<arch>'
This script finds those architectures and writes src/data/archErrors.json, which src/pages/errors/ renders.

Sources (no API keys needed):
  * llama.cpp git history of src/llama-arch.cpp  -> when each architecture was added, and the first release build
  * Hugging Face API, GGUF repos with expand[]=gguf -> architecture of each repo + 30-day downloads (demand signal)

Env:
  LLAMA_CPP_DIR       local clone of ggml-org/llama.cpp (shallow-since ~400 days is enough)
  ARCH_MIN_DOWNLOADS  minimum 30-day GGUF downloads per architecture (default 300000)
  ARCH_MAX_NEW        max new pages per run (default 4)
  ARCH_HF_JSON        optional path to a saved HF response list (for offline tests)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "src" / "data" / "archErrors.json"
LLAMA = pathlib.Path(os.environ.get("LLAMA_CPP_DIR", "/tmp/llama.cpp"))
MIN_DOWNLOADS = int(os.environ.get("ARCH_MIN_DOWNLOADS", "300000"))
MAX_NEW = int(os.environ.get("ARCH_MAX_NEW", "4"))
MAX_AGE_DAYS = 400

# Architectures that already have a hand-written guide: listed on the hub, no generated page.
MANUAL = {"qwen4exp": "/guides/fix-key-not-found-qwen4exp-context-length/"}
# Not chat/LLM checkpoints people load on their own (speech, encoders, draft heads, adapters).
SKIP = re.compile(r"(tts|asr|vad|embed|bert|clip|eagle|dflash|vocoder|wavtokenizer|controlvector|"
                  r"encoder|mtp|assistant|unknown|whisper|parakeet|canary|zonos|kokoro|moshi|voca|pocket|"
                  r"audio|music|ocr|vision|image|video)", re.I)
# Quantizers and labs whose repo names are the canonical model names.
TRUSTED = {"unsloth", "ggml-org", "bartowski", "lmstudio-community", "qwen", "google", "openbmb", "liquidai",
           "meta-models", "nvidia", "mistralai", "ibm-granite", "tencent", "zai-org", "deepseek-ai",
           "moonshotai", "allenai", "microsoft", "openai", "minimaxai", "inclusionai", "aleph-alpha", "zyphra"}
NOISE = re.compile(r"(uncensored|abliterated|heretic|steering|merge|test|tiny-random)", re.I)
UA = {"User-Agent": "LibreAIDeck-ArchErrors/1.0 (+https://libreaideck.com)", "Accept": "application/json"}


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(LLAMA), *args], capture_output=True, text=True, check=True).stdout


def arch_history() -> dict[str, dict]:
    """arch name -> {enum, sha, date} for architectures added inside the clone's history window."""
    log = git("log", "--reverse", "--format=@@C %H %cs %s", "-p", "-U0", "--", "src/llama-arch.cpp")
    seen: dict[str, dict] = {}
    first_sha = None
    sha = date = subject = None
    for line in log.splitlines():
        if line.startswith("@@C "):
            parts = line.split(" ", 3)
            sha, date, subject = parts[1], parts[2], (parts[3] if len(parts) > 3 else "")
            first_sha = first_sha or sha
            continue
        m = re.match(r'^\+\s*\{\s*LLM_ARCH_(\w+),\s*"([^"]+)"\s*\}', line)
        if m and m.group(2) not in seen:
            seen[m.group(2)] = {"enum": m.group(1), "sha": sha, "date": date, "subject": subject,
                               "preWindow": sha == first_sha}
    return {k: v for k, v in seen.items() if not v["preWindow"]}


def commit_meta(subject: str) -> dict:
    pr = re.search(r"\(#(\d+)\)\s*$", subject or "")
    title = re.sub(r"\s*\(#\d+\)\s*$", "", subject or "").strip()
    return {"commitTitle": title or None, "prNumber": int(pr.group(1)) if pr else None}


def pre_history() -> dict[str, dict]:
    """Pre-tokenizer names ('tokenizer_pre == "qwen4"') added inside the history window."""
    log = git("log", "--reverse", "--format=@@C %H %cs", "-p", "-U0", "--", "src/llama-vocab.cpp")
    seen: dict[str, dict] = {}
    first_sha = sha = date = None
    for line in log.splitlines():
        if line.startswith("@@C "):
            _, sha, date = line.split()[:3]
            first_sha = first_sha or sha
            continue
        if line.startswith("+"):
            for m in re.finditer(r'tokenizer_pre == "([^"]+)"', line):
                seen.setdefault(m.group(1), {"sha": sha, "date": date, "preWindow": sha == first_sha})
    return {k: v for k, v in seen.items() if not v["preWindow"]}


def match_pre(arch: str, pres: dict[str, dict]) -> str | None:
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    a = norm(arch)
    hits = [p for p in pres if norm(p) == a or (len(norm(p)) >= 4 and a.startswith(norm(p)))]
    return max(hits, key=len) if hits else None


def build_tags() -> dict[str, str]:
    out = subprocess.run(["git", "-C", str(LLAMA), "ls-remote", "--tags", "origin", "refs/tags/b*"],
                         capture_output=True, text=True, check=True).stdout
    tags = {}
    for line in out.splitlines():
        sha, ref = line.split("\t")
        name = ref.rsplit("/", 1)[1].replace("^{}", "")
        if re.fullmatch(r"b\d+", name):
            tags[sha] = name
    return tags


def first_build(sha: str, tags: dict[str, str]) -> str | None:
    if sha in tags:
        return tags[sha]
    try:
        later = git("rev-list", "--reverse", "--ancestry-path", f"{sha}..HEAD").split()
    except subprocess.CalledProcessError:
        return None
    for c in later:
        if c in tags:
            return tags[c]
    return None


def hf_gguf_repos() -> list[dict]:
    if os.environ.get("ARCH_HF_JSON"):
        return json.loads(pathlib.Path(os.environ["ARCH_HF_JSON"]).read_text())
    repos: dict[str, dict] = {}
    for sort in ("downloads", "trendingScore"):
        url = (f"https://huggingface.co/api/models?filter=gguf&sort={sort}&direction=-1&limit=500"
               "&expand[]=gguf&expand[]=downloads&expand[]=likes&expand[]=createdAt")
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                items = json.loads(r.read().decode("utf-8"))
        except Exception as ex:  # one failed list is fine, two means no data today
            print(f"[hf] {sort}: {ex}")
            continue
        for it in items:
            g = it.get("gguf") or {}
            if g.get("architecture"):
                repos[it["id"]] = {"id": it["id"], "downloads": it.get("downloads") or 0,
                                   "likes": it.get("likes") or 0, "createdAt": it.get("createdAt"),
                                   "gguf": {"architecture": g["architecture"], "total": g.get("total"),
                                            "context_length": g.get("context_length")}}
    return list(repos.values())


def clean_name(repo_id: str) -> str:
    n = repo_id.split("/", 1)[1]
    n = re.sub(r"[-_.]?(i1-)?gguf$", "", n, flags=re.I)
    n = re.sub(r"[-_](UD-)?(I?Q\d\w*|F16|BF16|MXFP4\w*|NVFP4\w*|imatrix)$", "", n, flags=re.I)
    return n


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"-(instruct|it|chat|thinking|hf)$", "", s)
    s = re.sub(r"([a-z])(\d)", r"\1-\2", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    s = re.sub(r"-a-(\d+(?:-\d+)?)b\b", r"-a\1b", s)
    return s


def models_for(rs: list[dict], limit: int = 8) -> list[dict]:
    """Official / well-known quantizer uploads first, then community fine-tunes, deduplicated by name."""
    rs = sorted(rs, key=lambda r: -r["downloads"])
    trusted = [r for r in rs if r["id"].split("/")[0].lower() in TRUSTED and not NOISE.search(r["id"])]
    clean = [r for r in rs if r not in trusted and not NOISE.search(r["id"])]
    rest = [r for r in rs if r not in trusted and r not in clean]
    models, names = [], set()
    for r in trusted + clean + rest:
        name = clean_name(r["id"])
        if name.lower() in names:
            continue
        names.add(name.lower())
        tot = (r["gguf"] or {}).get("total")
        models.append({"name": name, "repo": r["id"], "downloads": r["downloads"],
                       "paramsB": round(tot / 1e9, 1) if tot and tot > 5e8 else None,
                       "contextLength": (r["gguf"] or {}).get("context_length") or None,
                       "slugGuess": slugify(name)})
        if len(models) >= limit:
            break
    return models


def main() -> int:
    data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"archs": []}
    have = {a["arch"] for a in data["archs"]}
    today = dt.date.today()

    hist = arch_history()
    pres = pre_history()
    tags_cache: dict[str, str] | None = None
    print(f"[llama.cpp] {len(hist)} architectures added in the history window")
    repos = hf_gguf_repos()
    print(f"[hf] {len(repos)} GGUF repos with an architecture")
    by_arch: dict[str, list[dict]] = {}
    for r in repos:
        by_arch.setdefault(r["gguf"]["architecture"], []).append(r)

    if len(repos) >= 200:
        for e in data["archs"]:
            rs = by_arch.get(e["arch"])
            if rs:
                e["models"] = models_for(rs)
                e["hfDownloads30d"] = sum(r["downloads"] for r in rs)
                e["hfRepoCount"] = len(rs)
                e["refreshedAt"] = today.isoformat()
    for e in data["archs"]:
        if "commitTitle" not in e:
            subj = hist.get(e["arch"], {}).get("subject")
            if subj is None:
                try:
                    subj = git("log", "-1", "--format=%s", e["addedCommit"]).strip()
                except subprocess.CalledProcessError:
                    subj = ""
            e.update(commit_meta(subj))
            print(f"[backfill] {e['arch']}: {e['commitTitle']}")

    def attach_pre(e: dict) -> None:
        nonlocal tags_cache
        if "preTokenizer" in e:
            return
        name = match_pre(e["arch"], pres)
        if not name:
            e["preTokenizer"] = None
            return
        if tags_cache is None:
            tags_cache = build_tags()
        info = pres[name]
        e["preTokenizer"] = {"name": name, "date": info["date"], "sha": info["sha"],
                             "build": first_build(info["sha"], tags_cache)}
        print(f"[pre] {e['arch']}: pre-tokenizer '{name}' added {info['date']} ({e['preTokenizer']['build']})")

    for e in data["archs"]:
        attach_pre(e)

    cands = []
    for arch, info in hist.items():
        if arch in have or SKIP.search(arch):
            continue
        age = (today - dt.date.fromisoformat(info["date"])).days
        rs = by_arch.get(arch, [])
        total = sum(r["downloads"] for r in rs)
        if age > MAX_AGE_DAYS or total < MIN_DOWNLOADS:
            continue
        cands.append((total, arch, info, rs))
    cands.sort(reverse=True)
    if not cands:
        print("No new architectures with enough downloads.")
        if data["archs"]:
            OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0

    tags = build_tags()
    added = []
    for total, arch, info, rs in cands[:MAX_NEW]:
        models = models_for(rs)
        e = {
            "arch": arch,
            "slug": "key-not-found-" + re.sub(r"[^a-z0-9]+", "-", arch.lower()).strip("-"),
            "family": models[0]["name"] if models else arch,
            "llamaEnum": info["enum"],
            "addedDate": info["date"],
            "addedCommit": info["sha"],
            **commit_meta(info.get("subject", "")),
            "firstBuild": first_build(info["sha"], tags),
            "hfDownloads30d": total,
            "hfRepoCount": len(rs),
            "models": models,
            "manualGuide": MANUAL.get(arch),
            "createdAt": today.isoformat(),
        }
        attach_pre(e)
        data["archs"].append(e)
        added.append(e)
        print(f"[add] {arch} -> /errors/{e['slug']}/ ({total:,} downloads, build {e['firstBuild']}, {e['family']})")

    data["archs"].sort(key=lambda a: a["addedDate"], reverse=True)
    data["updatedAt"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
