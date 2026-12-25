#!/usr/bin/env python3
"""NeoRO update files for the uterine chapters: Uterus, Endometrium (13 subpages) and Uterine Sarcoma (December 2026).

Merges the topic modules uterus_a_early (adjuvant treatment of early and high-risk disease, EBRT technique),
uterus_b_advanced (stage III-IV and recurrent disease, systemic therapy), uterus_c_surgery (surgery, nodes,
molecular classes, staging), uterus_d_brachy (brachytherapy, definitive RT, recurrence, serous, clear cell,
toxicity), uterus_e_guidelines (guideline boxes) and uterus_f_sarcoma (uterine sarcoma and carcinosarcoma),
writes one update file per page, an index on Endometrium/Randomized, pointers on the parent, GOG and RTOG
pages, and a box listing figures in the original text that differ from their source.

Every number was read at the source linked in its entry's "Read at" line on 25 December 2026
(notes: /mnt/project-files/neoro-notes/uterus/).
Run: cd scripts && python3 gen_uterus.py
"""
import re
from collections import OrderedDict

from neoro_lib import S, HTML, write, wiki, a
from uterus_common import D, dump_refs
import uterus_a_early as A
import uterus_b_advanced as B
import uterus_c_surgery as C
import uterus_d_brachy as Db
import uterus_e_guidelines as Eg
import uterus_f_sarcoma as F

MODULES = [A, B, C, Db, Eg, F]

PAGE_LABEL = OrderedDict([
    ("Endometrium/Overview", "Overview"),
    ("Endometrium/Staging", "Staging"),
    ("Endometrium/Early_Stage", "Early Stage"),
    ("Endometrium/Locally_Advanced_Stage", "Locally Advanced Stage"),
    ("Endometrium/Definitive_RT", "Definitive RT"),
    ("Endometrium/Brachytherapy", "Brachytherapy"),
    ("Endometrium/Recurrence", "Recurrence"),
    ("Endometrium/UPSC", "Serous carcinoma"),
    ("Endometrium/Clear_Cell", "Clear cell carcinoma"),
    ("Endometrium/Guidelines", "Guidelines"),
    ("Uterine_Sarcoma/Overview", "Uterine sarcoma overview"),
    ("Uterine_Sarcoma/Leiomyosarcoma", "Leiomyosarcoma"),
    ("Uterine_Sarcoma/Staging", "Uterine sarcoma staging"),
])


def L(page):
    return wiki(page, PAGE_LABEL.get(page, page))


# Figures in the original text that differ from the paper they cite. The original text is left as it is.
CORR = OrderedDict([
    ("Endometrium/Early_Stage", [
        "Hogberg 2010 (NSGO-EC-9501/EORTC 55991 plus MaNGO ILIADE-III), pooled 5-year results, RT vs RT plus chemotherapy: the text gives PFS 72% vs 80%, cancer-specific survival 82% vs 89% and OS 79% vs 84%. Table 3 of the paper gives PFS 69% vs 78%, cancer-specific survival 78% vs 87% and OS 75% vs 82%. "
        "For the EORTC trial alone the text gives PFS 76% vs 85% and OS in endometrioid tumours 69% vs 80%; the paper gives 72% vs 79% and 75% vs 86%. Source: "
        + a("https://core.ac.uk/download/83752702.pdf", "full paper, Table 3") + ".",
    ]),
    ("Endometrium/Locally_Advanced_Stage", [
        "GOG 122: the text gives 388 patients and stage-adjusted 5-year OS 42% vs 52%. The abstract gives 422 patients entered and 396 assessable, and OS 42% vs 55%. Source: "
        + a("https://europepmc.org/article/MED/16330675", "Europe PMC abstract") + ".",
        "Italian trial (Maggi 2006): the dates are printed as 1990-1007; enrolment ran from 1990 to 1997. Source: "
        + a("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2360651/", "PMC full text") + ".",
    ]),
    ("Endometrium/Randomized", [
        "GOG 122, grade 3-4 toxicity: the text gives cardiac 15% vs 0% and neurologic 7% vs 1% in the order RT vs chemotherapy. The arms are swapped for these two items: this toxicity was in the doxorubicin/cisplatin arm. Source: "
        + a("https://pmc.ncbi.nlm.nih.gov/articles/mid/EMS57246/table/T7", "GOG-122 toxicity table (PMC)") + ".",
        "PORTEC-1, survival after relapse (2003): the text gives 65% at 3 years after distant relapse; the abstract gives 14%. The 65% is the 5-year survival after vaginal relapse in the control group. Source: "
        + a("https://repub.eur.nl/pub/74006", "Erasmus University abstract") + ".",
    ]),
])
GOG238 = ("GOG 238: the text gives PFS 63% (RT) vs 57% (chemoradiotherapy). These are close to the crude shares of patients without progression at the time of analysis (27 of 74 and 35 of 82 progressed). "
          "The paper's 3-year PFS is 73% vs 62%, HR 1.25 (95% CI 0.75-2.07). Source: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11681946/", "PMC full text") + ".")
CORR["Endometrium/Recurrence"] = [GOG238]
CORR["Endometrium/Randomized"].append(GOG238)
for m in MODULES:
    for page, items in getattr(m, "CORRECTIONS", {}).items():
        CORR.setdefault(page, []).extend(items)


def corr_box(items):
    return HTML("top", "<h4>Points in the original text that differ from their source</h4><p>The original wikibook text is left as it is. "
                "Checked on 25 December 2026:</p><ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")


