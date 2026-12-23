"""Stomach update (December 2026), part F: gaps left by the earlier topic modules (adjuvant sequential
chemotherapy, a reconstructed patient-data meta-analysis of D2 vs D1 dissection, further first-line
chemotherapy and targeted-agent phase III trials, and primary reports of ATTRACTION-2 and RATIONALE-305).

Every number comes from the research notes /mnt/project-files/neoro-notes/stomach/stomach_F_gaps.md
(23 Dec 2026), read at the sources listed in each entry's "Read at" line. Merged by gen_stomach.py.
Neo-CRAG, ARTIST 2 and REAL-2 from the same notes are handled in stomach_c_rt and stomach_e_advanced.
"""
from neoro_lib import E, G, HTML, a, wiki
from stomach_common import PL, GR, refs, sp

R = "Stomach/Resectable"
U = "Stomach/Unresectable"

# ============================================================== Resectable: adjuvant chemotherapy

ITACAS = E("ITACA-S (Italy, ITACA-S Study Group; NCT01640782 per a registry search result)", "adjuvant sequential FOLFIRI x4 then docetaxel plus cisplatin x3 vs 5-FU/leucovorin (de Gramont) x9, radically resected gastric or GEJ adenocarcinoma, pN+ or pN0 with pT2b-4, age 75 or under, ECOG performance status less than 2, resected within 8 weeks", [
    "Randomised open-label phase III superiority trial (1:1), stratified by centre and nodal status; 1106 enrolled, 1100 analysed (562 sequential, 538 5-FU/LV); accrual February 2005 - August 2009. Primary endpoint: DFS. FOLFIRI: irinotecan 180 mg/m2 day 1, LV 100 mg/m2, 5-FU 400 mg/m2 bolus plus 600 mg/m2/day 22-hour infusion, every 14 days x4; then docetaxel 75 mg/m2 plus cisplatin 75 mg/m2 day 1 every 21 days x3. Control: LV 100 mg/m2, 5-FU 400 mg/m2 bolus plus 600 mg/m2/day 22-hour infusion every 14 days x9. No RT.",
    "Bajetta E, Floriani I, Di Bartolomeo M, et al. Randomized trial on adjuvant treatment with FOLFIRI followed by docetaxel and cisplatin versus 5-fluorouracil and folinic acid for radically resected gastric cancer. Ann Oncol 2014;25:1373-1378."
    + sp(PL("Randomized trial on adjuvant treatment with FOLFIRI followed by docetaxel and cisplatin versus 5-fluorouracil and folinic acid for radically resected gastric cancer", "Bajetta", 2014, doi="10.1093/annonc/mdu146")) + ".",
    ("Outcomes (sequential vs 5-FU/LV), median follow-up 56.0 and 57.4 months:", [
        "5-year DFS 44.6% (95% CI 38.9-50.3) vs 44.6% (42.7-46.6); HR 1.00 (0.85-1.17), p=0.974.",
        "5-year OS 51.0% (44.8-56.8) vs 50.6% (48.3-53.1); HR 0.98 (0.82-1.18), p=0.865.",
        "Treatment completed: 421/552 (76.3%) vs 450/520 (86.5%).",
    ]),
    "Toxicity: grade 3-4 toxic episodes (grade 2 for neurotoxicity) in 361 (65.4%) vs 99 (19.0%), mainly haematological (neutropenia most common) and gastrointestinal; 3 toxic deaths (2 sequential, 1 5-FU/LV). Individual grade 3-4 rates (supplementary table) not read.",
    "Conclusion: the more intensive sequential regimen gave no DFS or OS benefit over 5-FU/LV monotherapy, which the authors consider an adequate standard adjuvant treatment.",
], read=[("University of Brescia repository PDF (full text)", "https://iris.unibs.it/bitstream/11379/454335/1/2014%20Annals%20of%20oncology%20ITACA.pdf")])

# ============================================================== Resectable: extent of lymph node dissection

