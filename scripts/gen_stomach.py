#!/usr/bin/env python3
"""NeoRO update files for the Stomach (gastric cancer) chapter (December 2026).

Merges the topic modules stomach_a_surgery (surgery and adjuvant chemotherapy), stomach_b_periop
(perioperative and neoadjuvant systemic therapy, junctional CRT vs chemotherapy), stomach_c_rt
(adjuvant and preoperative chemoradiotherapy, RT technique, palliative RT), stomach_d_guidelines
(guideline boxes, the NeoRO page Stomach/Guidelines, AJCC 8th edition staging) and stomach_e_advanced
(advanced and metastatic disease) and stomach_f_gaps (a second research pass that filled gaps), and writes one update file per page, plus an index on
Stomach/Randomized and a note on the Stomach parent page and the Overview page.

Every number was read at the source linked in its entry's "Read at" line during the
23 December 2026 research session (notes: /mnt/project-files/neoro-notes/stomach/stomach_*.md).
Run: cd scripts && python3 gen_stomach.py
"""
import re
from collections import OrderedDict

from neoro_lib import S, HTML, write, write_page, wiki
from stomach_common import D, dump_refs
import stomach_a_surgery as A
import stomach_b_periop as B
import stomach_c_rt as C
import stomach_d_guidelines as Dg
import stomach_e_advanced as E
import stomach_f_gaps as F

MODULES = [A, B, C, Dg, E, F]

PAGE_LABEL = {
    "Stomach/Resectable": "Resectable page",
    "Stomach/Unresectable": "Unresectable page",
    "Stomach/Overview": "Overview page",
    "Stomach/Staging": "Staging page",
}


def main():
    pages = OrderedDict()   # page -> list of sections
    names = OrderedDict()   # page -> list of trial names
    index = []              # (page, heading)
    for m in MODULES:
        for page, place, heading, intro, entries in m.BOXES:
            if place is None:
                pages.setdefault(page, []).extend(entries)
            else:
                pages.setdefault(page, []).append(S(place, heading, entries, intro=intro))
                if entries and heading:
                    index.append((page, heading))
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))

    for page, secs in pages.items():
        # build_site.py inserts each box straight after its anchor, so boxes sharing an anchor appear in
        # reverse file order; reverse them here so they read in the order the modules give.
        groups = OrderedDict()
        for sec in secs:
            m_ = re.search(r'data-place="([^"]+)"', sec)
            groups.setdefault(m_.group(1) if m_ else "", []).append(sec)
        secs = [x for g in groups.values() for x in (g if g and g[0] and 'data-place="top"' in g[0] else reversed(g))]
        ns = names.get(page, [])
        summary = ("Added evidence: " + "; ".join(ns) + ".") if ns else "Added NeoRO evidence boxes."
        write(page, summary, D, secs)

    for m in MODULES:
        for path, title, summary, parts in getattr(m, "PAGES", []):
            write_page(path, title, summary, D, parts)

    # Index on Stomach/Randomized
    by_page = OrderedDict()
    for page, heading in index:
        by_page.setdefault(page, []).append(heading)
    li = "".join(
        f"<li>{wiki(p, PAGE_LABEL.get(p, p))}: " + "; ".join(hs) + "</li>" for p, hs in by_page.items())
    write("Stomach/Randomized",
          "Index of the randomised trials, meta-analyses and guidelines added in December 2026, with links to the pages that describe them.",
          D, [HTML("top", "<h4>Randomised evidence added in December 2026</h4><p>Newer trials, long-term reports and meta-analyses are in green boxes on these pages:</p><ul>"
                   + li + "</ul><p>Current guidelines are on the NeoRO page " + wiki("Stomach/Guidelines", "Gastric cancer guidelines") + ".</p>")])

    nav = ("<p>NeoRO added newer randomised trials, long-term results, meta-analyses and current guidelines (ESMO, ASTRO 2025, NCCN, JGCA 2025, KGCA 2024, CSCO and others) "
           "to these pages in December 2026: " + ", ".join(wiki(p, PAGE_LABEL[p]) for p in by_page if p in PAGE_LABEL)
           + ". The guidelines are on a new NeoRO page, " + wiki("Stomach/Guidelines", "Gastric cancer guidelines")
           + ", and an index is on the " + wiki("Stomach/Randomized", "Gastric randomized evidence page") + ".</p>")
    write("Stomach", "Note pointing to the gastric pages updated in December 2026 and the new guidelines page.", D, [HTML("top", nav)])

    dump_refs()
    print("UNREADABLE:")
    for m in MODULES:
        for u in m.UNREADABLE:
            print(" -", u)


if __name__ == "__main__":
    main()
