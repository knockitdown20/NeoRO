#!/usr/bin/env python3
"""Check NeoRO update files and NeoRO pages without building the site.

Usage: python3 scripts/check_updates.py <page path> [<page path> ...]
A page path is either a wikibook page with updates/<path>.html or figures/<path>.html, or a NeoRO page in neoro_pages/<path>.html.
Checks that every data-place anchor exists, that the summary and date lines are there, and that
every /wiki/ link in the additions points to a page in the book (or a NeoRO page).
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_site as b  # noqa: E402  (module level only loads data; main() is not run)

LINK = re.compile(r'href="(/wiki/[^"#]*)')
bad = 0
for path in sys.argv[1:]:
    upd_files = [f for f in (os.path.join(b.UPDATES, path + ".html"), os.path.join(b.FIGURES, path + ".html")) if os.path.exists(f)]
    new_file = os.path.join(b.NEORO_PAGES, path + ".html")
    if upd_files:
        if path not in {p["path"] for p in b.pages}:
            print(f"FAIL {path}: no wikibook page with this path"); bad += 1; continue
        upd = b.load_update(path)
        with open(os.path.join(b.SRC, "html", path + ".html"), encoding="utf-8") as f:
            raw = f.read()
        try:
            b.apply_updates(raw, path, upd)
        except SystemExit as e:
            print(f"FAIL {path}: {e}"); bad += 1; continue
        text = "\n".join(open(f, encoding="utf-8").read() for f in upd_files)
    elif os.path.exists(new_file):
        text = open(new_file, encoding="utf-8").read()
        for need in ("title:", "summary:", "updated:"):
            if need not in text:
                print(f"FAIL {path}: missing '<!-- {need} ... -->'"); bad += 1
    else:
        print(f"FAIL {path}: no updates/, figures/ or neoro_pages/ file"); bad += 1; continue
    for url in map(html.unescape, LINK.findall(text)):
        if not b.resolve_title(url[6:]):
            print(f"FAIL {path}: link {url} does not point to a book or NeoRO page"); bad += 1
    for name in re.findall(r'src="asset:([^"]+)"', text):
        if not os.path.exists(os.path.join(b.ASSETS, name)):
            print(f"FAIL {path}: no picture assets/{name}"); bad += 1
    if text.count("<section") != text.count("</section>"):
        print(f"FAIL {path}: unbalanced <section> tags"); bad += 1
    print(f"ok   {path}: {text.count('<section')} boxes, {len(text)} characters")
sys.exit(1 if bad else 0)