AIOLFI = E("Aiolfi 2024 (PROSPERO CRD42023457461)", "D2 vs D1 lymphadenectomy at gastrectomy for gastric cancer: meta-analysis of 5 randomised trials using patient data reconstructed from published survival curves", [
    "Systematic review and meta-analysis of 5 RCTs; patient-level data were reconstructed from digitised published Kaplan-Meier curves (not true individual patient data from the trials). Restricted mean survival time difference (RMSTD) by a random-effects multivariate model plus flexible hazard-based regression; 1653 patients (805 D2, 48.7%). Trials: Hong Kong (Robertson 1994, n=54), MRC (Cuschieri 1999, n=400), Taiwan (Wu 2006, n=221), Dutch D1D2 (Songun 2010, n=711), IGCSG Italy (Degiuli 2021, n=267). Primary endpoint: OS; time horizons 60 and 120 months.",
    "Aiolfi A, Bona D, Bonitta G, et al. Long-term impact of D2 lymphadenectomy during gastrectomy for cancer: individual patient data meta-analysis and restricted mean survival time estimation. Cancers (Basel) 2024;16(2):424."
    + sp(PL("Long-Term Impact of D2 Lymphadenectomy during Gastrectomy for Cancer: Individual Patient Data Meta-Analysis and Restricted Mean Survival Time Estimation", "Aiolfi", 2024, pmid=38275865, doi="10.3390/cancers16020424")) + ".",
    ("Outcomes (RMSTD, D2 minus D1; positive favours D2; figures as printed):", [
        "OS at 60 months: +1.8 months (95% CI as printed -4.2 to 0.7; p=0.14). The printed interval does not contain the point estimate, probably a typographical error in the paper; the Discussion gives a slightly different figure (1.5 months).",
        "OS at 120 months: 1.6 months (95% CI -9.2 to 6.1; p=0.68).",
        "Cancer-specific survival at 60 months: 1.2 months (-3.9 to 5.7; p=0.72). DFS at 60 months: 0.8 months (-1.7 to 3.4; p=0.53).",
        "At 120 months the Results text gives 6.1 months (-5.2 to 17.7; p=0.28) and 3.5 months (-3.1 to 10.2; p=0.29) for CSS and DFS respectively; the labels appear swapped in the Results text, while the tables follow the abstract labels.",
        "No pooled hazard ratios; postoperative morbidity and mortality and recurrence patterns were not analysed.",
    ]),
    "The authors flag the mandatory splenectomy or distal pancreatectomy in the D2 arms of the MRC and Dutch trials as a confounder.",
    "Conclusion: D2 showed a trend towards better 60-month OS, CSS and DFS than D1 without statistical significance; the authors caution that the benefit should not be overestimated and that the extent of lymphadenectomy may be personalised.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10814228/")],
   tags=["Meta-analysis", "Reconstructed patient data, not original IPD"])

# ============================================================== Unresectable: first-line chemotherapy and targeted agents

JCOG9912 = E("JCOG9912 (Japan, JCOG, 34 institutions; NCT00142350)", "continuous-infusion 5-FU vs irinotecan plus cisplatin (IP) vs S-1, chemotherapy-naive metastatic or unresectable gastric adenocarcinoma", [
    "Randomised open-label phase III with minimisation; 704 patients (5-FU 234, IP 236, S-1 234). Primary endpoint: OS (superiority of IP vs 5-FU; non-inferiority of S-1 vs 5-FU). 5-FU 800 mg/m2/day days 1-5 every 4 weeks; irinotecan 70 mg/m2 days 1 and 15 plus cisplatin 80 mg/m2 day 1 every 4 weeks; S-1 40 mg/m2 twice daily days 1-28 every 6 weeks.",
    "Boku N, Yamamoto S, Fukuda H, et al. Fluorouracil versus combination of irinotecan plus cisplatin versus S-1 in metastatic gastric cancer: a randomised phase 3 study. Lancet Oncol 2009;10(11):1063-1069."
    + sp(PL("Fluorouracil versus combination of irinotecan plus cisplatin versus S-1 in metastatic gastric cancer: a randomised phase 3 study", "Boku", 2009, pmid=19818685, doi="10.1016/S1470-2045(09)70259-1")) + ".",
    ("Outcomes (follow-up not read):", [
        "Median OS 10.8 months (5-FU) vs 12.3 (IP) vs 11.4 (S-1).",
        "IP vs 5-FU: HR 0.85 (95% CI 0.70-1.04), p=0.0552 (superiority not shown).",
        "S-1 vs 5-FU: HR 0.83 (0.68-1.01), p=0.0005 for non-inferiority.",
        "Response rates and PFS: not read.",
    ]),
    "Toxicity: treatment-related deaths 3 (IP) and 1 (S-1); grade 3-4 rates not read.",
    "Conclusion: S-1 was non-inferior to infusional 5-FU and, being oral, can replace it (at least in Asia); irinotecan plus cisplatin was not superior to 5-FU.",
], read=[("Fujita Health University research portal abstract", "https://pure.fujita-hu.ac.jp/en/publications/fluorouracil-versus-combination-of-irinotecan-plus-cisplatin-vers/")],
   tags=["Abstract only"])

