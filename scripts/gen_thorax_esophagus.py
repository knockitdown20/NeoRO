#!/usr/bin/env python3
"""NeoRO update files for the Esophagus chapter (Thorax update, December 2026).

Covers: Esophagus (parent), Esophagus/Overview, Esophagus/Staging, Esophagus/Early_Stage
(neoadjuvant, adjuvant, organ preservation, definitive chemoradiotherapy, dose escalation, elderly,
early T1b, protons), Esophagus/Advanced_Stage (unresectable: systemic agents with definitive CRT,
brief first-line systemic therapy; dysphagia palliation is cross-linked to the NeoRO page
Palliation/Dysphagia), Esophagus/Randomized (index), Esophagus/RTOG_Esophagus, Esophagus/Guidelines
and Esophagus/Review.

Every number was read at the source linked in its entry's "Read at" line during the
23 December 2026 research session (notes: /home/claude/notes/thorax_esophagus.md).
Run: cd scripts && python3 gen_thorax_esophagus.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki
from esophagus_more import *  # second pass (23 December 2026): further trials and guideline boxes

D = "2026-12-23"

EARLY = wiki("Esophagus/Early_Stage", "Potentially resectable (Early Stage) page")
ADV = wiki("Esophagus/Advanced_Stage", "Unresectable (Advanced Stage) page")
GUIDE = wiki("Esophagus/Guidelines", "Guidelines page")
STAGING = wiki("Esophagus/Staging", "Staging page")
RAND = wiki("Esophagus/Randomized", "Randomized evidence index")
DYSPH = wiki("Palliation/Dysphagia", "Palliation of malignant dysphagia")
TOX = wiki("Toxicity/Esophagus", "Esophageal toxicity")

# ============================================================== neoadjuvant: long-term updates

CROSS10 = E("CROSS 10-year (Netherlands)", "neoadjuvant carboplatin/paclitaxel with 41.4 Gy in 23 fractions then surgery vs surgery alone, resectable oesophageal or junctional cancer", [
    "Long-term follow-up of the randomised phase III CROSS trial described above; 366 patients analysed; median follow-up 147 months (IQR 134-157). Primary endpoint of this report: overall survival.",
    "Eyck BM, van Lanschot JJB, Hulshof MCCM, et al. Ten-year outcome of neoadjuvant chemoradiotherapy plus surgery for esophageal cancer: the randomized controlled CROSS trial. J Clin Oncol 2021;39(18):1995-2004. "
    + doi("10.1200/JCO.20.03614") + ".",
    ("Outcomes (chemoradiotherapy and surgery vs surgery alone):", [
        "10-year overall survival 38% vs 25% (absolute gain 13%); HR 0.70 (95% CI 0.55-0.89). The effect did not change over time (interaction p=0.73).",
        "Death from oesophageal cancer HR 0.60 (0.46-0.80); death from other causes HR 1.17 (0.68-1.99).",
        "Isolated locoregional relapse HR 0.40 (0.21-0.72); isolated distant relapse HR 0.76 (0.52-1.13); synchronous locoregional and distant relapse HR 0.43 (0.26-0.72).",
    ]),
    "Conclusion: the overall survival benefit of preoperative chemoradiotherapy according to CROSS persists for at least 10 years.",
], read=[("author manuscript (Leiden repository)", "https://scholarlypublications.universiteitleiden.nl/access/item%3A3309036/download")])

NEOCRTEC_LT = E("NEOCRTEC5010 long-term (China)", "neoadjuvant vinorelbine/cisplatin with 40 Gy in 20 fractions then surgery vs surgery alone, locally advanced oesophageal SCC", [
    "Long-term report of the randomised phase III trial described above; 451 patients (224 vs 227); median follow-up 53.5 months (IQR 18.2-87.4).",
    "Yang H, Liu H, Chen Y, et al. Long-term efficacy of neoadjuvant chemoradiotherapy plus surgery for the treatment of locally advanced esophageal squamous cell carcinoma: the NEOCRTEC5010 randomized clinical trial. JAMA Surg 2021;156(8):721-729. "
    + doi("10.1001/jamasurg.2021.2373") + ", " + pm(34160577) + ".",
    ("Outcomes:", [
        "5-year overall survival 59.9% (95% CI 52.9-66.1%) vs 49.1% (42.3-55.6%); HR 0.74 (0.57-0.97), p=0.03.",
        "5-year disease-free survival 63.6% vs 43.0%; HR 0.60 (0.45-0.80), p<0.001.",
        "5-year cumulative incidence of locoregional recurrence 15.3% vs 27.9%, distant recurrence 24.3% vs 40.1%.",
    ]),
    "Conclusion: neoadjuvant chemoradiotherapy plus surgery improved long-term overall and disease-free survival and may be considered a standard of care for locally advanced oesophageal SCC.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8223138")])

FARON = E("IPD network meta-analysis (Faron 2023, Meta-Analysis Group)", "neoadjuvant chemotherapy (CS), neoadjuvant chemoradiotherapy (CRS) and surgery alone (S), oesophageal or junctional carcinoma", [
    "Individual participant data network meta-analysis: data obtained for 26 of 35 eligible randomised trials (4985 of 5807 patients); 12 CS vs S, 12 CRS vs S and 4 CRS vs CS comparisons. Primary endpoint: overall survival. PROSPERO CRD42018107158.",
    "Faron M, Cheugoua-Zanetsie M, Tierney J, Thirion P, Nankivell M, Winter K, et al. Individual participant data network meta-analysis of neoadjuvant chemotherapy or chemoradiotherapy in esophageal or gastroesophageal junction carcinoma. J Clin Oncol 2023 (issue 28):4535-4547.",
    ("Outcomes (overall survival):", [
        "CS vs S: HR 0.86 (95% CI 0.75-0.99), p=0.03.",
        "CRS vs S: HR 0.77 (0.68-0.87), p<0.001.",
        "CRS vs CS: HR 0.90 (0.74-1.09), p=0.27 (consistency p=0.26; heterogeneity p=0.0038).",
        "The benefit of CS was larger for junctional than for thoracic oesophageal tumours (p=0.036); the benefit of CRS was larger in women (CRS vs S p=0.003; CRS vs CS p=0.012).",
    ]),
    "Conclusion: both neoadjuvant approaches improve survival over surgery alone across histologies, with no strong overall survival difference between them.",
], read=[("abstract (Erasmus University repository)", "https://pure.eur.nl/en/publications/individual-participant-data-network-meta-analysis-of-neoadjuvant-/")],
   tags=["Meta-analysis", "Abstract only"])

# ============================================================== neoadjuvant: chemo vs chemoRT

POET_LT = E("POET long-term (German Oesophageal Cancer Study Group)", "preoperative chemotherapy vs chemotherapy followed by chemoradiotherapy (30 Gy), locally advanced adenocarcinoma of the oesophagogastric junction", [
    "Long-term results of the trial described above; 119 randomised and eligible (closed early). Primary endpoint: 3-year overall survival (not met).",
    "Stahl M, et al. Preoperative chemotherapy versus chemoradiotherapy in locally advanced adenocarcinomas of the oesophagogastric junction (POET): long-term results of a controlled randomised trial. Eur J Cancer 2017. " + pm(28628843) + " (full citation not shown on the page read).",
    ("Outcomes (chemoradiotherapy vs chemotherapy):", [
        "Overall survival HR 0.65 (95% CI 0.42-1.01), p=0.055; alive at 3 years 46.7% vs 26.1%, at 5 years 39.5% vs 24.4%.",
        "Local progression-free survival after resection HR 0.37 (0.16-0.85), p=0.01.",
        "In-hospital postoperative mortality 10.2% vs 3.8% (p=0.26).",
    ]),
], read=[("abstract (PubMed)", "https://www.pubmed.gov/28628843/")], tags=["Abstract only", "Closed early"])

NEOAEGIS = E("Neo-AEGIS (Ireland, UK, Europe; NCT01726452)", "CROSS chemoradiotherapy vs perioperative chemotherapy (modified MAGIC or FLOT), oesophageal and junctional adenocarcinoma", [
    "Open-label randomised phase III in 24 European centres; 377 randomised, 362 in the intention-to-treat analysis (184 perioperative chemotherapy, 178 CROSS). CROSS: 41.4 Gy in 23 fractions with weekly carboplatin AUC 2 and paclitaxel 50 mg/m2. Perioperative arm: modified MAGIC, FLOT allowed from May 2018 (15% received FLOT). Primary endpoint: overall survival; design changed from superiority to non-inferiority (margin HR 1.16, target 540).",
    "Reynolds JV, Preston SR, O'Neill B, et al. Trimodality therapy versus perioperative chemotherapy in the management of locally advanced adenocarcinoma of the oesophagus and oesophagogastric junction (Neo-AEGIS): an open-label, randomised, phase 3 trial. Lancet Gastroenterol Hepatol 2023;8(11):1015-1027. "
    + doi("10.1016/S2468-1253(23)00243-1") + ", " + pm(37734399) + ".",
    ("Outcomes (perioperative chemotherapy vs CROSS), median follow-up 38.8 months:", [
        "Median overall survival 48.0 vs 49.2 months; HR 1.03 (95% CI 0.77-1.38), p=0.82; 3-year overall survival 55% vs 57%.",
        "Median disease-free survival 32.4 vs 24.0 months; HR 0.89 (0.68-1.17).",
        "pCR 4% vs 12%; R0 82% vs 96%; ypN0 44% vs 60%; 90-day postoperative mortality 3% vs 2%.",
    ]),
    "Toxicity: grade 3-4 neutropenia 27% vs 6%; grade 3-4 diarrhoea 11% vs 0.",
    "Closed after the second interim futility analysis with 70% of the target; non-inferiority was not established (upper CI 1.38 above 1.16). Conclusion: similar survival despite inferior pathological response and margins with chemotherapy; underpowered; equipoise persists.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10567579")], tags=["Closed early: 377 of 540 patients"])

ESOPEC = E("ESOPEC (Germany)", "perioperative FLOT vs CROSS chemoradiotherapy (41.4 Gy) then surgery, resectable oesophageal adenocarcinoma", [
    "Open-label multicentre randomised phase III, February 2016-April 2020; 438 randomised (221 FLOT, 217 CROSS). FLOT: 4 cycles before and 4 after surgery (fluorouracil 2600 mg/m2, leucovorin 200 mg/m2, oxaliplatin 85 mg/m2, docetaxel 50 mg/m2, every 2 weeks). CROSS: carboplatin AUC 2 and paclitaxel 50 mg/m2 weekly x5 with 41.4 Gy in 23 fractions. Primary endpoint: overall survival.",
    "Hoeppner J, Brunner T, Schmoor C, et al. Perioperative chemotherapy or preoperative chemoradiotherapy in esophageal cancer. N Engl J Med 2025;392:323-335. " + doi("10.1056/NEJMoa2409408") + ", " + pm(39842010) + ".",
    ("Outcomes (FLOT vs CROSS), median follow-up 55 months:", [
        "Median overall survival 66 vs 37 months; HR 0.70 (95% CI 0.53-0.92), p=0.01; 3-year overall survival 57.4% vs 50.7%; 5-year 50.6% vs 38.7%.",
        "3-year progression-free survival 51.6% vs 35.0%; HR 0.66 (0.51-0.85).",
        "90-day postoperative mortality 3.1% vs 5.6%.",
        "Recurrence analysis (Hoeppner J, et al. J Clin Oncol 2025;43(32):3451-3456, " + pm(40632972) + "): 3-year cumulative incidence of locoregional recurrence 20.2% vs 17.4%, HR 1.00 (0.62-1.61), p=0.99; distant recurrence 31.5% vs 47.2%, HR 0.59 (0.43-0.82), p=0.002.",
    ]),
    "Toxicity: grade 3 or higher adverse events 58.0% vs 50.0%; serious adverse events 47.3% vs 41.8%.",
    "Conclusion: perioperative FLOT improved survival over preoperative chemoradiotherapy in resectable oesophageal adenocarcinoma; the gain came from fewer distant recurrences, with similar locoregional control.",
], read=[("abstract (FAU CRIS record)", "https://cris.fau.de/publications/336400821"),
         ("trial report (ASCO Post)", "https://ascopost.com/articles/2025/01-january/perioperative-chemotherapy-vs-preoperative-chemoradiotherapy-in-resectable-locally-advanced-esophageal-carcinoma/"),
         ("citation (NEJM CME page)", "https://ce.massmed.nejm.org/nejm-weekly-cme/content/perioperative-chemotherapy-or-preoperative-chemoradiotherapy-esophageal-cancer"),
         ("recurrence abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/40632972/")])

JCOG1109 = E("JCOG1109 NExT (Japan)", "neoadjuvant cisplatin/5-FU (CF) vs docetaxel/cisplatin/5-FU (DCF) vs CF with 41.4 Gy (CF-RT), locally advanced oesophageal SCC", [
    "Open-label randomised phase III (1:1:1), December 2012-July 2018; 601 patients (CF 199, DCF 202, CF-RT 200), followed by oesophagectomy with lymph node dissection. Primary endpoint: overall survival, DCF and CF-RT each compared with CF.",
    "Kato K, et al. Doublet chemotherapy, triplet chemotherapy, or doublet chemotherapy combined with radiotherapy as neoadjuvant treatment for locally advanced oesophageal cancer (JCOG1109 NExT): a randomised, controlled, open-label, phase 3 trial. Lancet 2024 (PII S0140-6736(24)00745-1).",
    ("Outcomes, median follow-up 50.7 months:", [
        "3-year overall survival 62.6% (CF), 72.1% (DCF), 68.3% (CF-RT). DCF vs CF HR 0.68 (95% CI 0.50-0.92), p=0.006; CF-RT vs CF HR 0.84 (0.63-1.12), p=0.12.",
        "Median overall survival 5.6 years (CF), not reached (DCF), 7.0 years (CF-RT).",
        "3-year progression-free survival 47.7%, 61.8% (HR 0.67, 0.51-0.88) and 58.5% (HR 0.77, 0.59-1.01).",
    ]),
    "Toxicity: grade 3-4 neutropenia 23%, 85%, 45%; febrile neutropenia 1%, 16%, 5%; oesophagitis (any grade) 3%, 5%, 61%; treatment-related deaths 2%, 2%, 1%.",
    "Conclusion: neoadjuvant triplet chemotherapy significantly improved overall survival over doublet chemotherapy; adding 41.4 Gy to doublet chemotherapy did not significantly improve survival.",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2024/06-june/esophageal-cancer-neoadjuvant-triplet-or-doublet-chemotherapy-with-or-without-radiotherapy/")],
   tags=["Figures from a secondary report"])

CMISG = E("CMISG1701 (China; NCT03001596)", "neoadjuvant paclitaxel/cisplatin with vs without concurrent RT, then minimally invasive oesophagectomy, cT3-4aN0-1 oesophageal SCC", [
    "Prospective multicentre randomised phase III (1:1, stratified by age, cN and centre); 264 patients in the intention-to-treat analysis. Primary endpoint: 3-year overall survival.",
    "Tang H, Wang H, Fang Y, et al. Neoadjuvant chemoradiotherapy versus neoadjuvant chemotherapy followed by minimally invasive esophagectomy for locally advanced esophageal squamous cell carcinoma: a prospective multicenter randomized clinical trial. Ann Oncol 2023;34(2):163-172. " + pm(36400384) + ".",
    ("Outcomes (chemoradiotherapy vs chemotherapy), median follow-up 43.9 months:", [
        "Overall survival HR 0.82 (95% CI 0.58-1.18), p=0.28; 3-year 64.1% vs 54.9%.",
        "Progression-free survival HR 0.83 (0.59-1.16), p=0.27; recurrence-free survival HR 1.07 (0.71-1.60), p=0.75.",
        "pCR 27.7% vs 2.9%, p<0.001.",
    ]),
    "Conclusion: neoadjuvant chemoradiotherapy followed by minimally invasive oesophagectomy was not associated with significantly better overall survival than neoadjuvant chemotherapy.",
], read=[("abstract (BVS/LILACS record)", "https://pesquisa.bvsalud.org/brasil/resource/en/mdl-36400384")], tags=["Abstract only"])

# ============================================================== adjuvant

CM577 = E("CheckMate 577 (international)", "adjuvant nivolumab vs placebo after neoadjuvant chemoradiotherapy and R0 resection with residual pathological disease, oesophageal or junctional cancer", [
    "Double-blind randomised phase III (2:1); 794 patients (532 nivolumab, 262 placebo); stage II-III cancer with residual pathological disease after neoadjuvant chemoradiotherapy and complete (R0) resection. Nivolumab 240 mg every 2 weeks for 16 weeks, then 480 mg every 4 weeks, up to 1 year. Primary endpoint: disease-free survival.",
    "Kelly RJ, Ajani JA, Kuzdzal J, et al. Adjuvant nivolumab in resected esophageal or gastroesophageal junction cancer. N Engl J Med 2021;384:1191-1203. " + pm(33789008) + ".",
    ("Outcomes:", [
        "Interim analysis (median follow-up 24.4 months): median DFS 22.4 vs 11.0 months; HR 0.69 (96.4% CI 0.56-0.86), p<0.001. Adenocarcinoma HR 0.75 (95% CI 0.59-0.96); SCC HR 0.61 (0.42-0.88).",
        "Final overall survival (ASCO 2025; Kelly RJ, et al. J Clin Oncol 2025;43(16 suppl):4000; median follow-up 78.3 months): median 51.7 vs 35.3 months; HR 0.85 (95.87% CI 0.70-1.04), p=0.1064, not statistically significant; 5-year overall survival 46% vs 41%.",
        "Updated DFS: median 21.8 vs 10.8 months; HR 0.76 (95% CI 0.63-0.91); 5-year DFS 37% vs 29%.",
        "Exploratory OS subgroups: oesophageal HR 0.69, junctional HR 1.14; PD-L1 CPS 1 or more HR 0.79, CPS below 1 HR 1.40. Subsequent anticancer therapy 46% vs 60%.",
    ]),
    "Toxicity: grade 3-4 treatment-related adverse events 13% vs 6%.",
    "Conclusion: adjuvant nivolumab significantly prolonged DFS; the final overall survival analysis did not reach statistical significance.",
], read=[("NEJM report (ASCO Post)", "https://ascopost.com/articles/2021/06-june/adjuvant-nivolumab-improves-disease-free-survival-vs-placebo-in-resected-esophageal-or-gastroesophageal-junction-cancer-after-neoadjuvant-chemoradiotherapy/"),
         ("final OS (OncLive)", "https://www.onclive.com/view/sustained-dfs-benefit-with-adjuvant-nivolumab-reinforces-soc-role-after-crt-in-esophageal-gej-cancer"),
         ("final OS (CancerNetwork)", "https://www.cancernetwork.com/view/adjuvant-nivolumab-provides-sustained-benefit-in-resected-esophageal-gej-cancer")],
   tags=["OS: congress report only"])

# ============================================================== organ preservation

SANO = E("SANO (Netherlands, 12 hospitals; NTR-6803)", "active surveillance vs standard oesophagectomy after clinical complete response to neoadjuvant CROSS chemoradiotherapy", [
    "Multicentre stepped-wedge cluster-randomised non-inferiority phase 3; 1115 screened, 309 included (198 active surveillance, 111 standard surgery), November 2017-January 2021. Surveillance patients had oesophagectomy only for confirmed or highly suspected locoregional regrowth without distant metastases. Primary endpoint: overall survival (non-inferiority margin 15%).",
    "van der Wilk BJ, Eyck BM, Wijnhoven BPL, et al. Neoadjuvant chemoradiotherapy followed by active surveillance versus standard surgery for oesophageal cancer (SANO trial): a multicentre, stepped-wedge, cluster-randomised, non-inferiority, phase 3 trial. Lancet Oncol 2025;26(4):425-436. "
    + doi("10.1016/S1470-2045(25)00027-0") + ".",
    ("Outcomes (surveillance vs surgery), median follow-up 38 months:", [
        "2-year overall survival, modified intention-to-treat: 74% (95% CI 69-78) vs 71% (62-78); non-inferior (one-sided 95% boundary 7% lower). HR 1.14 (0.74-1.78).",
        "2-year overall survival, intention-to-treat: 75% (68-80) vs 70% (63-77); non-inferior (boundary 6% lower). HR 0.83 (0.53-1.31).",
        "Median overall survival 43 vs 53 months (mITT); median DFS 35 vs 49 months (no p value reported).",
        "Postoperative complications 82% vs 84%; 90-day mortality 4% vs 5%. Nearly half of the surveillance patients avoided oesophagectomy.",
        "Secondary cost-effectiveness analysis (Gangaram Panday SSG, et al. JAMA Netw Open 2026;9(7):e2624615): 5-year QALY difference 0.11 (95% CI -0.10 to 0.33) and cost difference EUR 8374 (1792-15355) in favour of surveillance.",
    ]),
    "Conclusion: overall survival after active surveillance was non-inferior to standard surgery at 2 years; longer follow-up is needed for long-term efficacy.",
], read=[("abstract (Leiden repository)", "https://scholarlypublications.universiteitleiden.nl/handle/1887/4300153"),
         ("trial report (CancerNetwork)", "https://www.cancernetwork.com/view/active-surveillance-shows-noninferior-os-vs-surgery-in-esophageal-cancer"),
         ("cost analysis (JAMA Netw Open)", "https://jamanetwork.com/journals/jamanetworkopen/article-abstract/2852121")],
   tags=["Cluster-randomised (stepped wedge)", "Abstract only"])

# ============================================================== definitive CRT

JI2021 = E("Ji 2021 (China, multicentre; NCT02813967)", "concurrent S-1 with RT 54 Gy in 30 fractions vs RT alone 60 Gy in 30 fractions, oesophageal cancer, age 70-85", [
    "Open-label randomised phase III; 298 patients (149 per arm). S-1 70 mg/m2 per day on days 1-14 and 29-42. Primary endpoint: 2-year overall survival.",
    "Ji Y, Du X, Zhu W, et al. Efficacy of concurrent chemoradiotherapy with S-1 vs radiotherapy alone for older patients with esophageal cancer: a multicenter randomized phase 3 clinical trial. JAMA Oncol 2021;7(10):1459-1466. " + doi("10.1001/jamaoncol.2021.2705") + ".",
    ("Outcomes:", [
        "2-year overall survival 53.2% vs 35.8%; HR 0.63 (95% CI 0.47-0.85), p=0.002.",
        "Median progression-free survival 18.7 vs 9.5 months; HR 0.66 (0.50-0.87), p=0.003.",
    ]),
    "Toxicity: grade 3 or higher leukopenia 9.5% vs 2.7%; any-grade neutropenia 33.8% vs 22.1%, thrombocytopenia 25.7% vs 12.8%; treatment-related deaths 2.0% vs 2.7%.",
    "Conclusion: concurrent S-1 chemoradiotherapy was tolerable and gave significant benefit over RT alone in older patients.",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2021/08-august/s-1-chemoradiation-vs-radiotherapy-alone-in-patients-aged-70-to-85-with-esophageal-cancer/"),
         ("citation (commentary, PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9038893/")], tags=["Figures from a secondary report"])

ARTDECO = E("ARTDECO (Netherlands)", "definitive chemoradiotherapy 50.4 Gy vs dose escalation to 61.6 Gy to the primary tumour, locally advanced oesophageal cancer", [
    "Randomised phase III, September 2012-June 2018; 260 patients (130 per arm), inoperable and/or unresectable, 61% SCC and 39% adenocarcinoma. 50.4 Gy in 28 fractions of 1.8 Gy vs the same with a simultaneous integrated boost to the primary tumour (61.6 Gy in 2.2 Gy fractions); regional nodes 50.4 Gy in both arms. Weekly carboplatin AUC 2 and paclitaxel 50 mg/m2 for 6 weeks. Primary endpoint: local progression-free survival.",
    "Hulshof MCCM, Geijsen ED, Rozema T, et al. Randomized study on dose escalation in definitive chemoradiation for patients with locally advanced esophageal cancer (ARTDECO study). J Clin Oncol 2021;39(25):2816-2824. " + doi("10.1200/JCO.20.03697") + ".",
    ("Outcomes (61.6 Gy vs 50.4 Gy), median follow-up 50 months:", [
        "3-year local progression-free survival 73% vs 71%, p=0.62 (SCC 79% vs 75%; adenocarcinoma 61% vs 61%, as given in a commentary).",
        "3-year locoregional progression-free survival 59% vs 53%, p=0.24.",
        "3-year overall survival 39% vs 42%, p=0.22.",
    ]),
    "Toxicity: grade 4 14% vs 12%; grade 5 10% vs 5% (p=0.15).",
    "Conclusion: escalation to 61.6 Gy did not significantly increase local control in either histology.",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2021/06-june/effect-of-radiotherapy-dose-escalation-in-definitive-chemoradiation-for-locally-advanced-esophageal-cancer/"),
         ("citation (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/randomized-study-on-dose-escalation-in-definitive-chemoradiation-/"),
         ("commentary (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8940818/")])

XU2020 = E("Xu 2020 (China, 22 hospitals; NCT01937208)", "definitive chemoradiotherapy 60 Gy vs 50 Gy (2 Gy fractions), stage IIIA-IVA oesophageal SCC", [
    "Multicentre randomised phase III; 331 enrolled, 305 analysed (152 vs 153). IMRT with weekly concurrent docetaxel and cisplatin, then 2 cycles of consolidation chemotherapy. Primary endpoint: locoregional progression-free survival.",
    "Xu YJ, Zhu WG, Liao ZX, et al. [A multicenter randomized prospective study of concurrent chemoradiation with 60 Gy versus 50 Gy for inoperable esophageal squamous cell carcinoma]. Zhonghua Yi Xue Za Zhi 2020;100(23):1783-1788 (in Chinese). " + pm(32536123) + ".",
    ("Outcomes (60 Gy vs 50 Gy), median follow-up 27.3 months:", [
        "3-year locoregional progression-free survival 52.1% vs 50.1%; HR 0.95 (95% CI 0.69-1.31), p=0.761.",
        "3-year overall survival 54.1% vs 54.0%; HR 0.98 (0.71-1.38), p=0.927. 3-year PFS 48.5% vs 45.1%; HR 0.93 (0.68-1.26).",
        "Long-term update (ASTRO 2025, abstract 1112; Xu Y, Dong B, Cheng Q, et al.; 319 in the full analysis set; median follow-up 99.5 months): locoregional PFS HR 1.06 (0.80-1.39), p=0.70 (5-year 41.8% vs 43.3%; 10-year 21.1% vs 24.2%); overall survival HR 1.09 (0.83-1.44), p=0.53 (5-year 45.4% vs 45.6%; 10-year 21.2% vs 25.8%).",
    ]),
    "Toxicity: similar except more severe pneumonitis with 60 Gy (p=0.021).",
    "Conclusion: 50 Gy is recommended as the regular dose with concurrent chemoradiotherapy for oesophageal SCC; the long-term data support this.",
], read=[("abstract (BVS/LILACS record)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-32536123"),
         ("ASTRO 2025 abstract", "https://am25.astro.org/sessions/qp-19-21575/long-term-outcomes-of-dose-escalation-in-definitive-chemoradiotherapy-for-locally-advanced-es-106526")],
   tags=["Abstract only"])

HD594 = E("China, 9 centres (IJROBP 2023)", "definitive IMRT 59.4 Gy vs 50.4 Gy with weekly paclitaxel/carboplatin, inoperable thoracic oesophageal SCC", [
    "Randomised multicentre open-label phase 3 superiority trial, April 2016-April 2019; 167 enrolled, 144 in the modified intention-to-treat analysis (71 vs 73).",
    "High-dose versus standard-dose intensity-modulated radiotherapy with concurrent paclitaxel plus carboplatin for patients with thoracic esophageal squamous cell carcinoma: a randomized, multicenter, open-label, phase 3 superiority trial. Int J Radiat Oncol Biol Phys 2023;115(5):1129-1137. "
    + doi("10.1016/j.ijrobp.2022.11.006") + ", " + pm(36402359) + ". Authors not shown on the pages read.",
    "Outcomes (median follow-up 36.0 months): median overall survival 28.1 vs 26.0 months, p=0.54. Grade 3 or higher toxicity 62% vs 68.5% (p=0.675); 7 treatment-related deaths.",
    "Conclusion: 59.4 Gy did not improve survival compared with 50.4 Gy.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/36402359/")], tags=["Abstract only"])

ZHANG2024 = E("Zhang 2024 (China, 2x2 factorial)", "59.4 Gy vs 50.4 Gy and involved-field (IFI) vs elective nodal irradiation (ENI), concurrent chemoradiotherapy for locally advanced thoracic oesophageal SCC", [
    "Randomised multicentre phase III with 2x2 factorial design; 588 patients randomised to four groups, 564 in the full analysis set; median follow-up 64.6 months.",
    "Zhang J, Li M, Zhang K, et al. Concurrent chemoradiotherapy of different radiation doses and different irradiation fields for locally advanced thoracic esophageal squamous cell carcinoma: a randomized, multicenter, phase III clinical trial. Cancer Commun 2024;44(10):1173-1188. " + doi("10.1002/cac2.12601") + ", " + pm(39161079) + ".",
    ("Outcomes:", [
        "Dose: overall survival HR 0.90 (95% CI 0.72-1.11), p=0.318 (59.4 vs 50.4 Gy); median PFS 25.2 vs 18.0 months.",
        "Field: overall survival HR 0.99 (0.80-1.23), p=0.930 (IFI vs ENI); PFS HR 1.02 (0.82-1.25).",
        "No significant interaction between dose and field; no significant difference in severe adverse events.",
    ]),
    "Conclusion: IFI was about as effective as ENI; high dose suggested better PFS without a significant overall survival gain.",
    "Status: the Higher Education Press copy of the article states that it has been retracted (the notice says all authors disagree with the retraction) and that a correction was published; the PMC copy read on 23 December 2026 showed no notice. Treat these results with caution until the retraction is confirmed or withdrawn.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11483711/"), ("article page with retraction notice (Higher Education Press)", "https://journal.hep.com.cn/cc/EN/10.1002/cac2.12601"),
         ("abstract (DOAJ)", "https://doaj.org/article/a9c97e5a5da040c78e6266a9e7e7dc9d"),
         ("abstract summary (INCa)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-615/concurrent-chemoradiotherapy-of-different-radiation-doses-and-different-irradiation-fields-for-locally-advanced-thoracic-esophageal-squamous-cell-c")],
   tags=["Retraction reported"])

JCOG0508 = E("JCOG0508 (Japan, 23 institutions)", "diagnostic endoscopic resection then selective chemoradiotherapy, clinical T1b (SM1-2) N0 thoracic oesophageal SCC", [
    "Single-arm confirmatory study (not randomised), December 2006-July 2012; 176 underwent endoscopic resection. Group A (pT1a, negative margins, no lymphovascular invasion; no further treatment) 74; group B (pT1b with negative margins, or pT1a with lymphovascular invasion; prophylactic CRT, 41.4 Gy) 87; group C (positive vertical margin; definitive CRT) 15. Primary endpoint: 3-year overall survival in group B.",
    "Minashi K, Nihei K, Mizusawa J, et al. Efficacy of endoscopic resection and selective chemoradiotherapy for stage I esophageal squamous cell carcinoma. Gastroenterology 2019;157:382-390. " + doi("10.1053/j.gastro.2019.04.017") + ".",
    "Outcomes: 3-year overall survival 90.7% in group B (90% CI 84.0-94.7%) and 92.6% in all patients; 3-year PFS 89.7%. Grade 3-4 neutropenia 22.9%; no treatment-related deaths.",
    "Conclusion: selective CRT after diagnostic endoscopic resection is a minimally invasive option for clinical T1b (SM1-2) N0 SCC.",
], read=[("full text (Kyoto University)", "https://oncology.kuhp.kyoto-u.ac.jp/wp/wp-content/uploads/2022/07/20190726.pdf")],
   tags=["Single-arm, not randomised"])

LIN_PBT = E("MD Anderson / MGH (Lin 2020; NCT01512589)", "proton beam therapy (PBT) vs IMRT, both 50.4 Gy with concurrent chemotherapy, locally advanced oesophageal cancer", [
    "Randomised phase IIB with Bayesian design; 145 randomised (72 IMRT, 73 PBT), 107 evaluable (61 vs 46). Primary endpoints: total toxicity burden (TTB) and progression-free survival.",
    "Lin SH, Hobbs BP, Verma V, et al. Randomized phase IIB trial of proton beam therapy versus intensity-modulated radiation therapy for locally advanced esophageal cancer. J Clin Oncol 2020;38(14):1569-1579. "
    + doi("10.1200/JCO.19.02503") + ", " + pm(32160096) + ".",
    ("Outcomes:", [
        "Posterior mean TTB 39.9 (IMRT) vs 17.4 (PBT), about 2.3 times higher with IMRT; posterior probability that PBT lowered TTB 0.9989 (stopping boundary 0.9942).",
        "Mean postoperative complication score 19.1 vs 2.5 in operated patients.",
        "Progression-free survival similar (p=0.70). The 3-year overall survival figures differ between the abstract and the results section of the paper, so they are not given here.",
    ]),
    "Conclusion: PBT reduced the risk and severity of adverse events compared with IMRT with similar PFS. The phase III NRG-GI006 (NCT03801876) compares PBT with IMRT.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7213588")], tags=["Randomised phase II"])

# ============================================================== unresectable: systemic agents with dCRT

SCOPE1 = E("SCOPE1 long-term (UK)", "definitive chemoradiotherapy (50 Gy in 25 fractions with cisplatin/capecitabine) with vs without cetuximab", [
    "Long-term results of the randomised phase II/III trial; 258 randomised (129 per arm); median follow-up 46.2 months in survivors.",
    "Crosby T, Hurt CN, Falk S, et al. Long-term results and recurrence patterns from SCOPE-1: a phase II/III randomised trial of definitive chemoradiotherapy +/- cetuximab in oesophageal cancer. Br J Cancer 2017;116(6):709-716. "
    + doi("10.1038/bjc.2017.21") + ", " + pm(28196063) + ".",
    ("Outcomes (dCRT vs dCRT plus cetuximab):", [
        "Median overall survival 34.5 vs 24.7 months; HR 1.25 (95% CI 0.93-1.69), p=0.137 (multivariable HR 1.15, 0.84-1.57).",
        "81.6% and 83.3% of locoregional progressions were within the radiation field; distant-only progression was the most common first failure (46.9%).",
    ]),
    "Conclusion: cetuximab should not be used with chemoradiotherapy; future work should target local control and systemic therapy.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5355926")], tags=["Randomised phase II/III"])

RTOG0436 = E("NRG Oncology RTOG 0436 (USA)", "definitive chemoradiotherapy 50.4 Gy with weekly cisplatin/paclitaxel with vs without cetuximab, oesophageal or junctional cancer treated without surgery", [
    "Randomised phase 3, 2008-2013; 344 enrolled, 328 evaluable (159 cetuximab, 169 control). Cisplatin 25 mg/m2 and paclitaxel 50 mg/m2 weekly with 50.4 Gy in 1.8 Gy fractions; cetuximab 400 mg/m2 then 250 mg/m2 weekly. Primary endpoint: overall survival. Accrual stopped early (about 74% power).",
    "Suntharalingam M, Winter K, Ilson D, et al. Effect of the addition of cetuximab to paclitaxel, cisplatin, and radiation therapy for patients with esophageal cancer: the NRG Oncology RTOG 0436 phase 3 randomized clinical trial. JAMA Oncol 2017;3(11):1520-1528. "
    + doi("10.1001/jamaoncol.2017.1598") + ", " + pm(28687830) + ".",
    ("Outcomes (cetuximab vs control):", [
        "2-year overall survival 45% vs 44%; 3-year 34% vs 28%; HR 0.90 (95% CI 0.70-1.16), p=0.47.",
        "Clinical complete response 56% vs 58% (p=0.66); local failure HR 0.92 (0.66-1.28).",
    ]),
    "Toxicity: grade 4 adverse events 23% vs 17%; grade 5 4% vs 1%.",
    "Conclusion: adding cetuximab to concurrent chemoradiotherapy did not improve overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5710193")])

KN975 = E("KEYNOTE-975 (international)", "pembrolizumab vs placebo with definitive chemoradiotherapy, previously untreated unresectable oesophageal or junctional cancer", [
    "Randomised placebo-controlled phase III; presented at ESMO 2026 (abstract 2875O). Second interim analysis; PD-L1 CPS 10 or more population. The number of patients was not given in the report read.",
    ("Outcomes (pembrolizumab vs placebo), CPS 10 or more:", [
        "Event-free survival 15.2 vs 14.7 months; HR 0.97 (95% CI 0.77-1.23), p=0.3994; the prespecified EFS endpoint was not met, so other populations and overall survival were not formally tested.",
        "Overall survival 32.2 vs 35.0 months; HR 1.00 (0.77-1.30).",
        "Discontinuation for adverse events 34% vs 27%. The study was stopped after the negative efficacy analysis.",
    ]),
    "Conclusion (as reported): the results do not support adding pembrolizumab to definitive chemoradiotherapy.",
], read=[("congress summary (OncoDaily)", "https://oncodaily.com/gastrointestinal-oncology/esmo-2026-gec"),
         ("congress newsreel (ASCO Post)", "https://ascopost.com/multimedia/newsreels/2026/11-november/esophagealgej-cancer-pembrolizumab-or-placebo-plus-concurrent-definitive-chemoradiotherapy/")],
   tags=["Congress report only", "Early results only"])

KN590 = E("KEYNOTE-590 (international)", "pembrolizumab vs placebo with cisplatin/5-FU, first-line advanced oesophageal cancer (73% SCC)", [
    "Randomised placebo-controlled phase III; 749 patients (373 vs 376); 27% adenocarcinoma including Siewert type 1 junctional tumours.",
    "Sun JM, et al. Pembrolizumab plus chemotherapy versus chemotherapy alone for first-line treatment of advanced oesophageal cancer (KEYNOTE-590). Lancet 2021 (PII S0140-6736(21)01234-4).",
    "Median follow-up 22.6 months: SCC with CPS 10 or more, median overall survival 13.9 vs 8.8 months, HR 0.57 (95% CI 0.43-0.75); all patients 12.4 vs 9.8 months, HR 0.73 (0.62-0.86); PFS (all) 6.3 vs 5.8 months, HR 0.65 (0.55-0.76).",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2021/08-august/addition-of-pembrolizumab-to-chemotherapy-for-the-first-line-treatment-of-advanced-esophageal-cancer-keynote-590/")],
   tags=["Figures from a secondary report"])

CM648 = E("CheckMate 648 (international)", "nivolumab plus chemotherapy vs nivolumab plus ipilimumab vs chemotherapy, first-line advanced oesophageal SCC", [
    "Randomised phase III (1:1:1); 970 patients.",
    "Doki Y, Ajani JA, Kato K, et al. Nivolumab combination therapy in advanced esophageal squamous-cell carcinoma. N Engl J Med 2022;386:449-462.",
    "PD-L1 tumour cell 1% or more: median overall survival 15.4 (nivolumab-chemotherapy; HR 0.54, 99.5% CI 0.37-0.80) and 13.7 months (nivolumab-ipilimumab; HR 0.64, 98.6% CI 0.46-0.90) vs 9.1 months; all patients 13.2 (HR 0.74) and 12.7 (HR 0.78) vs 10.7 months.",
], read=[("trial report (ASCO Post)", "https://ascopost.com/articles/2022/05-may/overall-survival-benefit-with-nivolumab-plus-chemotherapy-or-ipilimumab-vs-chemotherapy-alone-in-esophageal-squamous-cell-carcinoma/")],
   tags=["Figures from a secondary report"])

# ============================================================== guideline boxes

ESMO2025 = G("top", "ESMO 2025 interim update (adenocarcinoma, metastatic SCC)", [
    ("Locally advanced resectable disease:", "multimodality treatment should be considered in all patients.", "[I, A]"),
    ("Adenocarcinoma:", "perioperative FLOT followed by surgery (based on ESOPEC: median overall survival 66 vs 37 months, HR 0.70).", "[I, A; ESMO-MCBS A]"),
    ("Adenocarcinoma, not suitable for FLOT:", "neoadjuvant CRT may be considered.", "[I, C]"),
    ("Definitive CRT (algorithm notes, ungraded):", "combined CRT is superior to RT alone in patients unable or unwilling to have surgery; neoadjuvant CRT plus surgery and definitive CRT are equally effective for overall survival; definitive CRT is preferred for patients unwilling or unfit for surgery and is preferred by many centres for very proximal (cervical) tumours.", ""),
    ("Advanced SCC, first line:", "tislelizumab plus chemotherapy for PD-L1-positive (TAP) tumours.", "[I, A]"),
], "Obermannová RL, Leong T, on behalf of the ESMO Guidelines Committee. ESMO Clinical Practice Guideline interim update on the treatment of locally advanced oesophageal and oesophagogastric junction adenocarcinoma and metastatic squamous-cell carcinoma. ESMO Open 2025;10(2):104134. "
   + doi("10.1016/j.esmoop.2025.104134") + ". Read at: " + a("https://aulavirtualcbj.com.ar/wp-content/uploads/2025/07/ESOFAGOPIIS205970292500002X.pdf", "PDF copy")
   + ". Base guideline: Obermannová R, Alsina M, Cervantes A, et al. Oesophageal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2022;33(10):992-1004, "
   + doi("10.1016/j.annonc.2022.07.003") + " (text not readable here).")

ASCO2020 = G("top", "ASCO 2020: locally advanced oesophageal carcinoma", [
    ("General:", "multimodality therapy is recommended for locally advanced oesophageal carcinoma.", ""),
    ("Adenocarcinoma:", "preoperative chemoradiotherapy or perioperative chemotherapy should be offered.", ""),
    ("SCC:", "preoperative chemoradiotherapy or chemoradiotherapy without surgery should be offered.", ""),
], "Shah MA, Kennedy EB, Catenacci DV, et al. Treatment of locally advanced esophageal carcinoma: ASCO guideline. J Clin Oncol 2020;38(23):2677-2694. " + doi("10.1200/JCO.20.00866") + ", " + pm(32568633)
   + ". Based on 17 RCTs. Read at: " + a("https://pubmed.ncbi.nlm.nih.gov/32568633/", "abstract (PubMed)") + "; evidence grades not shown in the abstract. It predates ESOPEC and CheckMate 577.")

JES2022 = G("top", "Japan Esophageal Society 2022", [
    ("cStage I (T1bN0M0):", "weak evidence to recommend definitive chemoradiotherapy with adequate follow-up and salvage therapy (CQ5).", "Strength C"),
    ("cStage II/III:", "strong evidence to recommend preoperative triplet chemotherapy (docetaxel, cisplatin, 5-FU) (CQ8); preoperative CRT for borderline resectable T3 disease is not excluded.", "Strength A"),
    ("After preoperative CRT and surgery without pCR:", "strong evidence to recommend postoperative nivolumab (CQ9).", "Strength A"),
    ("Salvage surgery:", "weak evidence to recommend salvage surgery for residual or recurrent lesions after CRT (CQ11).", "Strength C"),
    ("Unresectable cStage IVA:", "only weak evidence to recommend definitive chemoradiotherapy (CQ12).", "Strength C"),
], "Kitagawa Y, Ishihara R, Ishikawa H, et al. Esophageal cancer practice guidelines 2022 edited by the Japan Esophageal Society: part 1. Esophagus 2023;20(3):343-372. "
   + doi("10.1007/s10388-023-00993-2") + ", " + pm(36933136) + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10024303", "full text (PMC)") + ".")

CONTOUR = G("top", "Target volume consensus", [
    ("Expert consensus for IMRT (Wu 2015, 8 US GI radiation oncologists):", "CTV generally 3-4 cm above and below the GTV along the mucosa (at least 2 cm along uninvolved gastric mucosa for distal and junctional tumours) and at least 1 cm radially (0.5 cm into heart or uninvolved liver); proximal tumours: bilateral supraclavicular, paratracheal and prevascular nodes; distal and junctional tumours: celiac, gastrohepatic, lesser curvature and paracardial nodes.", "Consensus"),
    ("Neoadjuvant target volumes (Thomas 2021, 5 European centres):", "consensus delineation proposal and atlas for neoadjuvant RT; agreement between centres improved after the consensus meeting (first-round CTV Dice 0.59-0.88).", "Consensus"),
    CN_NEO,
], "Wu AJ, Bosch WR, Chang DT, et al. Expert consensus contouring guidelines for intensity modulated radiation therapy in esophageal and gastroesophageal junction cancer. Int J Radiat Oncol Biol Phys 2015;92(4):911-920. "
   + doi("10.1016/j.ijrobp.2015.03.030") + ", " + pm(26104943) + " (" + a("https://pmc.ncbi.nlm.nih.gov/articles/4481325", "full text, PMC") + "). "
   "Thomas M, Mortensen HR, Hoffmann L, et al. Proposal for the delineation of neoadjuvant target volumes in oesophageal cancer. Radiother Oncol 2021;156:102-112. " + doi("10.1016/j.radonc.2020.11.032") + ", " + pm(33285194) + " (abstract read). No ESTRO-ACROP oesophageal guideline was found." + CN_NEO_SRC)

# ============================================================== pages

def esophagus_parent():
    body = ("<h4>What's new (December 2026)</h4><ul>"
            "<li>Neoadjuvant: CROSS 10-year and NEOCRTEC5010 long-term results; ESOPEC (perioperative FLOT beat CROSS in adenocarcinoma); Neo-AEGIS; JCOG1109 NExT and CMISG1701 (SCC); IPD network meta-analysis. See the " + EARLY + ".</li>"
            "<li>Adjuvant nivolumab (CheckMate 577): DFS benefit; final overall survival not significant.</li>"
            "<li>Organ preservation: SANO (active surveillance after clinical complete response non-inferior at 2 years).</li>"
            "<li>Definitive CRT: dose escalation above 50-50.4 Gy did not help in four RCTs (ARTDECO, Xu, IJROBP 2023, Zhang); S-1 chemoradiotherapy in older patients; cetuximab and pembrolizumab added to definitive CRT were negative. See the " + EARLY + " and the " + ADV + ".</li>"
            "<li>Also added: RTOG 1010 (trastuzumab, negative), neoadjuvant chemo-immunotherapy in SCC (ESCORT-NEO, REVO, SCIENCE; pathological response only so far), postoperative RT after upfront surgery for SCC, definitive CRT chemotherapy partners and field trials, CONCORDE, SKYSCRAPER-07, and ESO-Shanghai 13 (local therapy for oligometastases, randomised phase II).</li>"
            "<li>Guidelines: ESMO 2026, ESMO 2025 interim update, STS/ASTRO 2023, NCCN, NICE NG83, ASCO 2020, German S3 2023, SEOM 2025, JES 2022, contouring consensus and PTCOG proton guidance on the " + GUIDE + ". Palliation of dysphagia: " + DYSPH + ".</li></ul>")
    write("Esophagus", "What's new box linking the December 2026 evidence and guideline updates of the oesophagus chapter.", D, [HTML("top", body)])


def overview():
    top = HTML("top", "<p>Treatment evidence added in December 2026 is on the " + EARLY + " (neoadjuvant, adjuvant, organ preservation, definitive chemoradiotherapy) and the "
               + ADV + "; current staging notes on the " + STAGING + "; guidelines on the " + GUIDE + ".</p>")
    epi = HTML("after:Epidemiology", "<h4>Current US figures</h4><ul>"
               "<li>American Cancer Society estimates for 2026: about 22,530 new cases (17,580 men, 4,950 women) and 16,290 deaths (12,940 men, 3,350 women); rates fairly stable, with a slight decline over the past two decades. Read at: "
               + a("https://www.cancer.org/cancer/types/esophagus-cancer/about/key-statistics.html", "ACS key statistics (revised 13 January 2026)") + ".</li></ul>")
    prog = HTML("after:Prognosis", "<h4>Current survival figures (SEER)</h4><ul>"
                "<li>5-year relative survival, SEER 21 (diagnosed 2016-2022): all stages 22.2%; localised 48.6%; regional 29.1%; distant 5.3%; unknown stage 15.9%. Read at: "
                + a("https://seer.cancer.gov/statfacts/html/esoph.html", "SEER Cancer Stat Facts") + ".</li></ul>")
    write("Esophagus/Overview", "Pointer box to the new evidence, ACS 2026 incidence and mortality estimates and SEER 2016-2022 stage-specific survival.", D, [top, epi, prog])


def staging():
    body = ("<h4>Current edition (checked December 2026)</h4><ul>"
            "<li>AJCC: the 8th edition chapter (Esophagus and Esophagogastric Junction) applies to cases diagnosed in 2026; the AJCC table of current staging systems lists no Version 9 protocol for the oesophagus (Version 9 exists for other sites, e.g. lung, thymus, anus, cervix). Read at: "
            + a("https://www.facs.org/media/c5ik5tkr/ajcc-current-staging-system-2026.pdf", "AJCC current staging system 2026 (ACS)") + ".</li>"
            "<li>UICC TNM 9th edition (2025): the NHS staging sheet for the oesophagus gives the same T, N and M definitions and the same clinical stage groups as the AJCC 8th edition tables above (SCC: I T1 N0-1; II T2 N0-1 or T3 N0; III T1-2 N2 or T3 N1-2; IVA T4 N0-2 or any N3; IVB M1. Adenocarcinoma: I T1 N0; IIA T1 N1; IIB T2 N0; III T2 N1 or T3-4a N0-1; IVA T1-4a N2, T4b N0-2 or any N3; IVB M1). If T or N is clinical and the other pathological, the clinical stage is used unless pM1. Read at: "
            + a("https://digital.nhs.uk/ndrs/data/cancer-data-training-materials/staging-sheets-v9/oesophagus-including-oesophagogastric-junction", "NHS Digital staging sheet (TNM 9)") + ".</li></ul>")
    write("Esophagus/Staging", "Note that AJCC 8th edition still applies in 2026 (no AJCC Version 9 for the oesophagus) and that UICC TNM 9 keeps the same clinical stage groups.", D, [HTML("after:8th_Edition", body)])


def early_stage():
    top = HTML("top", "<h4>What's new (December 2026)</h4><ul>"
               "<li>Neoadjuvant chemoradiotherapy vs surgery alone: survival gain maintained at 10 years (CROSS) and 5 years (NEOCRTEC5010); IPD network meta-analysis below.</li>"
               "<li>Adenocarcinoma: perioperative FLOT improved overall survival over CROSS in ESOPEC; Neo-AEGIS (mostly MAGIC) found similar survival.</li>"
               "<li>SCC: JCOG1109 favoured neoadjuvant DCF over CF, with CF plus 41.4 Gy not significantly better than CF; CMISG1701 found no significant OS difference between neoadjuvant CRT and chemotherapy.</li>"
               "<li>Adjuvant nivolumab (CheckMate 577), active surveillance (SANO), dose escalation (ARTDECO and three Chinese RCTs), older patients (S-1 chemoradiotherapy), endoscopic resection then CRT for cT1b (JCOG0508), protons vs IMRT (randomised phase IIB).</li>"
               "<li>Second pass: trastuzumab added to trimodality therapy (RTOG 1010) was negative; neoadjuvant chemo-immunotherapy trials in SCC report pathological response only so far; postoperative RT after upfront surgery for SCC (three small Chinese RCTs); definitive CRT chemotherapy partners (PRODIGE 5, ESO-Shanghai 1 and 2), CONCORDE and the field trials (involved field vs elective nodal irradiation).</li>"
               "<li>Systemic agents added to definitive CRT for unresectable disease and first-line systemic therapy are on the " + ADV + ". Guidelines: " + GUIDE + ".</li></ul>")
    neo = S("after:Neoadjuvant_Chemo-RT_+_Surgery_vs_Surgery_Alone", "Long-term results and IPD network meta-analysis", [CROSS10, NEOCRTEC_LT, FARON])
    refine = S("after:Neoadjuvant_Chemo-RT_+_Surgery_vs_Surgery_Alone", "Refining neoadjuvant chemoradiotherapy: dose, chemotherapy partner, HER2, PET-adapted therapy, timing of surgery",
               [RTOG1010, NEODRATEC, CALGB80803, PROTECT, NEORES2],
               intro="RTOG 1010 is a phase III trial; the others are randomised phase II trials or smaller trials, listed because they are the best randomised evidence on their questions.")
    vs = S("after:Neoadjuvant_Chemo_versus_neoadjuvant_Chemo-RT", "Neoadjuvant or perioperative chemotherapy vs neoadjuvant chemoradiotherapy: newer RCTs",
           [ESOPEC, NEOAEGIS, POET_LT, JCOG1109, CMISG],
           intro="Adenocarcinoma: ESOPEC, Neo-AEGIS, POET. Squamous cell carcinoma: JCOG1109, CMISG1701.")
    vsma = S("after:Neoadjuvant_Chemo_versus_neoadjuvant_Chemo-RT", "Meta-analyses of neoadjuvant chemotherapy vs chemoradiotherapy", [RONELL, FLEMING, LIANG],
             intro="The IPD network meta-analysis of Faron 2023 is listed above. None of these three includes ESOPEC with certainty. A Cochrane IPD network meta-analysis (CD014748) could not be read.")
    immuno = S("after:Neoadjuvant_Chemo_versus_neoadjuvant_Chemo-RT", "Neoadjuvant chemo-immunotherapy and chemoradiotherapy with immunotherapy (SCC)", [ESCORTNEO, REVO, SCIENCE],
               intro="KEYSTONE-002 (pembrolizumab with chemotherapy vs chemoradiotherapy, phase III) had no results in December 2026. A single-centre phase III of perioperative toripalimab (HCHTOG1909, Cancer Commun 2024) is not listed because the publisher's copy marks it as retracted.")
    adj = S("after:Surgery_+/-_Adjuvant_Chemo-RT", "Adjuvant immunotherapy after neoadjuvant chemoradiotherapy and resection", [CM577])
    adjrt = S("after:Surgery_+/-_Adjuvant_RT", "Postoperative RT or chemoradiotherapy after upfront oesophagectomy (SCC): newer randomised trials", [NI2021, CHEN2026, ZTOG1401],
              intro="All three are Chinese trials of patients who had surgery without neoadjuvant treatment; two closed early.")
    sano = S("after:Primary_Chemo-RT_vs._Chemo-RT_+_Surgery", "Active surveillance after clinical complete response", [SANO, SANO5],
             intro="The NEEDS trial (NCT04460352; definitive CRT with surveillance and salvage surgery as needed vs neoadjuvant CRT and surgery, SCC) and the French ESOSTRATE trial (NCT02551458) had no published results that could be found.")
    eld = S("after:RT_alone_vs_RT_+_Chemo", "Older patients", [JI2021, JECROG])
    chemo = S("after:Definitive_Chemo-RT", "Chemotherapy with definitive chemoradiotherapy: newer randomised trials", [PRODIGE5, ESOSH1, ESOSH2, ZHU2024],
              intro="Low-dose vs standard-dose cisplatin/5-FU (JCOG0303) is on the " + ADV + " with the other trials in unresectable disease.")
    induct = S("after:Neoadjuvant_chemotherapy_+_Chemo/RT", "Induction chemotherapy before definitive chemoradiotherapy", [LIU_IND])
    dose = S("after:Dose_Escalation", "Dose escalation in the IMRT era: randomised trials and meta-analyses", [ARTDECO, XU2020, HD594, ZHANG2024, CONCORDE, LUO2022, DAI2025],
             intro="SCOPE2 (dose escalation guided by PET response) has no published main results yet. The two meta-analyses rely mostly on non-randomised studies, while each large RCT was negative. A retraction has been reported for Zhang 2024 (see its entry).")
    field = S("after:Radiotherapy_techniques", "Involved-field vs elective nodal irradiation", [LYU2020, XIE2020, WANG2022],
              intro="Zhang 2024 (dose and field, 2x2 factorial) is in the dose escalation box above. The randomised trials disagree: Lyu 2020 and Zhang 2024 found similar survival, Xie 2020 found better survival with elective nodal irradiation.")
    t1b = S("after:Surgery_Alone_vs._RT_Alone", "Clinical T1b: endoscopic resection then selective chemoradiotherapy", [JCOG0508])
    pbt = S("after:Proton_Therapy", "Randomised evidence: protons vs IMRT", [LIN_PBT])
    write("Esophagus/Early_Stage",
          "Added CROSS 10-year and NEOCRTEC5010 long-term results, the Faron IPD network meta-analysis, ESOPEC, Neo-AEGIS, POET long-term, JCOG1109, CMISG1701, CheckMate 577 (with final OS), SANO (with 5-year results), ARTDECO and three Chinese dose RCTs, S-1 chemoradiotherapy in older patients, JCOG0508 and the proton vs IMRT phase IIB trial; "
          "second pass: RTOG 1010, Neo-DRATEC, CALGB 80803, PROTECT, NeoRes II, three meta-analyses of chemotherapy vs chemoradiotherapy, ESCORT-NEO, REVO, SCIENCE, three trials of postoperative RT after upfront surgery, PRODIGE 5, ESO-Shanghai 1 and 2, Zhu 2024, 3JECROG P-01, induction chemotherapy before definitive CRT, CONCORDE, two dose meta-analyses and the field trials (Lyu 2020, Xie 2020, Wang 2022 meta-analysis).",
          D, [top, adjrt, adj, refine, neo, immuno, vsma, vs, sano, chemo, eld, induct, dose, field, t1b, pbt])


def advanced_stage():
    top = HTML("top", "<p>Palliation of malignant dysphagia (stents, brachytherapy, external beam RT, with the newer RCTs) is covered on the NeoRO page " + DYSPH
               + " and is not repeated here. Dose escalation of definitive chemoradiotherapy, chemoradiotherapy in older patients and organ preservation are on the " + EARLY + ".</p>")
    dcrt = S("after:RT_+/-_chemotherapy", "Systemic agents added to definitive chemoradiotherapy (unresectable or non-surgical patients)", [SCOPE1, RTOG0436, KN975, SKY07, RAT311, NXCEL, LIU_NMA],
             intro="Durvalumab (KUNLUN, NCT04550260) and camrelizumab (ESCORT-CRT) with definitive chemoradiotherapy: no results found in December 2026. RATIONALE-311 is known only from the sponsor's lay summary.")
    chemoint = S("after:RT_+/-_chemotherapy", "Chemotherapy intensity with definitive chemoradiotherapy (unresectable SCC)", [JCOG0303])
    oligo = S("after:RT_+/-_chemotherapy", "Oligometastatic disease: local therapy added to systemic therapy", [ESOSH13, CHEN_MA],
              intro="No phase III trial of RT added to first-line systemic therapy in metastatic disease had results in December 2026; several are registered (for example EA2183, NCT04248452).")
    sysb = S("top", "Metastatic disease: first-line chemo-immunotherapy (brief)", [KN590, CM648],
             intro="Only the landmark phase III trials are listed; further agents (tislelizumab, toripalimab, camrelizumab) are named in the ESMO recommendations on the " + GUIDE + ".")
    write("Esophagus/Advanced_Stage",
          "Added SCOPE1 long-term, RTOG 0436 and KEYNOTE-975 (agents added to definitive chemoradiotherapy), brief KEYNOTE-590 and CheckMate 648, and a cross-link to the dysphagia palliation page; second pass: SKYSCRAPER-07, RATIONALE-311 (sponsor summary), NXCEL1311, a network meta-analysis of added agents, JCOG0303, ESO-Shanghai 13 and a meta-analysis of RT in advanced disease.",
          D, [top, sysb, oligo, chemoint, dcrt])


def randomized():
    rows = [
        ("Neoadjuvant CRT vs surgery alone (long-term)", "CROSS 10-year; NEOCRTEC5010 5-year; Faron IPD network meta-analysis", EARLY),
        ("Neoadjuvant chemotherapy vs CRT", "ESOPEC; Neo-AEGIS; POET long-term; JCOG1109 NExT; CMISG1701; meta-analyses (Ronellenfitsch 2024, Fleming 2026, Liang 2024)", EARLY),
        ("Refining neoadjuvant CRT", "RTOG 1010 (trastuzumab); Neo-DRATEC (dose); CALGB 80803 (PET-adapted); PROTECT (chemotherapy partner); NeoRes II (timing of surgery)", EARLY),
        ("Neoadjuvant immunotherapy (SCC)", "ESCORT-NEO; REVO; SCIENCE", EARLY),
        ("Postoperative RT after upfront surgery (SCC)", "Ni 2021; Chen 2026; ZTOG-1401", EARLY),
        ("Adjuvant immunotherapy", "CheckMate 577 (DFS; final OS)", EARLY),
        ("Organ preservation", "SANO (with 5-year results)", EARLY),
        ("Definitive CRT: chemotherapy", "PRODIGE 5/ACCORD 17; ESO-Shanghai 1; ESO-Shanghai 2; Zhu 2024; induction chemotherapy (Liu 2021); JCOG0303", EARLY),
        ("Definitive CRT: dose and field", "ARTDECO; Xu 2020 (with 10-year update); IJROBP 2023 (59.4 vs 50.4 Gy); Zhang 2024 (dose and IFI vs ENI; retraction reported); CONCORDE; Lyu 2020; Xie 2020; meta-analyses (Luo 2022, Dai 2025, Wang 2022)", EARLY),
        ("Older patients", "Ji 2021 and 3JECROG P-01 (S-1 chemoradiotherapy vs RT alone)", EARLY),
        ("Protons vs IMRT", "Lin 2020 (randomised phase IIB)", EARLY),
        ("Agents added to definitive CRT", "SCOPE1 long-term; RTOG 0436; KEYNOTE-975; SKYSCRAPER-07; RATIONALE-311; NXCEL1311; network meta-analysis (Liu 2021)", ADV),
        ("Oligometastatic disease", "ESO-Shanghai 13 (randomised phase II); meta-analysis (Chen 2026)", ADV),
        ("Metastatic first line", "KEYNOTE-590; CheckMate 648", ADV),
        ("Palliation of dysphagia", "see the NeoRO page", DYSPH),
    ]
    li = "".join(f"<li><b>{t}:</b> {x} ({w})</li>" for t, x, w in rows)
    write("Esophagus/Randomized", "Index of the randomised trials and meta-analyses added in December 2026, with links to the pages that describe them.", D,
          [HTML("top", "<h4>Randomised evidence added in December 2026</h4><ul>" + li + "</ul>")])


def rtog():
    body = ("<h4>Update (December 2026)</h4><ul>"
            "<li>RTOG 0436, listed above as open, has been published: adding cetuximab to cisplatin/paclitaxel and 50.4 Gy did not improve overall survival (HR 0.90, 95% CI 0.70-1.16; Suntharalingam M, et al. JAMA Oncol 2017;3(11):1520-1528, "
            + pm(28687830) + "). Details on the " + ADV + ".</li>"
            "<li>RTOG 1010 (trastuzumab added to carboplatin/paclitaxel, 50.4 Gy and surgery for HER2-overexpressing adenocarcinoma) has been published: no DFS benefit (HR 0.99, 95% CI 0.71-1.39; Safran HP, et al. Lancet Oncol 2022;23(2):259-269, "
            + pm(35038433) + "). Details on the " + EARLY + ".</li>"
            "<li>NRG-GI006 (NCT03801876): phase III randomised trial of proton beam therapy vs IMRT for oesophageal cancer (the trial listing could not be opened; title from search listings). The preceding randomised phase IIB trial is on the " + EARLY + ".</li></ul>")
    write("Esophagus/RTOG_Esophagus", "Brief note that RTOG 0436 and RTOG 1010 have been published (both negative) and that NRG-GI006 compares protons with IMRT.", D, [HTML("top", body)])


def guidelines():
    note = HTML("top", "<p>Current guidelines (checked December 2026) are in the orange boxes below. The ESMO 2026 full text and the NCCN principles of radiation therapy could not be read; their boxes say where the wording came from. No ASTRO guideline of its own was found; ASTRO co-authored the STS/ASTRO 2023 guideline. No English CSCO guideline and no Korean guideline were found. ASCO's 2026 guideline update covers advanced disease only. Palliative guidance: " + DYSPH + ".</p>")
    write("Esophagus/Guidelines",
          "Added ESMO 2026 (gastric and oesophageal), ESMO 2025 interim update with the 2022 base guideline, STS/ASTRO 2023 (with its graded recommendations), NCCN (algorithm), NICE NG83, ASCO 2020, German S3 2023, SEOM-GEMCAD-TTD 2025, Japan Esophageal Society 2022 (parts 1 and 2) with the 2024 junctional guideline, target volume consensus (with Chinese neoadjuvant recommendations 2024) and PTCOG 2021 proton boxes.",
          D, [note, ESMO2026, ESMO2025, STS_ASTRO, NCCN, NICE, ASCO2020, S3, SEOM, JES2022, JES_PART2, CONTOUR, PTCOG])


def review():
    body = ("<h4>Since this review was written (December 2026)</h4><ul>"
            "<li>Neoadjuvant chemoradiotherapy (CROSS, NEOCRTEC5010) has long-term survival benefit over surgery alone, and an IPD network meta-analysis found both neoadjuvant chemotherapy (HR 0.86) and chemoradiotherapy (HR 0.77) better than surgery alone, with no clear difference between them.</li>"
            "<li>In adenocarcinoma, perioperative FLOT gave longer overall survival than CROSS (ESOPEC, HR 0.70). In SCC, JCOG1109 favoured triplet chemotherapy over doublet, with doublet plus 41.4 Gy not significantly better.</li>"
            "<li>Adjuvant nivolumab after neoadjuvant chemoradiotherapy and resection with residual disease improved DFS (CheckMate 577).</li>"
            "<li>Active surveillance after clinical complete response was non-inferior to surgery at 2 years (SANO).</li>"
            "<li>Definitive chemoradiotherapy: escalation above 50-50.4 Gy did not improve outcomes in ARTDECO and three Chinese RCTs; cetuximab (SCOPE1, RTOG 0436) and pembrolizumab (KEYNOTE-975) added to definitive CRT did not help.</li>"
            "<li>Trastuzumab added to trimodality therapy for HER2-positive adenocarcinoma did not help (RTOG 1010). In oligometastatic SCC, local therapy added to systemic therapy improved PFS in a randomised phase II trial (ESO-Shanghai 13).</li>"
            "<li>Details on the " + EARLY + " and the " + ADV + "; index on the " + RAND + "; guidelines on the " + GUIDE + ".</li></ul>")
    write("Esophagus/Review", "Summary box of what has changed since the review was written, with links to the evidence pages.", D, [HTML("top", body)])


if __name__ == "__main__":
    esophagus_parent()
    overview()
    staging()
    early_stage()
    advanced_stage()
    randomized()
    rtog()
    guidelines()
    review()
