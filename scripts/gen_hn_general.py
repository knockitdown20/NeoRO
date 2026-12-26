#!/usr/bin/env python3
"""NeoRO update files for the general head and neck pages (December 2026).

Pages: Head_&_Neck/General, Concurrent_Chemo-RT, Neoadjuvant_Chemo, Post-op, Recurrent, Second_Primary, the index box and
pointers on Randomized (Level I Evidence), and the front page Head_&_Neck. The palliative page is written by
gen_pall_thoracic.py, which takes its newer trials from hn_general_reirr.py.

Merges the topic modules hn_general_crt (chemoradiotherapy), hn_general_io (anti-EGFR drugs and immunotherapy with RT),
hn_general_neoadj (induction, perioperative), hn_general_postop, hn_general_reirr (local treatment of recurrence),
hn_general_rm (systemic treatment of recurrent or metastatic disease) and hn_general_gen (general, second primaries).
Every number was read on 26 December 2026 at the source linked in its entry's "Read at" line.

The index on the Randomized page is made from the update files of all head and neck pages as they stand, so run this script
again after another head and neck page has changed. Run: cd scripts && python3 gen_hn_general.py
"""
import html
import os
import re
from collections import OrderedDict

from neoro_lib import ROOT, HTML, a, write, wiki
from hn_general_common import CIT, D, dump_records
import hn_general_crt as crt
import hn_general_io as io
import hn_general_neoadj as neo
import hn_general_postop as post
import hn_general_reirr as reirr
import hn_general_rm as rm
import hn_general_gen as gen

MODULES = [gen, crt, io, neo, post, reirr, rm]
H = "Head_&_Neck/"
SKIP = {H + "Palliation"}   # written by gen_pall_thoracic.py


def pmid(n, label="abstract"):
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{n}/", label)


SINGAPORE = "Singapore trial (Soo 2005): the text says 199 patients; 119 were randomised (" + pmid(16012523) + ")."
INTERGROUP = "Head and Neck Intergroup trial (Adelstein 2003): the text says 295/462 patients; the accrual goal was 362 (" + pmid(12506176) + ")."
GORTEC = "GORTEC 94-01 (Calais 1999): the text says 222 patients; the abstract says 226 were entered (" + pmid(10601378) + ")."
BONNER = "Bonner 2006: the text says that toxicity was comparable 'except 9 patients rash'. The abstract gives acneiform rash and infusion reactions as the exceptions, without this figure (" + pmid(16467544) + ")."
KHURI = ("INT/RTOG 91-15 (Khuri 2006): the text gives HR 1.3 for second primaries and 1.6 for death as former smokers compared with never smokers. In the abstract these compare current with former smokers "
         "(1.32 and 1.60); current vs never smokers were 1.64 and 2.51 (" + pmid(16595780) + ").")
BACHAUD = "French trial 1984-88 (Bachaud 1996): the text gives cisplatin 50 mg/m<sup>2</sup> weekly and severe late toxicity 15% vs 20%. The abstract gives a flat 50 mg weekly and 17% vs 22% (" + pmid(8985019) + ")."
R7303 = "RTOG 73-03: the long-term report is dated 1999; it was published in 1991. Its abstract has 118 supraglottic cancers among 277 patients (43%), where the text says 26% (" + pmid(1993628) + ")."