SPIRITS = E("SPIRITS (Japan, 38 centres; NCT00150670)", "S-1 plus cisplatin vs S-1 alone, chemotherapy-naive advanced gastric cancer", [
    "Randomised phase III, intention to treat; 305 enrolled (March 2002 - November 2004), 298 analysed (148 S-1/cisplatin, 150 S-1). Primary endpoint: OS. S-1 40-60 mg twice daily (by body surface area) for 3 weeks plus cisplatin 60 mg/m2 day 8, 5-week cycle; vs S-1 for 4 weeks of every 6.",
    "Koizumi W, et al. S-1 plus cisplatin versus S-1 alone for first-line treatment of advanced gastric cancer (SPIRITS trial): a phase III trial. Lancet Oncol 2008;9(3):215-221 (title wording and author list not shown on the record read)."
    + sp(PL("S-1 plus cisplatin versus S-1 alone for first-line treatment of advanced gastric cancer (SPIRITS trial): a phase III trial", "Koizumi", 2008, pmid=18282805)) + ".",
    ("Outcomes (S-1 plus cisplatin vs S-1; follow-up not read):", [
        "Median OS 13.0 months (IQR 7.6-21.9) vs 11.0 (5.6-19.8); HR 0.77 (95% CI 0.61-0.98), p=0.04.",
        "Median PFS 6.0 vs 4.0 months, p less than 0.0001.",
        "Response rate 54% (87 evaluable) vs 31% (106 evaluable).",
    ]),
    "Toxicity: more grade 3-4 leukopenia, neutropenia, anaemia, nausea and anorexia with the combination (rates not read); no treatment-related deaths.",
    "Conclusion: S-1 plus cisplatin is promising as standard first-line treatment for advanced gastric cancer.",
], read=[("BVS/LILACS MEDLINE abstract record", "https://pesquisa.bvsalud.org/sms/resource/pt/mdl-18282805")],
   tags=["Abstract only"])

