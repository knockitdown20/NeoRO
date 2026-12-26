#!/usr/bin/env python3
"""NeoRO update files for the nasopharynx pages, Head_&_Neck/Nasopharynx and its five subpages (December 2026).

Merges the topic modules npc_a_concurrent (chemoradiotherapy), npc_b_sequence (induction and adjuvant chemotherapy),
npc_c_io_metastatic (PD-1 inhibitors, metastatic disease), npc_d_rt (radiotherapy technique), npc_e_early_recurrent
(stage I-II, recurrence), npc_f_overview (epidemiology, screening, staging, guidelines) and npc_g_toxicity (side
effects). Each page gets a summary box with links to its boxes and, where needed, a box listing points in the original
text that differ from their source. The original text is left as it is.

The numbers were read on 26 December 2026 in PubMed records and open-access full texts (hn_npc_pubmed.py, run by
.github/workflows/hn_npc_pubmed.yml) and on the pages linked in each entry's "Read at" line.
Run: cd scripts && python3 gen_hn_npc.py
"""
import re
from collections import OrderedDict

from neoro_lib import HTML, write, wiki, a
from npc_common import D, NAS, OV, STG, EARLY, ADV, HO, dump_refs
import npc_a_concurrent as A
import npc_b_sequence as B
import npc_c_io_metastatic as C
import npc_d_rt as Dr
import npc_e_early_recurrent as Er
import npc_f_overview as F
import npc_g_toxicity as Gt

# Under a shared heading the boxes read in this order of modules.
MODULES = [F, A, B, C, Dr, Er, Gt]
FIRST = {"Concurrent_RT_with_biologics": C}   # PD-1 inhibitors before anti-EGFR antibodies
LABEL = OrderedDict([(OV, "Overview"), (STG, "Staging"), (EARLY, "Early Stage"), (ADV, "Advanced Stage"), (HO, "Ho's Technique")])


def L(page):
    return wiki(page, LABEL[page])


def pm(p):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{p}/", "PubMed")


NEWS = {
    OV: [
        "<b>Screening:</b> in a cluster-randomised trial in southern China, EBV antibody screening lowered NPC mortality (rate ratio 0.70, 95% CI 0.49-0.997) although only 30% took part.",
        "<b>Smoking:</b> individual data of 334,935 men show a higher risk in ever smokers (HR 1.32, 95% CI 1.07-1.63).",
        "<b>EBV DNA:</b> detectable plasma EBV DNA after radiotherapy is the strongest single prognostic marker.",
        "<b>Guidelines:</b> CSCO-ASCO 2026, ESMO-EURACAN 2021 with its 2023 update, SEOM-TTCC 2025 and others, in orange boxes under Treatment Overview.",
    ],
    STG: [
        "<b>Version 9 (2025) replaces the 8th edition.</b> Without distant metastasis there are only stages I-III: T4 or N3 is now stage III (was IVA), T3 or N2 is stage II, T1-2N1 is IB and T1-2N0 is IA.",
        "<b>N3</b> now includes advanced extranodal extension. <b>M1</b> is split by the number of metastases: up to 3 or more than 3.",
        "<b>When reading a paper,</b> check the edition first: the same patient can be stage III, IVA or IVB.",
    ],
    EARLY: [
        "<b>Stage II and T3N0:</b> IMRT alone was not inferior to IMRT with cisplatin in low-risk disease (3-year failure-free survival 90.5% vs 91.9%), with fewer grade 3-4 adverse events (17% vs 46%). The survival gain from concurrent cisplatin in stage II comes from the two-dimensional era.",
        "<b>IMRT</b> improved local control and survival over 2D radiotherapy in a randomised trial, and the saliva benefit lasts 15 years.",
        "<b>Side effects:</b> a table of dose limits read in NPC series and trials, and the randomised trials on mucositis, hearing, brain necrosis, nutrition and more.",
    ],
    ADV: [
        "<b>Induction chemotherapy</b> now improves overall survival in phase III trials: gemcitabine-cisplatin 87.9% vs 78.8% at 5 years (HR 0.51, 95% CI 0.34-0.78), and four cycles of docetaxel-cisplatin in N2-3 disease 90.3% vs 82.6% (HR 0.38, 0.18-0.82). The introduction of the original text predates this.",
        "<b>Metronomic capecitabine</b> for one year after chemoradiotherapy improved overall survival (HR 0.53, 95% CI 0.31-0.91).",
        "<b>PD-1 inhibitors</b> improved 3-year event- or progression-free survival in three phase III trials (HR 0.51-0.59), without an overall survival benefit so far. With toripalimab throughout, leaving out concurrent cisplatin was non-inferior.",
        "<b>Smaller volumes:</b> phase III trials support upper-neck radiotherapy in N0-1, sparing of the medial retropharyngeal nodes, and planning on the tumour left after induction chemotherapy.",
        "<b>Recurrence:</b> endoscopic surgery gave better survival than IMRT in resectable disease (3-year OS 85.8% vs 68.0%), and twice-daily small fractions better survival than standard fractions in advanced recurrence (74.6% vs 55.0%), with fewer fatal late complications.",
        "<b>De novo metastatic disease:</b> the benefit of locoregional radiotherapy rests on one trial from before the PD-1 era; randomised results with PD-1 inhibitors are awaited.",
    ],
}

