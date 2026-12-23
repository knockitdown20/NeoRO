#!/usr/bin/env python3
"""NeoRO update files for the Rectum chapter (December 2026).

Merges the topic modules rectum_a_schedules (RT schedules, preop vs postop, interval, side effects),
rectum_b_tnt (TNT, neoadjuvant chemotherapy, oxaliplatin, adjuvant chemotherapy), rectum_c_organ
(organ preservation, boosts, local excision, immunotherapy), rectum_d_surgery (lateral nodes, surgical
technique trials, IORT, reirradiation, adjuvant RT, RT technique, late effects) and rectum_e_guidelines
(guideline boxes, AJCC Version 9), and writes one update file per page, plus an index on
Rectum/Randomized and a summary box on Rectum/Review and the Rectum parent page.

Every number was read at the source linked in its entry's "Read at" line during the
23 December 2026 research session (notes: /home/claude/notes/rectum_*.md).
Run: cd scripts && python3 gen_rectum.py
"""
from collections import OrderedDict

from neoro_lib import S, HTML, write, wiki
from rectum_common import D, dump_refs
import rectum_a_schedules as A
import rectum_b_tnt as B
import rectum_c_organ as C
import rectum_d_surgery as Dm
import rectum_e_guidelines as E

MODULES = [A, B, C, Dm, E]

PAGE_LABEL = {
    "Rectum/Neoadjuvant_RT": "Neoadjuvant therapy page",
    "Rectum/Overview": "Overview page",
    "Rectum/Adjuvant_RT": "Adjuvant therapy page",
    "Rectum/RT_Salvage": "Recurrence and reirradiation page",
    "Rectum/Guidelines": "Guidelines page",
    "Rectum/Staging": "Staging page",
}


def main():
    pages = OrderedDict()   # page -> list of sections
    names = OrderedDict()   # page -> list of trial names
    index = []              # (page, heading, [names])
    for m in MODULES:
        for page, place, heading, intro, entries in m.BOXES:
            if place is None:
                pages.setdefault(page, []).extend(entries)
            else:
                pages.setdefault(page, []).append(S(place, heading, entries, intro=intro))
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))
        for page, place, heading, intro, entries in m.BOXES:
            if place is not None and entries:
                index.append((page, heading))

    for page, secs in pages.items():
        ns = names.get(page, [])
        kind = "guidelines" if page == "Rectum/Guidelines" else "evidence"
        summary = (f"Added {kind}: " + "; ".join(ns) + ".") if ns else "Added NeoRO evidence boxes."
        write(page, summary, D, secs)

    # Index on Rectum/Randomized
    by_page = OrderedDict()
    for page, heading in index:
        by_page.setdefault(page, []).append(heading)
    li = "".join(
        f"<li>{wiki(p, PAGE_LABEL.get(p, p))}: " + "; ".join(hs) + "</li>" for p, hs in by_page.items())
    write("Rectum/Randomized",
          "Index of the randomised trials, meta-analyses and guidelines added in December 2026, with links to the pages that describe them.",
          D, [HTML("top", "<h4>Randomised evidence added in December 2026</h4><p>Newer trials and long-term reports are in green boxes on these pages:</p><ul>"
                   + li + "</ul><p>Current guidelines are on the " + wiki("Rectum/Guidelines", "Guidelines page") + ".</p>")])

    nav = ("<p>NeoRO added newer randomised trials, long-term results, meta-analyses and current guidelines (ESMO 2025, ASCO 2024, ASTRO 2025 and others) "
           "to these pages in December 2026: " + ", ".join(wiki(p, PAGE_LABEL[p]) for p in by_page if p in PAGE_LABEL)
           + ". An index is on the " + wiki("Rectum/Randomized", "Randomized Evidence page") + ".</p>")
    write("Rectum", "Note pointing to the rectal pages updated in December 2026.", D, [HTML("top", nav)])

    dump_refs()
    print("UNREADABLE:")
    for m in MODULES:
        for u in m.UNREADABLE:
            print(" -", u)


if __name__ == "__main__":
    main()