FLAGS = E("FLAGS (international, 146 centres in 24 countries; NCT00400179 per an earlier search)", "cisplatin/S-1 (CS) vs cisplatin/infusional 5-FU (CF), untreated advanced gastric or GEJ adenocarcinoma, non-Asian population", [
    "Randomised phase III, stratified by centre, metastatic sites, prior adjuvant therapy and measurable disease; 1053 patients (CS 527, CF 526). Primary endpoint: OS (superiority of CS). CS: S-1 50 mg/m2 twice daily days 1-21 plus cisplatin 75 mg/m2 day 1 every 28 days; CF: 5-FU 1000 mg/m2/24 h for 120 hours plus cisplatin 100 mg/m2 day 1 every 28 days.",
    "Ajani JA, Rodriguez W, Bodoky G, et al. Multicenter phase III comparison of cisplatin/S-1 with cisplatin/infusional fluorouracil in advanced gastric or gastroesophageal adenocarcinoma study: the FLAGS trial. J Clin Oncol 2010;28(9):1547-1553."
    + sp(PL("Multicenter phase III comparison of cisplatin/S-1 with cisplatin/infusional fluorouracil in advanced gastric or gastroesophageal adenocarcinoma study: the FLAGS trial", "Ajani", 2010, pmid=20159816, doi="10.1200/JCO.2009.25.4706")) + ".",
    ("Outcomes (CS vs CF; follow-up not read):", [
        "Median OS 8.6 vs 7.9 months; HR 0.92 (95% CI 0.80-1.05), p=0.20 (not superior).",
        "Response and PFS: not read.",
    ]),
    "Toxicity (grade 3-4, CS vs CF; all p less than 0.05): neutropenia 32.3% vs 63.6%; complicated neutropenia 5.0% vs 14.4%; stomatitis 1.3% vs 13.6%; hypokalaemia 3.6% vs 10.8%; treatment-related deaths 2.5% vs 4.9%.",
    "Conclusion: cisplatin/S-1 did not prolong OS compared with cisplatin/infusional 5-FU but had a significantly better safety profile.",
], read=[("MD Anderson research portal abstract", "https://mdanderson.elsevierpure.com/en/publications/multicenter-phase-iii-comparison-of-cisplatins-1-with-cisplatinin")],
   tags=["Abstract only"])

AVAGAST = E("AVAGAST (multinational; NCT00548548 per a registry search result)", "bevacizumab vs placebo, both with capecitabine (or 5-FU) plus cisplatin, first-line advanced gastric cancer", [
    "Randomised double-blind placebo-controlled phase III; 774 patients (387 per arm, ITT). Primary endpoint: OS. Bevacizumab 7.5 mg/kg, cisplatin 80 mg/m2 day 1, capecitabine 1000 mg/m2 twice daily days 1-14, every 3 weeks; 5-FU allowed if unable to take oral drugs; cisplatin for 6 cycles, capecitabine and bevacizumab or placebo until progression.",
    "Ohtsu A, Shah MA, Van Cutsem E, et al. Bevacizumab in combination with chemotherapy as first-line therapy in advanced gastric cancer: a randomized, double-blind, placebo-controlled phase III study. J Clin Oncol 2011;29(30):3968-3976 (DOI and PMID not shown on the page read)."
    + sp(PL("Bevacizumab in combination with chemotherapy as first-line therapy in advanced gastric cancer: a randomized, double-blind, placebo-controlled phase III study", "Ohtsu", 2011)) + ".",
    ("Outcomes (bevacizumab vs placebo; follow-up not read, 517 deaths at analysis):", [
        "Median OS 12.1 vs 10.1 months; HR 0.87 (95% CI 0.73-1.03), p=0.1002 (not significant).",
        "Median PFS 6.7 vs 5.3 months; HR 0.80 (0.68-0.93), p=0.0037.",
        "ORR 46.0% vs 37.4%, p=0.0315.",
        "Preplanned subgroup analyses showed regional differences in efficacy (details not read).",
    ]),
    "Toxicity: grade 3-5 neutropenia 35% vs 37%; anaemia 10% vs 14%; decreased appetite 8% vs 11%; no new bevacizumab safety signals.",
    "Conclusion: the trial did not reach its primary OS objective; bevacizumab significantly improved PFS and ORR.",
], read=[("Fujita Health University research portal abstract", "https://pure.fujita-hu.ac.jp/en/publications/bevacizumab-in-combination-with-chemotherapy-as-first-line-therap/")],
   tags=["Abstract only"])