# Figures or statements in the original text that differ from their source, or that later evidence has overtaken.
CORR = OrderedDict([
    (OV, [
        "Epidemiology: smoking \"doesn't have a clear association\" with NPC. Individual data of 334,935 men show HR 1.32 (95% CI 1.07-1.63) for ever smokers. " + pm(33787881),
        "Retropharyngeal lymph nodes: \"not clear whether these are staged as N0 or N1\". They have been N1 since the 7th edition (2009), as the Staging page says.",
        "Response to treatment: \"high incidence of local failure\". In an IMRT series local recurrence at 5 years was 9.0% and distant metastasis 17.2%. " + pm(35223448),
        "Treatment overview: whether chemotherapy beyond concurrent treatment helps in stage III-IV is called unclear. Induction chemotherapy is now recommended (see the guideline boxes).",
        "Spread: the foramen lacerum is named as the route to the cavernous sinus. On MRI the foramen ovale was the commonest single route (26.4%). " + pm(19251378),
    ]),
    (EARLY, [
        "Chinese Stage II Trial (Chen QY 2011): 5-year PFS is given as 88% vs 79%; the abstract says 87.9% vs 77.8%. " + pm(22056739),
    ]),
    (ADV, [
        "Introduction: \"induction chemotherapy is currently not indicated\" and \"no benefit\" from adjuvant chemotherapy no longer hold (MAC-NPC 2023 and the trials below). " + pm(37269842),
        "Queen Mary Hospital trial (Kwong 2004; listed twice): arm 4 was concurrent chemoradiotherapy plus adjuvant chemotherapy, not \"adjuvant RT\". " + pm(15226332),
        "NPC-9901: arm 2 also had adjuvant cisplatin 80 mg/m2 and fluorouracil for 3 cycles. " + pm(16192584),
        "NPC-9902: late toxicity is given as 17% with conventional RT and 32% with accelerated RT plus chemotherapy; the abstract gives 14% and 34% at 3 years (p=0.05). " + pm(16904519),
        "Prince of Wales/Queen Elizabeth trial, 5-year OS: called a trend (p=0.07). The abstract adds an adjusted HR of 0.71 with p=0.049. " + pm(15812080),
        "Pooled AOCOA/Guangzhou data (Chua 2005): \"5-year DFS 63% vs 58%\" is disease-specific survival (63.5% vs 58.1%). Relapse-free survival was 50.9% vs 42.7% (p=0.014). " + pm(15657403),
        "AOCOA (Chua 1998): 334 patients were randomised; 286 is the number evaluable. " + pm(9840526),
        "Guangzhou (Ma 2001): 82% vs 74% is freedom from local recurrence (p=0.04), not locoregional control (p=0.05). " + pm(11230478),
        "Taiwan adjuvant trial (Chi 2002): OS is given as 60% vs 50% and RFS as 54% vs 54%; the abstract says 60.5% vs 54.5% and 49.5% vs 54.4%. " + pm(11955734),
        "RTOG 0225: \"2-year PFS 93%\" is the local progression-free rate (92.6%). Progression-free survival was 72.7%. " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC2720082/", "PMC full text"),
        "You 2020, metastatic disease: 70 Gy was given in 33 fractions, not 25. " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC7378870/", "PMC full text"),
    ]),
])


