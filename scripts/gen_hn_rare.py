#!/usr/bin/env python3
"""NeoRO update files for salivary gland, sinonasal, thyroid, ear, temporal bone, mucosal melanoma, esthesioneuroblastoma
and ameloblastoma (December 2026).

Merges the topic modules hn_rare_salivary (salivary cancer other than adenoid cystic), hn_rare_acc (adenoid cystic carcinoma,
particles, salivary staging and guidelines), hn_rare_sinonasal, hn_rare_thyroid_rai (radioiodine, workup, staging, guidelines),
hn_rare_thyroid_ebrt (external beam RT, systemic treatment, surgery, oncocytic carcinoma), hn_rare_anaplastic and hn_rare_other,
and writes one update file per page with a "What's new" box, plus pointers on the Sinonasal and Thyroid index pages.
The boxes that hn_rare_anaplastic holds for Thyroid/Medullary are added by gen_neuroendocrine.py, which writes that page.

Every number was read on 26 December 2026 at the source in its entry's "Read at" line.
Run: python3 scripts/gen_hn_rare.py (and gen_neuroendocrine.py), then python3 scripts/build_site.py.
"""
import re
from collections import OrderedDict

from neoro_lib import HTML, write, wiki
from hn_rare_common import D
import hn_rare_acc
import hn_rare_anaplastic
import hn_rare_other
import hn_rare_salivary
import hn_rare_sinonasal
import hn_rare_thyroid_ebrt
import hn_rare_thyroid_rai

# order matters where two modules write to one heading: guidelines and radiotherapy first
MODULES = [hn_rare_acc, hn_rare_salivary, hn_rare_sinonasal, hn_rare_thyroid_rai, hn_rare_thyroid_ebrt, hn_rare_anaplastic, hn_rare_other]
MTC = "Thyroid/Medullary"
JUMP_FROM = 12   # pages with at least this many boxes get a list of links to them

L = OrderedDict([
    ("Head_&_Neck/Sinonasal/Overview", "Overview"), ("Head_&_Neck/Sinonasal/Staging", "Staging"),
    ("Head_&_Neck/Sinonasal/Nasal_cavity", "Nasal cavity and vestibule"), ("Head_&_Neck/Sinonasal/Maxillary_sinus", "Maxillary sinus"),
    ("Head_&_Neck/Sinonasal/Ethmoid_sinuses", "Ethmoid sinuses"),
    ("Thyroid/Guidelines", "Official guidelines"), ("Thyroid/Workup", "Workup"), ("Thyroid/Staging", "Staging"),
    ("Thyroid/Papillary_and_follicular", "Papillary and follicular"), ("Thyroid/Hurthle_cell", "Hurthle cell (oncocytic)"),
    ("Thyroid/Anaplastic", "Anaplastic"), (MTC, "Medullary"),
])


def place_of(sec):
    return re.search(r'data-place="([^"]+)"', sec).group(1)


def heading_of(sec):
    m = re.search(r"<h[34][^>]*>(.*?)</h[34]>", sec) or re.search(r'data-label="([^"]+)"', sec)
    return re.sub("<[^>]+>", "", m.group(1)) if m else ""


def by_place(secs, page):
    """Group boxes by the order of their headings on the page; the acc boxes come first at Treatment, the general ones elsewhere."""
    groups = OrderedDict()
    for s in secs:
        groups.setdefault(place_of(s), []).append(s)
    return groups


def main():
    pages, names, news = OrderedDict(), OrderedDict(), OrderedDict()
    for m in MODULES:
        for page, sec in m.BOXES:
            if page != MTC:
                pages.setdefault(page, []).append(sec)
        for attr, d in (("NAMES", names), ("NEWS", news)):
            for page, ns in getattr(m, attr, {}).items():
                d.setdefault(page, []).extend(n for n in ns if n not in d.get(page, []))

    for page, secs in pages.items():
        groups = by_place(secs, page)
        top = groups.pop("top", [])
        raw = open(f"{hn_rare_acc.__file__.rsplit('/scripts/', 1)[0]}/original/html/{page}.html", encoding="utf-8").read()
        places = sorted(groups, key=lambda k: raw.find(f'id="{k[6:]}"'))
        reading = [s for p in places for s in groups[p]]
        jump = ""
        if len(reading) + len(top) >= JUMP_FROM:
            links = []
            for i, s in enumerate(reading):
                h = heading_of(s)
                if h and not h.startswith("Check"):
                    new = re.sub(r"(<section\b[^>]*>\n?)", rf'\g<1><span id="neoro-{i}"></span>', s, count=1)
                    groups[place_of(s)][groups[place_of(s)].index(s)] = new
                    links.append(f'<a href="#neoro-{i}">{h}</a>')
            jump = "<p><b>Added boxes on this page:</b> " + " | ".join(links) + "</p>"
        head = HTML("top", "<h3>What's new on this page (December 2026)</h3><ul>" + "".join(f"<li>{x}</li>" for x in news.get(page, []))
                    + "</ul>" + jump)
        # build_site.py puts each box straight after its heading, so boxes that share one are written in reverse
        out = [head] + top + [s for p in places for s in reversed(groups[p])]
        write(page, "Added: " + "; ".join(names.get(page, [])), D, out)

    def pointer(prefix, intro, extra=""):
        rows = "".join(f"<li><b>{wiki(p, t)}</b>: " + re.sub(r"</?b>", "", " ".join(x if x.endswith(".") else x + "." for x in news[p][:2])) + "</li>"
                       for p, t in L.items() if p.startswith(prefix) and p in news)
        return HTML("top", f"<h3>NeoRO updates in this section (December 2026)</h3><p>{intro}</p><ul>{rows}</ul>{extra}")

    write("Head_&_Neck/Sinonasal", "Sinonasal section: list of the pages updated in December 2026", D, [pointer(
        "Head_&_Neck/Sinonasal/", "Trials, meta-analyses, series and guidelines have been added to these pages; the first findings of each:",
        "<p>Related pages updated at the same time: " + wiki("Esthesioneuroblastoma", "Esthesioneuroblastoma") + ", "
        + wiki("Melanoma/Mucosal", "Mucosal melanoma") + ", " + wiki("Head_&_Neck/Salivary_gland", "Salivary gland (adenoid cystic carcinoma)") + ".</p>")])
    write("Thyroid", "Thyroid section: list of the pages updated in December 2026", D, [pointer(
        "Thyroid/", "Trials, meta-analyses, series and guidelines have been added to these pages; the first findings of each:")])


if __name__ == "__main__":
    main()