EXPAND = E("EXPAND (164 sites in 25 countries; EudraCT 2007-004219-75)", "capecitabine plus cisplatin with or without cetuximab, previously untreated locally advanced unresectable (M0) or metastatic gastric or GEJ adenocarcinoma", [
    "Randomised open-label phase III (1:1), permuted blocks stratified by stage, prior gastrectomy or oesophagectomy and prior (neo)adjuvant therapy; 904 patients (455 cetuximab, 449 control), enrolled 30 June 2008 - 15 December 2010. Primary endpoint: PFS by masked independent review. Capecitabine 1000 mg/m2 twice daily days 1-14 plus cisplatin 80 mg/m2 day 1 every 3 weeks; cetuximab 400 mg/m2 then 250 mg/m2 weekly.",
    "Lordick F, Kang YK, Chung HC, et al. Capecitabine and cisplatin with or without cetuximab for patients with previously untreated advanced gastric cancer (EXPAND): a randomised, open-label phase 3 trial. Lancet Oncol 2013;14(6):490-499."
    + sp(PL("Capecitabine and cisplatin with or without cetuximab for patients with previously untreated advanced gastric cancer (EXPAND): a randomised, open-label phase 3 trial", "Lordick", 2013, pmid=23594786, doi="10.1016/S1470-2045(13)70102-5")) + ".",
    ("Outcomes (cetuximab vs control; follow-up not read):", [
        "Median PFS 4.4 months (95% CI 4.2-5.5) vs 5.6 (5.1-5.7); HR 1.09 (0.92-1.29), p=0.32.",
        "OS: not given in the abstract versions read.",
    ]),
    "Toxicity: grade 3-4 AEs 83% (369/446) vs 77% (337/436), including diarrhoea, hypokalaemia, hypomagnesaemia, rash and hand-foot syndrome; grade 3-4 neutropenia more common in the control arm; grade 3-4 skin reactions and acneiform rash much more frequent with cetuximab; serious AEs 54% vs 44%.",
    "Conclusion: adding cetuximab to capecitabine-cisplatin gave no benefit over chemotherapy alone in first-line advanced gastric cancer.",
], read=[("Fujita Health University research portal abstract", "https://pure.fujita-hu.ac.jp/en/publications/capecitabine-and-cisplatin-with-or-without-cetuximab-for-patients/"),
         ("Korea University portal (checked for OS)", "https://pure.korea.ac.kr/en/publications/capecitabine-and-cisplatin-with-or-without-cetuximab-for-patients/")],
   tags=["Abstract only"])

LOGIC = E("LOGiC / TRIO-013 (global; NCT00680901 per a registry search result)", "CapeOx plus lapatinib 1250 mg daily vs CapeOx plus placebo, previously untreated HER2-positive advanced or metastatic gastric, oesophageal or GEJ adenocarcinoma", [
    "Randomised (1:1) placebo-controlled phase III; 545 randomised, 487 in the primary efficacy population (central HER2 amplification). Primary endpoint: OS in that population.",
    "Hecht JR, Bang YJ, Qin SK, et al. Lapatinib in combination with capecitabine plus oxaliplatin in human epidermal growth factor receptor 2-positive advanced or metastatic gastric, esophageal, or gastroesophageal adenocarcinoma: TRIO-013/LOGiC - a randomized phase III trial. J Clin Oncol 2016;34(5):443-451 (DOI not read)."
    + sp(PL("Lapatinib in combination with capecitabine plus oxaliplatin in human epidermal growth factor receptor 2-positive advanced or metastatic gastric, esophageal, or gastroesophageal adenocarcinoma: TRIO-013/LOGiC - a randomized phase III trial", "Hecht", 2016)) + ".",
    ("Outcomes (lapatinib vs placebo, primary efficacy population; follow-up not read):", [
        "Median OS 12.2 months (95% CI 10.6-14.2) vs 10.5 (9.0-11.3); HR 0.91 (0.73-1.12), not significant.",
        "Median PFS 6.0 (5.6-7.0) vs 5.4 (4.4-5.7) months; HR 0.82 (0.68-1.00), p=0.0381.",
        "ORR 53% (46.4-58.8) vs 39% (32.9-45.3), p=0.0031.",
        "Exploratory: OS longer with lapatinib in Asian and younger patients (figures not read).",
    ]),
    "Toxicity: increased with lapatinib, particularly diarrhoea (rates not read).",
    "Conclusion: lapatinib added to CapeOx did not improve OS in HER2-amplified gastroesophageal adenocarcinoma.",
], read=[("Sungkyunkwan University research portal abstract", "https://pure.skku.edu/en/publications/lapatinib-in-combination-with-capecitabine-plus-oxaliplatin-in-hu/")],
   tags=["Abstract only"])

