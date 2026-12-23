#!/usr/bin/env python3
"""NeoRO update files for the Pancreas chapter (December 2026).

Merges the topic modules panc_a_adjuvant (adjuvant chemotherapy and chemoradiotherapy, meta-analyses),
panc_b_neoadjuvant (neoadjuvant and perioperative therapy, meta-analyses, surgical-technique trials),
panc_c_locally_advanced (chemoradiotherapy vs chemotherapy, induction, dose, SBRT, IORT, pain),
panc_d_metastatic (advanced-stage phase III trials, AJCC 8th edition) and panc_e_guidelines (guideline boxes),
and writes one update file per page, plus an index on Pancreas/Randomized and a note on the Pancreas parent page.

Every number was read at the source linked in its entry's "Read at" line during the 23 December 2026 research
session (notes: /home/claude/notes/pancreas_*.md; copies in the project folder neoro-notes/pancreas/).
Run: cd scripts && python3 gen_pancreas.py
"""
from collections import OrderedDict

from neoro_lib import S, HTML, write, wiki
from panc_common import D, dump_refs
import panc_a_adjuvant as A
import panc_b_neoadjuvant as B
import panc_c_locally_advanced as C
import panc_d_metastatic as Dm
import panc_e_guidelines as E

MODULES = [A, B, C, Dm, E]

PAGE_LABEL = {
    "Pancreas/Resectable": "Resectable disease page",
    "Pancreas/Unresectable": "Unresectable disease page",
    "Pancreas/Guidelines": "Guidelines page",
    "Pancreas/Staging": "Staging page",
}



def main():
    pages = OrderedDict()
    names = OrderedDict()
    index = []
    for m in MODULES:
        for page, place, heading, intro, entries in m.BOXES:
            if place is None:
                pages.setdefault(page, []).extend(entries)
            else:
                pages.setdefault(page, []).append(S(place, heading, entries, intro=intro))
                if entries:
                    index.append((page, heading))
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))

    for page, secs in pages.items():
        # The builder inserts each "after:" box directly below its heading, so a later box with the same anchor lands
        # above an earlier one; reversing the "after:" boxes keeps the reading order of the modules.
        tops = [x for x in secs if 'data-place="top"' in x]
        afters = [x for x in secs if 'data-place="top"' not in x]
        secs = tops + afters[::-1]
        ns = names.get(page, [])
        kind = "guidelines" if page == "Pancreas/Guidelines" else "evidence"
        summary = (f"Added {kind}: " + "; ".join(ns) + ".") if ns else "Added NeoRO evidence boxes."
        write(page, summary, D, secs)

    by_page = OrderedDict()
    for page, heading in index:
        by_page.setdefault(page, []).append(heading)
    li = "".join(f"<li>{wiki(p, PAGE_LABEL.get(p, p))}: " + "; ".join(hs) + "</li>" for p, hs in by_page.items())
    write("Pancreas/Randomized",
          "Index of the randomised trials, meta-analyses and guidelines added in December 2026, with links to the pages that describe them.",
          D, [HTML("top", "<h4>Randomised evidence added in December 2026</h4><p>Newer trials, long-term reports and meta-analyses are in green boxes on these pages:</p><ul>"
                   + li + "</ul><p>Current guidelines are on the " + wiki("Pancreas/Guidelines", "Guidelines page") + "; the AJCC 8th edition is on the "
                   + wiki("Pancreas/Staging", "Staging page") + ".</p>")])

    nav = ("<p>NeoRO added newer randomised trials, long-term results, meta-analyses and current guidelines (ASTRO 2026, ESMO 2023, ASCO, JPS 2022, NICE and others) "
           "to these pages in December 2026: " + ", ".join(wiki(p, PAGE_LABEL[p]) for p in PAGE_LABEL)
           + ". An index is on the " + wiki("Pancreas/Randomized", "Level I evidence page") + ".</p>")
    write("Pancreas", "Note pointing to the pancreas pages updated in December 2026.", D, [HTML("top", nav)])

    dump_refs()
    print("UNREADABLE:")
    for m in MODULES:
        for u in m.UNREADABLE:
            print(" -", u)


if __name__ == "__main__":
    main()
