#!/usr/bin/env python3
"""NeoRO update files for the glioma pages of the CNS chapter (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session. Run: python3 scripts/gen_cns_glioma.py

Caution: commit df28b20 added ASTRO 2025 figure boxes by hand to the update files for
CNS/High_grade_glioma/Overview, Adjuvant_therapy and Recurrence. Running this script
overwrites them; restore those boxes (git diff) before committing a regenerated file.
"""
from neoro_lib import E, S, G, HTML, FIG, write, pm, doi, a, wiki

D = "2026-12-20"
IMG = "asset:who2021_glioma_classification.jpg"
ALT = ("Flowchart of the 2021 WHO classification of diffuse astrocytic and oligodendroglial gliomas. "
       "IDH-mutant tumours: retained ATRX with 1p/19q codeletion gives oligodendroglioma, IDH-mutant and 1p/19q-codeleted, "
       "CNS WHO grade 2 or 3; ATRX loss or intact 1p/19q with strong p53 staining gives astrocytoma, IDH-mutant, grade 2 or 3, "
       "or grade 4 if there is necrosis, microvascular proliferation or CDKN2A/B homozygous deletion. IDH-wildtype tumours: "
       "H3-wildtype with necrosis or microvascular proliferation, or with +7/-10, TERT promoter mutation or EGFR amplification, "
       "gives glioblastoma, IDH-wildtype, grade 4; midline H3 K27M mutation or H3 K27me3 loss with EZHIP overexpression gives "
       "diffuse midline glioma, H3 K27-altered, grade 4; H3.3 G34R/V mutation gives diffuse hemispheric glioma, H3 G34-mutant, grade 4.")
CAPTION = ("How the 2021 WHO classification of CNS tumours (CNS5) sorts diffuse astrocytic and oligodendroglial gliomas by "
           "IDH, ATRX, 1p/19q, p53, CDKN2A/B and histone H3 status. MVP: microvascular proliferation. "
           "Figure adapted from Kurokawa R, Kurokawa M, Baba A, et al. Major Changes in 2021 World Health Organization "
           "Classification of Central Nervous System Tumors. RadioGraphics 2022;42(5):1474-1493. "
           + doi("10.1148/rg.210236") + ". Not part of the CC BY-SA wikibook text. Select the figure to open it full size.")


def fig(place):
    return FIG(place, IMG, ALT, CAPTION)


# ---------------------------------------------------------------- shared entries
RTOG9802 = E("RTOG 9802 (NRG/RTOG, USA)", "RT alone vs RT followed by PCV, high-risk grade 2 glioma: long-term results", [
    "Randomized phase III. 251 eligible patients (1998-2002) with grade 2 astrocytoma, oligoastrocytoma or oligodendroglioma; "
    "age under 40 with subtotal resection or biopsy, or age 40 or more. RT 54 Gy in 30 fractions, alone or followed by 6 cycles of PCV.",
    "2016 -- Buckner JC, Shaw EG, Pugh SL, et al. N Engl J Med 2016;374(14):1344-1355. " + doi("10.1056/NEJMoa1500925") + ", " + pm(27050206) + ". Median follow-up 11.9 years; 55% of patients had died.",
    ("Outcomes:", [
        "Median overall survival 13.3 years with RT + PCV vs 7.8 years with RT; HR for death 0.59, p=0.003.",
        "10-year PFS 51% vs 21%; 10-year overall survival 60% vs 40%.",
    ]),
    "Toxicity (Laack 2015 review): grade 3 haematological toxicity 51% with RT + PCV vs 8% with RT; grade 4 15% vs 3%.",
    "Molecular analysis (Bell EH et al. J Clin Oncol 2020;38(29):3407-3417, " + doi("10.1200/JCO.19.02983") + ", " + pm(32706640) + "): 106 of 251 patients profiled. "
    "IDH-mutant codeleted: overall survival HR 0.21 (p=.029), PFS HR 0.13 (p&lt;.001) in favour of PCV. IDH-mutant non-codeleted: overall survival 11.4 vs 4.3 years, HR 0.38 (p=.013). "
    "IDH-wildtype: no significant difference. Exploratory, small numbers.",
    "Conclusion: adding PCV to RT prolonged progression-free and overall survival; in the molecular analysis both IDH-mutant subgroups benefited, with or without codeletion.",
], read=[("NEJM abstract (QxMD)", "https://www.qxmd.com/r/27050206"), ("Bell 2020 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/7527157"),
         ("Laack 2015 review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5434758")])

EORTC22033 = E("EORTC 22033-26033 (EORTC, NCIC-CTG, TROG, MRC-CTU)", "RT vs temozolomide alone, high-risk grade 2 glioma", [
    "Randomized phase III. 477 patients (2005-2012) with at least one high-risk feature (age 40 or more, progressive disease, tumour over 5 cm or crossing the midline, neurological symptoms). "
    "RT 50.4 Gy in 28 fractions vs dose-dense temozolomide 75 mg/m2 daily for 21 of 28 days, up to 12 cycles.",
    ("2016 -- Baumert BG et al. Lancet Oncol 2016;17(11):1521-1532. " + doi("10.1016/S1470-2045(16)30313-8") + ", " + pm(27686946) + ". Median follow-up 48 months.", [
        "PFS: median 46 months (RT) vs 39 months (temozolomide), HR 1.16 (95% CI 0.9-1.5), p=0.22.",
        "IDH-mutant non-codeleted tumours (n=165): PFS 55.4 vs 36.0 months, HR 1.86 (1.21-2.87) for temozolomide vs RT, p=0.004. No difference in IDH-mutant codeleted (HR 1.04) or IDH-wildtype tumours. Exploratory.",
        "Toxicity: grade 3-4 haematological toxicity 13.7% with temozolomide.",
    ]),
    ("2026 -- mature results: Baumert BG, Hegi ME, van den Bent MJ, et al. J Clin Oncol, published online 2 July 2026. " + doi("10.1200/JCO-25-02735") + ". Median follow-up 13.1 years.", [
        "PFS: median 3.6 years (RT) vs 3.1 years (temozolomide), HR 1.12 (0.93-1.36), p=.23. Overall survival: median 6.6 vs 8.0 years, HR 0.84 (0.67-1.05), p=.12.",
        "IDH-mutant 1p/19q-codeleted oligodendroglioma (n=109): overall survival 12.9 vs 14.9 years, HR 0.88 (0.52-1.49). IDH-mutant astrocytoma (n=178): median overall survival 6.6-6.7 years in both arms, p=.93. "
        "IDH-wildtype (n=64, exploratory): 2.5 vs 4.7 years, HR 0.47 (0.27-0.82).",
        "Once IDH-wildtype tumours were excluded, age 40 or more was not linked to a worse outcome.",
        "Conclusion: RT alone and temozolomide alone gave similar progression-free and overall survival overall and in each molecular subtype; molecular subtype, not first treatment, determined prognosis. Combined RT and chemotherapy, not tested here, is now standard for IDH-mutant astrocytoma.",
    ]),
], read=[("2016 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5124485/"),
         ("2026 report (Targeted Oncology)", "https://www.targetedonc.com/view/molecular-subtype-not-treatment-sequence-drives-low-grade-glioma-survival"),
         ("2026 report (HMP)", "https://www.hmpgloballearningnetwork.com/site/onc/news/radiotherapy-and-temozolomide-produce-comparable-long-term-outcomes-high-risk-low"),
         ("2026 report (cancer.fr)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-692-du-27-juillet-2026/temozolomide-versus-radiotherapy-as-first-line-therapy-for-low-grade-glioma-mature-results-of-a-randomized-phase-iii-trial-eortc-22033-26033-ncic")],
   tags=["2026 results read in congress and journal reports; JCO paper not opened"])

INDIGO = E("INDIGO (international)", "vorasidenib vs placebo, grade 2 IDH-mutant glioma after surgery only", [
    "Randomized, double-blind, phase III. 331 patients with residual or recurrent grade 2 IDH1/2-mutant astrocytoma or oligodendroglioma, no previous RT or chemotherapy. Vorasidenib 40 mg daily vs placebo; crossover allowed at progression.",
    "2023 -- Mellinghoff IK, van den Bent MJ, Blumenthal DT, et al. N Engl J Med 2023;389(7):589-601. " + doi("10.1056/NEJMoa2304194") + ", " + pm(37272516) + ". Median follow-up 14.2 months.",
    ("Outcomes:", [
        "PFS: median 27.7 vs 11.1 months, HR 0.39 (95% CI 0.27-0.56).",
        "Time to next intervention: median not reached vs 17.8 months, HR 0.26 (0.15-0.43).",
        "Secondary endpoints (Cloughesy TF et al. Lancet Oncol, online 1 October 2025, " + doi("10.1016/S1470-2045(25)00472-3") + "): PFS HR 0.35 (0.25-0.49); 6-month tumour growth rate -1.3% vs 14.4%; seizures 18.2 vs 51.2 per person-year.",
        "Extended follow-up (ASCO 2026, congress report): median follow-up 41.6 months; median PFS 44.1 months with vorasidenib. Overall survival has not been reported.",
    ]),
    "Toxicity: treatment-emergent grade 3 or worse adverse events 16.2% vs 5.5% (2023); grade 3 or worse ALT increase 9.6% vs 0%.",
    "Conclusion: vorasidenib improved PFS and delayed the next intervention. Vorasidenib was approved by the FDA on 6 August 2024 for grade 2 IDH1/2-mutant astrocytoma or oligodendroglioma after surgery (age 12 or more).",
], read=[("2023 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11445763"),
         ("2025 secondary endpoints (ASCO Post)", "https://ascopost.com/articles/2025/11-november/vorasidenib-in-idh12-mutant-low-grade-glioma/"),
         ("ASCO 2026 (Targeted Oncology)", "https://www.targetedonc.com/view/extended-follow-up-proves-vorasidenib-s-durability-in-idh-mutant-glioma")])

COCHRANE_EARLY = E("Cochrane review (Dhawan 2020)", "early vs delayed postoperative RT for low-grade glioma", [
    "Meta-analysis. One trial met the criteria: EORTC 22845 (van den Bent MJ et al. Lancet 2005;366(9490):985-990), 311 patients.",
    "Dhawan S, Patil CG, Chen C, Venteicher AS. Cochrane Database Syst Rev 2020;(1):CD009229. " + doi("10.1002/14651858.CD009229.pub3") + ".",
    "PFS: median 5.3 years (early RT) vs 3.4 years (delayed), HR 0.59 (0.45-0.77). Overall survival 7.4 vs 7.2 years, HR 0.97 (0.71-1.33), low-quality evidence. Seizures at 1 year 25% vs 41%. 65% of the delayed arm had RT at progression.",
    "Conclusion: early RT lengthened time to progression but not overall survival, perhaps because RT at progression works; cognition and quality of life were not assessed.",
], read=[("Cochrane abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD009229.pub3/pdf/CDSR/CD009229/CD009229_abstract.pdf")], tags=["Meta-analysis"])

