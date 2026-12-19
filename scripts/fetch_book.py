#!/usr/bin/env python3
"""Download a faithful copy of the Radiation Oncology wikibook from en.wikibooks.org.

Saves, for every page in the book (the cover page plus every subpage):
  original/wikitext/<path>.wiki   the page source exactly as stored on Wikibooks
  original/html/<path>.html       the page body as rendered by Wikibooks (action=parse)
and these indexes:
  original/pages.json        one record per page: title, pageid, revid, timestamp, size, path
  original/redirects.json    redirect pages inside the book and where they point
  original/images.json       files (images) each page uses, with their description page
  original/contributors.json registered contributor names and anonymous-edit count per page
  original/FETCH_INFO.json   when and how the copy was made

Only the Python standard library is used. Run: python3 scripts/fetch_book.py
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API = "https://en.wikibooks.org/w/api.php"
BOOK = "Radiation Oncology"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "original")
# Wikimedia asks automated tools to say who they are, with a way to make contact:
# https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy
_REPO = os.environ.get("GITHUB_SERVER_URL", "https://github.com") + "/" + os.environ.get("GITHUB_REPOSITORY", "")
UA = f"NeoRO-mirror/1.1 ({_REPO}; CC BY-SA copy of the Radiation Oncology wikibook) python-urllib"
PAUSE = 1.0  # seconds between requests, to stay well inside Wikimedia rate limits


def api(params, retries=10):
    params = dict(params, format="json", formatversion="2", maxlag="5")
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
            if "error" in data:
                if data["error"].get("code") == "maxlag":
                    time.sleep(5)
                    continue
                raise RuntimeError(json.dumps(data["error"]))
            time.sleep(PAUSE)
            return data
        except urllib.error.HTTPError as e:
            # 429 (too many requests) or a server error: wait as long as the server asks, or back off.
            retry_after = e.headers.get("Retry-After") if e.headers else None
            wait = int(retry_after) if retry_after and retry_after.isdigit() else min(15 * 2 ** attempt, 300)
            print(f"  HTTP {e.code}; waiting {wait}s before retrying", file=sys.stderr)
            time.sleep(wait)
        except (OSError, ValueError) as e:  # other network trouble: wait and retry
            wait = min(5 * 2 ** attempt, 300)
            print(f"  retry in {wait}s after: {e}", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(f"giving up on {url[:200]}")


def query_all(params, key):
    """Run a list query and follow 'continue' until every result is in."""
    out = []
    cont = {}
    while True:
        data = api(dict(params, **cont))
        out.extend(data.get("query", {}).get(key, []))
        if "continue" not in data:
            return out
        cont = data["continue"]


def title_to_path(title):
    """'Radiation Oncology/Head & Neck/Larynx' -> 'Head_&_Neck/Larynx'; cover -> 'index'."""
    if title == BOOK:
        return "index"
    rest = title[len(BOOK) + 1:]
    safe = []
    for part in rest.split("/"):
        part = part.replace(" ", "_")
        for ch in '<>:"\\|?*':
            part = part.replace(ch, "_")
        safe.append(part or "_")
    return "/".join(safe)


def save(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")

    # 1. List every page: the cover page plus all subpages (redirects listed separately).
    print("Listing pages...")
    sub = query_all({"action": "query", "list": "allpages", "apnamespace": 0,
                     "apprefix": BOOK + "/", "aplimit": "max",
                     "apfilterredir": "nonredirects"}, "allpages")
    titles = [BOOK] + [p["title"] for p in sub]
    redirect_list = query_all({"action": "query", "list": "allpages", "apnamespace": 0,
                               "apprefix": BOOK + "/", "aplimit": "max",
                               "apfilterredir": "redirects"}, "allpages")
    print(f"  {len(titles)} content pages, {len(redirect_list)} redirects")

    # 2. Source text, revision ids and dates, 50 titles per request.
    print("Downloading page source...")
    pages = []
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        data = api({"action": "query", "prop": "revisions|info", "titles": "|".join(batch),
                    "rvprop": "ids|timestamp|content|size", "rvslots": "main"})
        for p in data["query"]["pages"]:
            if p.get("missing"):
                print(f"  missing: {p['title']}", file=sys.stderr)
                continue
            rev = p["revisions"][0]
            path = title_to_path(p["title"])
            save(os.path.join(OUT, "wikitext", path + ".wiki"), rev["slots"]["main"]["content"])
            pages.append({"title": p["title"], "pageid": p["pageid"], "revid": rev["revid"],
                          "timestamp": rev["timestamp"], "size": rev["size"], "path": path})
        print(f"  {len(pages)}/{len(titles)}")

    # 3. Rendered HTML and the images each page uses, one request per page, pinned to the revision.
    print("Downloading rendered pages...")
    images = {}
    for n, rec in enumerate(pages, 1):
        data = api({"action": "parse", "oldid": rec["revid"],
                    "prop": "text|images|displaytitle", "disableeditsection": 1})
        save(os.path.join(OUT, "html", rec["path"] + ".html"), data["parse"]["text"])
        if data["parse"].get("images"):
            images[rec["title"]] = data["parse"]["images"]
        if n % 50 == 0:
            print(f"  {n}/{len(pages)}")

    # 4. Redirect targets.
    redirects = []
    for i in range(0, len(redirect_list), 50):
        batch = [r["title"] for r in redirect_list[i:i + 50]]
        data = api({"action": "query", "titles": "|".join(batch), "redirects": 1})
        redirects.extend(data["query"].get("redirects", []))

    # 5. Contributors per page, for the CC BY-SA credit.
    print("Downloading contributor lists...")
    contributors = {}
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        cont = {}
        while True:
            data = api(dict({"action": "query", "prop": "contributors", "titles": "|".join(batch),
                             "pclimit": "max"}, **cont))
            for p in data["query"]["pages"]:
                entry = contributors.setdefault(p["title"], {"users": [], "anonymous_edits": 0})
                entry["users"].extend(c["name"] for c in p.get("contributors", []))
                entry["anonymous_edits"] = max(entry["anonymous_edits"], p.get("anoncontributors", 0))
            if "continue" not in data:
                break
            cont = data["continue"]

    pages.sort(key=lambda r: r["title"])
    dump = lambda name, obj: save(os.path.join(OUT, name), json.dumps(obj, indent=1, ensure_ascii=False) + "\n")
    dump("pages.json", pages)
    dump("redirects.json", redirects)
    dump("images.json", images)
    dump("contributors.json", contributors)
    dump("FETCH_INFO.json", {
        "source": "https://en.wikibooks.org/wiki/Radiation_Oncology",
        "api": API, "started": started,
        "finished": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "content_pages": len(pages), "redirects": len(redirects),
        "pages_with_images": len(images),
        "license": "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)",
    })
    print(f"Done: {len(pages)} pages saved to {OUT}")
    if len(pages) != len(titles):
        sys.exit(f"Expected {len(titles)} pages but saved {len(pages)}")


if __name__ == "__main__":
    main()