def put(page, summary, sections):
    """write() with the page names in links encoded as build_site.py expects them (& as %26, ' as %27)."""
    enc = lambda m: m.group(0).replace("&amp;", "%26").replace("&#x27;", "%27")
    write(page, summary, D, [re.sub(r'href="/wiki/[^"]*"', enc, x) for x in sections])


def place(sec):
    return re.search(r'data-place="([^"]+)"', sec).group(1)


def title(sec):
    h = re.search(r"<h4>(.*?)</h4>", sec, re.S)
    if h:
        return re.sub(r"<[^>]+>", "", h.group(1))
    return re.search(r'data-label="([^"]+)"', sec).group(1)


def slug(t):
    return "npc-" + re.sub(r"[^a-z0-9]+", "-", t.lower())[:60].strip("-")


def heading_order(page):
    from neoro_lib import ROOT
    raw = open(f"{ROOT}/original/html/{page}.html", encoding="utf-8").read()
    return ["top"] + ["after:" + i for i in re.findall(r'<h[2-6][^>]*\bid="([^"]+)"', raw)]


def main():
    pages, names = OrderedDict((p, []) for p in LABEL), OrderedDict()
    for m in MODULES:
        for page, sec in m.BOXES:
            pages[page].append((m, sec))
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))

    for page, items in pages.items():
        groups = OrderedDict()
        for m, sec in items:
            groups.setdefault(place(sec), []).append((m, sec))
        for pl, g in groups.items():
            first = FIRST.get(pl[6:])
            if first and page == ADV:
                g.sort(key=lambda x: x[0] is not first)
        order = heading_order(page)
        seen, out, toc = set(), [], []
        for pl in sorted(groups, key=order.index):
            secs = []
            for _, sec in groups[pl]:
                t = title(sec)
                s = slug(t)
                if s in seen:
                    raise SystemExit(f"two boxes with the id {s} on {page}")
                seen.add(s)
                sec = re.sub(r"(<section\b[^>]*>)\n?", lambda k: k.group(1) + f'\n<span id="{s}"></span>', sec, count=1)
                sec = re.sub(r"\.\s+\.(?=\s|<)", ".", sec)
                secs.append(sec)
                kind = ' <span class="neoro-tag">Guideline</span>' if 'data-kind="guideline"' in sec else ""
                toc.append((pl, f'<li><a href="#{s}">{t}</a>{kind}</li>'))
            # build_site.py puts each box straight after its heading: the last in the file is shown first
            out.extend(secs if pl == "top" else reversed(secs))
        tops = []
        if page in NEWS:
            tops.append(HTML("top", "<h4>What is new since the original text (December 2026)</h4><ul>" + "".join(f"<li>{x}</li>" for x in NEWS[page])
                             + "</ul><p>Boxes added to this page:</p><ul>" + "".join(x for _, x in toc) + "</ul>"))
        if page in CORR:
            tops.append(HTML("top", "<h4>Points in the original text that differ from their source or are out of date</h4><p>The original wikibook text is left as it is. "
                             "Checked on 26 December 2026:</p><ul>" + "".join(f"<li>{x}</li>" for x in CORR[page]) + "</ul>"))
        put(page, "Added: " + "; ".join(names[page]) + ".", tops + out)

    put(NAS, "List of the nasopharynx pages updated in December 2026.", [HTML("top",
          "<h4>Updated in December 2026</h4><ul>"
          f"<li>{L(OV)}: epidemiology, EBV screening, imaging, prognosis, follow-up, children, and the current treatment guidelines.</li>"
          f"<li>{L(STG)}: AJCC/UICC version 9 next to the 8th edition, and how older stages translate.</li>"
          f"<li>{L(EARLY)}: stage I-II and T3N0, fractionation, IMRT trials, dose limits, and trials on side effects.</li>"
          f"<li>{L(ADV)}: chemoradiotherapy, induction and adjuvant chemotherapy, PD-1 inhibitors, target volumes and dose, protons, recurrence, metastatic disease.</li>"
          f"<li>{L(HO)}: long-term results of the historical technique.</li></ul>")])
    dump_refs()


if __name__ == "__main__":
    main()
