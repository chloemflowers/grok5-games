#!/usr/bin/env python3
"""Collect Grok 5 games from several public sources and refresh README.md and data/games.json.

Sources
  1. data/curated.json      - hand-checked entries from X posts, GitHub, the official launch page and game pages.
  2. GitHub repository search - new public repos whose name, description or README ties them to Grok 5 and to games.
  3. Official launch page   - https://spacexsi.com/news/grok-5 (game demos and their play links).
  4. Playable game pages    - pages linked from known entries; records whether they are reachable and whether they mention Grok 5.
  X itself is not queried here: the X API needs a bearer token. X findings live in data/curated.json.

Standard library only. Set GITHUB_TOKEN to raise the GitHub search rate limit (the default Actions token works).
The repository description is updated by the workflow from the text written to .description.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURATED = os.path.join(ROOT, "data", "curated.json")
GAMES = os.path.join(ROOT, "data", "games.json")
README = os.path.join(ROOT, "README.md")
OFFICIAL = "https://spacexsi.com/news/grok-5"
UA = "Mozilla/5.0 (compatible; grok5-games-collector/1.0)"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SELF = os.environ.get("GITHUB_REPOSITORY", "") or "chloemflowers/grok5-games"
# Earlier copies of this collector, never list them as discovered games.
SELF_COPIES = {"chloemflowers/grok5-games", "xianyu110/grok5-games"}

GROK5 = re.compile(r"grok[\s_-]?5(?![\d.])", re.I)
GAME = re.compile(r"\b(game|games|gamedev|gameplay|playable|roguelite|roguelike|shooter|racing|rpg|platformer|arcade)\b|游戏", re.I)
NOT_GAME_REPO = re.compile(r"\b(api|mcp|prompts?|benchmark|pricing|sdk|cli|n8n|waitlist)\b", re.I)

SEARCH_QUERIES = [
    "grok-5 game in:name,description,readme",
    '"grok 5" game in:name,description,readme',
    "grok-5 in:name,description",
    '"grok 5" in:description',
    "grok-5 gamedev",
    "grok 5 playable",
    "topic:grok-5",
]


def now_beijing():
    return dt.datetime.now(dt.timezone(dt.timedelta(hours=8)))


def fetch(url, headers=None, timeout=25):
    if url and not re.match(r"(?i)^https?://", url):
        url = "https://" + url
    h = {"User-Agent": UA, "Accept": "*/*"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read(3_000_000).decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:
        return 0, url, str(e)


def gh_headers():
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if TOKEN:
        h["Authorization"] = "Bearer " + TOKEN
    return h


def norm(url):
    if not url:
        return ""
    u = url.strip().rstrip("/").lower()
    u = re.sub(r"^http://", "https://", u)
    return u.replace("https://www.", "https://")


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


def near(text, window=160):
    spots = [m.start() for m in GROK5.finditer(text)]
    for g in GAME.finditer(text):
        if any(abs(g.start() - s0) <= window for s0 in spots):
            return True
    return False


def repo_key(url):
    return (url or "").replace("https://github.com/", "").strip("/").lower()


# ---------------------------------------------------------------- GitHub
def github_readme(full_name):
    st, _, body = fetch(
        "https://api.github.com/repos/" + full_name + "/readme",
        {**gh_headers(), "Accept": "application/vnd.github.raw"},
    )
    return body if st == 200 else ""


def github_search(known_repos, excluded_repos, previous):
    found = {}
    ok = 0
    errors = []
    for q in SEARCH_QUERIES:
        url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
            {"q": q, "per_page": 100, "sort": "updated"}
        )
        st, _, body = fetch(url, gh_headers())
        if st != 200:
            errors.append(q + ": HTTP " + str(st))
            continue
        ok += 1
        for it in json.loads(body).get("items", []):
            full = it["full_name"]
            if (SELF and full.lower() == SELF.lower()) or full.lower() in SELF_COPIES:
                continue
            if full.lower() in known_repos or full.lower() in excluded_repos or it.get("fork"):
                continue
            found[full] = it
    if ok == 0:
        return None, errors
    results = []
    for full, it in sorted(found.items()):
        head = " ".join([full, it.get("description") or "", " ".join(it.get("topics") or [])])
        text = head
        if not (GROK5.search(head) and GAME.search(head)):
            text = head + "\n" + github_readme(full)[:60000]
        if not (GROK5.search(text) and GAME.search(text)):
            continue
        # Grok 5 and a game word must appear close together, otherwise news digests that merely mention both get picked up.
        if not near(text):
            continue
        if (it.get("created_at") or "") < "2026-12-20":
            continue
        if NOT_GAME_REPO.search(it.get("description") or "") and not GAME.search(it.get("name", "")):
            continue
        prev = previous.get(full.lower())
        results.append({
            "id": "gh-" + full.lower().replace("/", "-"),
            "name": full,
            "category": "github-auto",
            "kind": "repo",
            "summary": (it.get("description") or "").strip() or "（仓库没有填写描述）",
            "play_url": it.get("homepage") or None,
            "repo_url": it["html_url"],
            "stars": it.get("stargazers_count", 0),
            "repo_created": (it.get("created_at") or "")[:10],
            "first_seen": prev["first_seen"] if prev else now_beijing().strftime("%Y-%m-%d"),
            "sources": [{"type": "github", "url": it["html_url"], "label": full}],
        })
    return results, errors


# ---------------------------------------------------------------- official page
def official_page():
    st, _, body = fetch(OFFICIAL)
    if st != 200:
        return {"ok": False, "status": st, "demos": []}
    demos = []
    for m in re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', body, flags=re.S | re.I):
        label = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))).strip()
        if re.match(r"(?i)^play\b", label):
            href = urllib.parse.urljoin(OFFICIAL, html.unescape(m.group(1)))
            demos.append({"label": label, "url": href})
    seen, uniq = set(), []
    for d in demos:
        k = norm(d["url"])
        if k not in seen:
            seen.add(k)
            uniq.append(d)
    return {"ok": True, "status": st, "demos": uniq}


# ---------------------------------------------------------------- play pages
def check_pages(entries):
    out = {}
    for e in entries:
        url = e.get("play_url")
        if not url or "github.com/" in url:
            continue
        st, _, body = fetch(url)
        title = ""
        m = re.search(r"<title[^>]*>(.*?)</title>", body, flags=re.S | re.I)
        if m:
            title = re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()[:120]
        out[e["id"]] = {
            "url": url,
            "status": st,
            "reachable": st == 200,
            "title": title,
            "mentions_grok5": bool(GROK5.search(body)),
            "checked": now_beijing().strftime("%Y-%m-%d"),
        }
    return out


# ---------------------------------------------------------------- render
CATEGORY_TITLES = [
    ("official", "官方发布的游戏与可游玩 3D 世界"),
    ("github", "GitHub 上的 Grok 5 游戏仓库"),
    ("community", "X 上网友分享的 Grok 5 游戏"),
]


def link(url, label=None):
    return "[" + (label or url) + "](" + url + ")" if url else "—"


def sources_md(srcs):
    parts = []
    for s in srcs:
        lab = s.get("label") or s["url"]
        if s.get("date"):
            lab += "（" + s["date"] + "）"
        parts.append(link(s["url"], lab))
    return "、".join(parts)


def cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def render(data):
    entries = data["entries"]
    auto = data["github_discovered"]
    n_games = len([e for e in entries if e["kind"] == "game"])
    L = []
    L.append("# Grok 5 游戏收集")
    L.append("")
    L.append("收集用 Grok 5（2026 年 12 月 31 日开放 beta）制作的游戏、可游玩的 3D 世界和相关开源仓库。来源包括 X 上的公开帖子、GitHub 仓库、Grok 5 官方发布页和各个可玩页面。")
    L.append("")
    L.append("- 人工核对的条目：**" + str(len(entries)) + "** 条，其中游戏 **" + str(n_games) + "** 款，其余是可游玩的 3D 世界、场景演示和合集")
    L.append("- GitHub 每日自动发现的仓库：**" + str(len(auto)) + "** 个")
    L.append("- 最近更新：" + data["updated_at"] + "（北京时间）")
    L.append("- 首次收集：" + data["collected_at"] + "（北京时间）")
    L.append("")
    L.append("> 「Grok 5 游戏」在这些来源里基本都指**用 Grok 5 做出来的游戏**，包括官方演示和网友作品，不是以 Grok 5 为题材的游戏。每条都附上来源链接；只在汇总帖里出现、页面本身没有注明模型的条目，会在说明里写清楚。")
    L.append("")
    for key, title in CATEGORY_TITLES:
        rows = [e for e in entries if e["category"] == key]
        if not rows:
            continue
        L.append("## " + title)
        L.append("")
        L.append("| 名称 | 简介 | 试玩 | 代码仓库 | 来源 |")
        L.append("|---|---|---|---|---|")
        for e in rows:
            repo = e.get("repo_url")
            L.append(
                "| " + cell(e["name"]) + " | " + cell(e["summary"]) + " | " + link(e.get("play_url"), "打开") + " | "
                + link(repo, repo.replace("https://github.com/", "") if repo else None) + " | " + sources_md(e["sources"]) + " |"
            )
        L.append("")
    L.append("## GitHub 每日自动发现")
    L.append("")
    if auto:
        L.append("| 仓库 | 描述 | 主页 | 星标 | 首次发现 |")
        L.append("|---|---|---|---|---|")
        for e in auto:
            L.append("| " + link(e["repo_url"], e["name"]) + " | " + cell(e["summary"]) + " | " + link(e.get("play_url")) + " | " + str(e.get("stars", 0)) + " | " + e["first_seen"] + " |")
    else:
        L.append("目前没有发现上面清单之外的新仓库。")
    L.append("")
    off = data["official_page"]
    L.append("## 官方发布页上的试玩链接")
    L.append("")
    if off.get("ok"):
        known = [norm(u) for e in entries for u in [e.get("play_url")] + e.get("aliases", []) if u]
        for d in off["demos"]:
            k = norm(d["url"])
            mark = "" if any(k == x or k.startswith(x + "/") or x.startswith(k + "/") for x in known) else "（清单之外的新链接）"
            L.append("- " + link(d["url"], d["label"]) + mark)
        if not off["demos"]:
            L.append("这次没有在官方页面上找到试玩链接。")
    else:
        L.append("这次没能读取官方发布页（HTTP " + str(off.get("status")) + "）。")
    L.append("")
    L.append("## 可玩页面检查")
    L.append("")
    L.append("| 名称 | 页面 | 状态 | 页面标题 | 页面提到 Grok 5 |")
    L.append("|---|---|---|---|---|")
    by_id = {e["id"]: e for e in entries + auto}
    for eid, p in data["page_checks"].items():
        name = by_id.get(eid, {}).get("name", eid)
        status = "可访问" if p["reachable"] else "HTTP " + str(p["status"])
        L.append("| " + cell(name) + " | " + link(p["url"]) + " | " + status + " | " + (cell(p["title"]) or "—") + " | " + ("是" if p["mentions_grok5"] else "否") + " |")
    L.append("")
    if data.get("excluded"):
        L.append("## 查过但没有收录")
        L.append("")
        for x in data["excluded"]:
            L.append("- " + link(x["url"], x["name"]) + "：" + x["reason"])
        L.append("")
    L.append("## 自动更新")
    L.append("")
    L.append("GitHub Actions 工作流 [update.yml](.github/workflows/update.yml) 每天北京时间 08:17 运行一次，也可以在 Actions 页面手动运行。每次运行会：")
    L.append("")
    L.append("1. 读取 data/curated.json 里人工核对过的条目，其中包括 X 上的发现。")
    L.append("2. 用 GitHub 仓库搜索查找新出现的 Grok 5 游戏仓库，名称、描述或 README 同时提到 Grok 5 和游戏才会收录。")
    L.append("3. 读取 Grok 5 官方发布页，列出上面的试玩链接，并标出清单之外的新链接。")
    L.append("4. 逐个打开已知的可玩页面，记录是否能访问、页面标题，以及页面是否提到 Grok 5。")
    L.append("5. 重新生成这份 README 和 data/games.json，有变化就提交；仓库简介（About）也会同步更新。")
    L.append("")
    L.append("X 的搜索接口需要 API 令牌，所以 Action 不会直接搜索 X。另外，GitHub 默认的 GITHUB_TOKEN 没有修改仓库简介的权限；要让每日运行自动改简介，需要在仓库 Secrets 里添加 REPO_DESCRIPTION_TOKEN（对这个仓库有 Administration: write 权限的 fine-grained token）。X 上的新游戏需要补充到 data/curated.json，之后的每日运行会保留这些条目。")
    L.append("")
    L.append("本地运行：python3 scripts/update.py")
    L.append("")
    return "\n".join(L)


def description_for(data):
    entries = data["entries"]
    n_games = len([e for e in entries if e["kind"] == "game"])
    n_auto = len(data["github_discovered"])
    d = (
        "Grok 5 游戏收集：" + str(len(entries)) + " 条人工核对条目（" + str(n_games) + " 款游戏），GitHub 自动发现 " + str(n_auto) + " 个仓库。"
        "来源：X、GitHub、官方发布页。每日自动更新，最近 " + data["updated_at"][:10]
    )
    return d[:350]


def stable(d):
    d = dict(d)
    d.pop("updated_at", None)
    d["page_checks"] = {k: {kk: vv for kk, vv in v.items() if kk != "checked"} for k, v in d.get("page_checks", {}).items()}
    return json.dumps(d, ensure_ascii=False, sort_keys=True)


def main():
    curated = load_json(CURATED, {"entries": [], "excluded": [], "collected_at": ""})
    prev = load_json(GAMES, {})
    entries = curated["entries"]
    known = {repo_key(e["repo_url"]) for e in entries if e.get("repo_url")}
    excluded = {repo_key(x["url"]) for x in curated.get("excluded", []) if "github.com/" in x["url"]}
    prev_auto = {e["name"].lower(): e for e in prev.get("github_discovered", [])}

    auto, gh_errors = github_search(known, excluded, prev_auto)
    if auto is None:
        auto = prev.get("github_discovered", [])
        print("GitHub search failed, keeping previous discoveries:", gh_errors)
    else:
        names = {e["name"].lower() for e in auto}
        for k, e in prev_auto.items():
            if k not in names and k not in known and k not in excluded:
                auto.append(e)
        auto.sort(key=lambda e: (e["first_seen"], e["name"].lower()))
        if gh_errors:
            print("some GitHub searches failed:", gh_errors)

    official = official_page()
    if not official["ok"] and prev.get("official_page", {}).get("ok"):
        official = prev["official_page"]
    pages = check_pages(entries + auto)
    for eid, p in pages.items():
        old = prev.get("page_checks", {}).get(eid)
        if p["status"] == 0 and old:
            pages[eid] = old

    data = {
        "collected_at": curated.get("collected_at", ""),
        "updated_at": now_beijing().strftime("%Y-%m-%d %H:%M"),
        "entries": entries,
        "github_discovered": auto,
        "official_page": official,
        "page_checks": pages,
        "excluded": curated.get("excluded", []),
    }

    changed = stable(data) != stable(prev) if prev else True
    if not changed:
        data["updated_at"] = prev.get("updated_at", data["updated_at"])
    readme = render(data)
    old_readme = open(README, encoding="utf-8").read() if os.path.exists(README) else ""
    if readme != old_readme:
        with open(README, "w", encoding="utf-8") as f:
            f.write(readme)
        changed = True
    if changed or not prev:
        with open(GAMES, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
    desc = description_for(data)
    print("entries:", len(entries), "github_discovered:", len(auto), "changed:", changed)
    print("description:", desc)
    with open(os.path.join(ROOT, ".description"), "w", encoding="utf-8") as f:
        f.write(desc + "\n")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write("changed=" + ("true" if changed else "false") + "\n")


if __name__ == "__main__":
    sys.exit(main())
