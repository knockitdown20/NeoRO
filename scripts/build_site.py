#!/usr/bin/env python3
"""Build the NeoRO static website from the copy in original/.

Each wikibook page becomes one HTML page under site/, with the page body exactly as
Wikibooks rendered it. Links between book pages point inside the site; every other link
points back to Wikibooks; pictures are shown from Wikimedia's own servers.
Every page carries the CC BY-SA credit and a link to the revision it was copied from.

Only the Python standard library is used. Run: python3 scripts/build_site.py
"""
import html
import json
import os
import re
import shutil
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "original")
OUT = os.path.join(ROOT, "site")
BOOK = "Radiation Oncology"
SITE_NAME = "NeoRO"
WB = "https://en.wikibooks.org"
LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"


def load(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        return json.load(f)


pages = load("pages.json")
redirects = {r["from"]: r["to"] for r in load("redirects.json")}
contributors = load("contributors.json")
info = load("FETCH_INFO.json")
by_title = {p["title"]: p for p in pages}
retrieved = info["finished"][:10]


def wiki_url(title, revid=None, action=None):
    t = urllib.parse.quote(title.replace(" ", "_"), safe="/:")
    if revid:
        return f"{WB}/w/index.php?title={t}&oldid={revid}"
    if action:
        return f"{WB}/w/index.php?title={t}&action={action}"
    return f"{WB}/wiki/{t}"


def out_file(path):
    return path + ".html"


def rel(from_path, to_path):
    """Relative link from one site page to another."""
    start = os.path.dirname(out_file(from_path)) or "."
    return urllib.parse.quote(os.path.relpath(out_file(to_path), start), safe="/._-~")


def rel_plain(from_path, target):
    start = os.path.dirname(out_file(from_path)) or "."
    return os.path.relpath(target, start)


def resolve_title(raw):
    title = urllib.parse.unquote(raw).replace("_", " ")
    title = redirects.get(title, title)
    return title if title in by_title else None


def fix_url(url, here):
    if url.startswith("#") or url.startswith("mailto:"):
        return url
    if url.startswith("//"):
        return "https:" + url
    if url.startswith("/wiki/"):
        base, _, frag = url[6:].partition("#")
        title = resolve_title(base)
        if title:
            link = rel(here, by_title[title]["path"])
            return link + ("#" + frag if frag else "")
        return WB + url
    if url.startswith("/w/") or url.startswith("/"):
        return WB + url
    return url


ATTR = re.compile(r'\b(href|src)="([^"]*)"')
SRCSET = re.compile(r'\bsrcset="([^"]*)"')


def rewrite(body, here):
    def attr(m):
        url = html.unescape(m.group(2))
        return f'{m.group(1)}="{html.escape(fix_url(url, here), quote=True)}"'

    def srcset(m):
        parts = []
        for item in html.unescape(m.group(1)).split(","):
            bits = item.strip().split(" ", 1)
            bits[0] = fix_url(bits[0], here)
            parts.append(" ".join(bits))
        return f'srcset="{html.escape(", ".join(parts), quote=True)}"'

    return SRCSET.sub(srcset, ATTR.sub(attr, body))


def short_name(title):
    return BOOK if title == BOOK else title.split("/")[-1]


def breadcrumbs(title, here):
    crumbs = [f'<a href="{rel(here, "index")}">{SITE_NAME}</a>']
    if title != BOOK:
        parts = title.split("/")[1:]
        for i in range(1, len(parts)):
            t = BOOK + "/" + "/".join(parts[:i])
            name = html.escape(parts[i - 1])
            crumbs.append(f'<a href="{rel(here, by_title[t]["path"])}">{name}</a>' if t in by_title else name)
        crumbs.append(html.escape(parts[-1]))
    return " › ".join(crumbs)


children = {}
for p in pages:
    if p["title"] != BOOK:
        parent = p["title"].rsplit("/", 1)[0]
        children.setdefault(parent, []).append(p)


def child_list(title, here):
    kids = sorted(children.get(title, []), key=lambda p: p["title"].lower())
    if not kids:
        return ""
    items = "".join(f'<li><a href="{rel(here, k["path"])}">{html.escape(short_name(k["title"]))}</a></li>' for k in kids)
    return f'<nav class="subpages"><h2>Pages in this section</h2><ul>{items}</ul></nav>'


CSS = """
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;margin:0;color:#202122;line-height:1.55;background:#fff}
header.site{background:#123a5c;color:#fff;padding:.6rem 1rem;display:flex;gap:1.2rem;align-items:center;flex-wrap:wrap}
header.site a{color:#fff;text-decoration:none}header.site .name{font-weight:700;font-size:1.25rem}
.notice{background:#fff8e1;border-bottom:1px solid #e0c97b;padding:.5rem 1rem;font-size:.9rem}
main{max-width:1100px;margin:0 auto;padding:1rem 1.2rem 2rem}
.crumbs{font-size:.9rem;color:#54595d;margin-bottom:.4rem}h1.title{font-weight:400;font-family:Georgia,serif;border-bottom:1px solid #a2a9b1;margin:.2rem 0 1rem}
a{color:#0645ad}a:visited{color:#0b0080}a.new{color:#ba0000}
table.wikitable{border-collapse:collapse;background:#f8f9fa;margin:1em 0}table.wikitable td,table.wikitable th{border:1px solid #a2a9b1;padding:.2em .4em}table.wikitable th{background:#eaecf0}
.thumb{margin:.5em;border:1px solid #c8ccd1;padding:3px;background:#f8f9fa;font-size:.9em}.tright{float:right;clear:right}.tleft{float:left;clear:left}
.mw-editsection,.noprint{display:none}.mw-collapsible-content,.mw-collapsed .mw-collapsible-content{display:block}
pre{white-space:pre-wrap;background:#f8f9fa;border:1px solid #eaecf0;padding:.6em}
nav.subpages{border-top:1px solid #a2a9b1;margin-top:2rem}nav.subpages ul{columns:2 18rem}
footer.credit{border-top:1px solid #a2a9b1;margin-top:2rem;padding-top:.6rem;font-size:.85rem;color:#54595d}
#filter{width:100%;max-width:30rem;padding:.4rem;font-size:1rem;margin:.5rem 0 1rem}
ul.tree ul{margin:0;padding-left:1.2rem}ul.tree{padding-left:1rem}
@media (max-width:700px){.tright,.tleft{float:none}table{display:block;overflow-x:auto}}
"""


def shell(title, here, body, footer):
    css = rel_plain(here, "neoro.css")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} – {SITE_NAME}</title>
