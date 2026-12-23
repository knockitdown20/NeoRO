"""Pancreas chapter, adjuvant module (December 2026): adjuvant chemotherapy and chemoradiotherapy after resection.

Source: /home/claude/notes/pancreas_A_adjuvant.md (agent A, 23 December 2026; copy in the project folder
neoro-notes/pancreas/). Every number was read at the URLs in each entry's "Read at" line. Merged by gen_pancreas.py.
"""
from neoro_lib import E
from panc_common import PL

P = "Pancreas/Resectable"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?resultType=core&query=EXT_ID:"


def sp(x):
    return " " + x if x else ""


# ============================================================== chemotherapy alternatives (phase III)

ESPAC3 = E("ESPAC-3 (version 2) - full report", "adjuvant 5-FU/folinic acid (folinic acid 20 mg/m2 then 5-FU 425 mg/m2 bolus days 1-5 every 28 days) vs gemcitabine 1000 mg/m2 weekly 3 of 4 weeks, 6 months, resected pancreatic ductal adenocarcinoma", [
    "Open-label randomised phase III, 159 centres, 1088 patients (551 vs 537), July 2000 - January 2007. Primary endpoint overall survival. (The wikibook page gives only the ASCO 2009 abstract.)",
    "Neoptolemos JP, Stocken DD, Bassi C, et al. Adjuvant chemotherapy with fluorouracil plus folinic acid vs gemcitabine following pancreatic cancer resection: a randomized controlled trial. JAMA 2010;304(10):1073-1081."
    + sp(PL("Adjuvant chemotherapy with fluorouracil plus folinic acid vs gemcitabine following pancreatic cancer resection: a randomized controlled trial", "Neoptolemos", 2010, pmid=20823433, doi="10.1001/jama.2010.1275")) + ".",
    "Median follow-up 34.2 months (IQR 27.1-43.4); 753 deaths (69%).",
    "Median OS 23.0 months (95% CI 21.1-25.0) with 5-FU/FA vs 23.6 months (21.4-26.4) with gemcitabine; HR 0.94 (0.81-1.08), p=0.39.",
    "Treatment-related serious adverse events: 77 patients (14%) with 5-FU/FA vs 40 (7.5%) with gemcitabine, p&lt;0.001.",
    "Conclusion: gemcitabine did not improve overall survival compared with 5-FU/FA in completely resected pancreatic cancer, with fewer serious adverse events.",
], read=[("University of Birmingham repository", "https://research.birmingham.ac.uk/en/publications/adjuvant-chemotherapy-with-fluorouracil-plus-folinic-acid-vs-gemc"),
         ("Newcastle University repository", "https://eprints.ncl.ac.uk/186474")])

ESPAC4 = E("ESPAC-4 (European Study Group for Pancreatic Cancer)", "adjuvant gemcitabine 1000 mg/m2 weekly x3 every 4 weeks for 6 cycles vs the same plus capecitabine 1660 mg/m2/day days 1-21 every 28 days, resected (R0 or R1) pancreatic ductal adenocarcinoma", [
    "Open-label randomised phase III, 92 hospitals, 732 patients (730 analysed: 366 vs 364), November 2008 - September 2014. Primary endpoint overall survival. (Listed as ongoing on the wikibook page.)",
    "Neoptolemos JP, Palmer DH, Ghaneh P, et al. Comparison of adjuvant gemcitabine and capecitabine with gemcitabine monotherapy in patients with resected pancreatic cancer (ESPAC-4): a multicentre, open-label, randomised, phase 3 trial. Lancet 2017;389:1011-1024."
    + sp(PL("Comparison of adjuvant gemcitabine and capecitabine with gemcitabine monotherapy in patients with resected pancreatic cancer (ESPAC-4): a multicentre, open-label, randomised, phase 3 trial", "Neoptolemos", 2017, doi="10.1016/S0140-6736(16)32409-6")) + ".",
    "Long-term report: Palmer DH, Jackson R, Springfeld C, et al. Pancreatic adenocarcinoma: long-term outcomes of adjuvant therapy in the ESPAC4 phase III trial. J Clin Oncol 2025;43(10):1240-1253."
    + sp(PL("Pancreatic Adenocarcinoma: Long-Term Outcomes of Adjuvant Therapy in the ESPAC4 Phase III Trial", "Palmer", 2025, doi="10.1200/JCO.24.01118")) + ".",
    ("Primary report (median follow-up 43.2 months), gemcitabine vs GemCap:", [
        "Median OS 25.5 months (22.7-27.9) vs 28.0 months (23.5-31.5); HR 0.82 (0.68-0.98), p=0.032. Estimated 5-year OS 16.3% vs 28.8%.",
        "Median relapse-free survival 13.1 vs 13.9 months; HR 0.86 (0.73-1.02), p=0.082.",
        "Median OS in R0: 27.9 vs 39.5 months; in R1: 23.0 vs 23.7 months.",
    ]),
    ("5-year update (ASCO 2020 abstract 4516):", [
        "Median OS 26.0 vs 27.7 months; HR 0.84 (0.70-0.99), p=0.049; 5-year OS 20% vs 28%. 61% R1, 80% node-positive.",
    ]),
    ("Long-term report (median follow-up 104 months, 566 deaths):", [
        "Median OS 28.4 months (25.2-32.0) vs 31.6 months (26.5-38.0); HR 0.83 (0.71-0.98), p=0.031.",
        "R0: 32.2 vs 49.9 months; HR 0.63 (0.47-0.84), p=0.002. Node-negative: 5-year OS 53% vs 59%; HR 0.63 (0.41-0.98), p=0.04. Node-positive: no significant difference (p=0.225).",
        "Patients who would not have been eligible for PRODIGE 24 (n=193): 20.7 vs 25.9 months; HR 0.71 (0.52-0.98), p=0.038.",
    ]),
    "Toxicity (2017): grade 3-4 adverse events in 54% vs 63% of patients; neutropenia 24% vs 38%, diarrhoea 2% vs 5%, hand-foot syndrome 0% vs 7%.",
    "Conclusion: adding capecitabine improved survival without a significant increase in overall toxicity (2017); GemCap is a standard option for patients not eligible for mFOLFIRINOX, with exploratory evidence of particular benefit in R0 and node-negative disease (2025).",
], read=[("White Rose repository (Lancet 2017 PDF)", "https://eprints.whiterose.ac.uk/114332/1/1-s2.0-S0140673616324096-main.pdf"),
         ("Christie repository (ASCO 2020 abstract)", "https://christie.openrepository.com/entities/publication/4380ed42-ac9c-4269-bb49-328dfd742e70"),
         ("LSTM repository (JCO 2025 abstract)", "https://research.lstmed.ac.uk/en/publications/pancreatic-adenocarcinoma-long-term-outcomes-of-adjuvant-therapy--2/"),
         ("ASCO Post", "https://ascopost.com/articles/2024/12-december/long-term-overall-survival-with-adjuvant-gemcitabine-capecitabine-vs-gemcitabine-in-pancreatic-adenocarcinoma/")])