CORR = OrderedDict([
    (H + "General", [
        SINGAPORE,
        "DAHANCA 5, HPV and hypoxia (Lassen 2010): the text says 'p16- improved LRC overall (HR 0.4)'. It was p16-positive disease that did better (HR 0.41) (" + pmid(19910068) + ").",
        "Planned neck dissection: the trial headed 'RTOG 98.02' is TROG 98.02, of the Trans Tasman group (" + pmid(18286488) + ").",
    ]),
    (H + "Concurrent_Chemo-RT", [
        INTERGROUP, GORTEC, BONNER,
        "Spain 2002-2007 (ASCO 2009 abstract): the text concludes that induction chemotherapy improves control. The final paper, by intention to treat, found no gain in PFS, time to treatment failure or OS ("
        + pmid(24256848) + "; entry below).",
    ]),
    (H + "Neoadjuvant_Chemo", [
        "TAX 323 (Vermorken 2007): the median survival figures are printed in the reverse order of the arms. Median OS was 18.8 months with TPF and 14.5 months with PF; deaths from toxicity were 2.3% and 5.5% ("
        + pmid(17960012) + ").",
    ]),
    (H + "Post-op", [
        SINGAPORE,
        "Carboplatin trial (Argiris 2007): the text gives 5-year DFS 53% with RT alone vs 41% with carboplatin, and OS 47% vs 41%. The abstract gives DFS 53% with carboplatin vs 49% with RT alone, and OS 47% with carboplatin vs 41% ("
        + pmid(18091334) + "). The differences were not significant.",
        "EORTC 22931: toxicity is described as 'minor differences'. Severe adverse effects occurred in 41% with cisplatin vs 21% with RT alone (p=0.001); late effects were similar (" + pmid(15128894) + ").",
        BACHAUD, R7303,
        "MD Anderson dose trial (2017): '5-yr and 1-yr FDM 64% and 60%' should read 5 and 10 years (" + pmid(28721881) + ").",
        "SEER analysis (Lavaf 2008): median follow-up was 4.3 years, not 4.7 (" + pmid(18076014) + "). In the RTOG 95-01 ASCO 2002 line, 'DFS 442%' is a typing error.",
        "Pending: RTOG 02-34 and RTOG 09-20 have both been published (entries below).",
        "The NCCN lists on this page date from 2008 to 2011 and are out of date.",
    ]),
    (H + "Recurrent", [
        "Overview: 2-year OS in RTOG 99-11 is given as 25.2%; the abstract says 25.9% (" + pmid(17947728) + ").",
        "Overview: 2-year OS in RTOG 96-10 is given as 16.9%; the final report says 15.2% (" + pmid(17764087) + "). The trial kept at least 6 hours between the daily fractions, not 4 (" + pmid(11728690) + ").",
    ]),
    (H + "Second_Primary", [
        KHURI,
        "SAKK 10/94 (Taussky 2005): the 521 patients are pooled from SAKK 10/94 (224) and a Geneva series treated with concomitant boost (297) (" + pmid(15936546) + ").",
    ]),
    (H + "Randomized", [
        SINGAPORE, INTERGROUP, GORTEC, BONNER, BACHAUD, R7303, KHURI,
        "EORTC 22931: the text says 'no difference between groups' for toxicity. Severe adverse effects occurred in 41% vs 21% (p=0.001) (" + pmid(15128894) + ").",
        "Slovenia 1997-2001 (mitomycin C and bleomycin) is listed under primary RT; it is a trial of postoperative RT.",
    ]),
])

# Short pointers under the headings of the Randomized page: (heading id, text)
C, N, P, R, S2, GN = (wiki(H + p, t) for p, t in (
    ("Concurrent_Chemo-RT", "Concurrent Chemo-RT"), ("Neoadjuvant_Chemo", "Neoadjuvant Chemotherapy"), ("Post-op", "Post-operative"),
    ("Recurrent", "Recurrent disease"), ("Second_Primary", "Second primary tumours"), ("General", "General")))