CATNON = E("CATNON (EORTC 26053-22054, intergroup)", "RT with or without concurrent and/or adjuvant temozolomide, 1p/19q non-codeleted anaplastic glioma: final analysis", [
    "Randomized, open-label, 2x2 factorial phase III. 751 patients (2007-2015). RT 59.4 Gy in 33 fractions; concurrent temozolomide 75 mg/m2 daily; adjuvant temozolomide 12 four-weekly cycles of 150-200 mg/m2 on days 1-5.",
    "Final analysis -- van den Bent MJ, ..., Baumert BG. Lancet Oncol, published January 2026 (" + doi("10.1016/S1470-2045(25)00614-X") + "; congress abstract J Clin Oncol 2025;43(16_suppl):2002). Median follow-up 10.9 years for overall survival.",
    ("Outcomes:", [
        "All patients: adjuvant temozolomide overall survival HR 0.65 (95% CI 0.54-0.77); concurrent temozolomide HR 0.91 (0.76-1.08).",
        "IDH-mutant astrocytoma (n=444, exploratory): adjuvant temozolomide median overall survival 12.5 vs 6.0 years, HR 0.54 (0.42-0.69); concurrent temozolomide 9.7 vs 7.2 years, HR 0.81 (0.63-1.04).",
        "IDH-wildtype (n=216): no benefit from concurrent (HR 1.04) or adjuvant temozolomide (HR 1.02).",
        "CDKN2A/B homozygous deletion (median overall survival 3.0 vs 9.6 years) and PDGFRA amplification were prognostic in IDH-mutant tumours but did not predict benefit from temozolomide. MGMT status was neither prognostic nor predictive in IDH-mutant astrocytoma.",
    ]),
    "Earlier reports: first interim, Lancet 2017; second interim, Lancet Oncol 2021 (adjuvant temozolomide overall survival 82.3 vs 46.9 months, HR 0.64; grade 3-4 haematological toxicity 15% with adjuvant and 9% with concurrent temozolomide; no treatment-related deaths).",
    "Conclusion: RT followed by 12 cycles of adjuvant temozolomide, without concurrent temozolomide, improves survival in IDH-mutant astrocytoma; temozolomide gave no benefit in IDH-wildtype tumours.",
], read=[("ASCO Post 2026", "https://ascopost.com/articles/2026/01-january/anaplastic-glioma-concurrent-vs-adjuvant-temozolomide/"),
         ("OncoDaily 2026", "https://oncodaily.com/new-paper-alert/catnon-final-results-idh-mutant-astrocytoma"),
         ("ASCO Post 2021 (second interim)", "https://ascopost.com/articles/2021/05-may/adjuvant-and-concurrent-temozolomide-in-1p19q-non-co-deleted-anaplastic-glioma-survival-benefit-analysis/")],
   tags=["Final results read in journal reports; Lancet Oncol paper not opened"])

RTOG9402 = E("RTOG 9402 (RTOG, USA and Canada)", "PCV before RT vs RT alone, anaplastic oligodendroglioma and oligoastrocytoma: long-term results", [
    "Randomized phase III. 291 eligible patients. RT 59.4 Gy in 33 fractions, with or without 4 cycles of PCV before RT.",
    "Cairncross G, Wang M, Shaw E, et al. J Clin Oncol 2013;31(3):337-343. " + doi("10.1200/JCO.2012.43.2674") + ", " + pm(23071247) + ". Median follow-up 11.3 years.",
    "All patients: median overall survival 4.6 vs 4.7 years, HR 0.79 (0.60-1.04). 1p/19q codeleted: 14.7 vs 7.3 years, HR 0.59 (0.37-0.95); PFS 8.4 vs 2.9 years, HR 0.47 (0.30-0.72). Non-codeleted: 2.6 vs 2.7 years, HR 0.85 (0.58-1.23).",
    "Toxicity: more acute toxicity with PCV; 2 early deaths from neutropenia.",
    "Conclusion: PCV plus RT may be especially effective in codeleted tumours (unplanned analysis).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3732012")])

EORTC26951 = E("EORTC 26951 (EORTC Brain Tumor Group)", "RT vs RT followed by 6 cycles of PCV, anaplastic oligodendroglial tumours: long-term results", [
    "Randomized phase III. 368 patients. RT 59.4 Gy, alone or followed by 6 cycles of PCV.",
    "van den Bent MJ, Brandes AA, Taphoorn MJB, et al. J Clin Oncol 2013;31(3):344-350. " + doi("10.1200/JCO.2012.43.2229") + ", " + pm(23071237) + ". Median follow-up 140 months.",
    "Overall survival 42.3 vs 30.6 months, HR 0.75 (0.60-0.95). 1p/19q codeleted (n=80): not reached vs 112 months, HR 0.56 (0.31-1.03).",
    "Conclusion: adding PCV after RT improved overall and progression-free survival; codeleted tumours seemed to benefit more.",
], read=[("abstract (University of Groningen)", "https://research.rug.nl/en/publications/adjuvant-procarbazine-lomustine-and-vincristine-chemotherapy-in-n/")])

NOA04 = E("NOA-04 (German Neuro-Oncology Working Group)", "RT first vs chemotherapy first (PCV or temozolomide), anaplastic glioma: long-term results", [
    "Randomized phase III. 318 patients randomised 2:1:1 to RT, PCV or temozolomide, with the other modality at progression.",
    "Wick W, Roth P, Hartmann C, et al. Neuro Oncol 2016;18(11):1529-1537. " + doi("10.1093/neuonc/now133") + ", " + pm(27370396) + ". Median follow-up 9.5 years.",
    "RT vs chemotherapy: time to treatment failure 4.6 vs 4.4 years, HR 0.99 (0.74-1.33); PFS 2.5 vs 2.7 years; overall survival 8 vs 6.5 years, HR 1.11 (0.8-1.55). "
    "In CIMP-codeleted tumours, PFS was 9.4 years with PCV, 4.46 years with temozolomide and 8.67 years with RT (PCV vs temozolomide HR 0.39, 0.17-0.92; exploratory).",
    "Conclusion: no subgroup did better with chemotherapy first than with RT first; molecular class predicted outcome better than histology.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5063521/")])

CODEL = E("CODEL (Alliance N0577, EORTC 26081, NCIC CEC.2)", "RT vs RT + temozolomide vs temozolomide alone, 1p/19q-codeleted anaplastic oligodendroglioma (first design)", [
    "Randomized phase III, 36 patients (12 per arm) before the trial was redesigned. RT 59.4 Gy in 33 fractions. The temozolomide-alone arm was then dropped and the trial now compares RT + PCV with RT + temozolomide; no results of the new design were found.",
    "Jaeckle KA, Ballman KV, van den Bent M, et al. Neuro Oncol 2021;23(3):457-467. " + doi("10.1093/neuonc/noaa168") + ", " + pm(32678879) + ". Median follow-up 7.5 years.",
    "PFS with temozolomide alone vs the RT arms: median 2.9 years vs not reached, HR 3.12 (95% CI 1.26-7.69). Overall survival not significantly different, HR 2.14 (0.53-8.61).",
    "Conclusion: temozolomide alone gave shorter PFS than the RT arms; treatment should include RT and chemotherapy.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7992874")], tags=["Small, stopped design"])

NMA_CODEL = E("Network meta-analysis (Costa Santos 2025)", "RT + PCV vs RT + temozolomide vs RT, 1p/19q-codeleted anaplastic oligodendroglioma", [
    "8 studies, 2416 patients; includes non-randomised data, and no trial has compared RT + PCV with RT + temozolomide directly.",
    "D'Alma Costa Santos MD et al. BMC Cancer 2025;25:1779. " + doi("10.1186/s12885-025-15085-w") + ", " + pm(41254593) + ".",
    "RT + PCV vs RT: overall survival HR 0.617 (0.465-0.819). RT + temozolomide vs RT: HR 0.913 (0.666-1.252). RT + PCV vs RT + temozolomide: overall survival HR 0.676 (0.585-0.781), PFS HR 0.431 (0.325-0.570). Most studies predate molecular criteria.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12625344")], tags=["Meta-analysis"])

# ---- glioblastoma
STUPP = E("EORTC 26981-22981 / NCIC CE.3", "RT 60 Gy alone vs RT with concomitant and adjuvant temozolomide: 5-year results", [
    "Randomized phase III, 573 patients. RT 60 Gy in 30 fractions; temozolomide 75 mg/m2 daily during RT, then up to 6 cycles of 150-200 mg/m2 on days 1-5 every 28 days. First report: Stupp R et al. N Engl J Med 2005.",
    "Stupp R et al. Lancet Oncol 2009;10(5):459-466. " + doi("10.1016/S1470-2045(09)70025-7") + ".",
    "Median overall survival 14.6 vs 12.1 months, HR 0.6 (0.5-0.7). Overall survival at 2 years 27.2% vs 10.9%; at 5 years 9.8% vs 1.9%.",
    "MGMT methylated: median overall survival 23.4 vs 15.3 months. Unmethylated: 12.6 vs 11.8 months; 2-year 14.8% vs 1.8%.",
    "Conclusion: the benefit lasted through 5 years; MGMT methylation was the strongest predictor of outcome and of benefit from temozolomide.",
], read=[("abstract (Princess Maxima Center)", "https://pure.prinsesmaximacentrum.nl/en/publications/effects-of-radiotherapy-with-concomitant-and-adjuvant-temozolomid/"),
         ("full text (University at Buffalo)", "https://ubneuro-ccohan.webapps.buffalo.edu/lectures/Lancet-Temozolomide.pdf")])

RTOG0525 = E("RTOG 0525 (RTOG)", "standard vs dose-dense adjuvant temozolomide", [
    "Randomized phase III, 833 patients randomised after starting chemoradiation. Standard 150-200 mg/m2 on days 1-5 vs dose-dense 75-100 mg/m2 on days 1-21, every 28 days.",
    "Gilbert MR, Wang M, Aldape KD, et al. J Clin Oncol 2013;31(32):4085-4091. " + doi("10.1200/JCO.2013.49.6968") + ", " + pm(24101040) + ". Median follow-up 31.5 months.",
    "Median overall survival 16.6 vs 14.9 months, HR 1.03 (0.88-1.20). PFS 5.5 vs 6.7 months, HR 0.87 (0.75-1.00). No benefit in either MGMT group.",
    "Toxicity: grade 3 or worse 34% vs 53%, mainly lymphopenia and fatigue.",
    "Conclusion: dose-dense temozolomide did not improve efficacy; MGMT methylation was confirmed as prognostic.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3816958")])

CETEG = E("CeTeG / NOA-09 (Germany)", "lomustine-temozolomide vs standard temozolomide with RT, MGMT-methylated glioblastoma", [
    "Randomized, open-label phase III, 141 patients aged 18-70. Lomustine 100 mg/m2 on day 1 plus temozolomide 100-200 mg/m2 on days 2-6 of 6-weekly courses, up to 6, vs standard temozolomide. RT 59-60 Gy in 30-33 fractions.",
    "Herrlinger U, Tzaridis T, Mack F, et al. Lancet 2019;393:678-688. " + pm(30782343) + ".",
    "Modified intention-to-treat overall survival 48.1 vs 31.4 months, HR 0.60 (0.35-1.03), stratified log-rank p=0.0492. PFS 16.7 months in both arms.",
    "Toxicity: grade 3 or worse adverse events 59% vs 51%; no treatment-related deaths.",
    "Conclusion: lomustine-temozolomide might improve survival in MGMT-methylated glioblastoma; the trial is small and overall and progression-free survival results differ, so interpret with caution.",
], read=[("full text (University of Freiburg)", "https://www.uniklinik-freiburg.de/fileadmin/mediapool/07_kliniken/nch_neurochir/publikationen/HerrlingerCeTeG-NOA09-Lancet2019.pdf")])

GEINO = E("GEINO 14-01 (Spain)", "6 vs 12 cycles of adjuvant temozolomide", [
    "Randomized phase II, 159 progression-free patients randomised after 6 adjuvant cycles.",
    "Balana C, Vaz MA, Sepulveda JM, et al. Neuro Oncol 2020;22(12):1851-1861. " + doi("10.1093/neuonc/noaa107") + ", " + pm(32328662) + ". Median follow-up 33.4 months.",
    "Median PFS 7.7 vs 9.5 months, HR 0.99 (0.71-1.38); overall survival 23.3 vs 18.2 months, HR 1.30 (0.90-1.88). More lymphopenia, thrombocytopenia and nausea with 12 cycles.",
    "Conclusion: continuing beyond 6 cycles added toxicity without benefit.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7746946")], tags=["Randomised phase II"])

AVAGLIO = E("AVAglio (international)", "RT + temozolomide with bevacizumab vs placebo", [
    "Randomized, double-blind phase III, 921 patients. Bevacizumab 10 mg/kg every 2 weeks during chemoradiation and maintenance, then 15 mg/kg every 3 weeks.",
    "Chinot OL, Wick W, Mason W, et al. N Engl J Med 2014;370:709-722. " + pm(24552318) + ". Safety: Saran F et al. Neuro Oncol 2016;18(7):991-1001.",
    "PFS 10.6 vs 6.2 months, HR 0.64. Overall survival 16.8 vs 16.7 months, HR 0.88 (not significant).",
    "Toxicity: grade 3 or worse adverse events 66.8% vs 51.3%; arterial thromboembolism 5.0% vs 1.3%.",
    "Conclusion: bevacizumab lengthened PFS and kept quality of life and performance status longer, but did not improve survival.",
], read=[("ESMO news", "https://www.esmo.org/Oncology-News/Bevacizumab-Fails-to-Improve-Overall-Survival-in-First-Line-Treatment-for-Glioblastoma"),
         ("Saran 2016 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4896538")], tags=["NEJM paper not opened; figures from ESMO report and safety paper"])

