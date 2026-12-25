#!/usr/bin/env python3
"""NeoRO update files for the vulva, vagina, ovary and fallopian tube chapters and the GYN front page (December 2026).

Merges the topic modules vvo_a_vulva (vulva evidence), vvo_b_vagina (vagina evidence, vulva and vagina staging and
guidelines, gestational trophoblastic disease), vvo_c_ovary_first (ovary: first-line surgery and systemic therapy),
vvo_d_ovary_parp_io (ovary: PARP inhibitors, immunotherapy), vvo_e_ovary_recurrent (ovary: recurrent disease) and
vvo_f_ovary_rt (ovary: radiotherapy, screening, granulosa cell tumour, staging, guidelines; fallopian tube), and writes
one update file per page plus notes on the Vagina and Ovary index pages.

Every number was read at the source linked in its entry's "Read at" line during the 25-26 December 2026 research session.
Boxes that need order on one heading: the builder puts each box straight after its anchor, so boxes sharing an anchor
are written in reverse here and read in the order the modules give.
Run: cd scripts && python3 gen_vvo.py
"""
import re
from collections import OrderedDict

from neoro_lib import S, HTML, write, wiki
from vvo_common import D, dump_refs
import vvo_a_vulva as A
import vvo_b_vagina as B
import vvo_c_ovary_first as C
import vvo_d_ovary_parp_io as Dp
import vvo_e_ovary_recurrent as Er
import vvo_f_ovary_rt as F

MODULES = [A, B, F, C, Dp, Er]
LABEL = {
    "Vulva": "Vulva", "Vulva/Guidelines": "Vulva guidelines",
    "Vagina/Staging": "Staging", "Vagina/Guidelines": "Official guidelines", "Vagina/Overview": "Overview",
    "Vagina/Treatment": "Treatment", "Ovary/Guidelines": "Official guidelines", "Ovary/Staging": "Staging",
    "Ovary/Overview": "Overview", "Ovary/Epithelial_ovarian": "Epithelial ovarian cancer",
    "Ovary/Granulosa_Cell_Tumor": "Granulosa cell tumour", "Fallopian_tube": "Fallopian tube",
}


def place_of(sec):
    m = re.search(r'data-place="([^"]+)"', sec)
    return m.group(1) if m else ""


def heading_of(sec):
    m = re.search(r"<h[34][^>]*>(.*?)</h[34]>", sec) or re.search(r'data-label="([^"]+)"', sec)
    return re.sub(r"\s*\(added December 2026\)", "", re.sub("<[^>]+>", "", m.group(1))) if m else ""


def main():
    pages, names = OrderedDict(), OrderedDict()
    for m in MODULES:
        for page, place, heading, intro, entries in m.BOXES:
            secs = entries if place is None else [S(place, heading, entries, intro=intro)]
            pages.setdefault(page, []).extend(secs)
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))

    heads = {p: [h for h in map(heading_of, secs) if h] for p, secs in pages.items()}

    def index(prefix, title):
        rows = "".join(f"<li>{wiki(p, LABEL[p])}: " + "; ".join(heads[p]) + "</li>"
                       for p in sorted(pages, key=lambda x: list(LABEL).index(x) if x in LABEL else 99) if p.startswith(prefix))
        return HTML("top", f"<h4>{title}</h4><p>Randomised trials, meta-analyses, staging and current guidelines are in marked boxes on these pages:</p><ul>{rows}</ul>")

    pages["Vagina"] = [index("Vagina/", "Updated in December 2026")]
    pages["Ovary"] = [index("Ovary/", "Updated in December 2026").replace(
        "</ul>\n</section>", f"</ul><p>Ovarian germ cell tumours are covered on {wiki('Germ_cell', 'Germ cell tumours')} and "
        f"{wiki('Germ_cell/Guidelines', 'its guidelines page')}; tubal cancer on {wiki('Fallopian_tube', 'Fallopian tube')}.</p>\n</section>")]

    pages["GYN"].insert(0, HTML("top", "<h4>Updated in December 2026</h4><p>All chapters of this section have new boxes with trials, meta-analyses, staging and guidelines: "
        + ", ".join([wiki("Vulva", "Vulva"), wiki("Vagina", "Vagina"), wiki("Cervix", "Cervix"), wiki("Endometrium", "Endometrial carcinoma"), wiki("Uterine_Sarcoma", "Uterine sarcomas"),
                     wiki("Fallopian_tube", "Fallopian tube"), wiki("Ovary", "Ovary")]) + ". Gestational trophoblastic disease, which has no page in the wikibook, is covered below.</p>"))

    # Epithelial page: jump list at the top, radiotherapy first
    eoc = pages["Ovary/Epithelial_ovarian"]
    links = []
    for i, sec in enumerate(eoc):
        h = heading_of(sec)
        if "<h4>" in sec and "(added December 2026)" in sec:
            eoc[i] = sec.replace("<h4>", f'<h4 id="neoro-{i}">', 1)
            links.append(f'<li><a href="#neoro-{i}">{h}</a></li>')
    eoc.insert(0, HTML("top", "<h4>Updated in December 2026</h4><p>Added boxes on this page, radiotherapy first:</p><ul>" + "".join(links) + "</ul>"))

    for page, secs in pages.items():
        groups = OrderedDict()
        for sec in secs:
            groups.setdefault(place_of(sec), []).append(sec)
        secs = [x for k, g in groups.items() for x in (g if k == "top" else reversed(g))]
        ns = names.get(page, [])
        summary = ("Added evidence: " + "; ".join(ns) + ".") if ns else "Links to the updated pages of this chapter."
        write(page, summary, D, secs)
    dump_refs()


if __name__ == "__main__":
    main()