JACOB = E("JACOB (multicentre, global; NCT01774786)", "pertuzumab vs placebo, both with trastuzumab plus cisplatin and a fluoropyrimidine, previously untreated HER2-positive metastatic gastric or GEJ cancer", [
    "Randomised double-blind placebo-controlled phase III (1:1); 780 patients (388 pertuzumab, 392 placebo). Primary endpoint: OS. Pertuzumab 840 mg or placebo plus trastuzumab 8 mg/kg loading then 6 mg/kg, cisplatin 80 mg/m2 and capecitabine 1000 mg/m2 twice daily or 5-FU 800 mg/m2/day for 120 hours, every 3 weeks.",
    "Primary (final) analysis: Tabernero J, Hoff PM, Shen L, et al. Pertuzumab plus trastuzumab and chemotherapy for HER2-positive metastatic gastric or gastro-oesophageal junction cancer (JACOB): final analysis of a double-blind, randomised, placebo-controlled phase 3 study. Lancet Oncol 2018;19(10) (pages not shown on the record read)."
    + sp(PL("Pertuzumab plus trastuzumab and chemotherapy for HER2-positive metastatic gastric or gastro-oesophageal junction cancer (JACOB): final analysis of a double-blind, randomised, placebo-controlled phase 3 study", "Tabernero", 2018, pmid=30217672, doi="10.1016/S1470-2045(18)30481-9")) + ".",
    "End-of-study analysis: Tabernero J, Hoff PM, Shen L, et al. Pertuzumab, trastuzumab, and chemotherapy in HER2-positive gastric/gastroesophageal junction cancer: end-of-study analysis of the JACOB phase III randomized clinical trial. Gastric Cancer 2023;26(1):123-131 (online 2022)."
    + sp(PL("Pertuzumab, trastuzumab, and chemotherapy in HER2-positive gastric/gastroesophageal junction cancer: end-of-study analysis of the JACOB phase III randomized clinical trial", "Tabernero", 2023, pmid=36066725, doi="10.1007/s10120-022-01335-4")) + ".",
    ("Primary analysis (pertuzumab vs placebo), median follow-up 24.4 and 25.0 months:", [
        "Median OS 17.5 months (95% CI 16.2-19.3) vs 14.2 (12.9-15.5); HR 0.84 (0.71-1.00), p=0.057; 242 vs 262 deaths. Primary endpoint not met.",
        "Grade 3-5 AEs: neutropenia 30% vs 28%, anaemia 15% vs 17%, diarrhoea 13% vs 6%.",
    ]),
    ("End-of-study analysis, median OS follow-up 46.1 and 44.4 months:", [
        "Median OS 18.1 vs 14.2 months; stratified HR 0.85 (95% CI 0.72-0.99).",
        "Median PFS 8.5 vs 7.2 months; HR 0.73 (0.62-0.85). ORR 57.0% vs 48.6%; median duration of response 10.2 vs 8.4 months.",
    ]),
    "Toxicity (end-of-study): grade 3-5 AEs 80.5% vs 74.2%; serious AEs 46.2% vs 40.2%; any-grade diarrhoea 62.6% vs 35.8% (mostly grade 1-2); symptomatic left ventricular systolic dysfunction 0.8% vs 0.3%, asymptomatic 5.2% vs 4.6%.",
    "Conclusion: the primary endpoint was missed; long-term follow-up showed some, limited, evidence of activity with acceptable safety.",
], read=[("Weill Cornell VIVO record (Lancet Oncol 2018 abstract)", "https://vivo.weill.cornell.edu/display/pubid30217672"),
         ("full text (PMC, end-of-study)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9813086")],
   tags=["Primary report abstract only"])

