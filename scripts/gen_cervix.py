#!/usr/bin/env python3
"""NeoRO update files for the Cervix chapter (December 2026).

Merges the topic modules cervix_a_early (early stage, surgery, postoperative treatment, CIN), cervix_b_locadv
(locally advanced disease: systemic therapy with RT, hyperthermia), cervix_c_technique (external beam technique,
protons, para-aortic recurrence, staging), cervix_d_brachy (brachytherapy), cervix_e_guidelines (guideline boxes)
and cervix_f_metastatic (the NeoRO page Cervix/Recurrent_and_Metastatic, prevention, screening, RTOG results), and
writes one update file per page, plus an index on Cervix/Randomized and a note on the Cervix front page.

Every number was read at the source linked in its entry's "Read at" line on 25 December 2026. PubMed records were
read through NCBI E-utilities on GitHub Actions; their citation data are kept in data/cervix_records.json.
Run: cd scripts && python3 gen_cervix.py
"""
import re
from collections import OrderedDict

from neoro_lib import S, HTML, write, write_page, wiki
from cervix_common import D, dump_refs, dump_records
import cervix_a_early as A
import cervix_b_locadv as B
import cervix_c_technique as C
import cervix_d_brachy as Dg
import cervix_e_guidelines as E
import cervix_f_metastatic as F

MODULES = [E, B, A, C, Dg, F]     # E first, so the guideline boxes open each page
PAGE_LABEL = OrderedDict([
    ("Cervix/Overview", "Overview"), ("Cervix/Staging", "Staging"), ("Cervix/Guidelines", "Guidelines"),
    ("Cervix/Preinvasive", "Preinvasive"), ("Cervix/IA", "Stage IA"),
    ("Cervix/Early_Stage_Nonbulky", "Early stage non-bulky"), ("Cervix/Early_Stage_Bulky", "Early stage bulky"),
    ("Cervix/Locally_Advanced", "Locally advanced"), ("Cervix/Para-aortic_Recurrence", "Para-aortic recurrence"),
    ("Cervix/Radiation_Technique", "Radiation technique"), ("Cervix/Brachytherapy", "Brachytherapy"),
    ("Cervix/Protons", "Proton therapy"), ("Cervix/RTOG_Cervix", "RTOG cervix trials"),
])


def tidy(sec):
    """Entries without a comparison: drop the dangling '--'."""
    return re.sub(r"</b> --\s+(?=<)", "</b> ", sec)


def main():
    pages, names, index = OrderedDict(), OrderedDict(), []
    for m in MODULES:
        for page, place, heading, intro, entries in m.BOXES:
            if place is None:
                pages.setdefault(page, []).extend(entries)
            else:
                pages.setdefault(page, []).append(S(place, heading, entries, intro=intro))
                index.append((page, heading))
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))
    for page, secs in pages.items():
        # The builder puts each box straight after its anchor, so boxes sharing an anchor come out in reverse
        # file order; reverse them here to keep the order of the modules.
        groups = OrderedDict()
        for sec in secs:
            groups.setdefault(re.search(r'data-place="([^"]+)"', sec).group(1), []).append(sec)
        secs = [x for k, g in groups.items() for x in (g if k == "top" else reversed(g))]
        secs = [tidy(x) for x in secs]
        write(page, "Added: " + "; ".join(names[page]) + ".", D, secs)
    for m in MODULES:
        for path, title, summary, parts in getattr(m, "PAGES", []):
            write_page(path, title, summary, D, [tidy(x) for x in parts])

    RM = wiki("Cervix/Recurrent_and_Metastatic", "Recurrent and metastatic")
    by_page = OrderedDict((p, []) for p in PAGE_LABEL)
    for page, heading in index:
        by_page[page].append(heading)
    li = "".join(f"<li>{wiki(p, PAGE_LABEL[p])}: " + "; ".join(hs) + "</li>" for p, hs in by_page.items() if hs)
    write("Cervix/Randomized", "Index of the randomised trials, meta-analyses and guidelines added in December 2026, with links to the pages that describe them.", D,
          [HTML("top", "<h4>Evidence added in December 2026</h4><p>Newer trials, long-term reports and meta-analyses are in green boxes on these pages:</p><ul>" + li
                + "<li>" + RM + " (new page): systemic therapy, and pelvic RT in stage IVB</li></ul><p>Current guidelines (ESMO 2026, ESGO/ESTRO/ESP 2023, ASTRO 2020 and others) are on "
                + wiki("Cervix/Guidelines", "Cervical cancer guidelines") + ".</p>")])
    write("Cervix", "Note pointing to the cervix pages updated in December 2026 and the new page on recurrent and metastatic disease.", D,
          [HTML("top", "<p>NeoRO added newer randomised trials, long-term results, meta-analyses and current guidelines to these pages in December 2026: "
                + ", ".join(wiki(p, l) for p, l in PAGE_LABEL.items()) + ". New NeoRO page: " + RM + ". An index is on "
                + wiki("Cervix/Randomized", "Randomized evidence") + ".</p>")])
    dump_refs()
    dump_records()


if __name__ == "__main__":
    main()