RTOG0825 = E("RTOG 0825 (NRG/RTOG)", "RT + temozolomide with bevacizumab vs placebo", [
    "Randomized, double-blind phase III, 637 patients. Bevacizumab or placebo 10 mg/kg every 2 weeks from week 4 of RT, for up to 12 maintenance cycles.",
    "Gilbert MR, Dignam JJ, Armstrong TS, et al. N Engl J Med 2014;370(8):699-708. " + doi("10.1056/NEJMoa1308573") + ", " + pm(24552317) + ".",
    "Overall survival 15.7 vs 16.1 months, HR 1.13, p=0.21. PFS 10.7 vs 7.3 months, HR 0.79 (0.66-0.94), short of the preset significance level.",
    "Patients on bevacizumab had more decline in cognition, symptoms and quality of life.",
    "Conclusion: first-line bevacizumab did not improve survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4201043")])

COCHRANE_BEV = E("Cochrane review (Ameratunga 2018)", "anti-angiogenic therapy for high-grade glioma", [
    "11 RCTs, 3743 patients; 8 first-line trials.",
    "Ameratunga M, Pavlakis N, Wheeler H, et al. Cochrane Database Syst Rev 2018;(11):CD008218. " + doi("10.1002/14651858.CD008218.pub4") + ".",
    "First-line: overall survival HR 0.93 (0.86-1.02), PFS HR 0.75 (0.69-0.82), both high certainty.",
    "Conclusion: anti-angiogenic therapy does not improve overall survival in newly diagnosed glioblastoma.",
], read=[("Cochrane abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD008218.pub4/pdf/CDSR/CD008218/CD008218_abstract.pdf")], tags=["Meta-analysis"])

EF14 = E("EF-14 (international, 83 sites)", "maintenance temozolomide with vs without Tumor Treating Fields", [
    "Randomized, open-label phase III (no sham device), 695 patients randomised 2:1 after chemoradiation, a median 3.8 months after diagnosis. TTFields 200 kHz, at least 18 hours a day.",
    "Stupp R, et al. JAMA 2017;318(23):2306-2316. " + doi("10.1001/jama.2017.18718") + ", " + pm(29260225) + ". Median follow-up 40 months.",
    "PFS 6.7 vs 4.0 months, HR 0.63 (0.52-0.76). Overall survival 20.9 vs 16.0 months, HR 0.63 (0.53-0.76); 5-year 13% vs 5%. Times are measured from randomisation.",
    "Toxicity: systemic adverse events 48% vs 44%; mild to moderate skin reaction under the arrays 52%.",
    "Conclusion: adding TTFields to maintenance temozolomide improved progression-free and overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/5820703")])

TRIDENT = E("TRIDENT / EF-32 (global)", "TTFields started with chemoradiation vs started with maintenance temozolomide", [
    "Randomized, open-label phase III, 981 patients randomised before chemoradiation. Both arms received TTFields; the control arm started them at maintenance, as in EF-14.",
    "ASTRO 2026 Annual Meeting, late-breaking abstract LBA 04.",
    "Overall survival 17.7 vs 17.5 months, HR 0.953 (0.82-1.10), p=0.52. PFS did not differ. About 25% in each arm never started the maintenance phase.",
    "Post hoc, MGMT-methylated patients who used the device per protocol during chemoradiation: 33.8 vs 23.8 months, HR 0.683 (0.484-0.963); hypothesis-generating only.",
    "Toxicity: device-related adverse events 76.2% vs 59.2%, mostly grade 1-2 skin.",
    "Conclusion: TTFields during chemoradiation were feasible and safe but did not improve overall survival.",
], read=[("ASTRO abstract", "https://amportal.astro.org/sessions/lba-01-22916/trident-phase-3-trial-of-tumor-treating-fields-ttfields-therapy-concurrent-with-temozolomide-113296"),
         ("Targeted Oncology", "https://www.targetedonc.com/view/phase-3-trident-trial-misses-survival-end-point-in-glioblastoma")], tags=["Congress report only"])

BALLO = E("Meta-analysis (Ballo 2023)", "TTFields + standard care vs standard care, newly diagnosed glioblastoma", [
    "EF-14 plus 8 retrospective cohorts; 1430 patients pooled for overall survival. Funded by the device maker; done before TRIDENT.",
    "Ballo MT, Conlon P, Lavy-Shahaf G, et al. J Neurooncol 2023;164(1):1-9. " + doi("10.1007/s11060-023-04348-w") + ", " + pm(37493865) + ".",
    "Pooled overall survival HR 0.63 (0.53-0.75).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10462574/")], tags=["Meta-analysis"])

SPECTRO = E("SPECTRO GLIO (France)", "60 Gy in 30 fractions vs a simultaneous boost to 72 Gy guided by MR spectroscopy, with temozolomide", [
    "Randomized phase III, 180 patients (closed early for slow accrual). Boost 72 Gy in 30 fractions (2.4 Gy) to spectroscopic abnormality, tumour bed or residual enhancement.",
    "Laprie A, Noel G, Chaltiel L, et al. Neuro Oncol 2024;26(1):153-163. " + doi("10.1093/neuonc/noad119") + ", " + pm(37417948) + ". Median follow-up 43.9 months.",
    "Overall survival 22.6 vs 22.2 months, HR 0.90 (0.64-1.27). PFS 8.6 vs 7.8 months. Nearly all relapses were local.",
    "Toxicity: grade 3 25% vs 24.1%; neurological deficits more frequent with the boost (67.5% vs 51.1%).",
    "Conclusion: the extra dose was well tolerated but did not improve overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10768994")])

INTRAGO = E("INTRAGO II (18 centres, 7 countries)", "maximal resection with an intraoperative RT boost vs resection alone, both followed by 60 Gy + temozolomide", [
    "Randomized, open-label phase III; 298 patients analysed. Kilovoltage intraoperative RT, 30 Gy at the cavity surface (20-25 Gy near organs at risk).",
    "Giordano FA, et al. Lancet Oncol 2026. Median follow-up 17.2 months.",
    "PFS 11.0 vs 11.4 months, HR 1.1 (0.85-1.44). Overall survival 17.7 vs 18.7 months, HR 1.2 (0.91-1.54). Local recurrence 72% vs 71% of progressions.",
    "Toxicity: grade 3-4 seizures 13% vs 7%; radiation necrosis 7% vs 2%; treatment-related serious adverse events 26% vs 19%.",
    "Conclusion: intraoperative dose escalation did not improve PFS, overall survival or local control and caused more serious adverse events.",
], read=[("ASCO Post", "https://ascopost.com/news/july-2026/radiotherapy-dose-escalation-with-intraoperative-radiotherapy-vs-surgery-alone-in-glioblastoma/"),
         ("OncoDaily", "https://oncodaily.com/radiotherapy/intrago-ii-radiotherapy")], tags=["Read in journal reports; Lancet Oncol paper not opened"])

BN001 = E("NRG BN001 (NRG Oncology)", "dose-intensified RT to 75 Gy in 30 fractions (photon IMRT or protons) vs 60 Gy photons, with temozolomide", [
    "Randomized phase II, 1:2. Photon cohort 229 eligible patients; proton cohort 193 (2014-2022), powered with one-sided alpha 0.15.",
    "Photon cohort (ASTRO 2020): median overall survival 18.7 vs 16.3 months, not significant; PFS HR 1.23 (0.93-1.64).",
    "Proton cohort (ASTRO 2025, LBA 15): 75 Gy protons vs 60 Gy photons, median overall survival 22.8 vs 22.0 months, HR 0.81 (70% CI 0.67-0.98), p=0.11. Grade 4 or worse neurological toxicity 5% vs 1.8%.",
    "Conclusion: photon dose escalation did not improve survival; proton dose escalation met the preset signal for a phase III trial.",
], read=[("ASCO Post 2025", "https://ascopost.com/articles/2025/10-october/dose-intensified-proton-therapy-for-newly-diagnosed-glioblastoma/"),
         ("News-Medical 2020", "https://www.news-medical.net/news/20201027/Preliminary-analysis-of-photon-therapy-treatment-group-1-shows-no-significant-differences-between-arms.aspx")],
   tags=["Randomised phase II", "Congress report only"])

MDACC_PROTON = E("MD Anderson proton vs IMRT (USA)", "protons vs IMRT, 60 Gy in 30 fractions with temozolomide", [
    "Randomized phase II, 67 treated patients. Primary endpoint time to cognitive failure.",
    "Brown PD, Chung C, Liu DD, et al. Neuro Oncol 2021;23(8):1337-1347. " + doi("10.1093/neuonc/noab040") + ", " + pm(33647972) + ". Median follow-up 48.7 months.",
    "Time to cognitive failure HR 0.88 (0.45-1.75). Overall survival 21.2 (IMRT) vs 24.5 months (protons), HR 0.86 (0.49-1.50).",
    "Toxicity: fewer grade 2 or worse toxicities per patient with protons (0.35 vs 1.15); patient-reported fatigue at 6 months 24% vs 58% (exploratory).",
    "Conclusion: protons did not delay cognitive failure but reduced toxicity and fatigue; protons outside trials to prevent cognitive decline are not justified.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8328012")], tags=["Randomised phase II"])

KUMAR = E("Kumar 2020 (India)", "RTOG-style volumes (oedema + 2 cm) vs MD Anderson-style volumes (GTV + 2 cm, boost + 0.5 cm)", [
    "Randomized, 50 patients. 60 Gy (40 Gy + 20 Gy boost) with temozolomide.",
    "Kumar N, Kumar R, Sharma SC, et al. Neuro Oncol Pract 2020;7(1):86-93. " + doi("10.1093/nop/npz024") + ", " + pm(32257287) + ".",
    "Median PFS 8.8 vs 6.1 months and overall survival 17 vs 12 months, favouring the smaller volumes; failure patterns did not differ. Small trial without molecular data.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7104885")], tags=["Randomised phase II"])

ZHONG = E("Zhong 2025 (China, single centre)", "smaller target volumes with moderately hypofractionated SIB-IMRT vs standard 60 Gy in 30 fractions, high-grade glioma", [
    "Randomized, 154 patients aged 18-70 (108 glioblastoma, 46 grade 3). 64-66 Gy / 60 Gy / 54 Gy in 27 fractions vs 60 Gy in 30, with temozolomide.",
    "Zhong L, Zhou P, Chen L, et al. JAMA Netw Open 2025;8(7):e2523053. " + doi("10.1001/jamanetworkopen.2025.23053") + ". Median follow-up 22 months.",
    "PFS 15.5 vs 13.5 months (p=0.89); overall survival 27.0 vs 21.0 months (p=0.24). Clinical target volume about 22.5% smaller; no more out-of-field recurrences. Grade 3-4 adverse events 5.3% vs 3.8%.",
], read=[("JAMA Netw Open abstract", "https://jamanetwork.com/journals/jamanetworkopen/article-abstract/2836783")])

HART = E("HART-GBM (India)", "60 Gy in 30 fractions vs a simultaneous boost of 60 Gy in 20 fractions, with temozolomide", [
    "Randomized phase II, 89 patients (median age about 45). Mallick S et al. J Neurooncol 2018;140:75-82.",
    "Median overall survival 18.1 vs 25.2 months, p=0.3; PFS 14.1 vs 13.1 months. One radionecrosis with hypofractionation.",
    "No phase III trial of hypofractionation in fit, younger adults was found. A meta-analysis of mostly non-randomised series (Chidley P et al. J Neurooncol 2022;160(2):361-374, " + doi("10.1007/s11060-022-04151-z") + ") pooled a median overall survival of 17.5 months with moderate hypofractionation. An Alberta randomised phase II trial (ages 18-70) has been presented at ASTRO, but its results could not be read.",
], read=[("Chidley 2022 meta-analysis (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9648463/")], tags=["Randomised phase II", "Read in a meta-analysis table only"])

