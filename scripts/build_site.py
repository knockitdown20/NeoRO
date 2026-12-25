#!/usr/bin/env python3
"""Build the NeoRO static website from the copy in original/.

Each wikibook page becomes one HTML page under site/, with the page body exactly as
Wikibooks rendered it. Links between book pages point inside the site; every other link
points back to Wikibooks; pictures are shown from Wikimedia's own servers.
Every page carries the CC BY-SA credit and a link to the revision it was copied from.
Edits made on the site itself with the in-page editor (editor/, edit.html) are kept in edits/ and
merged into the page last, after the updates; see page_edits.py.

Only the Python standard library is used. Run: python3 scripts/build_site.py
"""
import html
import json
import os
import re
import shutil
import sys
import urllib.parse

import page_edits

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "original")
OUT = os.path.join(ROOT, "site")
BOOK = "Radiation Oncology"
SITE_NAME = "NeoRO"
REPO_URL = "https://github.com/knockitdown20/NeoRO"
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

# NeoRO's own pages: new subsections that the wikibook does not have. Each file in
# neoro_pages/<path>.html starts with <!-- title: Radiation Oncology/... -->, <!-- summary: ... -->
# and <!-- updated: YYYY-MM-DD -->, then the page body (HTML, <section> boxes allowed).
NEORO_PAGES = os.path.join(ROOT, "neoro_pages")
NEW_TITLE = re.compile(r'<!--\s*title:\s*(.*?)\s*-->')
new_pages = []
if os.path.isdir(NEORO_PAGES):
    for root, _, files in os.walk(NEORO_PAGES):
        for name in sorted(files):
            if not name.endswith(".html"):
                continue
            f = os.path.join(root, name)
            with open(f, encoding="utf-8") as fh:
                text = fh.read()
            m = NEW_TITLE.search(text)
            if not m:
                raise SystemExit(f"{f}: needs a '<!-- title: Radiation Oncology/... -->' line")
            path = os.path.relpath(f, NEORO_PAGES)[:-5]
            if m.group(1) in by_title or any(p["path"] == path for p in pages):
                raise SystemExit(f"{f}: a wikibook page with this title or path already exists")
            new_pages.append({"title": m.group(1), "path": path, "neoro": True, "text": text})
for p in new_pages:
    by_title[p["title"]] = p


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
    if url.startswith("asset:"):
        # NeoRO's own figures, kept in assets/ and copied into site/assets/
        return rel_plain(here, "assets/" + url[len("asset:"):])
    if url.startswith("//"):
        return "https:" + url
    if url.startswith("/wiki/"):
        base, _, frag = url[6:].partition("#")
        title = resolve_title(base)
        if title:
            link = rel(here, by_title[title]["path"])
            return link + ("#" + frag if frag else "")
        return WB + url
    if url.startswith("/w/index.php") and "redlink=1" in url:
        # A red link in the wikibook to a page that NeoRO now has as one of its own pages.
        q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
        title = resolve_title(q.get("title", [""])[0])
        if title:
            return rel(here, by_title[title]["path"])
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
for p in pages + new_pages:
    if p["title"] != BOOK:
        parent = p["title"].rsplit("/", 1)[0]
        children.setdefault(parent, []).append(p)


def child_list(title, here):
    kids = sorted(children.get(title, []), key=lambda p: p["title"].lower())
    if not kids:
        return ""
    items = "".join(f'<li><a href="{rel(here, k["path"])}">{html.escape(short_name(k["title"]))}</a></li>' for k in kids)
    return f'<nav class="subpages"><h2>Pages in this section</h2><ul>{items}</ul></nav>'


UPDATES = os.path.join(ROOT, "updates")
FIGURES = os.path.join(ROOT, "figures")
ASSETS = os.path.join(ROOT, "assets")
EDITOR = os.path.join(ROOT, "editor")
SECTION = re.compile(r'<section\b([^>]*\bdata-place="([^"]+)"[^>]*)>(.*?)</section>', re.S)
SECTION_ATTR = re.compile(r'\bdata-(kind|label)="([^"]*)"')
SUMMARY = re.compile(r'<!--\s*summary:\s*(.*?)\s*-->', re.S)
UPDATED_ON = re.compile(r'<!--\s*updated:\s*(\d{4}-\d{2}-\d{2})\s*-->')


