#!/usr/bin/env python3
"""Show the edits made on the site with the in-page editor, and whether they clash with the sources as they stand.

Run it before changing a chapter (what has been edited there?) and again before pushing (did my update hit an edit?).
Nothing is changed, and site/ is rebuilt.

  python3 scripts/check_edits.py              every edited page
  python3 scripts/check_edits.py Prostate     pages whose path starts with Prostate
"""
import difflib
import json
import os
import sys

import build_site
import page_edits as pe


def passages(text):
    out = []

    def walk(node):
        for c in node.children:
            if isinstance(c, pe.Run):
                line = pe.plain(c) + "".join(f" [picture {i[5:].split('/')[-1][:60]}]" for i in pe.images_in(c))
                if line.strip():
                    out.append(line.strip())
            elif isinstance(c, pe.Node):
                walk(c)
    walk(pe.parse(text))
    return out


def main():
    start = sys.argv[1].strip("/") if len(sys.argv) > 1 else ""
    build_site.main()
    clashes, shown = 0, 0
    for path in pe.all_edits():
        if not path.startswith(start):
            continue
        shown += 1
        try:
            d = pe.load_edit(path)
        except Exception as e:
            print(f"\n== {path}: the edits file can't be read ({e})")
            clashes += 1
            continue
        print(f"\n== {path} (edited {d['saved'][:16]} UTC)")
        for l in difflib.unified_diff(passages(d["base"]), passages(d["edited"]), lineterm="", n=0):
            if l[:3] not in ("---", "+++") and l[0] in "+-":
                print("  " + l[0] + " " + l[1:][:300])
        f = os.path.join(build_site.OUT, "edits", path + ".json")
        if not os.path.exists(f):
            print("  !! no such page any more")
            clashes += 1
            continue
        with open(f, encoding="utf-8") as fh:
            for c in json.load(fh)["pending"]:
                clashes += 1
                print(f"  !! CLASH under \"{c['heading']}\"")
                for name in ("mine", "theirs"):
                    label = "edit (shown on the page)" if name == "mine" else "update (not shown)"
                    print(f"     {label}: {pe.plain(pe.parse(c[name]))[:400] or '(deleted)'}")
    print(f"\n{shown} edited pages, {clashes} passages where an update and an edit clash")


if __name__ == "__main__":
    main()