JASPAC = E("JASPAC 01 (Japan Adjuvant Study Group of Pancreatic Cancer)", "adjuvant gemcitabine 1000 mg/m2 days 1, 8, 15 every 4 weeks (up to 6 cycles) vs S-1 40-60 mg twice daily for 28 days every 6 weeks (up to 4 cycles), resected pancreatic cancer, Japan", [
    "Open-label randomised phase III non-inferiority trial, 33 hospitals, 385 patients (193 vs 192), April 2007 - June 2010. Primary endpoint overall survival (non-inferiority margin HR 1.25). Stopped after an interim analysis met its criteria.",
    "Uesaka K, Boku N, Fukutomi A, et al. Adjuvant chemotherapy of S-1 versus gemcitabine for resected pancreatic cancer: a phase 3, open-label, randomised, non-inferiority trial (JASPAC 01). Lancet 2016;388(10041):248-257."
    + sp(PL("Adjuvant chemotherapy of S-1 versus gemcitabine for resected pancreatic cancer: a phase 3, open-label, randomised, non-inferiority trial (JASPAC 01)", "Uesaka", 2016, pmid=27265347, doi="10.1016/S0140-6736(16)30583-9")) + ".",
    "Mortality HR (S-1 vs gemcitabine) 0.57 (95% CI 0.44-0.72), p&lt;0.0001 for non-inferiority and for superiority. 5-year OS 24.4% (18.6-30.8) with gemcitabine vs 44.1% (36.9-51.1) with S-1. Median OS and relapse-free survival not read.",
    "Toxicity: grade 3-4 leucopenia, neutropenia and transaminase rise more frequent with gemcitabine; stomatitis and diarrhoea more frequent with S-1 (rates not read).",
    "Conclusion: adjuvant S-1 can be a new standard of care for resected pancreatic cancer in Japanese patients; results should be assessed in non-Asian patients.",
], read=[("Europe PMC abstract record", EPMC + "27265347"), ("LILACS/BVS abstract", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-27265347")], tags=["Abstract only"])

PRODIGE24 = E("PRODIGE 24 / CCTG PA.6 (UNICANCER and Canadian Cancer Trials Group)", "adjuvant modified FOLFIRINOX every 2 weeks (oxaliplatin 85, irinotecan 180 then 150, leucovorin 400 mg/m2, 5-FU 2400 mg/m2 infusion) vs gemcitabine 1000 mg/m2 days 1, 8, 15 every 4 weeks, 24 weeks, age 18-79, resected (R0 or R1) PDAC", [
    "Open-label randomised phase III, 77 hospitals, 493 patients, April 2012 - October 2016. Primary endpoint disease-free survival.",
    "Conroy T, Hammel P, Hebbar M, et al. FOLFIRINOX or gemcitabine as adjuvant therapy for pancreatic cancer. N Engl J Med 2018;379(25):2395-2406."
    + sp(PL("FOLFIRINOX or Gemcitabine as Adjuvant Therapy for Pancreatic Cancer", "Conroy", 2018)) + ".",
    "Conroy T, Castan F, Lopez A, et al. Five-year outcomes of FOLFIRINOX vs gemcitabine as adjuvant therapy for pancreatic cancer: a randomized clinical trial. JAMA Oncol 2022;8(11):1571-1578."
    + sp(PL("Five-Year Outcomes of FOLFIRINOX vs Gemcitabine as Adjuvant Therapy for Pancreatic Cancer: A Randomized Clinical Trial", "Conroy", 2022, pmid=36048453, doi="10.1001/jamaoncol.2022.3829")) + ".",
    ("2018 report (median follow-up 33.6 months), mFOLFIRINOX vs gemcitabine:", [
        "Median DFS 21.6 vs 12.8 months; 3-year DFS 39.7% vs 21.4%; HR 0.58 (0.46-0.73), p&lt;0.001.",
        "Median OS 54.4 vs 35.0 months; HR 0.64 (0.48-0.86), p=0.003; 3-year OS 63.4% vs 48.6%.",
    ]),
    ("5-year report (median follow-up 69.7 months):", [
        "Median DFS 21.4 vs 12.8 months; HR 0.66 (0.54-0.82), p&lt;0.001; 5-year DFS 26.1% vs 19.0%.",
        "Median OS 53.5 vs 35.5 months; HR 0.68 (0.54-0.85), p=0.001; 5-year OS 43.2% vs 31.4%.",
        "Metastasis-free survival 29.4 vs 17.7 months (HR 0.64); cancer-specific survival 54.7 vs 36.3 months (HR 0.65).",
    ]),
    "Toxicity: grade 3-4 adverse events 75.9% vs 52.9%; one toxic death (gemcitabine arm, interstitial pneumonitis); no new safety signal at 5 years.",
    "Conclusion: mFOLFIRINOX led to significantly longer survival than gemcitabine, at the expense of greater toxicity; the 5-year update confirms the overall survival benefit.",
], read=[("Bar-Ilan University repository (NEJM 2018 abstract)", "https://cris.biu.ac.il/en/publications/folfirinox-or-gemcitabine-as-adjuvant-therapy-for-pancreatic-canc/"),
         ("PMC full text (JAMA Oncol 2022)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9437831/")])

APACT = E("APACT (international)", "adjuvant nab-paclitaxel 125 mg/m2 + gemcitabine 1000 mg/m2 vs gemcitabine 1000 mg/m2, days 1, 8, 15 of six 28-day cycles, resected PDAC", [
    "Open-label randomised phase III, 866 patients (432 vs 434). Primary endpoint independently assessed disease-free survival.",
    "Tempero MA, Pelzer U, O'Reilly EM, et al. Adjuvant nab-paclitaxel + gemcitabine in resected pancreatic ductal adenocarcinoma: results from a randomized, open-label, phase III trial. J Clin Oncol 2023;41(11):2007-2019."
    + sp(PL("Adjuvant nab-Paclitaxel + Gemcitabine in Resected Pancreatic Ductal Adenocarcinoma: Results From a Randomized, Open-Label, Phase III Trial", "Tempero", 2023, pmid=36521097, doi="10.1200/JCO.22.01134")) + ".",
    "Median follow-up 38.5 months at the primary analysis; 63.2 months at the final 5-year analysis.",
    "Independently assessed DFS 19.4 vs 18.8 months; HR 0.88 (0.729-1.063), p=0.18 (primary endpoint not met). Investigator-assessed DFS 16.6 vs 13.7 months; HR 0.82 (0.694-0.965), p=0.02.",
    "Final OS (555 events): 41.8 vs 37.7 months; HR 0.80 (0.678-0.947), p=0.0091.",
    "Toxicity: grade 3 or higher treatment-emergent adverse events 86% vs 68%; two treatment-related deaths in each arm.",
    "Conclusion: the primary endpoint was not met despite favourable overall survival with nab-paclitaxel + gemcitabine.",
], read=[("University of Glasgow repository", "https://eprints.gla.ac.uk/288466")])

CONKO005 = E("CONKO-005 (Germany)", "adjuvant gemcitabine + erlotinib 100 mg daily vs gemcitabine alone for 24 weeks, R0-resected pancreatic cancer", [
    "Randomised phase III, 57 centres, 436 patients, April 2008 - July 2013. Primary endpoint DFS.",
    "Sinn M, Bahra M, Liersch T, et al. CONKO-005: adjuvant chemotherapy with gemcitabine plus erlotinib versus gemcitabine alone in patients after R0 resection of pancreatic cancer: a multicenter randomized phase III trial. J Clin Oncol 2017;35(29):3330-3337."
    + sp(PL("CONKO-005: Adjuvant Chemotherapy With Gemcitabine Plus Erlotinib Versus Gemcitabine Alone in Patients After R0 Resection of Pancreatic Cancer: A Multicenter Randomized Phase III Trial", "Sinn", 2017, pmid=28817370, doi="10.1200/JCO.2017.72.6463")) + ".",
    "Median follow-up 54 months. Median DFS 11.4 months in both arms. Median OS 24.5 months with erlotinib vs 26.5 months without; 5-year OS 25% vs 20%. Hazard ratios not read.",
    "Conclusion: 24 weeks of gemcitabine + erlotinib did not improve DFS or OS.",
], read=[("LILACS/BVS abstract", "https://pesquisa.bvsalud.org/portal/resource/es/mdl-28817370"), ("University of Cologne repository", "https://kups.ub.uni-koeln.de/21436")], tags=["Abstract only"])

CONKO006 = E("CONKO-006 (Germany)", "gemcitabine + sorafenib vs gemcitabine + placebo for 12 cycles, R1-resected pancreatic ductal adenocarcinoma only", [
    "Randomised, double-blind, placebo-controlled phase IIb, 122 patients, February 2008 - September 2013. Primary aim: 18-month relapse-free survival from 42% to 60%.",
    "Sinn M, Liersch T, Riess H, et al. CONKO-006: a randomised double-blinded phase IIb-study of additive therapy with gemcitabine + sorafenib/placebo in patients with R1 resection of pancreatic cancer - final results. Eur J Cancer 2020;138:172-182."
    + sp(PL("CONKO-006: A randomised double-blinded phase IIb-study of additive therapy with gemcitabine + sorafenib/placebo in patients with R1 resection of pancreatic cancer - Final results", "Sinn", 2020, doi="10.1016/j.ejca.2020.06.032")) + ".",
    "Median relapse-free survival 8.5 vs 9.4 months, p=0.730; median OS 17.6 vs 17.5 months, p=0.481. More than 6 cycles of postoperative chemotherapy was associated with longer OS in a landmark analysis (p=0.021).",
    "Grade 3-4 diarrhoea 12% vs 2%; neutropenia 18% vs 25%.",
    "Conclusion: the first randomised trial limited to R1-resected PDAC; sorafenib improved neither relapse-free nor overall survival.",
], read=[("University of Cologne repository", "https://kups.ub.uni-koeln.de/31750")], tags=["Randomised phase II"])

PACS1 = E("PACS-1 (Japan)", "adjuvant S-1 for 6 vs 12 months, R0-resected PDAC stage I-III", [
    "Multicentre randomised phase II, 170 patients (85 per arm). Primary endpoint 2-year OS. The best randomised evidence found on the duration of adjuvant S-1.",
    "Kayashima H, Itoh S, Shimokawa M, et al. Effect of duration of adjuvant chemotherapy with S-1 (6 versus 12 months) for resected pancreatic cancer: the multicenter clinical randomized phase II postoperative adjuvant chemotherapy S-1 (PACS-1) trial. Int J Clin Oncol 2023;28:1520-1529."
    + sp(PL("Effect of duration of adjuvant chemotherapy with S-1 (6 versus 12 months) for resected pancreatic cancer: the multicenter clinical randomized phase II postoperative adjuvant chemotherapy S-1 (PACS-1) trial", "Kayashima", 2023, doi="10.1007/s10147-023-02399-7")) + ".",
    "Completion 64.7% (6 months) vs 44.0% (12 months). 2-year OS 71.5% vs 65.4%; HR 1.143 (80% CI 0.841-1.553), p=0.58. 2-year DFS 46.4% vs 44.9%; HR 1.069 (95% CI 0.727-1.572), p=0.64.",
    "Conclusion: 12 months of adjuvant S-1 was not superior to 6 months.",
], read=[("Springer full text", "https://link.springer.com/article/10.1007/s10147-023-02399-7")], tags=["Randomised phase II"])

IMPRESS = E("IMPRESS (NewLink Genetics, USA)", "standard adjuvant gemcitabine with or without 5-FU-based chemoradiation, with vs without algenpantucel-L immunotherapy, resected pancreatic cancer", [
    "Open-label randomised phase III, 722 patients. Primary endpoint overall survival.",
    "No peer-reviewed report found; results from the company statement as reported by OncLive (10 May 2016).",
    "Median OS 27.3 months with algenpantucel-L vs 30.4 months with standard therapy (not significant); 3-year survival 42.1% vs 41.4%.",
    "Conclusion: the vaccine did not improve overall survival.",
], read=[("OncLive", "https://www.onclive.com/view/pancreatic-cancer-vaccine-falls-short-in-phase-iii-trial")], tags=["Company statement only"])

# ============================================================== surgery +/- adjuvant chemotherapy

CONKO001 = E("CONKO-001 (Germany, Austria) - final report", "adjuvant gemcitabine 1000 mg/m2 days 1, 8, 15 every 4 weeks for 6 cycles vs observation, R0 or R1 resection", [
    "Open-label randomised phase III, 88 centres, 368 patients (354 in the intention-to-treat analysis), July 1998 - December 2004. Primary endpoint DFS.",
    "Oettle H, Neuhaus P, Hochhaus A, et al. Adjuvant chemotherapy with gemcitabine and long-term outcomes among patients with resected pancreatic cancer: the CONKO-001 randomized trial. JAMA 2013;310(14):1473-1481."
    + sp(PL("Adjuvant chemotherapy with gemcitabine and long-term outcomes among patients with resected pancreatic cancer: the CONKO-001 randomized trial", "Oettle", 2013, pmid=24104372, doi="10.1001/jama.2013.279201")) + ".",
    "Median follow-up 136 months.",
    "Median DFS 13.4 vs 6.7 months; HR 0.55 (0.44-0.69), p&lt;0.001; 5-year DFS 16.6% vs 7.0%; 10-year DFS 14.3% vs 5.8%.",
    "Median OS 22.8 vs 20.2 months; HR 0.76 (0.61-0.95), p=0.01; 5-year OS 20.7% vs 10.4%; 10-year OS 12.2% vs 7.7%.",
    "62% completed all 6 cycles.",
    "Conclusion: 6 months of adjuvant gemcitabine increased overall and disease-free survival compared with observation.",
], read=[("Hospital-hosted PDF of the JAMA paper", "https://www.krupp-krankenhaus.de/fileadmin/bilder/allg-viszeralchirurgie/Adjuvant_Chemotherapy_CONKO-001.pdf")])

JSAP02 = E("JSAP-02 (Japanese Study Group of Adjuvant Therapy for Pancreatic Cancer)", "adjuvant gemcitabine 1000 mg/m2 days 1, 8, 15 every 4 weeks for 3 cycles vs surgery alone", [
    "Randomised phase III, 10 centres, 118 eligible patients (58 vs 60), April 2002 - March 2005. Primary endpoint overall survival.",
    "Ueno H, Kosuge T, Matsuyama Y, et al. A randomised phase III trial comparing gemcitabine with surgery-only in patients with resected pancreatic cancer: Japanese Study Group of Adjuvant Therapy for Pancreatic Cancer. Br J Cancer 2009;101:908-915."
    + sp(PL("A randomised phase III trial comparing gemcitabine with surgery-only in patients with resected pancreatic cancer: Japanese Study Group of Adjuvant Therapy for Pancreatic Cancer", "Ueno", 2009, doi="10.1038/sj.bjc.6605256")) + ".",
    "Median follow-up 60.4 months for survivors. Median DFS 11.4 vs 5.0 months; HR 0.60 (0.40-0.89), p=0.01. Median OS 22.3 vs 18.4 months; HR 0.77 (0.51-1.14), p=0.19; 5-year OS 23.9% vs 10.6%.",
    "Grade 3-4 neutropenia 70% (mostly transient).",
    "Conclusion: adjuvant gemcitabine prolonged DFS; overall survival was not significantly different.",
], read=[("Nature (Br J Cancer) full text", "https://www.nature.com/articles/6605256")])

# ============================================================== chemoradiotherapy

EORTC40891 = E("EORTC 40891 - long-term results", "postoperative chemoradiation 40 Gy with 5-FU vs observation, pancreatic head (T1-2 N0-1a) and periampullary (T1-3 N0-1a) cancer", [
    "Randomised phase III, 218 patients (110 vs 108).",
    "Smeenk HG, van Eijck CHJ, Hop WCJ, et al. Long-term survival and metastatic pattern of pancreatic and periampullary cancer after adjuvant chemoradiation or observation: long-term results of EORTC trial 40891. Ann Surg 2007;246(5):734-740."
    + sp(PL("Long-term survival and metastatic pattern of pancreatic and periampullary cancer after adjuvant chemoradiation or observation: long-term results of EORTC trial 40891", "Smeenk", 2007, pmid=17968163, doi="10.1097/SLA.0b013e318156eef3")) + ".",
    "Median follow-up 11.7 years; 173 deaths (79%).",
    "Death rate ratio, chemoradiation vs observation, 0.91 (95% CI 0.68-1.23), p=0.54. 10-year OS 18% overall: 8% for pancreatic head and 29% for periampullary cancer.",
    "Conclusion: no benefit of adjuvant chemoradiation over observation; some patients with pancreatic cancer survive beyond 10 years.",
], read=[("Erasmus University repository", "https://repub.eur.nl/pub/35118"), ("LILACS/BVS abstract", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-17968163")], tags=["Abstract only"])

RTOG0848 = E("NRG Oncology/RTOG 0848 (USA)", "after curative pancreaticoduodenectomy for pancreatic head adenocarcinoma: step 1 gemcitabine with vs without erlotinib; step 2 (no progression after 5 cycles) a 6th cycle alone vs a 6th cycle followed by chemoradiation 50.4 Gy in 28 fractions with capecitabine (83%) or infusional 5-FU (15%)", [
    "Two-step trial. Step 1: randomised phase II, 322 patients, 2009-2014. Step 2: phase III, 354 patients (174 vs 180), closed October 2018; primary endpoint overall survival. IMRT in 81%, with central review.",
    "Abrams RA, Winter KA, Safran H, et al. Results of the NRG Oncology/RTOG 0848 adjuvant chemotherapy question - erlotinib+gemcitabine for resected cancer of the pancreatic head: a phase II randomized clinical trial. Am J Clin Oncol 2020;43(3):173-179."
    + sp(PL("Results of the NRG Oncology/RTOG 0848 Adjuvant Chemotherapy Question-Erlotinib+Gemcitabine for Resected Cancer of the Pancreatic Head: A Phase II Randomized Clinical Trial", "Abrams", 2020, pmid=31985516, doi="10.1097/COC.0000000000000633")) + ".",
    "Abrams RA, Winter KA, Goodman KA, et al. Adjuvant chemotherapy ± chemoradiotherapy for adenocarcinoma of the pancreatic head: results of the radiotherapy random assignment of NRG Oncology/RTOG 0848. J Clin Oncol 2026;44(24):2316-2328."
    + sp(PL("Adjuvant Chemotherapy ± Chemoradiotherapy for Adenocarcinoma of the Pancreatic Head: Results of the Radiotherapy Random Assignment of NRG Oncology/RTOG 0848", "Abrams", 2026, pmid=42456089, doi="10.1200/JCO-25-02520")) + " (first presented at ASCO 2024, abstract 4005).",
    "Step 1: median OS 29.9 vs 28.1 months; HR 1.04 (0.79-1.38), p=0.62.",
    ("Step 2 (median follow-up 7.4 years for survivors), chemotherapy alone vs chemotherapy + chemoradiation:", [
        "Median OS 31.1 vs 27.3 months; 5-year OS 23.1% vs 27.9%; HR 0.96 (90% CI 0.79-1.18), two-sided p=0.77. Primary endpoint not met.",
        "Median DFS 12.4 vs 15.6 months; 5-year DFS 15.2% vs 21.4%; HR 0.82 (95% CI 0.65-1.03), p=0.089.",
        "Treatment effect differed by nodal status (interaction p=0.0063 for OS, p=0.014 for DFS): chemoradiation was associated with better OS and DFS in node-negative patients (26% of patients) and no apparent effect in node-positive patients. ASCO Post reports 5-year OS of 48.1% vs 28.6% in node-negative patients (from the 2024 presentation).",
        "First failure (295 failures): distant only 38%, local only 23% (not read by arm).",
    ]),
    "Toxicity (step 2): highest grade 3 toxicity 19% vs 38%, p&lt;0.001 (mainly diarrhoea and lymphopenia); grade 4-5 5% vs 6%, p=0.68.",
    "Conclusion: adding chemoradiation to gemcitabine-based adjuvant chemotherapy did not significantly improve OS or DFS overall; the node-negative finding, if confirmed with current systemic therapy, would support adjuvant or neoadjuvant chemoradiation in node-negative disease.",
], read=[("PMC full text (JCO 2026)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13374715"), ("Duke Scholars (step 1)", "https://scholars.duke.edu/display/pub1428931"),
         ("ASCO Post (ASCO 2024)", "https://ascopost.com/articles/2024/06-june/addition-of-chemoradiation-to-adjuvant-systemic-therapy-differences-in-node-negative-vs-node-positive-pancreatic-cancer/")],
   tags=["Node-negative result is a subgroup analysis"])

CAPRI = E("CapRI (Germany, Italy)", "chemoradioimmunotherapy (5-FU 200 mg/m2/day infusion, cisplatin 30 mg/m2 weekly and interferon alfa-2b with 50.4 Gy in 28 fractions, then two courses of 5-FU) vs 5-FU/folinic acid bolus for 6 cycles, R0 or R1 resection", [
    "Open-label randomised phase III, 132 patients (64 vs 68), 2004-2007. Protocol primary endpoint 2-year overall survival. Doses from the published protocol.",
    "Schmidt J, Abel U, Debus J, et al. Open-label, multicenter, randomized phase III trial of adjuvant chemoradiation plus interferon alfa-2b versus fluorouracil and folinic acid for patients with resected pancreatic adenocarcinoma. J Clin Oncol 2012 (volume and pages not read)."
    + sp(PL("Open-label, multicenter, randomized phase III trial of adjuvant chemoradiation plus interferon alfa-2b versus fluorouracil and folinic acid for patients with resected pancreatic adenocarcinoma", "Schmidt", 2012, pmid=23008325)) + ".",
    "Median OS (intention to treat) 26.5 months vs 28.5 months; HR 1.04 (0.66-1.53), p=0.99.",
    "Grade 3-4 toxicity 85% vs 16%.",
    "Conclusion: chemoradioimmunotherapy did not improve survival compared with 5-FU, and with its toxicity cannot currently be recommended.",
], read=[("QxMD abstract", "https://read.qxmd.com/read/23008325"), ("PMC protocol (BMC Cancer 2005)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1087479")], tags=["Abstract only"])

TCOG = E("TCOG T3207 (Taiwan Cooperative Oncology Group)", "adjuvant gemcitabine vs gemcitabine plus chemoradiotherapy, resected pancreatic cancer", [
    "Randomised trial, 147 patients. Congress report only; the primary abstract could not be found.",
    "Figures as reported in Biagi JJ, Cosby R, Bahl M, et al. Adjuvant chemotherapy and radiotherapy in resected pancreatic ductal adenocarcinoma: a systematic review and clinical practice guideline. Curr Oncol 2023;30(7):6575-6586."
    + sp(PL("Adjuvant Chemotherapy and Radiotherapy in Resected Pancreatic Ductal Adenocarcinoma: A Systematic Review and Clinical Practice Guideline", "Biagi", 2023, pmid=37504342, doi="10.3390/curroncol30070482")) + ".",
    "Relapse-free survival HR 0.96 (95% CI 0.67-1.37); OS HR 1.07 (0.74-1.55): no benefit from adding chemoradiotherapy.",
], read=[("PMC full text of the Ontario guideline (secondary)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10378160/")], tags=["Congress report only", "Figures from a systematic review"])

RTOG9704 = E("RTOG 9704 / US Intergroup - 5-year final analysis", "5-FU vs gemcitabine before and after identical 5-FU chemoradiation (50.4 Gy in 28 fractions), resected pancreatic adenocarcinoma", [
    "Randomised phase III, 451 eligible patients (230 vs 221), July 1998 - July 2002. Primary endpoint overall survival (all patients and pancreatic head).",
    "Regine WF, Winter KA, Abrams R, et al. Fluorouracil-based chemoradiation with either gemcitabine or fluorouracil chemotherapy after resection of pancreatic adenocarcinoma: 5-year analysis of the U.S. Intergroup/RTOG 9704 phase III trial. Ann Surg Oncol 2011;18(5):1319-1326."
    + sp(PL("Fluorouracil-based chemoradiation with either gemcitabine or fluorouracil chemotherapy after resection of pancreatic adenocarcinoma: 5-year analysis of the U.S. Intergroup/RTOG 9704 phase III trial", "Regine", 2011, pmid=21499862, doi="10.1245/s10434-011-1630-6")) + ".",
    "Median follow-up 6.98 years for living patients. No significant OS difference in all patients.",
    "Pancreatic head (n=388), gemcitabine vs 5-FU: median OS 20.5 vs 17.1 months; 5-year OS 22% vs 18%; HR 0.84 (0.67-1.05), p=0.12; multivariate HR 0.82 (0.65-1.02), p=0.08.",
    "First relapse: local 30% (5-FU) vs 25% (gemcitabine); distant 70% vs 76%.",
    "Conclusion: sequencing 5-FU chemoradiation with gemcitabine was not associated with a significant improvement in overall survival; distant relapse in 70% or more justified RTOG 0848.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3548408")])

# ============================================================== meta-analyses

STOCKEN = E("Meta-analysis: adjuvant chemotherapy and chemoradiation (Stocken 2005)", "chemotherapy vs none and chemoradiation vs none after resection", [
    "Meta-analysis of 5 randomised trials (1386 patients, 939 with pancreatic cancer); individual patient data from 4 trials (875 patients).",
    "Stocken DD, Büchler MW, Dervenis C, et al. Meta-analysis of randomised adjuvant therapy trials for pancreatic cancer. Br J Cancer 2005;92:1372-1381."
    + sp(PL("Meta-analysis of randomised adjuvant therapy trials for pancreatic cancer", "Stocken", 2005, doi="10.1038/sj.bjc.6602513")) + ".",
    "Chemotherapy vs none: HR for death 0.75 (0.64-0.90), p=0.001; median 19.0 vs 13.5 months; 5-year 19% vs 12%.",
    "Chemoradiation vs none: HR 1.09 (0.89-1.32), p=0.43; median 15.8 vs 15.2 months; 5-year 12% vs 17%. Exploratory: chemoradiation appeared more effective with R1 margins (interaction p=0.04; confidence interval crossing 1).",
    "Conclusion: chemotherapy is effective adjuvant treatment and chemoradiation is not; further study of chemoradiation in R1 patients is justified.",
], read=[("Nature (Br J Cancer) full text", "https://www.nature.com/articles/6602513")], tags=["Meta-analysis"])

NEOPT09 = E("Pooled analysis: 5-FU/folinic acid vs observation, ESPAC-1 and ESPAC-3(v1) (Neoptolemos 2009)", "adjuvant 5-FU/folinic acid vs observation", [
    "Individual-patient-data meta-analysis of 3 randomised comparisons (ESPAC-1 2x2, ESPAC-1 plus, ESPAC-3 version 1), 458 patients.",
    "Neoptolemos JP, Stocken DD, Tudur Smith C, et al. Adjuvant 5-fluorouracil and folinic acid vs observation for pancreatic cancer: composite data from the ESPAC-1 and -3(v1) trials. Br J Cancer 2009;100(2):246-250."
    + sp(PL("Adjuvant 5-fluorouracil and folinic acid vs observation for pancreatic cancer: composite data from the ESPAC-1 and -3(v1) trials", "Neoptolemos", 2009, pmid=19127260, doi="10.1038/sj.bjc.6604838")) + ".",
    "Median OS 23.2 vs 16.8 months; HR 0.70 (0.55-0.88), p=0.003; 5-year OS 24% vs 14%.",
    "Conclusion: the evidence supports adjuvant 5-FU/folinic acid.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC2625958")], tags=["Meta-analysis"])

LIAO = E("Network meta-analysis of adjuvant treatments (Liao 2013)", "observation, 5-FU, gemcitabine, chemoradiation, and chemoradiation with 5-FU or gemcitabine", [
    "Bayesian network meta-analysis of 9 randomised trials.",
    "Liao WC, Chien KL, Lin YL, et al. Adjuvant treatments for resected pancreatic adenocarcinoma: a systematic review and network meta-analysis. Lancet Oncol 2013;14(11):1095-1103."
    + sp(PL("Adjuvant treatments for resected pancreatic adenocarcinoma: a systematic review and network meta-analysis", "Liao", 2013, pmid=24035532, doi="10.1016/S1470-2045(13)70388-7")) + ".",
    "HR for death vs observation (95% credible interval): 5-FU 0.62 (0.42-0.88); gemcitabine 0.68 (0.44-1.07); chemoradiation 0.91 (0.55-1.46); chemoradiation + 5-FU 0.54 (0.15-1.80); chemoradiation + gemcitabine 0.44 (0.10-1.81).",
    "Adjusted for the proportion node-positive: chemoradiation vs 5-FU 1.69 (1.12-2.54); chemoradiation vs gemcitabine 1.86 (1.04-3.23).",
    "Conclusion: 5-FU or gemcitabine chemotherapy is the optimum adjuvant treatment; chemoradiation plus chemotherapy is less effective and more toxic than chemotherapy.",
], read=[("National Taiwan University repository", "https://scholars.lib.ntu.edu.tw/handle/123456789/541006?locale=en")], tags=["Meta-analysis"])

REN = E("Meta-analysis: adjuvant chemotherapy with or without radiotherapy (Ren 2012)", "adjuvant chemotherapy vs surgery alone; adjuvant chemoradiotherapy vs surgery alone", [
    "Meta-analysis of randomised trials (literature 1965-2010).",
    "Ren F, Xu YC, Wang HX, et al. Adjuvant chemotherapy, with or without postoperative radiotherapy, for resectable advanced pancreatic adenocarcinoma: continue or stop? Pancreatology 2012;12(2):162-169."
    + sp(PL("Adjuvant chemotherapy, with or without postoperative radiotherapy, for resectable advanced pancreatic adenocarcinoma: continue or stop?", "Ren", 2012, pmid=22487527, doi="10.1016/j.pan.2012.02.002")) + ".",
    "Odds ratios (above 1 favours treatment): chemotherapy vs surgery alone, OS 1.98 (p&lt;0.001), 5-year survival 2.16 (p=0.007); chemoradiotherapy vs surgery alone, OS 0.99 (p=0.93), DFS 0.99 (p=0.95).",
    "Conclusion: adjuvant chemotherapy improves DFS and OS; the results do not support adjuvant radiotherapy.",
], read=[("Europe PMC abstract record", EPMC + "22487527")], tags=["Meta-analysis", "Abstract only"])

DEJESUS = E("Network meta-analysis of current adjuvant doublets and triplets (de Jesus 2021)", "mFOLFIRINOX, gemcitabine + capecitabine and gemcitabine + nab-paclitaxel, with gemcitabine as reference", [
    "Bayesian fixed-effect network meta-analysis of 3 randomised trials (ESPAC-4, PRODIGE 24, APACT; 2089 patients).",
    "de Jesus VHF, Riechelmann RP. Comparative efficacy of modified FOLFIRINOX, gemcitabine plus capecitabine and gemcitabine plus nab-paclitaxel as adjuvant treatment for resected pancreatic cancer: a Bayesian network meta-analysis. ecancermedicalscience 2021."
    + sp(PL("Comparative efficacy of modified FOLFIRINOX, gemcitabine plus capecitabine and gemcitabine plus nab-paclitaxel as adjuvant treatment for resected pancreatic cancer: a Bayesian network meta-analysis", "de Jesus", 2021, doi="10.3332/ecancer.2021.1276")) + ".",
    "OS HR vs gemcitabine (95% credible interval): mFOLFIRINOX 0.65 (0.48-0.86); gemcitabine + nab-paclitaxel 0.82 (0.69-0.97); gemcitabine + capecitabine 0.84 (0.71-1.00). mFOLFIRINOX vs gemcitabine + capecitabine 0.77 (0.54-1.07).",
    "Conclusion: mFOLFIRINOX is preferred for fit patients; the two doublets are reasonable alternatives.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8426008")], tags=["Meta-analysis"])

PARMAR = E("Network meta-analysis of adjuvant chemotherapy (Parmar 2020)", "adjuvant chemotherapy regimens and observation", [
    "Systematic review and network meta-analysis of 11 randomised trials.",
    "Parmar A, Chaves-Porras J, Saluja R, et al. Adjuvant treatment for resected pancreatic adenocarcinoma: a systematic review and network meta-analysis. Crit Rev Oncol Hematol 2020;145:102817."
    + sp(PL("Adjuvant treatment for resected pancreatic adenocarcinoma: A systematic review and network meta-analysis", "Parmar", 2020, pmid=31955005, doi="10.1016/j.critrevonc.2019.102817")) + ".",
    "As reported by the 2023 Ontario guideline: chemotherapy vs observation, DFS HR 0.56 (0.46-0.68) and OS HR 0.73 (0.63-0.84); mFOLFIRINOX vs gemcitabine, OS HR 0.64 (0.47-0.87).",
    "Conclusion (abstract): mFOLFIRINOX is the preferred adjuvant approach; for patients not eligible for it, no added benefit was found from gemcitabine + nab-paclitaxel.",
], read=[("Europe PMC abstract record", EPMC + "31955005"), ("Ontario guideline, PMC (hazard ratios)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10378160/")], tags=["Meta-analysis", "Figures from a systematic review"])

KAMARAJAH = E("Network meta-analysis including S-1 (Kamarajah 2020)", "9 adjuvant regimens including S-1, mFOLFIRINOX, gemcitabine + capecitabine, gemcitabine, 5-FU and chemoradiotherapy", [
    "Network meta-analysis of 12 phase III trials, 4947 patients.",
    "Kamarajah SK, Bundred JR, Alrawashdeh W, et al. HPB 2020;22(5):649-659 (title not read)."
    + sp(PL(None, "Kamarajah", 2020, doi="10.1016/j.hpb.2019.12.001")) + ".",
    "S-1 vs mFOLFIRINOX: OS mean difference 1.6 months (p=0.8); S-1 ranked best for OS and DFS, then mFOLFIRINOX, and lowest for grade 3-4 toxicity.",
    "Conclusion: S-1 or mFOLFIRINOX is superior to gemcitabine + capecitabine.",
], read=[("Newcastle University repository", "https://eprints.ncl.ac.uk/262694")], tags=["Meta-analysis", "Abstract only"])

XU = E("Network meta-analysis of adjuvant regimens including chemoradiotherapy (Xu 2017)", "9 regimens (S-1, 5-FU, gemcitabine, GemCap, 5-FU or gemcitabine with chemoradiation and others) and observation", [
    "Network meta-analysis of 13 randomised trials, 4098 patients.",
    "Xu JB, Jiang B, Chen Y, et al. Optimal adjuvant chemotherapy for resected pancreatic adenocarcinoma: a systematic review and network meta-analysis. Oncotarget 2017."
    + sp(PL("Optimal adjuvant chemotherapy for resected pancreatic adenocarcinoma: a systematic review and network meta-analysis", "Xu", 2017, doi="10.18632/oncotarget.19082")) + ".",
    "S-1 ranked best for 1- and 3-year OS and was least toxic; adding chemoradiation to chemotherapy gave no significant survival benefit. (Effect sizes not shown here: the summary reports them with values above 1 favouring treatment, and the measure used could not be confirmed.)",
    "Conclusion: S-1 is the optimum adjuvant chemotherapy in Asian patients (all S-1 data from Japan); chemotherapy plus chemoradiation was inferior to 5-FU or gemcitabine alone.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5655296")], tags=["Meta-analysis"])

BOXES = [
    (P, "after:Adjuvant_Therapy_Meta-Analysis", "Meta-analyses of adjuvant therapy (December 2026)",
     "Individual-patient-data, pairwise and network meta-analyses of randomised trials. Margin and node-status findings are exploratory.",
     [STOCKEN, NEOPT09, REN, LIAO, XU, PARMAR, KAMARAJAH, DEJESUS]),
    (P, "after:Surgery_+/-_Chemo-RT", "Adjuvant chemoradiation: newer and long-term reports",
     "", [EORTC40891, RTOG0848, CAPRI, TCOG]),
    (P, "after:Surgery_+_Chemo-RT:_Adjuvant_Chemo_Alternatives", "RTOG 9704: final analysis", "", [RTOG9704]),
    (P, "after:Surgery_+/-_Adjuvant_Chemo", "Adjuvant chemotherapy vs observation: final and further reports", "", [CONKO001, JSAP02]),
    (P, "after:Surgery_+_Chemo:_Adjuvant_Chemo_Alternatives", "Adjuvant chemotherapy regimens: phase III trials (December 2026)",
     "Trials of current adjuvant regimens, newest standard first. Comparisons of regimens across trials are in the network meta-analyses above.",
     [PRODIGE24, ESPAC4, JASPAC, APACT, ESPAC3, CONKO005, IMPRESS, CONKO006, PACS1]),
]

NAMES = {P: ["PRODIGE 24", "ESPAC-4", "JASPAC 01", "APACT", "ESPAC-3", "CONKO-001 final", "JSAP-02", "CONKO-005", "CONKO-006",
             "PACS-1", "IMPRESS", "RTOG 0848", "RTOG 9704 final", "EORTC 40891 long-term", "CapRI", "TCOG T3207",
             "adjuvant meta-analyses (Stocken, Neoptolemos, Ren, Liao, Xu, Parmar, Kamarajah, de Jesus)"]}

UNREADABLE = [
    "TCOG T3207: primary abstract not found; figures only from the Ontario guideline.",
    "Khanna 2006 meta-analysis of adjuvant 5-FU chemoradiotherapy: abstract not read, so not included.",
    "JASPAC 01: median OS, relapse-free survival and grade 3-4 rates not read (abstract only).",
    "CONKO-005: hazard ratios and toxicity not read. CapRI: volume, pages and follow-up not read.",
    "RTOG 0848 step 2: node-negative hazard ratios and recurrence sites by arm not read.",
    "IMPRESS: no peer-reviewed report; company statement only.",
    "Further Korean or Chinese adjuvant phase III trials: search incomplete (rate limits); none found.",
]
