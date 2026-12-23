#!/usr/bin/env python3
"""NeoRO update files for the Anal canal chapter (December 2026).

Merges the topic modules anal_a_crt (RT vs chemoradiation, chemotherapy trials, secondary analyses, reviews),
anal_b_rt (RT dose trials, treatment time, inguinal volumes, brachytherapy boost, planning guidance), anal_c_adv
(advanced disease, HIV, prevention) and anal_d_guidelines (guideline boxes, AJCC Version 9), and writes one update
file per page, plus an index on Anal_canal/Randomized and notes on Anal_canal/Review and the Anal_canal parent page.

Every number was read at the source linked in its entry's "Read at" line during the 23 December 2026 research
session (notes: /mnt/project-files/neoro-notes/anal/anal_*.md).
Run: cd scripts && python3 gen_anal.py
"""
import re
from collections import OrderedDict

from neoro_lib import S, HTML, write, wiki
from anal_common import D, dump_refs
import anal_a_crt as A
import anal_b_rt as B
import anal_c_adv as C
import anal_d_guidelines as Dg

MODULES = [A, B, C, Dg]

PAGE_LABEL = {
    "Anal_canal/Randomized": "Randomized Evidence page",
    "Anal_canal/RT_Technique": "RT Technique page",
    "Anal_canal/Overview": "Overview page",
    "Anal_canal/Guidelines": "Guidelines page",
    "Anal_canal/Staging": "Staging page",
}
PLACE = re.compile(r'<section data-place="([^"]+)"')


def ordered(secs):
    """The builder inserts each box straight after its heading, so boxes sharing one heading would appear in
    reverse order. Reverse each group of 'after:' boxes here so that they read in the order written."""
    groups = OrderedDict()
    for s in secs:
        groups.setdefault(PLACE.search(s).group(1), []).append(s)
    out = []
    for place, ss in groups.items():
        out.extend(ss if place == "top" else list(reversed(ss)))
    return out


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

    # index at the top of Anal_canal/Randomized
    by_page = OrderedDict()
    for page, heading in index:
        by_page.setdefault(page, []).append(heading)
    li = "".join(f"<li>{wiki(p, PAGE_LABEL.get(p, p))}: " + "; ".join(hs) + "</li>" for p, hs in by_page.items())
    pages.setdefault("Anal_canal/Randomized", []).insert(0, HTML("top",
        "<h4>Randomised evidence added in December 2026</h4><p>Newer trials, long-term results, meta-analyses and reviews are in green boxes on these pages:</p><ul>"
        + li + "</ul><p>Current guidelines are on the " + wiki("Anal_canal/Guidelines", "Guidelines page") + ".</p>"))

    for page, secs in pages.items():
        ns = names.get(page, [])
        kind = "guidelines" if page == "Anal_canal/Guidelines" else "evidence"
        summary = (f"Added {kind}: " + "; ".join(ns) + ".") if ns else "Added NeoRO evidence boxes."
        if page == "Anal_canal/Randomized":
            summary += " Index of the anal canal additions at the top."
        write(page, summary, D, ordered(secs))

    nav = ("<p>NeoRO added newer randomised trials (including the PLATO dose trials and POD1UM-303), long-term results, meta-analyses, prevention trials (ANCHOR) "
           "and current guidelines (ESMO 2021, ASTRO 2025, ASCO 2024 and others) to these pages in December 2026: "
           + ", ".join(wiki(p, PAGE_LABEL[p]) for p in PAGE_LABEL if p in pages)
           + ". An index is on the " + wiki("Anal_canal/Randomized", "Randomized Evidence page") + ".</p>")
    write("Anal_canal", "Note pointing to the anal canal pages updated in December 2026.", D, [HTML("top", nav)])
    write("Anal_canal/Review", "Note pointing to the newer evidence added to the anal canal pages in December 2026.", D,
          [HTML("top", "<h4>Newer evidence (December 2026)</h4>" + nav
                + "<p>In brief, from the sources read: 5-FU with mitomycin remains the standard with RT (RTOG 98-11 long-term, ACT II); "
                  "reduced-dose chemoradiation for small node-negative tumours met its 3-year endpoint in PLATO-ACT4 (congress report), "
                  "while dose escalation in PLATO-ACT5 did not improve early response; complete response is best judged at 26 weeks (ACT II); "
                  "carboplatin-paclitaxel with retifanlimab improved progression-free survival in advanced disease (POD1UM-303); "
                  "and treating anal HSIL lowered the risk of anal cancer in people with HIV (ANCHOR). Details and figures are on the pages above.</p>")])

    dump_refs()
    print("UNREADABLE:")
    for m in MODULES:
        for u in m.UNREADABLE:
            print(" -", u)


if __name__ == "__main__":
    main()
