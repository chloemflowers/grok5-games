#!/usr/bin/env python3
"""Collect Grok 5 games from several public sources and refresh README.md and data/games.json.

Sources
  1. data/curated.json      - hand-checked entries from X posts, GitHub, the official launch page and game pages.
  2. GitHub repository search - new public repos whose name, description or README ties them to Grok 5 and to games.
  3. Official launch page   - https://spacexsi.com/news/grok-5 (game demos and their play links).
  4. Playable game pages    - pages linked from known entries; records whether they are reachable and whether they mention Grok 5.
  5. X posts via Keenable - keyless web search (POST https://api.keenable.ai/v1/search/public) with site:x.com queries.

Standard library only. Set GITHUB_TOKEN to raise the GitHub search rate limit (the default Actions token works).
The repository description is updated by the workflow from the text written to .description.
"""
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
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


# Repositories that hold a game already listed in data/curated.json.
CURATED_GAME_REPOS = [
    ("开放世界 Pokémon 风格游戏（ashen_one）", r"pokemon[-_ ]?legends[-_ ]?skyreach|skyreach[-_ ]?coop|^#\s*Pok[eé]mon Legends:\s*Skyreach"),
]


def curated_game_for_repo(full, readme):
    title = "\n".join((readme or "").splitlines()[:40])
    for name, pat in CURATED_GAME_REPOS:
        if re.search(pat, full, re.I) or re.search(pat, title, re.I | re.M):
            return name
    return None


def clean_github_discoveries(auto):
    """Remove articles, profile pages, unrelated directories and copied repositories."""
    kept = []
    readmes = {}
    for e in auto or []:
        full = e["name"]
        owner, _, name = full.partition("/")
        if owner.lower() == name.lower():
            print("github skip", full, "profile repository")
            continue
        readme = github_readme(full)
        readmes[full.lower()] = readme
        head = " ".join([full, e.get("summary") or ""])
        if re.search(r"github\.com/(?:chloemflowers|xianyu110)/grok5-games(?![\w-])", readme, re.I):
            print("github skip", full, "article about this collection")
            continue
        curated_dup = curated_game_for_repo(full, readme)
        if curated_dup:
            print("github skip", full, "repository of curated game", curated_dup)
            continue
        first_lines = [line for line in readme.splitlines() if line.strip()][:8]
        # Remove standalone lists of links to news articles hosted elsewhere.
        evidence_lines = []
        for line in readme.splitlines():
            if re.match(r"\s*[-*]\s+(?:\*\*)?\[[^\]]+\]\(https?://[^)]+/(?:articles?|news|blog)/[^)]+\)", line, re.I):
                continue
            evidence_lines.append(line)
        if readme and not GROK5.search(head) and GROK5.search(head + "\n" + readme):
            text = head + "\n" + "\n".join(evidence_lines)
            if not (GROK5.search(text) and GAME.search(text) and near(text)):
                print("github skip", full, "only linked news mentions Grok 5")
                continue
        kept.append(e)

    def paragraphs(text):
        return {
            re.sub(r"\s+", " ", line).strip().lower()
            for line in text.splitlines()
            if len(line.strip()) >= 80
        }

    def title(text):
        m = re.search(r"^#\s+(.+?)\s*$", text, re.M)
        return m.group(1).strip().lower() if m else ""

    # Keep the most established copy. GitHub does not mark manually copied repositories as forks.
    preferred = sorted(
        kept,
        key=lambda e: (-int(e.get("stars") or 0), e.get("repo_created") or "", e["name"].lower()),
    )
    winners = []
    for e in preferred:
        text = readmes.get(e["name"].lower(), "")
        parts = paragraphs(text)
        duplicate = None
        for w in winners:
            other = readmes.get(w["name"].lower(), "")
            other_parts = paragraphs(other)
            if title(text) and title(text) == title(other) and parts and other_parts:
                common = len(parts & other_parts)
                if common >= 5 and common / min(len(parts), len(other_parts)) >= 0.6:
                    duplicate = w
                    break
        if duplicate:
            print("github skip", e["name"], "duplicate of", duplicate["name"])
        else:
            winners.append(e)
    keep_names = {e["name"].lower() for e in winners}
    return [e for e in kept if e["name"].lower() in keep_names]