<link rel="stylesheet" href="{css}"></head>
<body>
<header class="site"><a class="name" href="{rel(here, 'index')}">{SITE_NAME}</a>
<a href="{rel_plain(here, 'contents.html')}">All pages</a>
<a href="{rel_plain(here, 'credits.html')}">Credits and license</a></header>
<div class="notice">{SITE_NAME} is an unmodified copy of the
<a href="{WB}/wiki/Radiation_Oncology">Radiation Oncology</a> wikibook, copied on {retrieved}.
It has not yet been updated, so some content may be out of date. For education only; it is not medical advice.</div>
<main>{body}{footer}</main></body></html>
"""


def page_footer(p, here):
    c = contributors.get(p["title"], {"users": [], "anonymous_edits": 0})
    n_users = len(c["users"])
    return f"""<footer class="credit">
Copied from <a href="{wiki_url(p['title'])}">{html.escape(p['title'])}</a> on Wikibooks,
<a href="{wiki_url(p['title'], revid=p['revid'])}">revision {p['revid']}</a> of {p['timestamp'][:10]},
retrieved {retrieved}. Authors: {n_users} registered contributors and {c['anonymous_edits']} anonymous contributors;
see the <a href="{wiki_url(p['title'], action='history')}">page history</a> and the
<a href="{rel_plain(here, 'credits.html')}#p{p['pageid']}">credits page</a>.
Text is available under the <a href="{LICENSE_URL}">Creative Commons Attribution-ShareAlike 4.0 License</a>;
this copy is shared under the same license. Pictures are shown from Wikimedia Commons and Wikibooks under their own licenses.
</footer>"""


def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    write("neoro.css", CSS)
    write(".nojekyll", "")

    for p in pages:
        here = p["path"]
        with open(os.path.join(SRC, "html", here + ".html"), encoding="utf-8") as f:
            raw = f.read()
        heading = SITE_NAME + " – " + BOOK if p["title"] == BOOK else short_name(p["title"])
        body = (f'<div class="crumbs">{breadcrumbs(p["title"], here)}</div>'
                f'<h1 class="title">{html.escape(heading)}</h1>'
                f'<div class="mw-body-content">{rewrite(raw, here)}</div>{child_list(p["title"], here)}')
        write(out_file(here), shell(p["title"], here, body, page_footer(p, here)))

    # Contents page: the whole page tree, with a filter box.
    def tree(title):
        kids = sorted(children.get(title, []), key=lambda k: k["title"].lower())
        if not kids:
            return ""
        return "<ul>" + "".join(
            f'<li><a href="{rel("contents", k["path"])}">{html.escape(short_name(k["title"]))}</a>{tree(k["title"])}</li>'
            for k in kids) + "</ul>"

    orphans = [p for p in pages if p["title"] != BOOK and p["title"].rsplit("/", 1)[0] not in by_title
               and p["title"].count("/") > 1]
    orphan_html = ""
    if orphans:
        orphan_html = "<h2>Pages whose parent page does not exist</h2><ul>" + "".join(
            f'<li><a href="{rel("contents", p["path"])}">{html.escape(p["title"][len(BOOK) + 1:])}</a></li>'
            for p in sorted(orphans, key=lambda p: p["title"].lower())) + "</ul>"
    script = """<script>
