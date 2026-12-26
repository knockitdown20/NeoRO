#!/usr/bin/env python3
"""NeoRO update files for the Neuroendocrine tumours section (25 December 2026).

Merges the topic modules ne_net_trials and ne_net_guidelines (well-differentiated gastroenteropancreatic NET), ne_nec
(extrapulmonary neuroendocrine carcinoma; also boxes for NSCLC/LCNEC and SCLC), ne_mtc (medullary thyroid carcinoma),
ne_merkel, ne_neuroblastoma, ne_ppgl (paraganglioma and phaeochromocytoma) and ne_acc (adrenocortical carcinoma), and
writes one update file per page with a "What's new" box, plus pointers on Neuroendocrine and Carcinoid.
The boxes for Paraganglioma, NSCLC/LCNEC and the SCLC pages are added by the older generators of those pages
(gen_cns_benign.py, gen_thorax_nsclc_misc.py, gen_thorax_sclc.py) through ne_merge.py; run those three as well.

Every number was read at the source in its entry's "Read at" line on 25 December 2026.
Run: python3 scripts/gen_neuroendocrine.py, then python3 scripts/build_site.py.
PubMed IDs still missing are listed in data/refs_neuroendocrine.json; pmids_neuroendocrine.yml looks them up.
"""
from collections import OrderedDict

from neoro_lib import HTML, write, wiki
from ne_common import D, dump_refs
from ne_merge import order
import ne_net_trials
import ne_net_guidelines
import ne_nec
import ne_mtc
import ne_merkel
import ne_neuroblastoma
import ne_ppgl
import ne_acc
import hn_rare_anaplastic  # its Thyroid/Medullary boxes (26 December 2026)

MODULES = [ne_net_guidelines, ne_net_trials, ne_nec, ne_mtc, ne_merkel, ne_neuroblastoma, ne_ppgl, ne_acc]
ELSEWHERE = ("Paraganglioma", "NSCLC/", "SCLC/")  # written by the older generators

OV, GI, APP, PAN = "Neuroendocrine/Overview", "Carcinoid/GI_Carcinoid", "Carcinoid/Appendix", "Pancreatic_Endocrine_Neoplasm"
NEC, MTC, MCC = "Extrapulmonary_high_grade_neuroendocrine_tumors", "Thyroid/Medullary", "Merkel"
NB, PPGL, ACC, LUNG = "Neuroblastoma", "Paraganglioma", "Adrenocortical", "Carcinoid/Lung"

L = {OV: "Neuroendocrine overview", GI: "Gastrointestinal carcinoid", APP: "Carcinoid of the appendix",
     PAN: "Pancreatic endocrine neoplasms", NEC: "Extrapulmonary high-grade neuroendocrine tumours",
     MTC: "Medullary thyroid carcinoma", MCC: "Merkel cell carcinoma", NB: "Neuroblastoma",
     PPGL: "Paraganglioma and phaeochromocytoma", ACC: "Adrenocortical carcinoma", LUNG: "Lung carcinoid",
     "SCLC": "Small cell lung cancer", "NSCLC/LCNEC": "Large cell neuroendocrine carcinoma of the lung"}


def lk(p):
    return wiki(p, L[p])


def new(*items, note=""):
    return HTML("top", "<h3>What's new on this page (December 2026)</h3><ul>" + "".join(f"<li>{i}</li>" for i in items)
                + "</ul>" + (f"<p>{note}</p>" if note else ""))