# ---------------------------------------------------------------- X via Keenable
# Keenable is a web search index, not the X API. `site:x.com` queries return public X posts with snippets.
KEENABLE = "https://api.keenable.ai/v1/search/public"
X_QUERIES = [
    'site:x.com "Grok 5" game',
    "site:x.com Grok5 game",
    "site:x.com grok-5 game",
    'site:x.com 游戏 "Grok 5"',
    'site:x.com "Grok 5" built game playable',
    'site:x.com "Grok 5" gamedev',
    'site:x.com "Grok 5" three.js game',
    'site:x.com "made with Grok 5" game',
    'site:x.com "Grok 5" browser game',
    'site:x.com "用 Grok 5" 游戏',
    'site:x.com "Grok 5" roguelite',
    'site:x.com "Grok 5 Beta" iPhone game',
]
X_STATUS = re.compile(r"https?://(?:www\.)?(?:x|twitter)\.com/([A-Za-z0-9_]{1,20})/status/(\d+)")
# The post says someone made or built something.
MADE = re.compile(
    r"\b(built|build|made|make|making|created|remake|remade|rebuild|rebuilt|recreate[d]?|port(?:ed)?|asked grok 5 to|one prompt)\b"
    r"|做|制作|重建|复刻|搓|移植|生成|开发",
    re.I,
)
# ... and that something is a game.
GAME_X = re.compile(
    r"\b(game|games|gameplay|playable|roguelite|roguelike|shooter|racer|racing game|rpg|platformer|kart|deckbuilder)\b|游戏",
    re.I,
)
# Posts that only talk about plans, access, benchmarks or news are not games.
NOT_A_GAME = re.compile(
    r"\b(give me access|can you give|i will build|will be insane|looking forward|how can make|prediction)\b|申请入口",
    re.I,
)
# Launch news and access/pricing posts mention games only as a capability.
NEWS_OR_ACCESS = re.compile(
    r"开测|申请直链|request beta|提交排队|标价|每百万|定价|api 标价|等待审批|能去申",
    re.I,
)
# Real-time 3D scene demos are not games.
SCENE_DEMO = re.compile(
    r"渲染场景|3D 实时渲染|图形能力验证|实时 3D 场景|3d scenes?\b|scene demo",
    re.I,
)
# Phrases that identify a game already in data/curated.json, including reposts and translations.
DISTINCTIVE_WORDS = {
    "barrage", "battalion", "cinderwake", "payback", "ultora", "sfracing", "manhattan", "detour",
    "thaleia", "pillguys", "farty", "gibber", "sunchaser", "lastlap30", "starman", "chomp",
    "dannylimanseta", "hopedj", "hsprafrique", "parkersmith", "ramensnipez", "tetsuoai", "uiuc",
    "potetos", "dune2v", "xqc", "skate", "diablo", "francisco",
}
PROMO = re.compile(r"soundtrack|soundverse|配乐", re.I)

KNOWN_GAME_PHRASES = [
    ("Ultora", r"dark fantasy deckbuilder|deckbuilder in godot"),
    ("Grand Detour", r"brazilian coast|巴西海岸"),
    ("SF Racing", r"san francisco|旧金山|sf-racing|sfracing|racing through san francisco"),
    ("The Manhattan Project", r"manhattan|曼哈顿"),
    ("Grand Detour", r"grand detour|grand-detour|coastal landscapes to dynamic weather"),
    ("Payback", r"max payne"),
    ("Cinderwake", r"diablo[- ]like game[^.]{0,80}watching|watching publicly available gameplay videos"),
    ("Skate 3 风格滑板游戏", r"skate 3"),
    ("Kill the Sky", r"kill[- ]the[- ]sky"),
    ("Grok AAA Experiments", r"grok aaa|aaa experiments|poteto"),
    ("Ultora", r"\bultora\b"),
    ("Don't Move", r"don'?t move"),
    ("Pill Guys", r"pill guys"),
    ("Farty Bird", r"farty bird"),
    ("The Jinx of Gibber Isle", r"gibber isle"),
    ("Cinderwake", r"cinderwake"),
    ("Barrage Battalion", r"barrage battalion"),
    ("Toy Car", r"grok-5-toy-car"),
    ("The Lyre of Thaleia", r"thaleia"),
    ("Chomp Kart", r"chomp kart"),
    ("Cinderwake", r"sanctuary[- ]fan[- ]arpg"),
    ("开放世界 Pokémon 风格游戏", r"skyreach"),
]
# Words too common to identify a game.
STOP = set("""grok game games with built make made this that from using play here https http the and for its into about just your have"
    " been they them their were what when will would could should more most some only also than then very really like after"
    " before while where which there these those over under each every other such even much many still first time video"
    " status photo beta model models agents agent session code three threejs playable browser full entire own one prompt"
    " style inspired based all new now out post posts thread demo demos world worlds scene scenes 游戏""".split())


