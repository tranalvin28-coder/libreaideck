"""Find fresh GitHub issues about llama.cpp load errors for architectures we track, and draft a reply for each.

Drafts are collected into ONE issue in this repo (label: answer-drafts) for a human to review and post by hand.
Nothing is ever posted to other repositories.
Env: GITHUB_TOKEN, GITHUB_REPOSITORY. Optional: DAYS (default 14), MY_LOGIN (default skillnest-dev).
"""
import json, os, re, time, datetime, urllib.request, urllib.parse

TOKEN = os.environ["GITHUB_TOKEN"]
OWN = os.environ["GITHUB_REPOSITORY"]
DAYS = int(os.environ.get("DAYS", "14"))
MY_LOGIN = os.environ.get("MY_LOGIN", "skillnest-dev").lower()
TARGETS = ["ollama/ollama", "ggml-org/llama.cpp", "lmstudio-ai/lmstudio-bug-tracker"]
STAFF = {"OWNER", "MEMBER", "COLLABORATOR"}
SITE = "https://libreaideck.com"
LABEL = "answer-drafts"


def api(path, method="GET", body=None):
    url = path if path.startswith("http") else "https://api.github.com" + path
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "libreaideck-issue-drafts"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def bnum(b):
    m = re.match(r"b(\d+)$", b or "")
    return int(m.group(1)) if m else 0


def min_build(a):
    bs = [b for b in [a.get("firstBuild"), (a.get("preTokenizer") or {}).get("build")] if bnum(b)]
    return max(bs, key=bnum) if bs else None


def draft(a, repo):
    mb = min_build(a)
    pre = a.get("preTokenizer") or {}
    reason = f"`{a['arch']}` support was added to llama.cpp in {a['firstBuild']}"
    if pre.get("build") and bnum(pre["build"]) > bnum(a["firstBuild"]):
        reason += f", but its `{pre['name']}` pre-tokenizer only arrived in {pre['build']}, so you need **{mb} or newer**"
    else:
        reason += f", so you need **{mb} or newer**"
    fix = {
        "ollama/ollama": "Update Ollama to the latest release. Ollama bundles its own llama.cpp, so if the newest release still fails, its bundled build is older than " + mb + " and support will come in a later release.",
        "ggml-org/llama.cpp": f"Download release {mb} or later, or `git pull` and rebuild.",
        "lmstudio-ai/lmstudio-bug-tracker": "In LM Studio go to Settings → Runtime and update the llama.cpp runtime (it updates separately from the app). It needs to be based on " + mb + " or newer.",
    }[repo]
    link = SITE + (a.get("manualGuide") or f"/errors/{a['slug']}/")
    return (f"This error means the llama.cpp build you're running is older than the model. {reason}.\n\n"
            f"{fix}\n\n"
            f"Error text variants, affected models and the first build for other architectures: {link}")


def main():
    archs = json.load(open("src/data/archErrors.json"))["archs"]
    since = (datetime.date.today() - datetime.timedelta(days=DAYS)).isoformat()

    # Issues already listed in earlier draft issues
    seen = set()
    for st in ("open", "closed"):
        for it in api(f"/repos/{OWN}/issues?labels={LABEL}&state={st}&per_page=100"):
            seen.update(re.findall(r"https://github\.com/[^\s)]+/issues/\d+", it.get("body") or ""))

    found = []
    for a in archs:
        if not min_build(a):
            continue
        repos = " ".join(f"repo:{r}" for r in TARGETS)
        q = f'"{a["arch"]}" {repos} is:issue created:>={since}'
        try:
            res = api("/search/issues?per_page=20&q=" + urllib.parse.quote(q))
        except Exception as e:
            print("search failed", a["arch"], e); time.sleep(5); continue
        time.sleep(2.5)  # search API: 30 requests/minute
        for it in res.get("items", []):
            url = it["html_url"]
            text = (it.get("title") or "") + "\n" + (it.get("body") or "")
            if url in seen or a["arch"] not in text:
                continue
            if not re.search(r"key not found|unknown (model )?architecture|unknown pre-tokenizer|failed to load|error loading model", text, re.I):
                continue
            repo = "/".join(url.split("/")[3:5])
            if repo not in TARGETS:
                continue
            comments = api(it["comments_url"] + "?per_page=100") if it.get("comments") else []
            if any(c.get("author_association") in STAFF for c in comments):
                continue  # maintainers already answered
            if any((c.get("user") or {}).get("login", "").lower() == MY_LOGIN for c in comments):
                continue
            mb = min_build(a)
            if any(mb in (c.get("body") or "") for c in comments):
                continue  # someone already gave the build
            found.append((a, repo, it, len(comments)))

    if not found:
        print("No new issues to answer."); return
    today = datetime.date.today().isoformat()
    parts = [f"Issues found {today} (created in the last {DAYS} days, no maintainer reply yet). "
             "Read each issue first; post only where the draft fits, by hand, and edit freely. Skip anything unsure.\n"]
    for a, repo, it, nc in found:
        parts.append(f"---\n\n### {it['title']}\n{it['html_url']}  \n`{repo}` · {nc} comments · opened {it['created_at'][:10]} · arch `{a['arch']}`\n\n"
                     f"<details><summary>Draft reply</summary>\n\n```\n{draft(a, repo)}\n```\n\n</details>\n")
    try:
        api(f"/repos/{OWN}/labels", "POST", {"name": LABEL, "color": "0e8a16"})
    except Exception:
        pass
    api(f"/repos/{OWN}/issues", "POST", {"title": f"Issues to answer – {today} ({len(found)})", "body": "\n".join(parts), "labels": [LABEL]})
    print(f"Created draft issue with {len(found)} items.")


if __name__ == "__main__":
    main()