TOPS = {
    OV: new(
        "<b>Radioligand therapy (PRRT):</b> NETTER-2 (first line, G2-3) and COMPETE (vs everolimus) are both positive for progression-free survival; neither has shown a survival gain so far.",
        "<b>External beam radiotherapy and SBRT:</b> no randomised trial and no radiotherapy society guideline was found for well-differentiated NET. The retrospective series report local control of about 90% or more with SBRT.",
        "<b>Liver-directed treatment:</b> RETNET found no difference between bland and chemoembolisation.",
        "<b>Systemic treatment:</b> phase III trials from CLARINET to CABINET.",
        "<b>Guidelines:</b> WHO grading, then ENETS, NANETS, ESMO, ASCO, NICE and others, radiotherapy and PRRT first.",
        note="The original text lists the 2010 NANETS guidelines, which have been replaced."),
    GI: new(
        "<b>Staging:</b> AJCC Version 9 (2024) in place of the 7th edition below.",
        "<b>PRRT:</b> NETTER-1 with its final overall survival (48.0 vs 36.3 months, not significant).",
        "<b>Other evidence:</b> octreotide (PROMID), interferon, resection of the primary, endoscopic resection of rectal NET.",
        "<b>Guidelines:</b> ENETS small-intestinal, colorectal and gastroduodenal papers. None gives a graded recommendation for external beam radiotherapy.",
        note="Trials that included several sites are on " + lk(OV) + "."),
    APP: new(
        "<b>Staging:</b> AJCC Version 9 (2024) in place of the 7th edition below.",
        "<b>Surgery:</b> for completely removed tumours of 1-2 cm, a European cohort and a US registry study found no survival gain from right hemicolectomy.",
        "<b>Radiotherapy:</b> no study in localised appendiceal NET was found."),
    PAN: new(
        "<b>PRRT:</b> OCLURANDOM (vs sunitinib, randomised phase II) and NEOLUPANET (before surgery).",
        "<b>External beam radiotherapy and SBRT:</b> small series only. NANETS does not support routine radiotherapy after surgery.",
        "<b>Systemic treatment:</b> sunitinib, RADIANT-3, SANET-p, SEQTOR, E2211 and COOPERATE-2.",
        "<b>Staging and guidelines:</b> AJCC Version 9 and the ENETS 2023 papers; observation of small non-functioning tumours (ASPEN).",
        note="NETTER-2, COMPETE, CABINET and CLARINET also included pancreatic NET; they are on " + lk(OV) + "."),
    MTC: new(
        "<b>Postoperative radiotherapy:</b> no randomised trial. A systematic review found fewer neck relapses but no consistent effect on survival; US registry analyses found no survival gain.",
        "<b>Systemic treatment:</b> selpercatinib vs cabozantinib or vandetanib (LIBRETTO-531) improved progression-free and, in 2026, overall survival.",
        "<b>Staging:</b> the 8th edition differs from the stage list below.",
        "<b>Guidelines:</b> ATA 2015 (replaces the 2009 version below), ESMO 2022 and UK 2016."),
    MCC: new(
        "<b>Postoperative radiotherapy:</b> one randomised trial (nodal RT, closed early), three pooled analyses and two National Cancer Database analyses.",
        "<b>Nodes:</b> nodal radiotherapy and dissection gave similar survival in non-randomised comparisons for a positive sentinel node.",
        "<b>Dose:</b> moderate hypofractionation and a single 8 Gy fraction (retrospective), and a table comparing the doses in five guidelines.",
        "<b>Adjuvant immunotherapy:</b> STAMP and ADAM (phase III) did not significantly improve recurrence-free survival; no trial has shown a survival benefit.",
        "<b>Guidelines:</b> ESTRO 2026, NCCN 2.2026, ESMO-EURACAN 2024, European consensus 2022 and German S2k 2022.",
        "<b>Staging:</b> AJCC 8th edition.",
        note="The overview below says that only one prospective trial exists and that TROG 96:07 suggests a benefit from chemoradiotherapy. A randomised trial was published in 2012; TROG 96:07 had a single arm, and the comparison listed further down this page found no survival benefit from adding chemotherapy."),
    NB: new(
        "<b>Radiotherapy, primary site:</b> no completed randomised trial. 21.6 Gy is the standard dose; in COG ANBL0532 a boost to 36 Gy for gross residual tumour did not improve local control. HR-NBL2 randomises this question and is recruiting.",
        "<b>Metastatic sites:</b> North American and European practice differ; both sets of rules are shown.",
        "<b>High-risk trials:</b> consolidation (BuMel, tandem transplantation), induction, dinutuximab, isotretinoin, and five Cochrane reviews.",
        "<b>Low and intermediate risk, stage 4S:</b> prospective studies of less treatment, and low-dose liver radiotherapy.",
        "<b>Risk groups:</b> the COG 2021 classification, based on the INRG stage."),
    ACC: new(
        "<b>Postoperative radiotherapy:</b> no randomised trial. Two meta-analyses link it to longer survival or fewer recurrences in localised disease, and matched series to fewer local recurrences; a US registry analysis of R0 resections found no survival gain.",
        "<b>Advanced disease:</b> a European series in which 50-60 Gy or SBRT controlled lesions for longer than 20-49 Gy.",
        "<b>Randomised trials:</b> ADIUVO, FIRM-ACT and linsitinib.",
        "<b>Guidelines and staging:</b> ESE-ENSAT 2018, ESMO-EURACAN 2020, AAES 2022 and the current stage groups, in which stage IV means distant metastasis only."),
}