# Posts reviewed by hand on 2027-01-02 and found not to be a distinct, new Grok 5 game.
X_REVIEWED_EXCLUSIONS = {
    "2138872597618336014": "转述纽约哥斯拉片段；该片段已排除，只是演示视频，不是可玩的游戏",
    "2138920664241508801": "poteto 的实时 3D 场景演示，不是游戏",
    "2138923552531214724": "只是回复「wow that's powerful」，本身没有展示游戏",
    "2138945342284681289": "用 Opus + Astra 做的游戏汇总，不是 Grok 5 游戏",
    "2138977534888874380": "3D 库和工具清单，不是具体游戏",
    "2138983846733357253": "模型新闻和评论",
    "2139051864867950842": "已收录的 ashen_one 开放世界 Pokémon 游戏的后续更新",
    "2139063000074277347": "直播浏览器游戏 MAYDAY 的转发，与 @_MaxBlade 原帖重复",
    "2139083681692348706": "能力评测，不是具体游戏",
    "2139084144235946044": "动作捕捉工具，不是游戏",
    "2139085777707614550": "模型对比测试，不是具体游戏",
    "2139107625719746993": "跑分和评论，不是具体游戏",
    "2139118719020232806": "直播浏览器游戏 MAYDAY 的转发，与 @_MaxBlade 原帖重复",
    "2139119350787301627": "已收录的 Cinderwake（sanctuary-fan-arpg）的后续更新",
    "2139142000247001547": "直播浏览器游戏 MAYDAY 的转发，与 @_MaxBlade 原帖重复",
    "2139165101668356533": "直播浏览器游戏 MAYDAY 的转述，与 @_MaxBlade 原帖重复",
    "2139131106980975011": "直播浏览器游戏 MAYDAY 的教程式转述，视频画面与 @_MaxBlade 原帖相同",
}
# Posts already published before this review. They stay even if a newer rule would match them.
X_KEEP_PUBLISHED = {
    "2138741605595283665", "2138854148850290987", "2138915283033268307",
    "2138740271773094078", "2138740880085582235", "2138811553776586907",
}
# Commentary, benchmarks, tooling lists and demos that mention games but do not show a distinct Grok 5 game.
X_NOT_DISTINCT_GAME = [
    (r"哥斯拉|godzilla|kaiju", "哥斯拉演示片段或对其的转述，不是可玩的游戏"),
    (r"动作捕捉|motion[- ]capture|mocap", "动作捕捉工具，不是游戏"),
    (r"intelligence index|frontier\s?rsi|teslabench|跑分", "跑分或评论，不是具体游戏"),
    (r"\bagainst\b[^.]{0,80}\b(?:grok 4|gpt|gemini|opus|astra|claude)", "模型对比测试，不是具体游戏"),
    (r"opus\s*\+\s*astra|opus and astra", "其他模型做的游戏，不是 Grok 5 游戏"),
    (r"goldmine|\b\d+ free 3d|repos? (?:list|to use)|工具清单|资源清单", "工具或资源清单，不是具体游戏"),
    (r"^\s*(?:@[A-Za-z0-9_]+\s*)+(?:wow|nice|cool|amazing|great)\b", "只是回复评论，没有展示游戏"),
]


def x_reviewed_reason(sid, text):
    if sid in X_REVIEWED_EXCLUSIONS:
        return X_REVIEWED_EXCLUSIONS[sid]
    if sid in X_KEEP_PUBLISHED:
        return None
    for pat, why in X_NOT_DISTINCT_GAME:
        if re.search(pat, text or "", re.I | re.M):
            return why
    return None


def post_json(url, payload, headers, timeout=40):
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode("utf-8", "ignore"))
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception:
        return 0, None


def tokens(text):
    return {t for t in re.findall(r"[a-z0-9][a-z0-9.'-]*[a-z0-9]|[a-z0-9]", (text or "").lower()) if len(t) > 2 and t not in STOP}


def known_x_index(entries, excluded):
    ids, handles, words = set(), set(), set()
    for e in entries:
        for s in e.get("sources", []):
            m = X_STATUS.search(s.get("url", ""))
            if m:
                ids.add(m.group(2))
                handles.add(m.group(1).lower())
        words |= tokens(e.get("name", ""))
        for u in [e.get("play_url")] + e.get("aliases", []):
            if u:
                host = re.sub(r"^https?://", "", u).split("/")[0].lower()
                words |= {p for p in re.split(r"[.\-]", host) if len(p) > 3 and p not in STOP and p not in ("www", "com", "vercel", "github", "apps", "pages", "dev")}
    for x in excluded:
        m = X_STATUS.search(x.get("url", ""))
        if m:
            ids.add(m.group(2))
    return ids, handles, words


def x_reject_reason(text, published, known_words):
    """Why a post is not a new Grok 5 game, or None if it looks like one."""
    if published and published < "2026-12-30":
        return "早于 Grok 5 beta 发布"
    if not GROK5.search(text):
        return "没有提到 Grok 5"
    if SCENE_DEMO.search(text):
        return "是 3D 场景演示，不是游戏"
    if not GAME_X.search(text):
        return "不是游戏"
    if not MADE.search(text):
        return "没有说做出了游戏"
    if NOT_A_GAME.search(text):
        return "只是计划、申请或评论"
    if NEWS_OR_ACCESS.search(text):
        return "发布新闻或申请说明，不是具体游戏"
    if PROMO.search(text):
        return "配乐或推广帖，不是具体游戏"
    for name, pat in KNOWN_GAME_PHRASES:
        if re.search(pat, text, re.I):
            return "与已收录条目重复（" + name + "）"
    # Only distinctive identifiers count; generic words such as "three.js" or "racing" do not.
    overlap = tokens(text) & (known_words & DISTINCTIVE_WORDS)
    if overlap:
        return "与已收录条目重复（" + ", ".join(sorted(overlap)[:4]) + "）"
    return None


FX_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
STATUS_ANY = re.compile(r"(?:x|twitter)\.com/(?:[A-Za-z0-9_]{1,20}|i)/status/(\d+)")