def read_blocks(folder, path):
    """Return (summary, date, [(attrs, place, html)]) for updates/<path>.html or figures/<path>.html, or None."""
    f = os.path.join(folder, path + ".html")
    if not os.path.exists(f):
        return None
    with open(f, encoding="utf-8") as fh:
        text = fh.read()
    summary = SUMMARY.search(text)
    date = UPDATED_ON.search(text)
    if not date:
        raise SystemExit(f"{f}: needs an '<!-- updated: YYYY-MM-DD -->' line")
    blocks = [(dict(SECTION_ATTR.findall(attrs), date=date.group(1)), place, inner)
              for attrs, place, inner in SECTION.findall(text)]
    if not blocks:
        raise SystemExit(f"{f}: needs at least one <section data-place=...>")
    return (summary.group(1) if summary else ""), date.group(1), blocks


def load_update(path):
    """Return (summary, date, [(attrs, place, html)]) for a page, or None.

    A page's boxes come from updates/<path>.html and from figures/<path>.html, which holds slide figures and is kept
    apart because the generator scripts rewrite the files in updates/. Figure boxes stand right under their heading,
    before the other boxes there; at the top of a page they come after the other boxes."""
    found = [u for u in (read_blocks(UPDATES, path), read_blocks(FIGURES, path)) if u]
    if not found:
        return None
    return "; ".join(u[0] for u in found if u[0]), max(u[1] for u in found), [b for u in found for b in u[2]]


def update_box(inner, date, attrs=None):
    """A green evidence box, an orange box for guideline recommendations (data-kind="guideline"), or a yellow box for quoted ASTRO recommendations (data-kind="astro")."""
    attrs = attrs or {}
    date = attrs.get("date") or date
    if attrs.get("kind") == "figure":
        label = attrs.get("label") or "NeoRO figure"
        return (f'<aside class="neoro-update neoro-figure"><div class="neoro-update-label">{label} · added {date}</div>'
                f'{inner}</aside>')
    if attrs.get("kind") == "astro":
        label = attrs.get("label") or "ASTRO guideline recommendations"
        return (f'<aside class="neoro-update neoro-astro"><div class="neoro-update-label">{label} · added {date}</div>'
                f'{inner}</aside>')
    if attrs.get("kind") == "guideline":
        label = attrs.get("label") or "Guideline recommendations"
        return (f'<aside class="neoro-update neoro-guideline"><div class="neoro-update-label">{label} · added {date}</div>'
                f'{inner}</aside>')
    return (f'<aside class="neoro-update"><div class="neoro-update-label">NeoRO update · {date}</div>'
            f'{inner}</aside>')