POINT = [
    ("Pre-op_RT_vs._Post-op_RT", f"Newer trials of preoperative vs postoperative RT (ARTSCAN 2) are on {P}."),
    ("Induction_Chemotherapy_vs._Surgery_+_Post-op_RT",
     f"KEYNOTE-689 (neoadjuvant and adjuvant pembrolizumab around surgery and postoperative RT) and the trials of chemotherapy before surgery are on {N} and {P}."),
    ("Post-op_RT_vs._Post-op_concurrent_chemo-RT",
     f"Later evidence on {P}: the 2025 pooled update of RTOG 9501 and EORTC 22931 (OS HR 0.81), weekly cisplatin (JCOG1008), RTOG 0920, RTOG 0234 and nivolumab (NIVOPOST-OP)."),
    ("Primary_RT_vs._Concurrent_Chemo-RT",
     f"Later evidence on {C}: MACH-NC 2021 (concomitant chemotherapy, OS HR 0.83), weekly vs 3-weekly cisplatin (ConCERT, NRG-HN009, Tata Memorial) and docetaxel for patients who cannot have cisplatin."),
    ("Primary_RT_+/-_Cetuximab",
     f"Later evidence on {C}: cetuximab vs cisplatin (ARTSCAN III), other anti-EGFR antibodies, and immunotherapy with RT (JAVELIN Head and Neck 100, KEYNOTE-412, NRG-HN004, REACH)."),
    ("Primary_RT_vs._Induction_Chemo_+_RT", f"Later evidence on {N} and, for induction followed by chemoradiotherapy, on {C}."),
    ("Altered_fractionation", "Later evidence is on " + wiki(H + "Altered_Fractionation", "Altered Fractionation") + "."),
    ("Hypoxia", "Later evidence is on " + wiki(H + "Hypoxia", "Hypoxia") + "."),
    ("Second_Primary_Prevention", f"Trials not listed here, and later reports, are on {S2}."),
    ("Nasopharnynx", "Later trials, among them induction chemotherapy and immunotherapy, are on " + wiki(H + "Nasopharynx/Advanced_Stage", "Nasopharynx: Advanced Stage") + "."),
    ("Oropharynx", "Trials in HPV-associated disease are on " + wiki(H + "Oropharynx", "Oropharynx") + "."),
    ("Larynx", "Later evidence is on " + wiki(H + "Larynx/Overview", "Larynx: Overview") + "."),
    ("Recurrence", f"Later evidence on {R}: re-irradiation (GORTEC 98-03, MIRI, SBRT), oligometastases (OMET) and first-line immunotherapy (KEYNOTE-048)."),
]

# Pages read for the index, in the order shown
INDEX = OrderedDict([
    (H + "General", "General"), (H + "Concurrent_Chemo-RT", "Concurrent Chemo-RT"), (H + "Neoadjuvant_Chemo", "Neoadjuvant Chemotherapy"),
    (H + "Post-op", "Post-operative"), (H + "Recurrent", "Recurrent disease"), (H + "Second_Primary", "Second primary tumours"), (H + "Palliation", "Palliation"),
    (H + "Nasopharynx/Overview", "Nasopharynx: Overview"), (H + "Nasopharynx/Early_Stage", "Nasopharynx: Early Stage"), (H + "Nasopharynx/Advanced_Stage", "Nasopharynx: Advanced Stage"),
    (H + "Oropharynx", "Oropharynx"), (H + "Oral_cavity", "Oral cavity"), (H + "Larynx/Overview", "Larynx: Overview"), (H + "Larynx/Glottis", "Glottis"),
    (H + "Larynx/Supraglottis", "Supraglottis"), (H + "Larynx/Subglottis", "Subglottis"), (H + "Hypopharynx", "Hypopharynx"), (H + "Unknown_primary", "Unknown primary"),
    (H + "Salivary_gland", "Salivary gland"), (H + "Sinonasal/Overview", "Sinonasal: Overview"), (H + "Sinonasal/Maxillary_sinus", "Maxillary sinus"),
    (H + "Sinonasal/Ethmoid_sinuses", "Ethmoid sinuses"), (H + "Sinonasal/Nasal_cavity", "Nasal cavity"),
    ("Thyroid/Papillary_and_follicular", "Papillary and follicular thyroid cancer"), ("Thyroid/Medullary", "Medullary thyroid cancer"), ("Thyroid/Anaplastic", "Anaplastic thyroid cancer"),
    ("Ear_Cancer", "Ear"), ("Melanoma/Mucosal", "Mucosal melanoma"), ("Esthesioneuroblastoma", "Esthesioneuroblastoma"),
    (H + "RT_Technique", "Treatment technique"), (H + "Altered_Fractionation", "Altered Fractionation"), (H + "Protons", "Protons"), (H + "Neutrons", "Neutrons"),
    (H + "Brachytherapy", "Brachytherapy"), (H + "Hypoxia", "Hypoxia"), ("HN-supportive_care", "Supportive care"), ("Supportive_care/Oral_mucositis", "Oral mucositis"),
    ("Toxicity/Head_&_Neck", "Head and neck toxicity"), ("Toxicity/Mucositis", "Mucositis"), ("Toxicity/Parotid", "Parotid and xerostomia"), ("Toxicity/Dysphagia", "Dysphagia"),
    ("Toxicity/Osteoradionecrosis", "Osteoradionecrosis"), ("Toxicity/Inner_Ear", "Inner ear"),
])
LEVEL1 = re.compile(r"randomi[sz]ed|phase III|phase II/III|meta-analys|individual patient data", re.I)
NOT1 = re.compile(r"not randomi[sz]ed|non-?randomi[sz]ed|no randomi[sz]ed|retrospective series|registry analysis|single-arm", re.I)