def fx_tweet(handle, sid):
    """Public post data from the fxtwitter API (media, quoted post, linked posts). None on failure."""
    st, _, body = fetch("https://api.fxtwitter.com/" + handle + "/status/" + sid, headers={"User-Agent": FX_UA, "Accept": "application/json"})
    if st != 200:
        return None
    try:
        return json.loads(body).get("tweet")
    except Exception:
        return None


def tweet_media(t):
    out = []
    for m in ((t or {}).get("media") or {}).get("all") or []:
        out.append({"type": m.get("type"), "url": m.get("url"), "thumb": m.get("thumbnail_url"), "duration": m.get("duration")})
    return out


def media_key(m):
    u = m.get("thumb") or m.get("url") or ""
    mm = re.search(r"/(?:amplify_video_thumb|ext_tw_video_thumb|tweet_video_thumb)/(\d+)/", u)
    if mm:
        return "v" + mm.group(1)
    mm = re.search(r"/media/([^?.]+)", u)
    return "p" + mm.group(1) if mm else u


def known_media_keys(entries):
    """Media of the X posts behind curated entries, so reposts of the same video are recognized."""
    keys = {}
    for e in entries:
        for src in e.get("sources", []):
            m = X_STATUS.search(src.get("url", ""))
            if not m:
                continue
            t = fx_tweet(m.group(1), m.group(2))
            if not t:
                continue
            for md in tweet_media(t) + tweet_media(t.get("quote")):
                keys.setdefault(media_key(md), e["name"])
    return keys


def x_resolve_post(item, known_ids, known_media):
    """Check the full post. Returns a skip reason, or None. Also records author, media and referenced posts on the item."""
    t = fx_tweet(item["handle"], item["status_id"])
    if not t:
        return None
    author = (t.get("author") or {}).get("screen_name") or item["handle"]
    item["author"] = author
    text = t.get("text") or ""
    refs = set(STATUS_ANY.findall(text))
    q = t.get("quote") or {}
    if q.get("id"):
        refs.add(str(q["id"]))
    refs.discard(item["status_id"])
    hit = refs & known_ids
    if hit:
        return "转发或引用了已收录帖子 " + sorted(hit)[0]
    media = tweet_media(t) or tweet_media(q)
    for md in media:
        k = media_key(md)
        if k in known_media:
            return "视频或图片与已收录条目相同（" + known_media[k] + "）"
    full = text + " " + (q.get("text") or "")
    item["_refs"] = sorted(refs)
    item["_media_keys"] = sorted({media_key(md) for md in media + tweet_media(q) if media_key(md)})
    if full.strip():
        if item["status_id"] not in X_KEEP_PUBLISHED:
            reason = x_reviewed_reason(item["status_id"], full)
            if reason:
                return reason
            for pat, why in KNOWN_GAME_URLS:
                if re.search(pat, full, re.I):
                    return "与已收录条目重复（" + why + "）"
        reason = x_reject_reason(full + " grok 5 game built", item.get("published") or "", set())
        if reason and reason.startswith("与已收录条目重复"):
            return reason
    if media:
        item["media"] = media[0]
    return None


# Play addresses of curated games, checked against the full post text.
KNOWN_GAME_URLS = [
    (r"sanctuary[- ]fan[- ]arpg", "Cinderwake"),
    (r"pokemon[- ]legends[- ]skyreach", "开放世界 Pokémon 风格游戏"),
]