def apply_updates(raw, path, upd):
    """Insert each update box at its place: 'top', or 'after:<heading id>'."""
    _, date, blocks = upd
    top = []
    for attrs, place, inner in blocks:
        box = update_box(inner, date, attrs)
        if place == "top":
            top.append(box)
            continue
        if not place.startswith("after:"):
            raise SystemExit(f"{path}: unknown place {place!r}")
        anchor = place[len("after:"):]
        m = re.search(r'<h([2-6])[^>]*\bid="' + re.escape(anchor) + r'"[^>]*>.*?</h\1>', raw, re.S)
        if not m:
            raise SystemExit(f"{path}: no heading with id {anchor!r}")
        end = m.end()
        wrapper_close = re.match(r'(?:\s*<span[^>]*mw-editsection.*?</span>)?\s*</div>', raw[end:], re.S)
        if wrapper_close and "mw-heading" in raw[max(0, m.start() - 80):m.start()]:
            end += wrapper_close.end()
        raw = raw[:end] + box + raw[end:]
    return "".join(top) + raw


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
.neoro-update{border:1px solid #2e7d32;border-left:6px solid #2e7d32;background:#f1f8f1;padding:.6rem .9rem;margin:1rem 0;border-radius:4px}
.neoro-update-label{font-weight:700;color:#1b5e20;font-size:.85rem;text-transform:uppercase;letter-spacing:.03em;margin-bottom:.3rem}
.neoro-guideline{border-color:#e65100;border-left-color:#e65100;background:#fff3e0}.neoro-guideline .neoro-update-label{color:#bf360c}
.neoro-guideline .rec{margin:.35rem 0}.neoro-guideline .lvl{font-size:.8rem;color:#6d4c41;font-weight:600}
.neoro-astro{border-color:#f9a825;border-left-color:#f9a825;background:#fffde7}.neoro-astro .neoro-update-label{color:#8a6a00}
.neoro-astro .rec{margin:.35rem 0}.neoro-astro .lvl{font-size:.8rem;color:#7a5c00;font-weight:600}
.neoro-figure{border-color:#455a64;border-left-color:#455a64;background:#f5f7f8}.neoro-figure .neoro-update-label{color:#37474f}
.neoro-figure figure{margin:.3rem 0}.neoro-figure img{max-width:100%;height:auto;border:1px solid #cfd8dc;background:#fff}
.neoro-figure figcaption{font-size:.85rem;color:#3c4043;margin-top:.35rem}
.neoro-crops{display:flex;flex-wrap:wrap;gap:1rem 1.6rem;align-items:flex-start}.neoro-crops figure{margin:0;max-width:100%}.neoro-crops img{display:block}
.fig-fix{border-left:4px solid #c62828;background:#fdecea;color:#202122;padding:.35rem .6rem;margin:0 0 .4rem;font-size:.88rem}
.fig-note{display:block;border-left:4px solid #f9a825;background:#fffde7;color:#202122;padding:.3rem .6rem;margin-top:.35rem}
.gl-refs,.gl-refs a,.gl-refs a:visited{color:#00838f}.gl-refs{font-size:.88rem;margin:.1rem 0 .5rem 1.2rem}
.neoro-tag{display:inline-block;background:#eceff1;border:1px solid #90a4ae;color:#37474f;border-radius:3px;font-size:.75rem;padding:0 .35rem;margin-left:.35rem;font-weight:600}
.neoro-update li.src{font-size:.85rem;color:#3c4043;list-style:none}
.neoro-img{box-sizing:border-box;max-width:100%;margin:.6rem 0}.neoro-img>a{display:block}.neoro-img img{display:block;width:100%;height:auto}
.neoro-img figcaption{font-size:.88rem;color:#3c4043;margin-top:.3rem}.neoro-img.neoro-center{margin-left:auto;margin-right:auto}
.neoro-img.neoro-left{float:left;clear:left;margin:.3rem 1.1rem .6rem 0}.neoro-img.neoro-right{float:right;clear:right;margin:.3rem 0 .6rem 1.1rem}
.mw-body-content:has(.neoro-img)::after{content:"";display:block;clear:both}
.neoro-update h3,.neoro-update h4{margin:.6rem 0 .3rem}.neoro-update .src{font-size:.85rem;color:#3c4043}
table.changes td{vertical-align:top;padding:.3rem .6rem;border-bottom:1px solid #eaecf0}
@media (max-width:700px){.neoro-img.neoro-left,.neoro-img.neoro-right{float:none}.neoro-img.neoro-left{margin-right:auto}.neoro-img.neoro-right{margin-left:auto}}
@media (max-width:700px){.tright,.tleft{float:none}table{display:block;overflow-x:auto}}
"""


def editor_tag(p, here, edit):
    """The in-page editor's first script. It does nothing in a browser without an editing key."""
    up = rel_plain(here, "editor/loader.js")
    return (f'\n<script src="{up}" defer data-page="{html.escape(p["path"], quote=True)}" data-root="{up[:-len("editor/loader.js")]}"'
            f' data-title="{html.escape(p["title"], quote=True)}" data-rev="{html.escape(edit["rev"], quote=True) if edit else ""}"></script>')


def edited_body(path, body_html, problems):
    """Merge the edits made with the in-page editor into a page body. Returns (body, edit or None)."""
    try:
        edit = page_edits.apply_edit(path, body_html)
    except Exception as e:  # a damaged edits file must never stop the site from being published
        problems.append((path, f"its edits file could not be used ({e}); the page is shown without the edits"))
        return body_html, None
    if not edit:
        return body_html, None
    for c in edit["clashes"]:
        problems.append((path, f"an update and an edit changed the same passage under \"{c.get('heading', '')}\"; the edit is shown"))
    out = os.path.join(OUT, "edits", path + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"rev": edit["rev"], "saved": edit["saved"], "base": edit["base"], "pending": edit["clashes"]}, f, ensure_ascii=False)
    return edit["html"], edit


def shell(title, here, body, footer, updated=False, neoro=False, edit=None, editor=""):
    css = rel_plain(here, "neoro.css")
    book = f'<a href="{WB}/wiki/Radiation_Oncology">Radiation Oncology</a>'
    if neoro:
        notice = (f"This page was written by {SITE_NAME} and is not part of the {book} wikibook. "
                  f"Green boxes hold trial evidence and orange boxes guideline recommendations, each with its sources. "
                  f"For education only; it is not medical advice.")
    elif edit:
        boxes = ("It also has NeoRO updates: green boxes for newer evidence, orange boxes for guideline recommendations, yellow boxes "
                 "for quoted ASTRO guideline recommendations, grey boxes for figures added by NeoRO. ") if updated else ""
        notice = (f"This page comes from the {book} wikibook as copied on {retrieved}, and NeoRO has edited it since, "
                  f"most recently on {edit['saved']}. {boxes}Some content may be out of date. "
                  f"For education only; it is not medical advice.")
    elif updated:
        notice = (f"This page has NeoRO updates: green boxes for newer evidence, orange boxes for guideline recommendations, yellow boxes for quoted ASTRO guideline recommendations, grey boxes for figures added by NeoRO. "
                  f"Everything outside the coloured boxes is the "
                  f"unmodified text of the {book} wikibook as copied on {retrieved}, and may be out of date. "
                  f"For education only; it is not medical advice.")
    else:
        notice = (f"{SITE_NAME} is a copy of the {book} wikibook, copied on {retrieved}. This page has not been "
                  f"updated yet, so some content may be out of date. For education only; it is not medical advice.")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} – {SITE_NAME}</title>
<link rel="stylesheet" href="{css}"></head>
<body>
<header class="site"><a class="name" href="{rel(here, 'index')}">{SITE_NAME}</a>
<a href="{rel_plain(here, 'contents.html')}">All pages</a>
<a href="{rel_plain(here, 'changes.html')}">Updates</a>
<a href="{rel_plain(here, 'credits.html')}">Credits and license</a></header>
<div class="notice">{notice}</div>
<main>{body}{footer}</main>{editor}</body></html>
"""


def edit_history(path):
    return f"{REPO_URL}/commits/main/{urllib.parse.quote('edits/' + path + '.json', safe='/')}"


def page_footer(p, here, updated=False, edit=None):
    if edit:
        changed = (f' NeoRO has {"added the update boxes on this page and " if updated else ""}edited its text or pictures, most recently on '
                   f'{edit["saved"]} (<a href="{edit_history(p["path"])}">all edits</a>); the linked revision has the original text.')
    else:
        changed = " NeoRO has added the update boxes on this page; the rest is unchanged." if updated else ""
    c = contributors.get(p["title"], {"users": [], "anonymous_edits": 0})
    n_users = len(c["users"])
    return f"""<footer class="credit">
Copied from <a href="{wiki_url(p['title'])}">{html.escape(p['title'])}</a> on Wikibooks,
<a href="{wiki_url(p['title'], revid=p['revid'])}">revision {p['revid']}</a> of {p['timestamp'][:10]},
retrieved {retrieved}. Authors: {n_users} registered contributors and {c['anonymous_edits']} anonymous contributors;
see the <a href="{wiki_url(p['title'], action='history')}">page history</a> and the
<a href="{rel_plain(here, 'credits.html')}#p{p['pageid']}">credits page</a>.
Text is available under the <a href="{LICENSE_URL}">Creative Commons Attribution-ShareAlike 4.0 License</a>;
this copy is shared under the same license.{changed} Pictures are shown from Wikimedia Commons and Wikibooks under their own licenses.
</footer>"""


KEY_URL = ("https://github.com/settings/personal-access-tokens/new?name=NeoRO%20page%20editor"
           "&description=Lets%20the%20Edit%20button%20on%20NeoRO%20save%20pages&target_name=knockitdown20&expires_in=366&contents=write")


def editor_page(edited, problems):
    rows = "".join(
        f'<tr><td>{e["saved"]}</td><td><a href="{rel("edit", p["path"])}">{html.escape(p["title"][len(BOOK) + 1:] or BOOK)}</a></td>'
        f'<td>{len(e["clashes"]) or ""}</td></tr>' for e, p in sorted(edited, key=lambda x: x[0]["saved"], reverse=True))
    table = (f'<table class="changes"><tr><th>Last edited</th><th>Page</th><th>Passages to review</th></tr>{rows}</table>'
             if rows else "<p>None yet.</p>")
    lost = "".join(f"<li>{html.escape(path)}: {html.escape(what)}</li>" for path, what in problems if "edits file" in what)
    return f"""<style>
.nro-steps li{{margin:.6rem 0}}#nro-key{{width:100%;max-width:34rem;padding:.55rem;font-size:1rem;box-sizing:border-box}}
.nro-page button{{font:inherit;padding:.5rem 1rem;border-radius:8px;border:1px solid #123a5c;background:#fff;color:#123a5c;cursor:pointer;margin:.5rem .4rem .2rem 0}}
.nro-page button.main{{background:#123a5c;color:#fff}}.nro-page button:disabled{{opacity:.5}}
#nro-result{{min-height:1.5em}}.nro-bad{{color:#a3260b}}.nro-good{{color:#1b5e20}}.nro-page [hidden]{{display:none}}
</style>
<div class="nro-page"><h1 class="title">Editor set-up</h1>
<div id="nro-have" hidden>
<p><strong>Editing is on in this browser.</strong> Open any page and press <strong>Edit</strong> at the bottom right.</p>
<button type="button" id="nro-forget">Remove the key from this browser</button></div>
<div id="nro-need">
<p>Only someone with a GitHub key for NeoRO can save changes. Do this once in each browser you edit from.</p>
<ol class="nro-steps">
<li><a href="{html.escape(KEY_URL)}" target="_blank" rel="noopener">Open GitHub's key page</a>, signed in as the owner of NeoRO. The name, the expiry of one year and the one permission it needs are already filled in.</li>
<li>Under <strong>Repository access</strong>, choose <strong>Only select repositories</strong> and pick <strong>NeoRO</strong>.</li>
<li>Under <strong>Permissions</strong>, check that <strong>Contents</strong> says <strong>Read and write</strong>. Leave everything else as it is.</li>
<li>Press <strong>Generate token</strong> and copy the key it shows. GitHub shows it only once.</li>
<li>Paste it here and press <strong>Save the key in this browser</strong>.</li></ol>
<form id="nro-form"><label for="nro-key">GitHub key</label><br>
<input id="nro-key" type="password" autocomplete="off" spellcheck="false" placeholder="github_pat_…"><br>
<button type="submit" class="main" id="nro-save">Save the key in this browser</button>
<p id="nro-result" role="status"></p></form>
<p>The key stays in this browser and is sent only to GitHub. Never paste it into a chat or a file. To cancel it, delete it on GitHub under Settings, Developer settings, Personal access tokens, Fine-grained tokens.</p>
<h2>Try it first</h2><p>Practice mode shows the Edit button until you close the tab. You can change anything; nothing is saved.</p>
<button type="button" id="nro-practice">Start practice mode</button></div>
<h2>Pages you have edited</h2>{table}{f"<ul>{lost}</ul>" if lost else ""}</div>
<script src="editor/core.js"></script><script src="editor/setup.js"></script>"""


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
    if os.path.isdir(ASSETS):
        shutil.copytree(ASSETS, os.path.join(OUT, "assets"))
    shutil.copytree(EDITOR, os.path.join(OUT, "editor"))

    changes = []
    edited, problems = [], []
    for p in pages:
        here = p["path"]
        with open(os.path.join(SRC, "html", here + ".html"), encoding="utf-8") as f:
            raw = f.read()
        upd = load_update(here)
        if upd:
            raw = apply_updates(raw, here, upd)
            changes.append((upd[1], p, upd[0], len(upd[2])))
        heading = SITE_NAME + " – " + BOOK if p["title"] == BOOK else short_name(p["title"])
        page_html, edit = edited_body(here, rewrite(raw, here), problems)
        if edit:
            edited.append((edit, p))
        body = (f'<div class="crumbs">{breadcrumbs(p["title"], here)}</div>'
                f'<h1 class="title">{html.escape(heading)}</h1>'
                f'<div class="mw-body-content">{page_html}</div>{child_list(p["title"], here)}')
        write(out_file(here), shell(p["title"], here, body, page_footer(p, here, bool(upd), edit), updated=bool(upd),
                                    edit=edit, editor=editor_tag(p, here, edit)))

    for p in new_pages:
        here = p["path"]
        m_sum = SUMMARY.search(p["text"])
        m_date = UPDATED_ON.search(p["text"])
        if not m_date:
            raise SystemExit(f"neoro_pages/{here}.html: needs an '<!-- updated: YYYY-MM-DD -->' line")
        date = m_date.group(1)
        body_html = re.sub(r'<!--.*?-->\s*', "", p["text"], count=0, flags=re.S)

        def box(m):
            return update_box(m.group(3), date, dict(SECTION_ATTR.findall(m.group(1))))
        body_html = SECTION.sub(box, body_html)
        changes.append((date, p, (m_sum.group(1) if m_sum else "") + " (new NeoRO page)",
                        max(1, len(SECTION.findall(p["text"])))))
        page_html, edit = edited_body(here, rewrite(body_html, here), problems)
        if edit:
            edited.append((edit, p))
        body = (f'<div class="crumbs">{breadcrumbs(p["title"], here)}</div>'
                f'<h1 class="title">{html.escape(short_name(p["title"]))}</h1>'
                f'<div class="mw-body-content">{page_html}</div>{child_list(p["title"], here)}')
        since = f' and edited most recently on {edit["saved"]} (<a href="{edit_history(here)}">all edits</a>)' if edit else ""
        footer = (f'<footer class="credit">This page was written by NeoRO on {date}{since}; it is not part of the '
                  f'<a href="{WB}/wiki/Radiation_Oncology">Radiation Oncology</a> wikibook. It is shared under the '
                  f'<a href="{LICENSE_URL}">Creative Commons Attribution-ShareAlike 4.0 License</a>, like the rest of NeoRO.</footer>')
        write(out_file(here), shell(p["title"], here, body, footer, updated=False, neoro=True, editor=editor_tag(p, here, edit)))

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
    body = (f'<h1 class="title">All pages ({len(pages) + len(new_pages)})</h1>'
            f'<input id="filter" type="search" placeholder="Filter page names" aria-label="Filter page names">'
            f'<ul class="tree"><li><a href="index.html">{BOOK} (cover page)</a>{tree(BOOK)}</li></ul>{orphan_html}{script}')
    write("contents.html", shell("All pages", "contents", body, ""))

    # Updates page: every page NeoRO has changed.
    known = {(p["path"]) for p in pages}
    for folder in (UPDATES, FIGURES):
        for root, _, files in os.walk(folder):
            for name in files:
                rel_path = os.path.relpath(os.path.join(root, name), folder)
                if name.endswith(".html") and rel_path[:-5] not in known:
                    raise SystemExit(f"{os.path.basename(folder)}/{rel_path} does not match any page in the book")
    changes.sort(key=lambda c: (c[0], c[1]["title"]), reverse=True)
    rows = "".join(
        f'<tr><td>{d}</td><td><a href="{rel("changes", p["path"])}">{html.escape(p["title"][len(BOOK) + 1:] or BOOK)}</a></td>'
        f'<td>{html.escape(summary)}</td><td>{n}</td></tr>' for d, p, summary, n in changes)
    wiki_edited = [p for _, p in edited if not p.get("neoro")]
    if edited:
        edited.sort(key=lambda e: (e[0]["saved"], e[1]["title"]), reverse=True)
        edit_rows = "".join(
            f'<tr><td>{e["saved"]}</td><td><a href="{rel("changes", p["path"])}">{html.escape(p["title"][len(BOOK) + 1:] or BOOK)}</a></td>'
            f'<td><a href="{edit_history(p["path"])}">All edits</a></td></tr>' for e, p in edited)
        edits_html = (f'<h2>Edited pages</h2><p>NeoRO has edited the text or pictures of these pages themselves, outside the boxes too.</p>'
                      f'<table class="changes"><tr><th>Last edited</th><th>Page</th><th>History</th></tr>{edit_rows}</table><h2>Added boxes and pages</h2>')
    else:
        edits_html = ""
    body = (f'<h1 class="title">Updates</h1>'
            f'<p>NeoRO adds newer evidence in green boxes and guideline recommendations in orange and yellow boxes, on top of the '
            f'{"wikibook text" if wiki_edited else "unmodified wikibook text"}, so you can always see '
            f'what came from the wikibook and what was added. Each update gives its sources. '
            f'{len(changes) - len(new_pages)} of {len(pages)} wikibook pages have updates so far, and NeoRO has added {len(new_pages)} pages of its own.</p>'
            + edits_html
            + (f'<table class="changes"><tr><th>Date</th><th>Page</th><th>What changed</th><th>Boxes</th></tr>{rows}</table>'
               if changes else "<p>No pages have been updated yet.</p>"))
    write("changes.html", shell("Updates", "changes", body, ""))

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
            f'Text inside the green NeoRO update boxes was added by NeoRO and is shared under the same license. '
            + (f'NeoRO has also edited {len(wiki_edited)} wikibook page{"s" if len(wiki_edited) > 1 else ""}; each says so at the top and the <a href="changes.html">Updates page</a> lists them. ' if wiki_edited else "") +
            f''
            f'Figures in grey NeoRO figure boxes are not part of the wikibook; each caption names its source. '
            f'Pictures are not copied; they are shown from Wikimedia Commons and Wikibooks, each under its own license '
            f'(follow a picture to its description page to see it).</p>'
            f'<p>Contributor lists below come from the Wikibooks contributors API at the time of copying.</p>'
            + "".join(rows))
    write("credits.html", shell("Credits and license", "credits", body, ""))

    # The editor's set-up page. No page links to it, so readers don't meet it.
    paths = {p["path"] for p in pages + new_pages}
    for path in page_edits.all_edits():
        if path not in paths:
            problems.append((path, "it has an edits file but there is no such page any more"))
    page = shell("Editor set-up", "edit", editor_page(edited, problems), "")
    page = re.sub(r'<div class="notice">.*?</div>\n', "", page, count=1, flags=re.S)
    write("edit.html", page.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1))
    for path, what in problems:
        print(f"::warning title=Page edits::{path}: {what}" if os.environ.get("GITHUB_ACTIONS") else f"EDITS {path}: {what}", file=sys.stderr)
    print(f"Built {len(pages)} pages and {len(new_pages)} NeoRO pages into {OUT}; {len(changes)} pages have NeoRO updates or are new; "
          f"{len(edited)} pages have edits made on the site, {len(problems)} of them to look at")


if __name__ == "__main__":
    main()