RAT305P = E("RATIONALE-305 primary (final) analysis (global; NCT03777657)", "tislelizumab 200 mg q3w vs placebo, each with investigator-choice chemotherapy (5-FU plus cisplatin or capecitabine plus oxaliplatin), previously untreated HER2-negative locally advanced unresectable or metastatic gastric or GEJ adenocarcinoma, any PD-L1", [
    "Randomised double-blind phase III (1:1); 997 patients (501 vs 496). Primary endpoint: OS in the PD-L1 TAP 5% or more and ITT populations; superiority tested at one-sided alpha 0.025; about 384 deaths (TAP 5% or more) and 768 (ITT) planned at the final analysis. TAP 5% or more OS was significant at a prior prespecified interim analysis. The 3-year follow-up is listed separately (see 'RATIONALE-305 3-year follow-up' in the box 'First-line HER2-negative disease: immunotherapy').",
    "Qiu MZ, Oh DY, Kato K, et al. Tislelizumab plus chemotherapy versus placebo plus chemotherapy as first line treatment for advanced gastric or gastro-oesophageal junction adenocarcinoma: RATIONALE-305 randomised, double blind, phase 3 trial. BMJ 2024;385:e078876 (as cited in the 3-year report; the BMJ page itself was not read)."
    + sp(PL("Tislelizumab plus chemotherapy versus placebo plus chemotherapy as first line treatment for advanced gastric or gastro-oesophageal junction adenocarcinoma: RATIONALE-305 randomised, double blind, phase 3 trial", "Qiu", 2024, doi="10.1136/bmj-2023-078876"))
    + ". Congress: ESMO 2023, abstract LBA80.",
    ("Outcomes (tislelizumab vs placebo), minimum follow-up 24.6 months (cut-off 28 February 2023, final analysis):", [
        "ITT OS: median 15.0 months (95% CI 13.6-16.5) vs 12.9 (12.1-14.1); HR 0.80 (0.70-0.92), one-sided p=0.0011.",
        "TAP 5% or more OS (final analysis, as quoted in the 3-year report): median 16.4 vs 12.8 months; HR 0.71 (0.58-0.86).",
        "ITT PFS 6.9 (5.7-7.2) vs 6.2 (5.6-6.9) months; HR 0.78 (0.67-0.90). ITT ORR 47.3% (42.9-51.8) vs 40.5% (36.2-45.0).",
    ]),
    "Toxicity: grade 3 or higher TRAEs 268 (53.8%) vs 246 (49.8%); discontinuation for TRAEs 16.1% vs 8.1%; deaths due to TRAEs 1.2% vs 0.4%.",
    "Conclusion: statistically significant, clinically meaningful OS benefit in the ITT population with acceptable tolerability; a potential first-line option.",
], read=[("ESMO 2023 LBA80 abstract page", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2023/tislelizumab-tis-plus-chemotherapy-chemo-vs-placebo-pbo-plus-chemo-as-first-line-1l-treatment-of-advanced-gastric-or-gastroesophageal-junct?page=2"),
         ("3-year report quoting the final analysis (PMC full text)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12858542")],
   tags=["Congress report only", "Figures from a secondary report"])

# ============================================================== Unresectable: later lines, primary reports

ATT2P = E("ATTRACTION-2 primary report (ONO-4538-12; Japan, South Korea, Taiwan; NCT02267343)", "nivolumab 3 mg/kg q2w vs placebo, advanced gastric or GEJ cancer refractory to or intolerant of at least 2 prior chemotherapy regimens", [
    "Randomised double-blind placebo-controlled phase III (2:1); 493 patients (330 nivolumab, 163 placebo; safety population 330 and 161). Primary endpoint: OS. Data cut-off 13 August 2016 (ASCO GI abstract). The 2-year update is listed separately (see 'ATTRACTION-2 2-year update' in the box 'Second and later lines').",
    "Kang YK, Boku N, Satoh T, et al. Nivolumab in patients with advanced gastric or gastro-oesophageal junction cancer refractory to, or intolerant of, at least two previous chemotherapy regimens (ONO-4538-12, ATTRACTION-2): a randomised, double-blind, placebo-controlled, phase 3 trial. Lancet 2017 (volume and pages 390:2461-2471 as cited by the 2-year update; not shown on the record read)."
    + sp(PL("Nivolumab in patients with advanced gastric or gastro-oesophageal junction cancer refractory to, or intolerant of, at least two previous chemotherapy regimens (ONO-4538-12, ATTRACTION-2): a randomised, double-blind, placebo-controlled, phase 3 trial", "Kang", 2017, doi="10.1016/S0140-6736(17)31827-5"))
    + ". Congress: Kang YK, et al. J Clin Oncol 35, 2017 (suppl 4S; abstr 2).",
    ("Outcomes (nivolumab vs placebo, Lancet abstract), median follow-up in surviving patients 8.87 months (IQR 6.57-12.37) vs 8.59 (5.65-11.37):", [
        "Median OS 5.26 months (95% CI 4.60-6.37) vs 4.14 (3.42-4.86); HR 0.63 (0.51-0.78), p less than 0.0001.",
        "12-month OS 26.2% (20.7-32.0) vs 10.9% (6.2-17.0).",
        "ASCO GI 2017 abstract (slightly different presentation figures): median OS 5.32 vs 4.14 months, HR 0.63 (0.50-0.78); median PFS 1.61 vs 1.45 months, HR 0.60 (0.49-0.75), p less than 0.0001; ORR 11.2% (7.7-15.6) vs 0%.",
    ]),
    "Toxicity: grade 3-4 treatment-related AEs 34/330 (10%) vs 7/161 (4%); treatment-related deaths 5 (2%) vs 2 (1%); no new safety signals.",
    "Conclusion: the survival benefit suggests nivolumab may be a new treatment option for heavily pretreated advanced gastric or GEJ cancer.",
], read=[("National Taiwan University scholars record (Lancet abstract)", "https://scholars.lib.ntu.edu.tw/signposting/describedby/a889bf06-a8d8-4bd2-93e8-9b14f310410b"),
         ("ASCO GI 2017 abstract", "https://ace.asco.org/content/175894/abstract/139651")],
   tags=["Abstract only"])

# ============================================================== boxes

BOXES = [
    (R, "after:Adjuvant_chemotherapy",
     "Adjuvant chemotherapy: sequential intensification", "",
     [ITACAS]),
    (R, "after:Extent_of_lymph_node_dissection",
     "D2 vs D1: reconstructed patient-data meta-analysis", "",
     [AIOLFI]),
    (U, "after:Advanced",
     "First-line chemotherapy and targeted agents: further phase III trials", "",
     [JCOG9912, SPIRITS, FLAGS, AVAGAST, EXPAND, LOGIC, JACOB, RAT305P]),
    (U, "after:Advanced",
     "Later lines: primary reports", "",
     [ATT2P]),
]

NAMES = {
    R: ["ITACA-S", "Aiolfi reconstructed-IPD MA (D2 vs D1)"],
    U: ["JCOG9912", "SPIRITS", "FLAGS", "AVAGAST", "EXPAND", "LOGiC/TRIO-013", "JACOB (incl. end-of-study)",
        "RATIONALE-305 primary/final analysis", "ATTRACTION-2 primary report"],
}

UNREADABLE = [
    "RATIONALE-305 BMJ 2024 full paper: not read (no BMJ page found; repository pages refused or blank); figures from the ESMO 2023 LBA80 abstract and the 3-year report's quotation.",
    "ATTRACTION-2 Lancet 2017 abstract via Europe PMC: rate-limited by the fetch service; read instead via a National Taiwan University scholars record.",
    "EXPAND overall survival: not in the abstract versions read (two university portals); full paper not tried.",
    "AVAGAST DOI and PMID, LOGiC DOI: not shown on the pages read; LOGiC PMID seen only in a search-result URL (not passed on).",
    "ITACA-S PMID: seen only in a library search-result URL, not confirmed on PubMed (not passed on); individual grade 3-4 toxicity rates (supplementary table) not read.",
    "JCOG9912, SPIRITS, FLAGS, AVAGAST, EXPAND, LOGiC: follow-up durations and several secondary figures not in the abstracts read.",
]