def _preview_dhash(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            im = im.convert("L").resize((9, 8))
            px = list(im.getdata())
    except Exception:
        return None
    bits = 0
    for y in range(8):
        for x in range(8):
            bits = (bits << 1) | (1 if px[y * 9 + x] > px[y * 9 + x + 1] else 0)
    return bits


def collapse_x_same_preview(items):
    """Drop X discoveries whose preview frame is the same picture as an earlier kept discovery
    (re-uploaded copies of the same video). Posts published before the 2027-01-02 review stay."""
    order = sorted(items, key=lambda p: (p.get("published") or "9999", int(p["status_id"])))
    kept = []
    drop = set()
    for p in order:
        f = (p.get("preview") or {}).get("file")
        h = _preview_dhash(os.path.join(ROOT, f)) if f and os.path.exists(os.path.join(ROOT, f)) else None
        same = None
        if h is not None:
            for k, kh in kept:
                if kh is not None and bin(h ^ kh).count("1") <= 3:
                    same = k
                    break
        if same and p["status_id"] not in X_KEEP_PUBLISHED:
            print("x skip", p["status_id"], "@" + p["handle"], "预览画面与 X 发现 @" + same["handle"], same["status_id"], "相同，是同一游戏的转发或转述")
            drop.add(p["status_id"])
            continue
        kept.append((p, h))
    return [p for p in items if p["status_id"] not in drop]


def collapse_x_reposts(items, skipped):
    """Keep one post per game among X discoveries: drop posts that quote or link another kept post,
    or that share its video or image. The earliest post (then the lowest status id) is kept."""
    order = sorted(items, key=lambda p: (p.get("published") or "9999", int(p["status_id"])))
    kept = []
    for p in order:
        refs = set(p.get("_refs") or [])
        keys = set(p.get("_media_keys") or [])
        if p.get("media"):
            keys.add(media_key(p["media"]))
        dup = None
        for k in kept:
            k_keys = set(k.get("_media_keys") or [])
            if k.get("media"):
                k_keys.add(media_key(k["media"]))
            if k["status_id"] in refs or p["status_id"] in set(k.get("_refs") or []) or (keys & k_keys):
                dup = k
                break
        if dup and p["status_id"] not in X_KEEP_PUBLISHED:
            skipped.append((p["status_id"], p["handle"], "与 X 发现 @" + dup["handle"] + " " + dup["status_id"] + " 是同一游戏的转发或转述"))
            continue
        if dup and dup["status_id"] not in X_KEEP_PUBLISHED:
            kept.remove(dup)
            skipped.append((dup["status_id"], dup["handle"], "与 X 发现 @" + p["handle"] + " " + p["status_id"] + " 是同一游戏的转发或转述"))
        kept.append(p)
    keep_ids = {p["status_id"] for p in kept}
    out = []
    for p in items:
        p.pop("_refs", None)
        p.pop("_media_keys", None)
        if p["status_id"] in keep_ids:
            out.append(p)
    return out


def x_search_keenable(entries, excluded, previous):
    """Return (items, status, skipped). Previous items are kept unless they are now recognized as duplicates or non-games."""
    prev_items = list(previous or [])
    known_ids, _, known_words = known_x_index(entries, excluded)
    known_media = known_media_keys(entries)
    # Generic words that appear in curated names or hosts but do not identify a game.
    known_words -= {"project", "engine", "labs", "last", "car", "don't", "dont", "move", "world", "open", "style", "kart"}
    ok, errors, hits = 0, [], {}
    for q in X_QUERIES:
        st, data = post_json(
            KEENABLE,
            {"query": q, "max_results": 20},
            {"X-Keenable-Title": "grok5-games-collector", "Content-Type": "application/json", "User-Agent": UA},
        )
        if st != 200 or not isinstance(data, dict):
            errors.append(q + ": HTTP " + str(st))
            continue
        ok += 1
        for r in data.get("results", []):
            m = X_STATUS.search(r.get("url") or "")
            if not m:
                continue
            sid = m.group(2)
            if sid not in hits:
                hits[sid] = {"handle": m.group(1), "result": r, "queries": []}
            hits[sid]["queries"].append(q)
    status = {"ok_queries": ok, "total_queries": len(X_QUERIES), "errors": errors, "candidates": len(hits),
              "checked_at": now_beijing().strftime("%Y-%m-%d %H:%M")}
    skipped = []
    kept = []
    for p in prev_items:
        text = p.get("snippet") or ""
        reason = None
        if p["status_id"] in known_ids:
            reason = "已在人工核对清单中"
        elif x_reviewed_reason(p["status_id"], text):
            reason = x_reviewed_reason(p["status_id"], text)
        elif text:
            reason = x_reject_reason(text, p.get("published") or "", known_words)
        if reason:
            skipped.append((p["status_id"], p["handle"], "移除之前的结果：" + reason))
        else:
            kept.append(p)
    if ok == 0:
        status["failed"] = True
        status["skipped"] = len(skipped)
        return kept, status, skipped
    seen_ids = set(known_ids) | {p["status_id"] for p in kept}
    added = []
    for sid, h in sorted(hits.items(), key=lambda kv: kv[1]["result"].get("published_at") or ""):
        if sid in seen_ids:
            continue
        r = h["result"]
        text = (r.get("snippet") or "") + " " + (r.get("title") or "")
        published = (r.get("published_at") or "")[:10]
        reason = x_reviewed_reason(sid, text) or x_reject_reason(text, published, known_words)
        if reason:
            skipped.append((sid, h["handle"], reason))
            continue
        snippet = re.sub(r"\s+", " ", r.get("snippet") or "").strip()
        added.append({
            "status_id": sid,
            "handle": h["handle"],
            "url": "https://x.com/" + h["handle"] + "/status/" + sid,
            "published": published,
            "snippet": snippet[:400],
            "queries": sorted(set(h["queries"])),
            "first_seen": now_beijing().strftime("%Y-%m-%d"),
        })
        seen_ids.add(sid)
    resolved = []
    for item in kept + added:
        verdict = x_resolve_post(item, known_ids, known_media)
        if verdict:
            skipped.append((item["status_id"], item["handle"], verdict))
            continue
        resolved.append(item)
    resolved = collapse_x_reposts(resolved, skipped)
    status["skipped"] = len(skipped)
    return resolved, status, skipped



# ---------------------------------------------------------------- previews
MEDIA = os.path.join(ROOT, "data", "media.json")
PREVIEW_DIR = os.path.join(ROOT, "assets", "previews")


def load_media():
    return load_json(MEDIA, {})


def _download_bytes(url, limit=25_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": FX_UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read(limit)
    except Exception:
        return None


def _brightness(path):
    try:
        from PIL import Image, ImageStat
    except Exception:
        return None
    try:
        im = Image.open(path).convert("L")
        return ImageStat.Stat(im).mean[0]
    except Exception:
        return 0


def _save_preview(src_path, dst_path):
    """Resize to at most 960px wide and save as JPEG. Falls back to copying if Pillow is missing."""
    try:
        from PIL import Image
    except Exception:
        shutil.copy(src_path, dst_path)
        return os.path.exists(dst_path)
    try:
        im = Image.open(src_path)
        im.seek(0)
        im = im.convert("RGB")
        if im.width > 960:
            im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
        im.save(dst_path, quality=84, optimize=True)
        return True
    except Exception:
        return False


def make_x_preview(item):
    """Save a preview image for a newly found X post under assets/previews. Returns the relative path or None."""
    media = item.get("media")
    if not media:
        t = fx_tweet(item["handle"], item["status_id"])
        ms = tweet_media(t) or tweet_media((t or {}).get("quote"))
        media = ms[0] if ms else None
    if not media:
        return None
    os.makedirs(PREVIEW_DIR, exist_ok=True)
    rel = "assets/previews/x-" + item["status_id"] + ".jpg"
    dst = os.path.join(ROOT, rel)
    with tempfile.TemporaryDirectory() as tmp:
        if media.get("type") == "video" and media.get("url") and shutil.which("ffmpeg"):
            dur = media.get("duration") or 20
            for frac in (0.3, 0.5, 0.15):
                frame = os.path.join(tmp, "frame.jpg")
                try:
                    subprocess.run(
                        ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(max(1, dur * frac)), "-i", media["url"],
                         "-frames:v", "1", "-vf", "scale=960:-1", frame],
                        timeout=120, check=False,
                    )
                except Exception:
                    continue
                if os.path.exists(frame) and (_brightness(frame) or 0) > 18 and _save_preview(frame, dst):
                    item["preview"] = {"file": rel, "kind": "video", "link": item["url"], "source": "X 原帖视频截图"}
                    return rel
        thumb = media.get("thumb") or (media.get("url") if media.get("type") == "photo" else None)
        if thumb:
            data = _download_bytes(thumb)
            if data:
                raw = os.path.join(tmp, "thumb")
                with open(raw, "wb") as f:
                    f.write(data)
                if (_brightness(raw) or 0) > 18 and _save_preview(raw, dst):
                    kind = "video" if media.get("type") == "video" else "image"
                    item["preview"] = {"file": rel, "kind": kind, "link": item["url"],
                                       "source": "X 原帖视频封面" if kind == "video" else "X 原帖图片"}
                    return rel
    return None


def preview_cell(p):
    if not p or not os.path.exists(os.path.join(ROOT, p["file"])):
        return "—"
    img = '<img src="' + p["file"] + '" width="240" alt="预览">'
    if p.get("link"):
        img = '<a href="' + p["link"] + '">' + img + "</a>"
    if p.get("kind") == "video":
        img += "<br>视频截图"
    return img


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



def rewrite_play_links_to_norgamer(readme):
    """Point play links at the matching NorGamer game page when one exists."""
    import json as _json
    from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode
    path = os.path.join(ROOT, "data", "norgamer-play-map.json")
    if not os.path.exists(path):
        return readme
    mapping = _json.load(open(path, encoding="utf-8"))

    def norm(u, drop_query=False, drop_play=False):
        u = (u or "").strip().replace("&amp;", "&")
        p = urlparse(u)
        host = p.netloc.lower()
        if host.startswith("www."):
            host = host[4:]
        path_ = p.path or "/"
        if path_ != "/" and path_.endswith("/"):
            path_ = path_[:-1]
        if drop_play and path_.endswith("/play"):
            path_ = path_[:-5] or "/"
        if path_.endswith("/index.html"):
            path_ = path_[:-11] or "/"
        q = ""
        if not drop_query and p.query:
            qs = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if k.lower() not in ("ref", "utm_source", "utm_medium", "utm_campaign")]
            q = urlencode(qs)
        return urlunparse(("https", host, path_, "", q, ""))

    def lookup(u):
        host = urlparse(u).netloc.lower()
        if any(s in host for s in ("x.com", "twitter.com", "github.com", "linux.do", "norgamer.com")):
            return None
        for key in (norm(u), norm(u, True), norm(u, True, True)):
            if key in mapping:
                return mapping[key]
        return None

    def repl_md(m):
        label, url = m.group(1), m.group(2)
        if label.strip() in ("原帖", "查看", "来源") or label.startswith("原帖"):
            return m.group(0)
        slug = lookup(url)
        if not slug:
            return m.group(0)
        return "[" + label + "](https://norgamer.com/zh/game/" + slug + ")"

    def repl_href(m):
        slug = lookup(m.group(2))
        if not slug:
            return m.group(0)
        return m.group(1) + "https://norgamer.com/zh/game/" + slug + m.group(3)

    readme = re.sub(r"\[([^\]]*)\]\((https?://[^)\s]+)\)", repl_md, readme)
    readme = re.sub(r'(href=")(https?://[^"]+)(")', repl_href, readme)
    return readme