document.getElementById('filter').addEventListener('input',function(e){var q=e.target.value.toLowerCase();
document.querySelectorAll('ul.tree li').forEach(function(li){li.style.display=li.textContent.toLowerCase().indexOf(q)>-1?'':'none';});});
</script>"""
    body = (f'<h1 class="title">All pages ({len(pages)})</h1>'
            f'<input id="filter" type="search" placeholder="Filter page names" aria-label="Filter page names">'
            f'<ul class="tree"><li><a href="index.html">{BOOK} (cover page)</a>{tree(BOOK)}</li></ul>{orphan_html}{script}')
    write("contents.html", shell("All pages", "contents", body, ""))

    # Credits page: license, source and contributors for every page.
    rows = []
    for p in pages:
        c = contributors.get(p["title"], {"users": [], "anonymous_edits": 0})
        names = ", ".join(html.escape(u) for u in c["users"]) or "none listed"
        rows.append(f'<h3 id="p{p["pageid"]}"><a href="{rel("credits", p["path"])}">{html.escape(p["title"])}</a></h3>'
                    f'<p>Source: <a href="{wiki_url(p["title"], revid=p["revid"])}">revision {p["revid"]}</a> '
                    f'({p["timestamp"][:10]}) · <a href="{wiki_url(p["title"], action="history")}">history</a><br>'
                    f'Registered contributors: {names}. Anonymous contributors: {c["anonymous_edits"]}.</p>')
    body = (f'<h1 class="title">Credits and license</h1>'
            f'<p>{SITE_NAME} is a copy of the wikibook <a href="{WB}/wiki/Radiation_Oncology">Radiation Oncology</a> '
            f'by its contributors on Wikibooks, copied through the Wikibooks API on {retrieved}. '
            f'The text is licensed under <a href="{LICENSE_URL}">CC BY-SA 4.0</a>, and this copy is shared under the same license. '
            f'Pictures are not copied; they are shown from Wikimedia Commons and Wikibooks, each under its own license '
            f'(follow a picture to its description page to see it).</p>'
            f'<p>Contributor lists below come from the Wikibooks contributors API at the time of copying.</p>'
            + "".join(rows))
    write("credits.html", shell("Credits and license", "credits", body, ""))
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