def main():
    pages, names, index = OrderedDict(), OrderedDict(), OrderedDict()
    for m in MODULES:
        for page, place, heading, intro, entries in m.BOXES:
            if place is None:
                pages.setdefault(page, []).extend(entries)
            else:
                pages.setdefault(page, []).append(S(place, heading, entries, intro=intro or ""))
                if entries and heading:
                    index.setdefault(page, []).append(heading)
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))

    for page, items in CORR.items():
        if page != "Endometrium/Randomized":
            pages.setdefault(page, []).append(corr_box(items))

    for page, secs in pages.items():
        # build_site.py inserts each box straight after its anchor, so boxes sharing an anchor appear in
        # reverse file order; reverse them here so they read in the order the modules give ("top" keeps order).
        groups = OrderedDict()
        for sec in secs:
            groups.setdefault(re.search(r'data-place="([^"]+)"', sec).group(1), []).append(sec)
        out = []
        for place, g in groups.items():
            out.extend(g if place == "top" else reversed(g))
        # A citation whose links are still being looked up leaves ". ." behind: tidy it.
        out = [re.sub(r"\.\s+\.(?=\s|<)", ".", x) for x in out]
        ns = names.get(page, [])
        write(page, ("Added evidence: " + "; ".join(ns) + ".") if ns else "Added NeoRO evidence boxes.", D, out)

    order = [p for p in PAGE_LABEL if p in index]
    li = "".join(f"<li>{L(p)}: " + "; ".join(index[p]) + "</li>" for p in order)
    write("Endometrium/Randomized",
          "Index of the randomised trials, meta-analyses and guidelines added to the uterine pages in December 2026, and figures in the original text that differ from their source.",
          D, [HTML("top", "<h4>Evidence added in December 2026</h4><p>Newer trials, long-term reports and meta-analyses are in green boxes on these pages:</p><ul>"
                   + li + "</ul><p>Current guidelines are in orange boxes on the " + wiki("Endometrium/Guidelines", "Guidelines page") + ".</p>"),
              corr_box(CORR["Endometrium/Randomized"])])

    endo = ", ".join(L(p) for p in PAGE_LABEL if p in pages and p.startswith("Endometrium"))
    sarc = ", ".join(L(p) for p in PAGE_LABEL if p in pages and p.startswith("Uterine_Sarcoma"))
    idx = wiki("Endometrium/Randomized", "Randomized Evidence page")
    endo_nav = ("<p>NeoRO added newer randomised trials, long-term results, meta-analyses and current guidelines to these endometrial cancer pages in December 2026: "
                + endo + ". An index is on the " + idx + ".</p>")
    sarc_nav = "<p>Uterine sarcoma pages updated in December 2026: " + sarc + ".</p>" if sarc else ""
    write("Endometrium", "Note pointing to the endometrial cancer pages updated in December 2026.", D, [HTML("top", endo_nav)])
    write("Uterus", "Note pointing to the endometrial cancer and uterine sarcoma pages updated in December 2026.", D, [HTML("top", endo_nav + sarc_nav)])
    if sarc:
        write("Uterine_Sarcoma", "Note pointing to the uterine sarcoma pages updated in December 2026.", D, [HTML("top", sarc_nav)])

    early, adv, rec = (wiki("Endometrium/" + p, t) for p, t in (
        ("Early_Stage", "Early Stage"), ("Locally_Advanced_Stage", "Locally Advanced Stage"), ("Recurrence", "Recurrence")))
    write("Endometrium/GOG_Endometrium", "Where the results of GOG and NRG endometrial trials listed as open or without a publication are now described.", D, [HTML("top",
          "<h4>Results since this list was made</h4><p>The lists below date from about 2010 and are kept as they were. Trials shown there as open or without a publication that have since reported:</p><ul>"
          f"<li><b>GOG-0249</b> (pelvic RT vs vaginal brachytherapy plus chemotherapy): {early}.</li>"
          f"<li><b>GOG-0258</b> (chemoradiotherapy vs chemotherapy, stage III-IVA): {adv}.</li>"
          f"<li><b>GOG-0184</b> (chemotherapy after RT with or without paclitaxel): {adv}.</li>"
          f"<li><b>GOG-0238</b> (RT with or without cisplatin for recurrence): {rec}.</li>"
          f"<li><b>GOG-0209, GOG-0177 and GOG-0163</b> (first-line chemotherapy): {rec}.</li>"
          f"</ul><p>Newer NRG trials: NRG-GY018 on {rec}, NRG-GY020 on {early}.</p>")])
    write("Endometrium/RTOG_Endometrium", "Where the results of later RTOG and NRG endometrial trials are described.", D, [HTML("top",
          "<h4>Later RTOG and NRG trials</h4><p>The lists below are kept as they were. Later trials with an RTOG or NRG number are described elsewhere:</p><ul>"
          f"<li><b>NRG-RTOG 1203 (TIME-C)</b> (IMRT vs 3D pelvic RT): {early}.</li>"
          f"<li><b>NRG-GY020</b> (RT with or without pembrolizumab, MMR-deficient early stage): {early}.</li></ul>")])

    dump_refs()
    for k in ("UNREADABLE", "NO_RESULTS"):
        print(k)
        for m in MODULES:
            for u in getattr(m, k, []):
                print(" -", u)


if __name__ == "__main__":
    main()