def render(data, media=None):
    media = media or {}
    entries = data["entries"]
    auto = data["github_discovered"]
    n_games = len([e for e in entries if e["kind"] == "game"])
    L = []
    L.append("# Grok 5 游戏收集")
    L.append("")
    L.append("NorGamer：[https://norgamer.com/](https://norgamer.com/)")
    L.append("")
    L.append("收集用 Grok 5（2026 年 12 月 31 日开放 beta）制作的游戏、可游玩的 3D 世界和相关开源仓库。来源包括 X 上的公开帖子、GitHub 仓库、Grok 5 官方发布页、各个可玩页面，以及 LINUX DO 上的相关讨论。")
    L.append("")
    L.append("- 人工核对的条目：**" + str(len(entries)) + "** 条，其中游戏 **" + str(n_games) + "** 款，其余是可游玩的 3D 世界、场景演示和合集")
    L.append("- GitHub 每日自动发现的仓库：**" + str(len(auto)) + "** 个")
    L.append("- 每日通过 Keenable 在 X 上自动发现的帖子：**" + str(len(data.get("x_discovered", []))) + "** 条")
    L.append("- 最近更新：" + data["updated_at"] + "（北京时间）")
    L.append("- 首次收集：" + data["collected_at"] + "（北京时间）")
    L.append("")
    n_prev = sum(1 for e in entries if (media.get(e["id"]) or {}).get("file") and os.path.exists(os.path.join(ROOT, media[e["id"]]["file"])))
    n_prev += sum(1 for x in data.get("x_discovered", []) if (x.get("preview") or {}).get("file") and os.path.exists(os.path.join(ROOT, x["preview"]["file"])))
    L.append("预览图：下面的表格里有 **" + str(n_prev) + "** 条带图片或视频截图，点图片可以打开游戏页面或原帖。标注「视频截图」的是原帖视频里的一帧，GitHub 不能直接播放外部视频，点图可以去原帖看视频。")
    L.append("")
    L.append("> 「Grok 5 游戏」在这些来源里基本都指**用 Grok 5 做出来的游戏**，包括官方演示和网友作品，不是以 Grok 5 为题材的游戏。每条都附上来源链接；只在汇总帖里出现、页面本身没有注明模型的条目，会在说明里写清楚。")
    L.append("")
    for key, title in CATEGORY_TITLES:
        rows = [e for e in entries if e["category"] == key]
        if not rows:
            continue
        L.append("## " + title)
        L.append("")
        L.append("| 预览 | 名称 | 简介 | 试玩 | 代码仓库 | 来源 |")
        L.append("|---|---|---|---|---|---|")
        for e in rows:
            repo = e.get("repo_url")
            L.append(
                "| " + preview_cell(media.get(e["id"])) + " | " + cell(e["name"]) + " | " + cell(e["summary"]) + " | " + link(e.get("play_url"), "打开") + " | "
                + link(repo, repo.replace("https://github.com/", "") if repo else None) + " | " + sources_md(e["sources"]) + " |"
            )
        L.append("")
    xs = data.get("x_discovered", [])
    L.append("## X 每日自动发现（经 Keenable 搜索）")
    L.append("")
    L.append("这些帖子由每日运行通过 Keenable 网页搜索（site:x.com）找到，按规则筛选为「用 Grok 5 做出的游戏」，并排除了与上面人工核对条目重复的帖子。简介摘自搜索结果摘要，未经人工核对，点开原帖可以确认。")
    L.append("")
    if xs:
        L.append("| 预览 | 作者 | 日期 | 搜索摘要 | 原帖 | 首次发现 |")
        L.append("|---|---|---|---|---|---|")
        for x in xs:
            L.append("| " + preview_cell(x.get("preview")) + " | @" + (x.get("author") or x["handle"]) + " | " + (x.get("published") or "—") + " | " + cell(x.get("snippet")) + " | " + link(x["url"], "查看") + " | " + x["first_seen"] + " |")
    else:
        L.append("目前没有发现上面清单之外的新帖子。")
    st = data.get("x_search") or {}
    if st:
        L.append("")
        if st.get("failed"):
            L.append("最近一次 Keenable 搜索全部失败，这里保留的是之前的结果。")
        else:
            L.append("最近一次 Keenable 搜索：" + str(st.get("ok_queries")) + "/" + str(st.get("total_queries")) + " 个查询成功，检查了 " + str(st.get("candidates")) + " 条 X 帖子（" + str(st.get("checked_at")) + "，北京时间）。")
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
    L.append("## LINUX DO 上的相关讨论")
    L.append("")
    L.append("这些是 LINUX DO 上讨论用 Grok 5 做游戏的帖子。它们补充的是社区讨论和已收录游戏的来源，没有发现清单之外、并且能确认是 Grok 5 做出来的新游戏。")
    L.append("")
    L.append("| 帖子 | 和游戏有关的内容 |")
    L.append("|---|---|")
    L.append("| [grok5好像有点强啊，xqc和土豆姐在连麦直播用grok5](https://linux.do/t/topic/3463381) | 讨论 xQc 和土豆姐连麦直播里用 Grok 5 做的游戏，回复里给出了 [Grand Detour](https://grand-detour.vercel.app/) 的试玩链接，并提到还有一个赛车游戏。 |")
    L.append("| [纯业余Grok 5评价，来自XQC](https://linux.do/t/topic/3464941) | 看过 xQc 直播后的评价，认为 Grok 5 在游戏设计上做得不错。 |")
    L.append("| [开特斯拉飞跃前车：Grok 5 造出旧金山赛道、1609 公里任你飙](https://linux.do/t/topic/3465125) | 转述 Grok 5 做出旧金山赛车场景的报道，对应已收录的 SF Racing。 |")
    L.append("| [grok5 没人讨论吗](https://linux.do/t/topic/3463706) | 讨论帖里有人提到看 xQc 许愿做出来的游戏，觉得 Grok 5 在游戏效果上比 Grok 4.7 强很多。 |")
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
    L.append("1. 读取 data/curated.json 里人工核对过的条目，其中包括首次收集时在 X 上找到的游戏。")
    L.append("2. 用 GitHub 仓库搜索查找新出现的 Grok 5 游戏仓库，名称、描述或 README 同时提到 Grok 5 和游戏才会收录。")
    L.append("3. 读取 Grok 5 官方发布页，列出上面的试玩链接，并标出清单之外的新链接。")
    L.append("4. 逐个打开已知的可玩页面，记录是否能访问、页面标题，以及页面是否提到 Grok 5。")
    L.append("5. 通过 Keenable 网页搜索 site:x.com，用多个关键词查找 X 上用 Grok 5 做游戏的帖子，筛掉与游戏无关或已收录的帖子，把新帖子加入上面的「X 每日自动发现」。Keenable 失败或被限流时只给出警告，保留之前的结果，继续使用其他来源。")
    L.append("6. 重新生成这份 README 和 data/games.json，有变化就提交；仓库简介（About）也会尝试同步更新。")
    L.append("")
    L.append("Keenable 是公开网页的搜索索引，不是 X 官方接口，刚发布的帖子可能还没收录，摘要也可能不完整。另外，GitHub 默认的 GITHUB_TOKEN 没有修改仓库简介的权限；要让每日运行自动改简介，需要在仓库 Secrets 里添加 REPO_DESCRIPTION_TOKEN（对这个仓库有 Administration: write 权限的 fine-grained token）。X 上的新游戏需要补充到 data/curated.json，之后的每日运行会保留这些条目。")
    L.append("")
    L.append("本地运行：python3 scripts/update.py")
    L.append("")
    return "\n".join(L)


