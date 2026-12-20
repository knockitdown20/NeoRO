#!/usr/bin/env python3
"""Check breast generator modules: every page exists and every 'after:' heading id is on that page.
Usage: python3 scripts/check_breast.py gen_breast_a [gen_breast_b ...]"""
import importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import breast_common as bc
from neoro_lib import ROOT
paths = {p["path"] for p in json.load(open(os.path.join(ROOT, "original", "pages.json")))}
for m in sys.argv[1:]:
    importlib.import_module(m)
bad = 0
for page, r in bc.REG.items():
    if page not in paths:
        print("NO SUCH PAGE", page); bad += 1; continue
    raw = open(os.path.join(ROOT, "original", "html", page + ".html"), encoding="utf-8").read()
    for s in r["sections"]:
        m = re.search(r'data-place="([^"]+)"', s)
        if not m:
            print("NO data-place in a section on", page); bad += 1; continue
        place = m.group(1)
        if place == "top":
            continue
        anchor = place[len("after:"):]
        if not re.search(r'<h([2-6])[^>]*\bid="' + re.escape(anchor) + r'"', raw):
            print("NO HEADING", page, anchor); bad += 1
        if s.count("<ul") != s.count("</ul>") or s.count("<li") != s.count("</li>"):
            print("UNBALANCED list tags in a section on", page, place); bad += 1
    print(f"{page}: {len(r['sections'])} sections; summary: {'; '.join(r['summary'])[:120]}")
print("problems:", bad, "| refs without PMID:", len(bc.REFS))
