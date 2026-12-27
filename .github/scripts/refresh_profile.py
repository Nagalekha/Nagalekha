"""Rebuild the generated parts of README.md.

- SUBSTACK-POSTS: newest posts from the Substack feed
- OSS-TABLE:      open source PRs (merged or open) from both GitHub accounts
- OSS-SUMMARY:    one-line count used in "Right now"

Hand-written PR descriptions and project blurbs live in .github/profile-data.json.
A PR without a note there is listed with its title.
"""

import json
import os
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import OrderedDict

README = "README.md"
DATA = ".github/profile-data.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def gh(path, params=None):
    url = "https://api.github.com" + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    return json.loads(get(url, headers))


def replace_block(text, tag, body, inline=False):
    sep = "" if inline else "\n"
    pattern = rf"(<!-- {tag}:START -->{sep}).*?({sep}<!-- {tag}:END -->)"
    new, n = re.subn(pattern, lambda m: m.group(1) + body + m.group(2), text, flags=re.S)
    if n != 1:
        raise SystemExit(f"Marker {tag} not found exactly once in {README}")
    return new


# ---------- Substack ----------

def substack_posts(feed, limit):
    try:
        posts = [(i.findtext("title"), i.findtext("link")) for i in ET.fromstring(get(feed)).iter("item")]
        print("Substack: read the feed directly")
    except Exception as e:  # Substack usually blocks GitHub's runners
        print(f"Substack: direct fetch failed ({e}), using rss2json")
        data = json.loads(get("https://api.rss2json.com/v1/api.json?rss_url=" + urllib.parse.quote(feed, safe="")))
        if data.get("status") != "ok":
            raise RuntimeError(f"rss2json failed: {data.get('message')}")
        posts = [(i["title"], i["link"]) for i in data["items"]]
    if not posts:
        raise RuntimeError("no posts in feed")
    esc = lambda t: t.strip().replace("[", "\\[").replace("]", "\\]")
    return "\n".join(f"- [{esc(t)}]({l.strip()})" for t, l in posts[:limit])


# ---------- Open source ----------

def stars(n):
    if n >= 10000:
        return f"{round(n / 1000)}k★"
    if n >= 1000:
        return f"{n / 1000:.1f}k★"
    return f"{n}★"


def open_source(cfg):
    q = " ".join(["is:pr"] + [f"author:{a}" for a in cfg["authors"]] + [f"-{x}" for x in cfg["exclude"]])
    items = gh("/search/issues", {"q": q, "per_page": 100, "sort": "created", "order": "desc"})["items"]

    prs = []
    for it in items:
        repo = it["repository_url"].split("/repos/")[1]
        merged = bool(it.get("pull_request", {}).get("merged_at"))
        if it["state"] == "closed" and not merged:
            continue  # closed without merging: leave it off the profile
        prs.append({"repo": repo, "number": it["number"], "title": it["title"],
                    "url": it["html_url"], "merged": merged})

    # Group by repo, newest activity first (search results are already newest first)
    by_repo = OrderedDict()
    for pr in prs:
        by_repo.setdefault(pr["repo"], []).append(pr)

    # Only public projects with some following: skips coursework and team class repos
    infos = {repo: gh(f"/repos/{repo}") for repo in by_repo}
    for repo, info in infos.items():
        if info.get("private") or info["stargazers_count"] < cfg.get("min_stars", 0):
            print(f"Skipping {repo} (private or under {cfg.get('min_stars', 0)} stars)")
            del by_repo[repo]
    prs = [p for p in prs if p["repo"] in by_repo]

    rows = ["| Project | What I changed | Status |", "|:--|:--|:--|"]
    for repo, repo_prs in by_repo.items():
        info = infos[repo]
        blurb = cfg["repos"].get(repo) or info.get("language") or "Project"
        name = cfg["names"].get(repo) or info["name"]
        project = f"[**{name}**](https://github.com/{repo})<br><sub>{blurb} · {stars(info['stargazers_count'])}</sub>"
        for i, pr in enumerate(repo_prs):
            key = f"{repo}#{pr['number']}"
            note = cfg["prs"].get(key) or f"[[{pr['title']}]]"
            note = re.sub(r"\[\[(.+?)\]\]", lambda m: f"[{m.group(1)}]({pr['url']})", note).replace("|", "\\|")
            owner, rname = repo.split("/")
            badge = (f"![](https://img.shields.io/github/pulls/detail/state/{owner}/{rname}/{pr['number']}"
                     f"?style=flat-square&label=%23{pr['number']})")
            rows.append(f"| {project if i == 0 else ''} | {note} | {badge} |")

    merged = [p for p in prs if p["merged"]]
    merged_repos = {p["repo"] for p in merged}
    in_review = len(prs) - len(merged)
    if merged:
        where = (f"[{cfg['names'].get(next(iter(merged_repos))) or next(iter(merged_repos)).split('/')[1]}]"
                 f"(https://github.com/{next(iter(merged_repos))})"
                 if len(merged_repos) == 1 else f"{len(merged_repos)} projects")
        summary = f"**{len(merged)} PR{'s' if len(merged) != 1 else ''} merged** into {where}"
    else:
        summary = "PRs in progress"
    if in_review:
        summary += f", {in_review} more in review"
    return "\n".join(rows), summary


def main():
    cfg = json.load(open(DATA, encoding="utf-8"))
    text = open(README, encoding="utf-8").read()

    try:
        text = replace_block(text, "SUBSTACK-POSTS", substack_posts(cfg["substack_feed"], cfg["max_posts"]))
    except RuntimeError as e:
        print(f"Substack: skipped ({e}), keeping the current list")

    table, summary = open_source(cfg)
    text = replace_block(text, "OSS-TABLE", "\n" + table + "\n")  # blank lines keep the table apart from the markers
    text = replace_block(text, "OSS-SUMMARY", summary, inline=True)
    print(summary)

    open(README, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