def description_for(data):
    entries = data["entries"]
    n_games = len([e for e in entries if e["kind"] == "game"])
    n_auto = len(data["github_discovered"])
    n_x = len(data.get("x_discovered") or [])
    media = {}
    media_path = os.path.join(ROOT, "data", "media.json")
    if os.path.exists(media_path):
        with open(media_path, encoding="utf-8") as f:
            media = json.load(f)
    n_prev = sum(1 for e in entries if (media.get(e["id"]) or {}).get("file") and os.path.exists(os.path.join(ROOT, media[e["id"]]["file"])))
    n_prev += sum(1 for x in data.get("x_discovered", []) if (x.get("preview") or {}).get("file") and os.path.exists(os.path.join(ROOT, x["preview"]["file"])))
    d = (
        "Grok 5 游戏收集：" + str(len(entries)) + " 条人工核对条目（" + str(n_games) + " 款游戏），GitHub 自动发现 " + str(n_auto) + " 个仓库，Keenable 在 X 上发现 " + str(n_x) + " 条游戏帖子，README 含 " + str(n_prev) + " 张预览图。"
        "来源：X、GitHub、官方发布页、LINUX DO。NorGamer：https://norgamer.com/ 。每日自动更新，最近 " + data["updated_at"][:10]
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

    auto = clean_github_discoveries(auto)

    x_items, x_status, x_skipped = x_search_keenable(entries, curated.get("excluded", []), prev.get("x_discovered", []))
    if x_status.get("failed"):
        print("::warning::Keenable X search failed for every query; keeping previously found X posts.", x_status.get("errors"))
    elif x_status.get("errors"):
        print("::warning::Some Keenable X queries failed:", x_status["errors"])
    for sid, handle, reason in x_skipped:
        print("x skip", sid, "@" + handle, reason)
    prev_x = {p["status_id"] for p in prev.get("x_discovered", [])}
    print("x_discovered:", len(x_items), "new this run:", len([x for x in x_items if x["status_id"] not in prev_x]))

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
        "x_discovered": x_items,
        "x_search": x_status,
        "official_page": official,
        "page_checks": pages,
        "excluded": curated.get("excluded", []),
    }

    changed = stable(data) != stable(prev) if prev else True
    if not changed:
        data["updated_at"] = prev.get("updated_at", data["updated_at"])
    media = load_media()
    for x in x_items:
        if not x.get("preview") or not os.path.exists(os.path.join(ROOT, x["preview"]["file"])):
            try:
                make_x_preview(x)
            except Exception as ex:
                print("preview failed for", x["status_id"], ex)
    x_items = collapse_x_same_preview(x_items)
    data["x_discovered"] = x_items
    readme = render(data, media)
    readme = rewrite_play_links_to_norgamer(readme)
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