SECTION = HTML("top", (
    "<h3>NeoRO updates in this section (December 2026)</h3>"
    "<p>Randomised trials, meta-analyses, radiotherapy series and current guidelines have been added to these pages:</p><ul>"
    "<li>" + lk(OV) + ": WHO grading, guidelines, PRRT, SBRT, liver-directed and systemic trials</li>"
    "<li>" + lk(GI) + ", " + lk(APP) + " and " + lk(LUNG) + "</li>"
    "<li>" + lk(PAN) + "</li>"
    "<li>" + lk(NEC) + "</li>"
    "<li>" + lk("SCLC") + " and " + lk("NSCLC/LCNEC") + "</li>"
    "<li>" + lk(MCC) + "</li>"
    "<li>" + lk(MTC) + "</li>"
    "<li>" + lk(NB) + "</li>"
    "<li>" + lk(PPGL) + "</li>"
    "<li>" + lk(ACC) + " (filed under neuroendocrine tumours in the book's table of contents, not listed below)</li></ul>"
    "<p>The list below also names tumours without a page here. Phaeochromocytoma is now covered on " + lk(PPGL)
    + "; for neuroendocrine carcinoma of the cervix see " + wiki("Cervix", "Cervix") + ".</p>"))

CARCINOID = HTML("top", (
    "<h4>NeoRO updates (December 2026)</h4><ul>"
    "<li>" + lk(GI) + ": AJCC Version 9 staging, ENETS guidance, NETTER-1, PROMID, surgery</li>"
    "<li>" + lk(APP) + ": AJCC Version 9 staging, ENETS guidance, extent of surgery</li>"
    "<li>" + lk(LUNG) + ": a NeoRO page on radiotherapy for lung carcinoids; the SPINET trial of lanreotide and an SBRT series are on " + lk(OV) + "</li>"
    "<li>Trials that included several sites: " + lk(OV) + "</li></ul>"))


def main():
    pages, names = OrderedDict(), OrderedDict()
    for m in MODULES:
        for page, sec in m.BOXES:
            if not page.startswith(ELSEWHERE):
                pages.setdefault(page, []).append(sec)
        for page, ns in m.NAMES.items():
            names.setdefault(page, []).extend(n for n in ns if n not in names.get(page, []))
    pages[MTC] += [sec for page, sec in hn_rare_anaplastic.BOXES if page == MTC]
    names[MTC] += [n for n in hn_rare_anaplastic.NAMES[MTC] if n not in names[MTC]]
    TOPS[MTC] = TOPS[MTC].replace("</ul>", "".join(f"<li>{x}</li>" for x in hn_rare_anaplastic.NEWS[MTC]) + "</ul>", 1)
    for page, secs in pages.items():
        if page in TOPS:
            secs = [TOPS[page]] + secs
        write(page, "Added: " + "; ".join(names[page]), "2026-12-26" if page == MTC else D, order(secs))
    write("Neuroendocrine", "Neuroendocrine section: list of the pages updated in December 2026", D, [SECTION])
    write("Carcinoid", "Pointers to the updated carcinoid pages", D, [CARCINOID])
    dump_refs()


if __name__ == "__main__":
    main()