def strip(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()


def place_of(sec):
    return re.search(r'data-place="([^"]+)"', sec).group(1)


def heading_of(sec):
    m = re.search(r"<h[34][^>]*>(.*?)</h[34]>", sec) or re.search(r'data-label="([^"]+)"', sec)
    return re.sub(r"\s*\(added (26 )?December 2026\)", "", strip(m.group(1))) if m else ""


def evidence_index():
    """One <details> per page: its evidence boxes with the names of the randomised trials and meta-analyses in them."""
    out = []
    for page, label in INDEX.items():
        f = os.path.join(ROOT, "updates", page + ".html")
        if not os.path.exists(f):
            continue
        rows, n = [], 0
        groups = OrderedDict()
        for sec in re.findall(r"<section.*?</section>", open(f, encoding="utf-8").read(), re.S):
            groups.setdefault(place_of(sec), []).append(sec)
        for sec in [x for k, g in groups.items() for x in (g if k == "top" else reversed(g))]:   # reading order
            if 'data-kind="' in sec:
                continue
            names = []
            for e in re.split(r"(?=<li><b>)", sec)[1:]:
                m = re.match(r"<li><b>(.*?)</b> --", e, re.S)
                head = e.split('<li class="src">')[0]
                if not m or not LEVEL1.search(strip(head)) or (NOT1.search(strip(head[:900])) and "meta-analys" not in head.lower()):
                    continue
                nm = re.sub(r"\s*\([^()]*(\([^()]*\)[^()]*)*\)", "", strip(m.group(1)))
                if nm and nm not in names:
                    names.append(nm)
            if names:
                n += len(names)
                rows.append(f"<li>{html.escape(heading_of(sec) or 'Trials', quote=False)}: " + html.escape("; ".join(names), quote=False) + "</li>")
        if rows:
            out.append(f"<details><summary><b>{label}</b> ({n})</summary><p>{wiki(page, 'Open the ' + label + ' page')}</p><ul>" + "".join(rows) + "</ul></details>")
    return "".join(out)


def corr_box(items):
    return HTML("top", "<h4>Points in the original text that differ from their source</h4><p>The original wikibook text is left as it is. "
                "Checked on 26 December 2026:</p><ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")


def jump(secs):
    """Jump list at the top of a long page; gives each box's heading an id."""
    links = []
    for i, sec in enumerate(secs):
        h = heading_of(sec)
        if "<h4>" in sec and h:
            secs[i] = sec.replace("<h4>", f'<h4 id="neoro-{i}">', 1)
            links.append(f'<li><a href="#neoro-{i}">{html.escape(h, quote=False)}</a></li>')
    return HTML("top", "<h4>Updated in December 2026</h4><p>Evidence boxes added to this page:</p><ul>" + "".join(links) + "</ul>")


def main():
    pages, names = OrderedDict(), OrderedDict()
    for m in MODULES:
        for page, sec in m.BOXES:
            if page not in SKIP:
                pages.setdefault(page, []).append(sec)
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))

    for page, secs in pages.items():
        first = [jump(secs)]
        if page in CORR:
            secs.append(corr_box(CORR[page]))
        secs[:0] = first
        # build_site.py puts each box straight after its anchor, so boxes sharing an anchor are written in reverse ("top" keeps order)
        groups = OrderedDict()
        for sec in secs:
            groups.setdefault(place_of(sec), []).append(sec)
        out = [x for k, g in groups.items() for x in (g if k == "top" else reversed(g))]
        out = [re.sub(r"\.\s+\.(?=\s|<)", ".", x) for x in out]
        write(page, "Added evidence: " + "; ".join(names.get(page, [])) + ".", D, out)

    write(H + "Randomized", "Index of the randomised trials and meta-analyses added to the head and neck pages in December 2026, pointers under the headings, and figures in the original text that differ from their source.", D,
          [HTML("top", "<h4>Level I evidence added in December 2026, by page</h4><p>The lists below this box date from about 2010 and are kept as they were. Newer randomised trials and meta-analyses are described on the pages they belong to; "
                "open a page's line to see the names. The number is the count of entries, some of which group several small trials.</p>" + evidence_index()),
           corr_box(CORR[H + "Randomized"])]
          + [HTML("after:" + k, f"<p>{t}</p>") for k, t in POINT])

    def up(items):
        return ", ".join(wiki(p, t) for p, t in items if os.path.exists(os.path.join(ROOT, "updates", p + ".html")))
    site = up([(H + "Nasopharynx", "Nasopharynx"), (H + "Oropharynx", "Oropharynx"), (H + "Oral_cavity", "Oral cavity"), (H + "Larynx", "Larynx"), (H + "Hypopharynx", "Hypopharynx"),
               (H + "Unknown_primary", "Unknown primary"), (H + "Salivary_gland", "Salivary gland"), (H + "Sinonasal", "Nasal cavity and sinuses"), ("Thyroid", "Thyroid"), ("Ear_Cancer", "Ear"),
               ("Temporal_Bone_Tumor", "Temporal bone"), ("Melanoma/Mucosal", "Mucosal melanoma"), ("Esthesioneuroblastoma", "Esthesioneuroblastoma"), (H + "Ameloblastoma", "Ameloblastoma")])
    tech = up([(H + "Anatomy", "Anatomy and contouring"), (H + "RT_Technique", "Treatment technique"), (H + "Altered_Fractionation", "Altered fractionation"), (H + "Protons", "Protons"), (H + "Neutrons", "Neutrons"),
               (H + "Brachytherapy", "Brachytherapy"), (H + "Hypoxia", "Hypoxia"), ("Toxicity/Head_&_Neck", "Toxicity"), ("HN-supportive_care", "Supportive care")])
    write("Head_&_Neck", "Front page: the head and neck pages updated in December 2026 and what the newer evidence shows.", D, [HTML("top",
          "<h4>Updated in December 2026</h4><p>Newer trials, meta-analyses and guidelines are in marked boxes on these pages. An index of the randomised evidence is on "
          + wiki(H + "Randomized", "Level I Evidence") + ".</p><ul>"
          f"<li>{C}: chemotherapy with RT lowers mortality (MACH-NC 2021, HR 0.83); weekly cisplatin 40 mg/m<sup>2</sup> was non-inferior to 3-weekly in ConCERT and JCOG1008; no phase III trial of immunotherapy with definitive RT met its primary endpoint.</li>"
          f"<li>{N}: perioperative pembrolizumab improved event-free survival (KEYNOTE-689, HR 0.73); induction chemotherapy before chemoradiotherapy has not improved survival in most trials.</li>"
          f"<li>{P}: updated RTOG 9501/EORTC 22931 analysis, weekly cisplatin, and nivolumab with postoperative chemoradiotherapy (NIVOPOST-OP, DFS HR 0.76).</li>"
          f"<li>{R}: re-irradiation, SBRT, oligometastases and systemic treatment. {wiki(H + 'Palliation', 'Palliation')} is also updated.</li>"
          f"<li>{GN}: HPV, staging, treatment delays, follow-up and the neck after chemoradiotherapy (PET-NECK). {S2}: risk, screening and chemoprevention.</li>"
          + (f"<li>By site: {site}.</li>" if site else "") + (f"<li>Technique and toxicity: {tech}.</li>" if tech else "") + "</ul>")])
    for extra in ("35428653", "41713468", "38780927"):   # cited by gen_pall_thoracic.py and gen_pall_pelvic.py
        CIT(extra)
    dump_records()


if __name__ == "__main__":
    main()