FAILED = [
    E("CENTRIC (EORTC)", "chemoradiation with or without cilengitide, MGMT-methylated", [
        "Phase III, 545 patients. Stupp R, et al. Lancet Oncol 2014;15(10):1100-1108. " + doi("10.1016/S1470-2045(14)70379-1") + ".",
        "Median overall survival 26.3 months in both arms, HR 1.02 (0.81-1.29)."],
      read=[("abstract (Erasmus University)", "https://pure.eur.nl/en/publications/cilengitide-combined-with-standard-treatment-for-patients-with-ne/")]),
    E("CheckMate 498 (international)", "RT + nivolumab vs RT + temozolomide, MGMT-unmethylated", [
        "Phase III, 560 patients. Omuro A, Brandes AA, Carpentier AF, et al. Neuro Oncol 2023;25(1):123-134. " + doi("10.1093/neuonc/noac099") + ", " + pm(35419607) + ".",
        "Overall survival 13.4 vs 14.9 months, HR 1.31 (1.09-1.58). Conclusion: nivolumab cannot replace temozolomide."],
      read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9825306")]),
    E("CheckMate 548 (international)", "chemoradiation with nivolumab vs placebo, MGMT-methylated or indeterminate", [
        "Phase III, 716 patients. Lim M, Weller M, Idbaih A, et al. Neuro Oncol 2022;24(11):1935-1949. " + doi("10.1093/neuonc/noac116") + ", " + pm(35511454) + ".",
        "Overall survival 28.9 vs 32.1 months, HR 1.1 (0.9-1.3); PFS 10.6 vs 10.3 months. Treatment-related grade 3-4 adverse events 52.4% vs 33.6%."],
      read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9629431")]),
    E("NRG BN007", "RT + ipilimumab and nivolumab vs RT + temozolomide, MGMT-unmethylated", [
        "Randomized phase II, 159 patients. Lassman AB, et al. J Clin Oncol 2025. " + doi("10.1200/JCO-25-00618") + ".",
        "PFS 7.7 vs 8.5 months, HR 1.47 (95% CI 0.98-2.2); will not go on to phase III."],
      read=[("ASCO Post", "https://ascopost.com/articles/2025/08-august/glioblastoma-dual-immunotherapy-plus-radiotherapy-in-newly-diagnosed-mgmt-unmethylated-disease/")], tags=["Randomised phase II"]),
    E("ACT IV (22 countries)", "rindopepimut vs control with adjuvant temozolomide, EGFRvIII-positive", [
        "Phase III, 745 patients. Weller M, et al. Lancet Oncol 2017;18(10):1373-1385. " + doi("10.1016/S1470-2045(17)30517-X") + ".",
        "Minimal residual disease: overall survival 20.1 vs 20.0 months, HR 1.01 (0.79-1.30)."],
      read=[("full text (CORE)", "https://core.ac.uk/download/132293321.pdf")]),
    E("INTELLANCE-1 / RTOG 3508", "chemoradiation with depatuxizumab mafodotin vs placebo, EGFR-amplified", [
        "Phase III, 639 patients. Lassman AB, Pugh SL, Wang TJC, et al. Neuro Oncol 2023;25(2):339-350. " + doi("10.1093/neuonc/noac173") + ", " + pm(35849035) + ".",
        "Overall survival 18.9 vs 18.7 months, HR 1.02 (0.82-1.26). Corneal epitheliopathy 94%."],
      read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9925712")]),
    E("EORTC 1709 / CCTG CE.8", "chemoradiation with or without marizomib", [
        "Phase III, 749 patients. Neuro Oncol 2024;26(9):1670-1682. " + doi("10.1093/neuonc/noae053") + ", " + pm(38502052) + ".",
        "Overall survival 17 vs 16.5 months, HR 1.04; more toxicity with marizomib."],
      read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/38502052/")]),
    E("Alliance A071102", "adjuvant temozolomide with veliparib vs placebo, MGMT-hypermethylated", [
        "Phase II/III, 447 patients. Sarkaria JN, Ballman KV, Kizilbash SH, et al. JAMA Oncol 2024;10(12):1637-1644. " + doi("10.1001/jamaoncol.2024.4361") + ", " + pm(39480453) + ".",
        "Overall survival 28.1 vs 24.8 months, adjusted HR 0.93 (90% CI 0.78-1.12), not significant. Grade 3-4 haematological toxicity 49.8% vs 23.5%."],
      read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11528341")]),
]

# ---- elderly
ELDERLY = [
    E("ANOCEF (France)", "focal RT 50 Gy in 28 fractions + supportive care vs supportive care alone, age 70 or more", [
        "Randomized phase III, 85 patients (81 glioblastoma), KPS 70 or more; stopped at the first interim analysis.",
        "Keime-Guibert F, Chinot O, Taillandier L, et al. N Engl J Med 2007. " + pm(17429084) + ". Median follow-up 21 weeks.",
        "Median overall survival 29.1 vs 16.9 weeks, HR 0.47 (0.29-0.76). Quality of life and cognition did not differ; no severe RT toxicity.",
        "Conclusion: RT modestly improves survival in older patients without reducing quality of life."],
      read=[("abstract (themednet)", "https://www.themednet.org/publications/radiotherapy-for-glioblastoma-in-the-elderly")]),
    E("Roa 2004 (Canada)", "60 Gy in 30 fractions vs 40 Gy in 15 fractions, age 60 or more", [
        "Randomized, 100 patients. Roa W, Brasher PM, Bauman G, et al. J Clin Oncol 2004. " + pm(15051755) + ".",
        "Survival 5.1 vs 5.6 months, p=0.57. More patients needed higher steroid doses after 60 Gy (49% vs 23%).",
        "Conclusion: the short course is a reasonable option for older patients."],
      read=[("abstract (themednet)", "https://themednet.org/publications/abbreviated-course-of-radiation-therapy-in-older-patients-with-glioblastoma-multiforme-a-prospective-randomized-clinical-trial")]),
    E("Nordic trial (7 countries)", "temozolomide vs 34 Gy in 10 fractions vs 60 Gy in 30 fractions, age 60 or more", [
        "Randomized phase III, 342 patients. Temozolomide 200 mg/m2 days 1-5 every 28 days, up to 6 cycles.",
        "Malmström A, et al. Lancet Oncol 2012. " + pm(22877848) + ".",
        "Median overall survival: temozolomide 8.3 vs 60 Gy 6.0 months, HR 0.70 (0.52-0.93); 34 Gy 7.5 months vs 60 Gy, HR 0.85 (0.64-1.12). Over age 70: temozolomide vs 60 Gy HR 0.35 (0.21-0.56); 34 Gy vs 60 Gy HR 0.59 (0.37-0.93).",
        "With temozolomide, MGMT-methylated tumours did better (9.7 vs 6.8 months, HR 0.56).",
        "Conclusion: 60 Gy gave poor results, especially over 70; temozolomide and hypofractionated RT are both standard options."],
      read=[("abstract (QxMD)", "https://www.qxmd.com/r/22877848")]),
    E("NOA-08 (Germany)", "dose-dense temozolomide alone vs RT 60 Gy alone, age over 65", [
        "Randomized phase III non-inferiority trial, 373 patients analysed, KPS 60 or more. Temozolomide 100 mg/m2 one week on, one week off.",
        "Wick W, et al. Lancet Oncol 2012;13(7):707-715. " + pm(22578793) + ".",
        "Overall survival 8.6 vs 9.6 months, HR 1.09 (0.84-1.42), non-inferior. Event-free survival in MGMT-methylated tumours 8.4 (temozolomide) vs 4.6 months (RT); in unmethylated 3.3 vs 4.6 months.",
        "Conclusion: temozolomide alone was non-inferior to RT alone; MGMT status helps choose between them."],
      read=[("abstract (TU Dresden)", "https://fis.tu-dresden.de/portal/en/publications/temozolomide-chemotherapy-alone-versus-radiotherapy-alone-for-malignant-astrocytoma-in-the-elderly(fccd52f9-ef9c-4e77-85f3-13278619ccc1).html")]),
    E("IAEA trial (international)", "25 Gy in 5 fractions vs 40 Gy in 15 fractions, elderly and/or frail patients", [
        "Randomized phase III non-inferiority trial, 98 patients. Roa W, Kepka L, Kumar N, et al. J Clin Oncol 2015. " + pm(26392096) + ". Median follow-up 6.3 months.",
        "Overall survival 7.9 vs 6.4 months, p=0.988; PFS 4.2 months in both arms; quality of life did not differ.",
        "Conclusion: the 1-week course is an option for elderly and/or frail patients."],
      read=[("abstract (QxMD)", "https://read.qxmd.com/read/26392096/international-atomic-energy-agency-randomized-phase-iii-study-of-radiation-therapy-in-elderly-and-or-frail-patients-with-newly-diagnosed-glioblastoma-multiforme")]),
    E("CCTG CE.6 / EORTC 26062 / TROG 08.02", "40 Gy in 15 fractions with or without concurrent and adjuvant temozolomide, age 65 or more", [
        "Randomized phase III, 562 patients, median age 73.",
        "Perry JR, Laperriere N, O'Callaghan CJ, et al. N Engl J Med 2017;376(11):1027-1037. " + doi("10.1056/NEJMoa1611977") + ", " + pm(28296618) + ".",
        "Overall survival 9.3 vs 7.6 months, HR 0.67 (0.56-0.80); PFS 5.3 vs 3.9 months, HR 0.50. MGMT methylated: 13.5 vs 7.7 months, HR 0.53 (0.38-0.73). Unmethylated: 10.0 vs 7.9 months, HR 0.75 (0.56-1.01), p=0.055.",
        "MGMT re-analysis (Hegi ME et al. Neuro Oncol 2024;26(10):1867-1875, " + doi("10.1093/neuonc/noae108") + "): with a validated cut-off, patients with truly unmethylated tumours got no clear benefit from temozolomide, alone (Nordic and NOA-08) or added to RT (CE.6).",
        "Conclusion: adding temozolomide to short-course RT prolonged survival."],
      read=[("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/short-course-radiation-plus-temozolomide-in-elderly-patients-with"),
            ("Hegi 2024 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11449086")]),
    E("Cochrane network meta-analysis (Hanna 2020)", "treatment of newly diagnosed glioblastoma in older people", [
        "12 RCTs, about 1818 patients. Hanna C, Lawrie TA, Rogozinska E, et al. Cochrane Database Syst Rev 2020;CD013261. " + doi("10.1002/14651858.CD013261.pub2") + ".",
        "Chemoradiation vs 40 Gy RT alone: overall survival HR 0.67 (0.56-0.80), high certainty. Temozolomide alone vs chemoradiation: HR 1.42 (1.01-1.98), low certainty.",
        "Conclusion: in fitter older people chemoradiation probably prolongs survival compared with RT and may compared with temozolomide alone."],
      read=[("Cochrane abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD013261.pub2/pdf/CDSR/CD013261/CD013261_abstract.pdf")], tags=["Meta-analysis"]),
]


def low_grade():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<p>The 2021 WHO classification (CNS5) no longer uses "low-grade glioma" as a diagnosis: grade 2 diffuse gliomas are now <b>astrocytoma, IDH-mutant</b> or <b>oligodendroglioma, IDH-mutant and 1p/19q-codeleted</b>, and IDH-wildtype tumours with glioblastoma features are glioblastoma (see the figure below). Since this page was written:</p>
<ul>
<li><b>RTOG 9802</b> long-term results showed longer overall survival with RT followed by PCV than with RT alone (13.3 vs 7.8 years), and its molecular analysis found benefit in both IDH-mutant subgroups.</li>
<li><b>EORTC 22033-26033</b> mature results (2026) found no difference in progression-free or overall survival between RT alone and temozolomide alone, overall or by molecular subtype.</li>
<li><b>INDIGO</b> showed that vorasidenib lengthens PFS in grade 2 IDH-mutant glioma after surgery alone, so RT and chemotherapy can be deferred in some patients; overall survival has not been reported.</li>
<li>EANO (2021), ASCO-SNO (2022, updated 2025) and ESTRO-EANO (2024) guidelines are summarised in orange boxes below.</li>
</ul>""")
    guide_sys = G("after:RT_+/-_Chemotherapy", "EANO 2021 and ASCO-SNO 2022/2025: grade 2 IDH-mutant glioma", [
        ("EANO, astrocytoma grade 2", "Watch and wait only in selected patients (younger, gross total resection, no symptoms beyond seizures). When treatment is needed, standard is involved-field RT followed by PCV (RTOG 9802); 50-54 Gy in 1.8-2 Gy fractions, followed by PCV or temozolomide. Early RT prolongs PFS, not overall survival.", "Class II, level B"),
        ("EANO, oligodendroglioma grade 2", "Watch and wait is justified after gross total resection, and may apply under 40 with incomplete resection and no deficit beyond epilepsy. If treated: RT 50-54 Gy followed by PCV; chemotherapy alone is investigational.", "Class III, level B"),
        ("ASCO-SNO, oligodendroglioma grade 2", "Offer RT + PCV (rec 1.1); temozolomide is a reasonable alternative when toxicity is a concern. Initial treatment may be deferred in some patients with favourable factors or toxicity concerns (rec 1.2).", "Moderate quality, strong (RT + PCV)"),
        ("ASCO-SNO, astrocytoma grade 2", "Offer RT + adjuvant chemotherapy, temozolomide or PCV (rec 1.4); treatment may be deferred in favourable patients (rec 1.5). Reference regimen: 54 Gy in 30 fractions (RTOG 9802).", "Moderate quality, strong"),
        ("ASCO-SNO 2025 update (vorasidenib)", "Rec 1.2.1 and 1.5.1: vorasidenib may be offered for grade 2 IDH-mutant oligodendroglioma or astrocytoma when, after one or more surgeries, RT and chemotherapy have been or can be deferred. Adults only.", "Evidence rating not read"),
    ], "From: Weller M, van den Bent M, Preusser M, et al. EANO guidelines on the diagnosis and treatment of diffuse gliomas of adulthood. Nat Rev Clin Oncol 2021;18(3):170-186 ("
       + doi("10.1038/s41571-020-00447-z") + ", " + pm(33293629) + "); Mohile NA, Messersmith H, Gatson NTN, et al. Therapy for diffuse astrocytic and oligodendroglial tumors in adults: ASCO-SNO guideline. Neuro Oncol 2022;24(3):358-383 ("
       + doi("10.1093/neuonc/noab279") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8917406", "PMC") + "); ASCO-SNO rapid recommendation update, J Clin Oncol 2025 (" + doi("10.1200/JCO-25-00250")
       + "), read through " + a("https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-643-du-5-mai-2025/therapy-for-diffuse-astrocytic-and-oligodendroglial-tumors-in-adults-asco-sno-guideline-rapid-recommendation-update", "a summary") + ". Summarised in NeoRO's words.")
    guide_estro = G("after:Adjuvant_RT_Dose", "ESTRO-EANO 2024: target delineation and dose for IDH-mutant grade 2-3 glioma", [
        ("Imaging", "Planning MRI at 3T if possible (1.5T acceptable), 3D isotropic 1 mm or less with 3D FLAIR and 3D T1 before and after contrast, taken at the start of planning. Amino acid PET (FET, MET, FDOPA) is optional but valuable for delineation.", ""),
        ("GTV", "Resection cavity plus residual tumour. In grade 2, T2/FLAIR abnormality thought to be tumour is included; in grade 3, T2/FLAIR change that looks like oedema can be left out.", ""),
        ("CTV and PTV", "CTV = GTV + 10 mm (grade 2) or 15 mm (grade 3), trimmed at anatomical barriers but not where spread is possible (hippocampus, corpus callosum). PTV 3 mm or less, depending on set-up.", ""),
        ("Dose", "Grade 2: 50.4 Gy in 28 fractions recommended; 54 Gy in 30 acceptable; 45 Gy in 25 advised against. Grade 3: 59.4 Gy in 33 fractions standard for non-codeleted tumours; do not exceed 60 Gy in 30. Dose follows grade, not histology.", ""),
        ("Organs at risk", "Use the EPTN atlas and constraints. If hippocampal sparing is used, bilateral hippocampus D40% below 7.3 Gy.", ""),
        ("Protons", "No published randomised trials in adults; protons may matter most for younger patients with favourable grade 2 IDH-mutant tumours. IMRT/VMAT are the preferred photon techniques.", ""),
    ], "From: Baumert BG, Jaspers JPM, Keil VC, et al. ESTRO-EANO guideline on target delineation and radiotherapy for IDH-mutant WHO CNS grade 2 and 3 diffuse glioma. Radiother Oncol 2024 ("
       + doi("10.1016/j.radonc.2024.110594") + "; read at " + a("https://www.brainlife.org/fulltext/2024/Baumert_BG241023_RadiotherOncol.pdf", "brainlife.org") + "). Summarised in NeoRO's words.")
    dose_note = HTML("after:Adjuvant_RT_Dose", "<p>The two dose trials on this page (EORTC 22844, 45 vs 59.4 Gy; NCCTG/RTOG/ECOG, 50.4 vs 64.8 Gy) found no benefit from the higher dose. NeoRO has not re-checked their figures.</p>")
    rano = S("after:Prognostic_Factors", "Extent of resection: RANO resect classification (2025)", [
        E("RANO resect group (16 centres)", "classes of residual T2/FLAIR volume after surgery for IDH-mutant grade 2 glioma", [
            "Retrospective cohort, 1391 patients, externally validated in 381. Karschnia P, Young JS, ..., Tonn JC. Lancet Oncol 2025;26(12):1638-1650. " + doi("10.1016/S1470-2045(25)00534-0") + ".",
            "Classes: 1 supramaximal; 2 maximal (0-5 cm3 residual); 3 submaximal (5-25 cm3); 4 minimal (over 25 cm3). 10-year overall survival 98%, 82%, 75% and 48%; 5-year PFS 83%, 44%, 25% and 12%."],
          read=[("abstract (TU Munich)", "https://portal.fis.tum.de/en/publications/a-prognostic-classification-system-for-extent-of-resection-in-idh/")], tags=["Retrospective, prognostic only"]),
    ])
    write("CNS/Low_grade_glioma",
          "Low-grade (grade 2) glioma: WHO 2021 figure; RTOG 9802 long-term and molecular, EORTC 22033 mature 2026, INDIGO (vorasidenib), Cochrane early vs delayed RT, RANO resect; EANO, ASCO-SNO and ESTRO-EANO guidelines",
          D, [top, fig("after:Overview"), rano, dose_note, guide_estro,
              S("after:Early_vs_Delayed_Radiotherapy", "Meta-analysis", [COCHRANE_EARLY]),
              S("after:RT_+/-_Chemotherapy", "RT with or without chemotherapy, and RT vs chemotherapy: long-term results", [RTOG9802, EORTC22033]),
              guide_sys,
              S("after:Observation", "Deferring RT: IDH inhibitor", [INDIGO])])


def anaplastic():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<p>Under the 2021 WHO classification, "anaplastic" tumours are now <b>astrocytoma, IDH-mutant, grade 3</b> or <b>oligodendroglioma, IDH-mutant and 1p/19q-codeleted, grade 3</b>; IDH-wildtype tumours with glioblastoma features count as glioblastoma (see the figure below). Since this page was written:</p>
<ul>
<li><b>CATNON</b> final analysis (2026): 12 cycles of adjuvant temozolomide after RT prolonged survival in IDH-mutant astrocytoma (median 12.5 vs 6.0 years); concurrent temozolomide did not add a significant benefit, and IDH-wildtype tumours did not benefit.</li>
<li>Long-term <b>RTOG 9402</b> and <b>EORTC 26951</b> results support RT with PCV in codeleted tumours; <b>NOA-04</b> found chemotherapy first no better than RT first.</li>
<li><b>CODEL</b>'s first design found shorter PFS with temozolomide alone than with RT.</li>
</ul>""")
    guide = G("after:Adjuvant_RT_+/-_Chemotherapy", "EANO 2021, ASCO-SNO 2022 and ESTRO-EANO 2024: grade 3 IDH-mutant glioma", [
        ("EANO, astrocytoma grade 3", "RT 60 Gy in 1.8-2 Gy fractions (54-60 Gy) followed by about 12 cycles of maintenance temozolomide (CATNON); the role of concurrent temozolomide is uncertain.", "Class II, level B"),
        ("EANO, oligodendroglioma grade 3", "Standard is RT 54-60 Gy followed by PCV (EORTC 26951, RTOG 9402). Watch and wait may be considered under 40 without CDKN2A/B deletion, after gross total resection and without deficits.", "Class II, level B"),
        ("ASCO-SNO", "Oligodendroglioma grade 3: offer RT + PCV (rec 1.3), temozolomide as an alternative when toxicity is a concern. Astrocytoma grade 3: offer RT + adjuvant temozolomide (rec 1.6). Reference regimens 59.4 Gy in 33 fractions.", "Moderate quality, strong"),
        ("ESTRO-EANO dose", "59.4 Gy in 33 fractions is standard for non-codeleted grade 3 tumours; alternatives include 56 Gy in 28, 54-57.6 Gy in 30-32 or a 54/60 Gy SIB; do not exceed 60 Gy in 30. A lower dose for codeleted grade 3 tumours is reasonable but unproven. CTV = GTV + 15 mm.", ""),
    ], "From: Weller M et al. Nat Rev Clin Oncol 2021;18(3):170-186 (" + doi("10.1038/s41571-020-00447-z") + "); Mohile NA et al. Neuro Oncol 2022;24(3):358-383 ("
       + doi("10.1093/neuonc/noab279") + "); Baumert BG et al. Radiother Oncol 2024 (" + doi("10.1016/j.radonc.2024.110594") + "). Summarised in NeoRO's words.")
    write("CNS/Anaplastic_glioma",
          "Anaplastic (grade 3) glioma: WHO 2021 figure; CATNON final 2026, RTOG 9402 and EORTC 26951 long-term, NOA-04, CODEL, network meta-analysis; EANO, ASCO-SNO and ESTRO-EANO guidelines",
          D, [top, fig("after:Overview"),
              S("after:Adjuvant_RT_+/-_Chemotherapy", "RT with or without chemotherapy: final and long-term results", [CATNON, RTOG9402, EORTC26951, CODEL, NMA_CODEL]),
              guide,
              S("after:Adjuvant_RT_vs._Chemotherapy", "Chemotherapy first vs RT first: long-term results", [NOA04])])


def hgg_overview():
    top = HTML("top", "<p>Under the 2021 WHO classification, glioblastoma means <b>glioblastoma, IDH-wildtype, grade 4</b>. An IDH-wildtype diffuse astrocytic glioma also counts as glioblastoma without necrosis or microvascular proliferation if it has TERT promoter mutation, EGFR amplification or +7/-10; an IDH-mutant astrocytoma with necrosis, microvascular proliferation or CDKN2A/B homozygous deletion is <b>astrocytoma, IDH-mutant, grade 4</b>, not glioblastoma (see the figure below). Trials and guidelines on adjuvant treatment are on "
               + wiki("CNS/High_grade_glioma/Adjuvant_therapy", "Adjuvant therapy") + ", and recurrence on " + wiki("CNS/High_grade_glioma/Recurrence", "Recurrence") + ".</p>")
    eor = S("after:Surgery", "Meta-analysis: extent of resection", [
        E("Brown 2016", "gross total vs subtotal resection in glioblastoma", [
            "37 non-randomised studies, 41,117 adults. Brown TJ, Brennan MC, Li M, et al. JAMA Oncol 2016;2(11):1460-1469. " + doi("10.1001/jamaoncol.2016.1373") + ".",
            "Gross total resection: 1-year mortality RR 0.62 (0.56-0.69), 2-year mortality RR 0.84 (0.79-0.89); 1-year PFS RR 0.66 (0.43-0.99). Evidence quality moderate to low."],
          read=[("full text (JAMA Oncology)", "https://jamanetwork.com/journals/jamaoncology/fullarticle/2528564")], tags=["Meta-analysis of non-randomised studies"])])
    write("CNS/High_grade_glioma/Overview", "High-grade glioma overview: WHO 2021 figure and definition of glioblastoma; extent-of-resection meta-analysis",
          D, [top, fig("after:Pathology"), eor])


def adjuvant():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Standard for fit adults</b> (under about 70, good performance status) is still 60 Gy in 30 fractions with concomitant and adjuvant temozolomide (EORTC/NCIC: 5-year survival 9.8% vs 1.9%).</li>
<li><b>Added treatments:</b> only TTFields during maintenance temozolomide (EF-14) improved overall survival in a phase III trial; starting TTFields with chemoradiation (TRIDENT, 2026) added nothing. Dose-dense temozolomide, bevacizumab, cilengitide, nivolumab and several targeted drugs did not improve survival. Lomustine-temozolomide (CeTeG) gave a borderline survival gain in MGMT-methylated tumours in a small trial.</li>
<li><b>RT dose escalation</b> did not help: a spectroscopy-guided 72 Gy boost (SPECTRO GLIO), an intraoperative boost (INTRAGO II) and 75 Gy photons (NRG BN001). 75 Gy with protons met a phase II signal and will go to phase III.</li>
<li><b>Older or frail patients:</b> 40 Gy in 15 fractions with temozolomide (CE.6), or short-course RT or temozolomide alone chosen by MGMT status.</li>
<li>Guidelines: ASTRO 2025 (replacing ASTRO 2016; Tables 3-5 summarised under Radiation), ESTRO-EANO 2023 (target delineation), EANO 2021 and ASCO-SNO 2022, summarised in orange boxes.</li>
</ul>""")
    ASTRO_SRC = ("From: Yeboa DN, Braunstein SE, Cabrera A, et al. Radiation therapy for WHO grade 4 adult-type diffuse glioma: an ASTRO clinical practice guideline. "
                 "Pract Radiat Oncol 2025;15(5):451-471 (" + doi("10.1016/j.prro.2025.05.014") + ", " + pm(40578479) + "). It replaces the 2016 ASTRO glioblastoma guideline and is endorsed by ESTRO, RANZCR and SNO. "
                 "Grades: strength (strong or conditional) and quality of evidence (high, moderate, low or expert opinion); consensus needed 75% agreement or more (90% for expert opinion). "
                 "Summarised in NeoRO's words from the full guideline; the table numbers are the guideline's. ASTRO reserves all rights in the guideline, so its tables and figures are not reproduced here.")
    guide_astro = G("after:Radiation", "ASTRO 2025 guideline: newly diagnosed WHO grade 4 diffuse glioma", [
        ("Table 3, rec 1", "Fractionated RT after biopsy or resection.", "Strong; high"),
        ("Table 3, rec 2", "Concurrent temozolomide with RT, then adjuvant temozolomide. Concurrent 75 mg/m2 7 days a week during RT; adjuvant 150-200 mg/m2 on 5 days of each 28-day cycle for 6 cycles.", "Strong; high"),
        ("Table 3, rec 3", "Supratentorial tumours after chemoradiation: alternating electric field therapy (TTFields) for 18 hours a day or more, starting during adjuvant temozolomide.", "Conditional; moderate"),
        ("Table 4, rec 1", "Age under 70 and KPS 60 or more: partial-brain RT 60 Gy in 30 fractions with concurrent and adjuvant temozolomide.", "Strong; high"),
        ("Table 4, rec 2", "Age 70 or more and KPS 50 or more: partial-brain RT 40.05 Gy in 15 fractions with concurrent and adjuvant temozolomide.", "Conditional; moderate"),
        ("Table 4, rec 3", "Frail patients: partial-brain RT alone, 34 Gy in 10 fractions or 25 Gy in 5. Frailty means reduced physiological reserve and greater vulnerability to adverse outcomes.", "Conditional; low"),
        ("Table 4, rec 4", "Very frail, or KPS 40 or less: supportive care instead of RT and/or systemic therapy.", "Conditional; expert opinion"),
        ("Figure 2 (management algorithm), in words", "KPS 40 or less: supportive care. KPS 50 or more: assess frailty. Frail: 34 Gy in 10 or 25 Gy in 5 fractions. Not frail and 70 or older: 40.05 Gy in 15 with concurrent and adjuvant temozolomide. Not frail, under 70, KPS 60 or more: 60 Gy in 30 with concurrent and adjuvant temozolomide, with or without TTFields (supratentorial tumours). Not frail, under 70, KPS 50: 40.05 Gy in 15 with or without concurrent and adjuvant temozolomide is an optional path, by task force consensus rather than a formal recommendation, because such patients were poorly represented in trials. The text adds that temozolomide alone may be considered for older patients with MGMT-methylated tumours who cannot have combined treatment or RT.", "Consensus for the KPS 50 path"),
        ("Table 5, rec 1", "IMRT (including VMAT) rather than 3D conformal RT, to reduce toxicity.", "Strong; moderate"),
        ("Table 5, rec 2: with a cone-down or boost", "GTV1 = resection cavity, residual enhancement on postoperative T1 contrast and T2/FLAIR change (non-enhancing tumour). GTV2 = resection cavity and residual enhancement. CTV1/2 = GTV1/2 + 10-20 mm, trimmed at natural barriers (bone, dura). PTV1/2 = CTV1/2 + 3-5 mm.", "Strong; low"),
        ("Table 5, rec 3: single phase", "GTV = resection cavity and residual enhancement on T1 contrast. CTV = GTV + 10-20 mm, expanded further as needed to cover T2/FLAIR change (non-enhancing tumour), trimmed at natural barriers. PTV = CTV + 3-5 mm.", "Strong; low"),
        ("Table 5, rec 4", "Volumetric brain MRI with and without contrast for planning, preferably 14 days or less before RT starts.", "Strong; expert opinion"),
        ("Table 5, rec 5", "Daily image guidance, to allow smaller CTV-to-PTV margins.", "Strong; expert opinion"),
        ("Text, no graded recommendation", "Start RT about 3-6 weeks after surgery (expert opinion), sooner (under 3 weeks from final pathology) after needle biopsy alone. Up to 12 adjuvant cycles may be an option, but may not improve outcomes and may raise haematological toxicity. There is no consensus to prefer protons over IMRT. The text reviews bevacizumab, nivolumab and lomustine-temozolomide without recommending them.", ""),
    ], ASTRO_SRC)
    guide_main = G("after:Radiation", "EANO 2021 and ASCO-SNO 2022: newly diagnosed glioblastoma", [
        ("EANO 2021", "Under 70 with KPS over 70: resection or biopsy, then involved-field RT (60 Gy in 1.8-2 Gy fractions) with concomitant and 6 cycles of maintenance temozolomide (class I, level A). CTV margin 1.0-2.0 cm. Benefit of temozolomide in MGMT-unmethylated tumours probably marginal (class II, level B). TTFields remain controversial.", ""),
        ("ASCO-SNO 2022", "Offer concurrent temozolomide with RT (rec 2.2) and 6 months of adjuvant temozolomide (rec 2.3) (moderate, strong). TTFields may be added to adjuvant temozolomide (rec 2.4; moderate, weak). Bevacizumab not recommended for newly diagnosed disease (rec 2.5). No recommendation on lomustine-temozolomide.", ""),
    ], "From: Weller M et al. Nat Rev Clin Oncol 2021;18(3):170-186 (" + doi("10.1038/s41571-020-00447-z") + "); Mohile NA et al. Neuro Oncol 2022;24(3):358-383 ("
       + doi("10.1093/neuonc/noab279") + "). Summarised in NeoRO's words.")
    guide_estro = G("after:WBRT_vs._Limited-Volume_RT", "ESTRO-EANO 2023: target delineation for glioblastoma", [
        ("GTV", "All postoperative contrast-enhancing areas (resection cavity and residual enhancing tumour). Non-enhancing T2/FLAIR areas judged to be tumour may be included.", ""),
        ("CTV", "GTV + 15 mm in three dimensions (reduced from 20 mm in 2016). Oedema should not be included. Trim 5 mm at the ventricles and 0 mm at falx, tentorium, bone, optic structures and brainstem; no trimming at the corpus callosum or peduncles. The subventricular zone should not be targeted on purpose.", "Consensus"),
        ("PTV", "3 mm recommended; 2-5 mm acceptable depending on image guidance.", "100% agreement"),
        ("Dose", "60 Gy in 2 Gy fractions with concurrent temozolomide for adults with good performance status. Older patients (over 65-70): 40.05 Gy in 15 or 34 Gy in 10; 25 Gy in 5 for older or frail patients with smaller tumours.", ""),
        ("Imaging", "Postoperative MRI within 72 hours; a new MRI within 2 weeks before RT, mandatory after subtotal resection. FET PET is a valuable extra tool.", ""),
        ("Protons", "Not recommended for primary glioblastoma treatment.", "100% agreement"),
    ], "From: Niyazi M, Andratschke N, Bendszus M, et al. ESTRO-EANO guideline on target delineation and radiotherapy details for glioblastoma. Radiother Oncol 2023;184:109663 ("
       + doi("10.1016/j.radonc.2023.109663") + ", " + pm(37059335) + "; read at " + a("https://eprints.gla.ac.uk/297382/1/297382.pdf", "University of Glasgow") + "). Modified Delphi consensus. Summarised in NeoRO's words.")
    guide_elderly = G("after:Elderly_Patients", "Guidelines for older and frail patients with glioblastoma", [
        ("ASTRO 2025", "Age 70 or more with KPS 50 or more: 40.05 Gy in 15 fractions with concurrent and adjuvant temozolomide (conditional, moderate). Frail: 34 Gy in 10 or 25 Gy in 5 alone (conditional, low). Very frail or KPS 40 or less: supportive care (conditional, expert opinion). Not frail, under 70, KPS 50: 40.05 Gy in 15 with or without temozolomide is an optional path by consensus (Figure 2).", ""),
        ("EANO 2021", "Older patients not fit for combined treatment should be treated by MGMT status, with RT (for example 15 x 2.66 Gy) or temozolomide alone.", "Class II, level B"),
        ("ASCO-SNO 2022", "Hypofractionated RT with temozolomide (for example 40.05 Gy in 15) is a reasonable alternative when a 6-week course may not be worth it (rec 2.6; moderate, weak). Older or poor performance status: supportive care alone, hypofractionated RT alone (MGMT unmethylated) or temozolomide alone (MGMT methylated) (rec 2.7; low, weak).", ""),
    ], "From the ASTRO 2025, EANO 2021 and ASCO-SNO 2022 guidelines cited in the guideline boxes under Radiation (ASTRO 2025 read in full). Summarised in NeoRO's words.")
    jcog = HTML("after:Elderly_Patients", "<p>Ongoing: <b>JCOG1910</b> (Japan) compares 25 Gy in 5 fractions with 40 Gy in 15 fractions, both with temozolomide, in patients aged 71 or more (phase III non-inferiority; Arakawa Y et al. BMC Cancer 2021;21:1105, "
                + doi("10.1186/s12885-021-08834-0") + "). No results found by December 2026.</p>")
    write("CNS/High_grade_glioma/Adjuvant_therapy",
          "Glioblastoma adjuvant therapy: EORTC/NCIC 5-year, RTOG 0525, CeTeG, GEINO 14-01, AVAglio, RTOG 0825, EF-14, TRIDENT, SPECTRO GLIO, INTRAGO II, NRG BN001, MD Anderson protons, fractionation and volume trials, failed phase III trials, elderly trials (ANOCEF to CE.6) and meta-analyses; ASTRO 2025, ESTRO-EANO 2023, EANO and ASCO-SNO guidelines",
          D, [top, guide_astro, guide_main,
              S("after:WBRT_vs._Limited-Volume_RT", "Target volume", [KUMAR]), guide_estro,
              S("after:Dose_Determination", "Dose escalation", [SPECTRO, INTRAGO, BN001]),
              S("after:Hypofractionated_RT", "Hypofractionation in fit adults", [HART, ZHONG]),
              S("after:Proton_Therapy", "Protons", [MDACC_PROTON],
                intro="See also the proton cohort of NRG BN001 under Dose Determination."),
              S("after:Bevacizumab_(Avastin)", "Bevacizumab: phase III trials and meta-analysis", [AVAGLIO, RTOG0825, COCHRANE_BEV]),
              S("after:Temozolomide", "Temozolomide: long-term results and schedule trials", [STUPP, RTOG0525, CETEG, GEINO]),
              S("after:Alternating_Electric_Fields", "Tumor Treating Fields", [EF14, TRIDENT, BALLO]),
              S("after:Elderly_Patients", "Older and frail patients: randomised trials and meta-analysis", ELDERLY), guide_elderly, jcog,
              S("after:Trials_that_failed", "Phase III trials that did not improve survival (2014-2025)", FAILED)])


def recurrence():
    rtog1205 = E("NRG Oncology/RTOG 1205 (USA)", "re-irradiation 35 Gy in 10 fractions + bevacizumab vs bevacizumab alone, recurrent glioblastoma", [
        "Randomized phase II, 170 eligible patients, bevacizumab-naive; previous RT at least 6 months earlier, tumour 6 cm or less, KPS 60 or more.",
        "Tsien CI, Pugh SL, Dicker AP, et al. J Clin Oncol 2023;41(6):1285-1295. " + doi("10.1200/JCO.22.00164") + ", " + pm(36260832) + ". Median follow-up 12.8 months.",
        "Overall survival 10.1 vs 9.7 months, HR 0.98 (80% CI 0.79-1.23). PFS 7.1 vs 3.8 months, HR 0.73 (95% CI 0.53-1.00); 6-month PFS 54.3% vs 29.1%.",
        "Toxicity: acute grade 3 or worse CNS adverse events 4.8% with re-irradiation; no delayed grade 3 or worse CNS events.",
        "Conclusion: re-irradiation did not improve overall survival but improved PFS and was safe; it remains reasonable for small recurrences, MGMT-methylated tumours and good performance status."],
      read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9940937")], tags=["Randomised phase II"])
    gliaa = E("GLIAA / NOA-10 (Germany, 15 centres)", "FET-PET-guided vs contrast MRI-guided re-irradiation, recurrent glioblastoma", [
        "Randomized, open-label trial, 200 patients with recurrence 1-6 cm, previous 59.4-60 Gy at least 6 months earlier. Re-irradiation 39 Gy in 13 fractions.",
        "Grosu A-L, Weber WA, Graf E, et al. Lancet Oncol, online 19 December 2025. " + doi("10.1016/S1470-2045(25)00642-4") + ". Median follow-up 12.2 months.",
        "PFS 4.0 vs 4.9 months, HR 1.14 (0.85-1.52); overall survival 9.4 vs 9.0 months, HR 1.01 (0.75-1.37). Radionecrosis 8% vs 7%; no treatment-related deaths.",
        "Conclusion: FET-PET delineation did not improve outcomes; contrast-enhanced T1 MRI remains the preferred method."],
      read=[("full text (brainlife.org)", "https://www.brainlife.org/fulltext/2025/Grosu_AL251219_LancetOncol.pdf")], tags=["Randomised phase II"])
    marwah = E("Meta-analyses of re-irradiation", "pooled outcomes, mostly non-randomised studies", [
        "Kazmi F, Soon YY, Leong YH, et al. J Neurooncol 2019;142:79-90 (" + doi("10.1007/s11060-018-03064-0") + "): 50 studies, 2095 patients. Pooled 12-month overall survival 36%, 12-month PFS 17%, grade 3 or worse toxicity 7%.",
        "Marwah R, Xing D, Squire T, et al. J Neurooncol 2023;164(3):505-524 (" + doi("10.1007/s11060-023-04441-0") + ", " + pm(37733174) + "): 31 studies, 2084 patients. Re-irradiation plus systemic therapy vs systemic therapy alone: overall survival HR 0.73 (0.56-0.95), low certainty. Bevacizumab with re-irradiation reduced radionecrosis, RR 0.17 (0.06-0.48)."],
      read=[("Kazmi 2019 (Springer)", "https://link.springer.com/10.1007/s11060-018-03064-0"), ("Marwah 2023 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10589175/")], tags=["Meta-analysis"])
    ongoing = HTML("after:Salvage_RT", "<p>Ongoing: <b>LEGATO</b> (EORTC-2227-BTG), phase III, lomustine with or without re-irradiation 35 Gy in 10 fractions at first progression; 155 of 411 patients enrolled by February 2026, accrual expected to finish in June 2027 (Preusser M et al. Trials 2024;25:366, "
                   + doi("10.1186/s13063-024-08213-7") + "; " + a("https://cordis.europa.eu/project/id/101103655/reporting", "CORDIS") + "). <b>GlioCave</b> (NOA 17), randomised phase II, cavity re-irradiation after gross total re-resection vs observation; no results found.</p>")
    guide_rt = G("after:Salvage_RT", "ESTRO/EANO 2025 and ASTRO 2025: re-irradiation of glioblastoma", [
        ("Selection", "Decide in a multidisciplinary team. Re-irradiation may be considered with KPS 60 or more and more than 6 months since previous RT, whatever the age or MGMT status (conditional, moderate, 89%). No overall survival benefit has been shown; longer PFS can be expected. Lesions larger than about 5-6 cm, multifocal or leptomeningeal disease are usually excluded.", "ESTRO/EANO"),
        ("Targets", "GTV = enhancing lesion plus new or growing T2/FLAIR change plus amino acid PET-avid areas. CTV margin not required (optional 3-5 mm); PTV 3 mm at most.", "ESTRO/EANO, strong, expert opinion"),
        ("Dose", "EQD2 of 36 Gy or more (strong, moderate), for example 35 Gy in 10 fractions or 27-30 Gy in 3-5 fractions; single-fraction radiosurgery for small lesions (up to about 3 cm). Sum cumulative doses as EQD2 with an alpha/beta of 3 Gy.", "ESTRO/EANO"),
        ("Follow-up", "MRI every 3 months and a clinical toxicity check at 6 weeks.", "ESTRO/EANO, strong, moderate"),
        ("ASTRO 2025, Table 6, rec 1", "Confirm suspected recurrence by pathology or advanced imaging (MR perfusion, spectroscopy or PET).", "ASTRO: conditional; low"),
        ("ASTRO 2025, Table 6, rec 2", "Re-irradiation for KPS 70 or more, an in-field interval of 6 months or more and/or a focal tumour of 6 cm or less in maximum diameter, after a multidisciplinary, patient-centred discussion. Enrolment in trials or multi-institution registries is encouraged.", "ASTRO: conditional; moderate"),
        ("ASTRO 2025, Table 6, rec 3", "Options: conventionally fractionated RT, hypofractionated RT, radiosurgery, fractionated stereotactic RT or brachytherapy.", "ASTRO: conditional; moderate"),
        ("ASTRO 2025, Table 6, rec 4", "GTV = contrast-enhancing tumour, non-enhancing tumour and/or resection cavity on MRI.", "ASTRO: conditional; moderate"),
        ("ASTRO 2025, Table 6, rec 5", "Concomitant bevacizumab to reduce toxicity (it appears to lower the risk of radiation necrosis).", "ASTRO: conditional; moderate"),
        ("Definition", "The 2022 ESTRO-EORTC consensus defines re-irradiation as a new course of RT that overlaps previously irradiated volumes, or that does not overlap but raises concern about cumulative-dose toxicity.", ""),
    ], "From: Andratschke N, et al. ESTRO/EANO recommendation on reirradiation of glioblastoma. Radiother Oncol 2025;204:110696 (" + doi("10.1016/j.radonc.2024.110696") + "; read at "
       + a("https://pure.amsterdamumc.nl/ws/files/138869928/Estroeano-recommendation-on-reirradiation-of-glioblastoma.pdf", "Amsterdam UMC") + "); Yeboa DN et al. Pract Radiat Oncol 2025;15(5):451-471 ("
       + doi("10.1016/j.prro.2025.05.014") + ", read in full; table numbers are the guideline's, and its tables are not reproduced because ASTRO reserves all rights); Andratschke N, Willmann J, Appelt AL, et al. Lancet Oncol 2022;23(10):e469-e478 (" + doi("10.1016/S1470-2045(22)00447-8") + "). Summarised in NeoRO's words.")
    chemo = [
        E("EORTC 26101", "lomustine with or without bevacizumab, first progression", [
            "Phase III, 437 patients randomised 2:1. Wick W, Gorlia T, Bendszus M, et al. N Engl J Med 2017;377(20):1954-1963. " + doi("10.1056/NEJMoa1707358") + ".",
            "Overall survival 9.1 vs 8.6 months, HR 0.95 (0.74-1.21); PFS 4.2 vs 1.5 months, HR 0.49 (0.39-0.61). Grade 3-5 adverse events 63.6% vs 38.1%.",
            "Conclusion: longer PFS without a survival advantage."],
          read=[("abstract (QxMD)", "https://www.qxmd.com/r/29141164")]),
        E("BELOB (Netherlands)", "bevacizumab vs lomustine vs both, first recurrence", [
            "Randomized phase II, 148 patients analysed. Taal W, Oosterkamp HM, Walenkamp AME, et al. Lancet Oncol 2014;15(9):943-953. " + doi("10.1016/S1470-2045(14)70314-6") + ".",
            "9-month overall survival: lomustine 43%, bevacizumab 38%, combination 63%. Led to EORTC 26101."],
          read=[("abstract (Erasmus University)", "https://repub.eur.nl/pub/54258")], tags=["Randomised phase II"]),
        E("REGAL", "cediranib, cediranib + lomustine or lomustine", [
            "Phase III, 325 patients. Batchelor TT, Mulholland P, Neyns B, et al. J Clin Oncol 2013;31(26):3212-3218. " + doi("10.1200/JCO.2012.47.2464") + ".",
            "No PFS or overall survival gain over lomustine (overall survival 8.0, 9.4 and 9.8 months)."],
          read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4021043")]),
        E("CheckMate 143", "nivolumab vs bevacizumab, first recurrence", [
            "Phase III, 369 patients. Reardon DA, Brandes AA, Omuro A, et al. JAMA Oncol 2020;6(7). " + doi("10.1001/jamaoncol.2020.1024") + ".",
            "Overall survival 9.8 vs 10.0 months, HR 1.04 (0.83-1.30); response rate 7.8% vs 23.1%."],
          read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/7243167/")]),
        E("REGOMA (Italy) and GBM AGILE", "regorafenib vs lomustine", [
            "REGOMA, randomised phase II, 119 patients: overall survival 7.4 vs 5.6 months, HR 0.50 (0.33-0.75) (Lombardi G et al. Lancet Oncol 2019;20(1):110-119, " + doi("10.1016/S1470-2045(18)30675-2") + ").",
            "GBM AGILE regorafenib arm (Bayesian phase II/III platform; Wen PY et al. J Clin Oncol 2026, " + doi("10.1200/JCO-25-01137") + "): at recurrence, overall survival 9.20 vs 9.69 months, HR 1.07 (95% CrI 0.81-1.42), with more toxicity. It did not confirm REGOMA."],
          read=[("REGOMA abstract (University of Padua)", "https://www.research.unipd.it/handle/11577/3410510"), ("GBM AGILE full text (brainlife.org)", "https://www.brainlife.org/fulltext/2026/Wen_PY260414_JClinOncol.pdf")]),
        E("Other negative phase III trials", "against lomustine or chemotherapy control arms", [
            "EF-11: TTFields alone vs physician's choice chemotherapy, 237 patients; overall survival 6.6 vs 6.0 months, HR 0.86 (0.66-1.12), with fewer severe adverse events (Stupp R et al. Eur J Cancer 2012;48(14), " + doi("10.1016/j.ejca.2012.04.011") + ").",
            "Enzastaurin vs lomustine, 266 patients: overall survival 6.6 vs 7.1 months, HR 1.20 (Wick W et al. J Clin Oncol 2010;28(7):1168-1174).",
            "GLOBE: VB-111 + bevacizumab vs bevacizumab, 256 patients: overall survival 6.8 vs 7.9 months, HR 1.20 (Cloughesy TF et al. Neuro Oncol 2020;22(5):705-717)."],
          read=[("EF-11 abstract (Weill Cornell)", "https://vivo.weill.cornell.edu/display/pubid22608262"), ("enzastaurin (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2834468"), ("GLOBE (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7229248")]),
    ]
    guide_chemo = G("after:Salvage_chemotherapy", "EANO 2021 and ASCO-SNO 2022: recurrent glioblastoma", [
        ("EANO", "Standards are less well defined. Second surgery is an option for about 20-30% of patients. Nitrosoureas, temozolomide rechallenge and bevacizumab are options without proven survival benefit; lomustine 90-110 mg/m2 is increasingly seen as the standard. The value of re-irradiation is debated.", "Class II, level B"),
        ("ASCO-SNO", "No recommendation for or against any treatment strategy at recurrence (rec 2.8); refer to clinical trials where possible.", "Low quality, no recommendation"),
    ], "From: Weller M et al. Nat Rev Clin Oncol 2021;18(3):170-186 (" + doi("10.1038/s41571-020-00447-z") + "); Mohile NA et al. Neuro Oncol 2022;24(3):358-383 (" + doi("10.1093/neuonc/noab279") + "). Summarised in NeoRO's words.")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Re-irradiation:</b> in NRG/RTOG 1205, adding 35 Gy in 10 fractions to bevacizumab lengthened PFS but not overall survival; GLIAA found no gain from FET-PET-based targeting. The phase III LEGATO trial (lomustine with or without re-irradiation) is still recruiting. ESTRO/EANO (2025) and ASTRO (2025) give selection, target and dose recommendations.</li>
<li><b>Systemic therapy:</b> lomustine is the usual control arm; adding bevacizumab (EORTC 26101), nivolumab (CheckMate 143) and regorafenib (GBM AGILE) did not improve overall survival.</li>
</ul>""")
    write("CNS/High_grade_glioma/Recurrence",
          "Recurrent glioblastoma: NRG/RTOG 1205, GLIAA, LEGATO and GlioCave (ongoing), re-irradiation meta-analyses, EORTC 26101, BELOB, REGAL, CheckMate 143, REGOMA and GBM AGILE; ESTRO/EANO 2025, ASTRO 2025, EANO and ASCO-SNO guidance",
          D, [top, S("after:Salvage_RT", "Re-irradiation: randomised trials and meta-analyses", [rtog1205, gliaa, marwah]), ongoing, guide_rt,
              S("after:Salvage_chemotherapy", "Systemic therapy at recurrence: randomised trials", chemo), guide_chemo])


def randomized():
    lgg = HTML("after:Low_grade_gliomas_(WHO_I-II)", "<p>Newer and long-term results, with full details on "
               + wiki("CNS/Low_grade_glioma", "Low grade glioma") + ":</p><ul>"
               "<li><b>RTOG 9802</b>, RT vs RT + PCV: overall survival 13.3 vs 7.8 years, HR 0.59 (Buckner, NEJM 2016).</li>"
               "<li><b>EORTC 22033-26033</b>, RT vs temozolomide: no difference in overall survival at 13.1 years, HR 0.84 (0.67-1.05) (Baumert, JCO 2026).</li>"
               "<li><b>INDIGO</b>, vorasidenib vs placebo after surgery only: PFS 27.7 vs 11.1 months, HR 0.39 (Mellinghoff, NEJM 2023).</li>"
               "<li><b>EORTC 22845</b>, early vs delayed RT (Cochrane 2020): PFS HR 0.59, overall survival HR 0.97.</li></ul>")
    hg3 = HTML("after:High_Grade_(WHO_III)_Gliomas", "<p>Newer and long-term results, with full details on "
               + wiki("CNS/Anaplastic_glioma", "Anaplastic glioma") + ":</p><ul>"
               "<li><b>CATNON</b> final analysis: adjuvant temozolomide overall survival HR 0.65 (0.54-0.77), and 0.54 in IDH-mutant astrocytoma; concurrent temozolomide HR 0.91 (Lancet Oncol 2026).</li>"
               "<li><b>RTOG 9402</b> (codeleted: 14.7 vs 7.3 years) and <b>EORTC 26951</b> (HR 0.75) long-term results, JCO 2013.</li>"
               "<li><b>NOA-04</b> long-term: chemotherapy first no better than RT first (Neuro Oncol 2016).</li>"
               "<li><b>CODEL</b> first design: temozolomide alone gave shorter PFS than RT, HR 3.12 (Neuro Oncol 2021).</li></ul>")
    gbm = HTML("after:Glioblastoma_Multiforme_(WHO_IV)", "<p>Phase III trials since 2013, with full details on "
               + wiki("CNS/High_grade_glioma/Adjuvant_therapy", "Adjuvant therapy") + " and "
               + wiki("CNS/High_grade_glioma/Recurrence", "Recurrence") + ":</p><ul>"
               "<li>Positive: <b>EF-14</b>, TTFields with maintenance temozolomide, overall survival HR 0.63; <b>CE.6</b>, 40 Gy in 15 fractions with temozolomide in patients 65 or older, HR 0.67; <b>CeTeG/NOA-09</b>, lomustine-temozolomide in MGMT-methylated tumours, HR 0.60 (borderline, small trial).</li>"
               "<li>No overall survival gain: RTOG 0525 (dose-dense temozolomide), AVAglio and RTOG 0825 (bevacizumab), CENTRIC (cilengitide), CheckMate 498 and 548 (nivolumab), ACT IV, INTELLANCE-1, EORTC 1709, SPECTRO GLIO (72 Gy boost), INTRAGO II (intraoperative boost), TRIDENT (TTFields from the start of chemoradiation).</li>"
               "<li>Recurrence: EORTC 26101 (lomustine with or without bevacizumab), CheckMate 143, REGAL; NRG/RTOG 1205 (re-irradiation + bevacizumab, randomised phase II) improved PFS only.</li></ul>")
    write("CNS/Glioma/Randomized", "Glioma randomized trials: summary of newer and long-term results with links to the detailed entries",
          D, [lgg, hg3, gbm])


def protons():
    body = S("after:By_Site", "Randomised evidence on protons for brain tumours (December 2026)", [
        MDACC_PROTON,
        E("NRG BN001, proton cohort", "75 Gy protons vs 60 Gy photons in glioblastoma", [
            "Randomized phase II, 193 patients: overall survival 22.8 vs 22.0 months, HR 0.81 (70% CI 0.67-0.98); met the signal for a phase III trial. Details on " + wiki("CNS/High_grade_glioma/Adjuvant_therapy", "Adjuvant therapy") + "."],
          read=[("ASCO Post", "https://ascopost.com/articles/2025/10-october/dose-intensified-proton-therapy-for-newly-diagnosed-glioblastoma/")], tags=["Randomised phase II", "Congress report only"]),
        E("NRG BN005", "protons vs IMRT for cognition in IDH-mutant grade 2-3 glioma", [
            "Randomized phase II; accrual closed 15 March 2024. No results published by December 2026. Other proton vs photon trials named in the ESTRO-EANO 2024 guideline: NOA GLioProPh and UK APPROACH."],
          read=[("NRG Oncology", "https://www.nrgoncology.org/BN005")], tags=["Not yet reported"]),
    ], intro="Guideline positions: ESTRO-EANO 2023 does not recommend protons for primary glioblastoma (100% agreement). ESTRO-EANO 2024 notes there are no published randomised trials in adults with IDH-mutant grade 2-3 glioma, and that protons may matter most for younger patients with favourable tumours. EANO 2021 says protons need randomised trials before routine use.")
    write("CNS/Protons", "CNS protons: MD Anderson randomised phase II, NRG BN001 proton cohort, NRG BN005 status, guideline positions",
          D, [body])


def cns_index():
    top = HTML("top", """<h3>NeoRO updates in this chapter (December 2026)</h3>
<p>Newer trials, meta-analyses and guidelines have been added to these pages:</p>
<ul>
<li>Glioma: """ + wiki("CNS/Low_grade_glioma", "Low grade glioma") + ", " + wiki("CNS/Anaplastic_glioma", "Anaplastic glioma") + ", "
               + wiki("CNS/High_grade_glioma/Overview", "High grade glioma overview") + ", " + wiki("CNS/High_grade_glioma/Adjuvant_therapy", "Adjuvant therapy") + ", "
               + wiki("CNS/High_grade_glioma/Recurrence", "Recurrence") + ", " + wiki("CNS/Glioma/Randomized", "Glioma randomized trials") + ", " + wiki("CNS/Protons", "Protons") + """</li>
<li>Other tumours: """ + wiki("CNS/Meningioma", "Meningioma") + ", " + wiki("CNS/Ependymoma", "Ependymoma") + ", " + wiki("Brainstem_Glioma", "Brainstem glioma") + ", "
               + wiki("CNS/Germinoma", "Germinoma") + ", " + wiki("Craniopharyngioma", "Craniopharyngioma") + ", " + wiki("CNS/Pituitary_adenoma", "Pituitary adenoma") + ", "
               + wiki("CNS/Acoustic_neuroma", "Acoustic neuroma") + ", " + wiki("CNS/Arteriovenous_malformation", "Arteriovenous malformation") + ", "
               + wiki("CNS/Trigeminal_neuralgia/Treatment", "Trigeminal neuralgia treatment") + ", " + wiki("Primary_CNS_Lymphoma", "Primary CNS lymphoma") + ", " + wiki("Chordoma", "Chordoma") + ", " + wiki("Sarcoma/Chondrosarcoma", "Chondrosarcoma") + ", "
               + wiki("Paraganglioma", "Paraganglioma") + ", " + wiki("Sarcoma/Hemangiopericytoma", "Hemangiopericytoma (solitary fibrous tumour)") + ", " + wiki("CNS/CSF_involvement", "CSF involvement") + """</li>
<li>Children: """ + wiki("Medulloblastoma/Randomized", "Medulloblastoma") + ", " + wiki("Peds/CNS_PNET", "CNS PNET") + ", " + wiki("CNS/Pineal", "Pineal tumours") + ", " + wiki("Peds/ATRT", "ATRT") + ", "
               + wiki("CNS/NGGCT", "NGGCT") + ", " + wiki("CNS/Choroid_Plexus", "Choroid plexus tumours") + ", " + wiki("Pilocytic_Astrocytoma", "Pilocytic astrocytoma") + ", " + wiki("Optic_Pathway_Glioma", "Optic pathway glioma") + ", " + wiki("Retinoblastoma", "Retinoblastoma") + """</li>
<li>Metastases: """ + wiki("Palliation/Brain_Metastases/Randomized", "Brain metastases") + " (all subpages), " + wiki("Palliation/Spinal_Cord_Compression", "Spinal cord compression") + ", " + wiki("Spinal_radiosurgery", "Spinal radiosurgery") + """</li>
<li>Benign and functional conditions, toxicity: """ + wiki("CNS/Cavernous_malformation", "Cavernous malformation") + ", " + wiki("Epilepsy", "Epilepsy") + ", " + wiki("CNS/Cluster_Headaches", "Cluster headaches") + ", "
               + wiki("CNS/Trigeminal_neuralgia/Overview", "Trigeminal neuralgia") + ", " + wiki("Toxicity/Brain", "Brain toxicity") + ", " + wiki("Toxicity/Brainstem", "Brainstem toxicity") + ", " + wiki("CNS/RTOG_Brain", "RTOG brain trials") + """</li>
</ul>
<p>The 2007 WHO classification below has been replaced by the 2021 WHO classification of CNS tumours (CNS5), which combines histology with molecular markers. The figure under the classification heading shows how CNS5 sorts diffuse gliomas.</p>""")
    write("CNS", "CNS chapter: list of updated pages; WHO 2021 diffuse glioma figure", D,
          [top, fig("after:2007_WHO_Classification")])


if __name__ == "__main__":
    cns_index()
    low_grade()
    anaplastic()
    hgg_overview()
    adjuvant()
    recurrence()
    randomized()
    protons()
