"""Pancreas chapter, neoadjuvant module (December 2026): neoadjuvant and perioperative therapy for resectable and
borderline resectable disease, meta-analyses, and newer randomised surgical-technique trials.

Source: /home/claude/notes/pancreas_B_neoadjuvant.md (agent B, 23 December 2026; copy in neoro-notes/pancreas/).
Every number was read at the URLs in each entry's "Read at" line. Merged by gen_pancreas.py.
"""
from neoro_lib import E
from panc_common import PL

P = "Pancreas/Resectable"


def sp(x):
    return " " + x if x else ""


# ============================================================== neoadjuvant chemoradiotherapy

PREOPANC = E("PREOPANC (Dutch Pancreatic Cancer Group) - primary and long-term reports", "preoperative chemoradiotherapy (3 cycles of gemcitabine 1000 mg/m2, the second with 36 Gy in 15 fractions of 2.4 Gy), surgery, then 4 cycles of adjuvant gemcitabine vs immediate surgery and 6 cycles of adjuvant gemcitabine, resectable and borderline resectable pancreatic cancer", [
    "Randomised phase III, 16 centres, 246 eligible patients (119 vs 127; 113 borderline resectable), April 2013 - July 2017. Primary endpoint overall survival by intention to treat.",
    "Versteijne E, Suker M, Groothuis K, et al. Preoperative chemoradiotherapy versus immediate surgery for resectable and borderline resectable pancreatic cancer: results of the Dutch randomized phase III PREOPANC trial. J Clin Oncol 2020;38(16):1763-1773."
    + sp(PL("Preoperative Chemoradiotherapy Versus Immediate Surgery for Resectable and Borderline Resectable Pancreatic Cancer: Results of the Dutch Randomized Phase III PREOPANC Trial", "Versteijne", 2020, pmid=32105518, doi="10.1200/JCO.19.02274")) + ".",
    "Versteijne E, van Dam JL, Suker M, et al. Neoadjuvant chemoradiotherapy versus upfront surgery for resectable and borderline resectable pancreatic cancer: long-term results of the Dutch randomized PREOPANC trial. J Clin Oncol 2022;40(11):1220-1230."
    + sp(PL("Neoadjuvant Chemoradiotherapy Versus Upfront Surgery for Resectable and Borderline Resectable Pancreatic Cancer: Long-Term Results of the Dutch Randomized PREOPANC Trial", "Versteijne", 2022, pmid=35084987, doi="10.1200/JCO.21.02233")) + ".",
    ("2020 report (median follow-up 27 months), chemoradiotherapy vs immediate surgery:", [
        "Median OS 16.0 vs 14.3 months; HR 0.78 (0.58-1.05), p=0.096 (not significant).",
        "DFS HR 0.73 (0.55-0.96), p=0.032; locoregional failure-free interval HR 0.56 (0.38-0.83), p=0.0034; distant metastasis-free interval HR 0.82 (0.58-1.14), p=0.24.",
        "Resection 61% vs 72% (p=0.058); R0 among resected 71% vs 40% (p&lt;0.001); node-positive 33% vs 78%.",
    ]),
    ("2022 long-term report (median follow-up 59 months):", [
        "Median OS 15.7 (12.9-20.6) vs 14.3 months (12.7-17.9); HR 0.73 (0.56-0.96), p=0.025. 3-year OS 27.7% vs 16.5%; 5-year OS 20.5% vs 6.5%.",
        "Resectable subgroup HR 0.79 (0.54-1.16), p=0.23; borderline resectable subgroup HR 0.67 (0.45-0.99), p=0.045.",
        "DFS HR 0.69 (0.53-0.91), p=0.009; locoregional failure-free interval median 31.2 vs 13.4 months, HR 0.57 (0.39-0.83), p=0.004; distant metastasis-free interval HR 0.74 (0.54-1.03), p=0.070.",
    ]),
    "Toxicity: serious adverse events 52% vs 41% (p=0.096); major surgical complications and postoperative mortality did not differ.",
    "Conclusion (2022): neoadjuvant gemcitabine-based chemoradiotherapy improves overall survival compared with upfront surgery and adjuvant gemcitabine in resectable and borderline resectable pancreatic cancer.",
], read=[("PMC full text (2020)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8265386"), ("Leiden University repository (2022)", "https://scholarlypublications.universiteitleiden.nl/access/item%3A3672389/view"),
         ("ASCO Post (2022)", "https://ascopost.com/articles/2022/02-february/neoadjuvant-chemoradiotherapy-vs-upfront-surgery-in-resectable-and-borderline-resectable-pancreatic-cancer/")])

PREOPANC2 = E("PREOPANC-2 (Dutch Pancreatic Cancer Group)", "neoadjuvant FOLFIRINOX x8 then surgery with no adjuvant therapy vs neoadjuvant gemcitabine-based chemoradiotherapy (PREOPANC regimen, 36 Gy in 15 fractions), surgery and 4 cycles of adjuvant gemcitabine, resectable or borderline resectable PDAC", [
    "Open-label randomised phase III, 375 patients (188 vs 187), June 2018 - January 2021. Primary endpoint overall survival.",
    "Janssen QP, van Dam JL, van Bekkum ML, et al. Lancet Oncol 2025 (exact title, volume and pages not read)."
    + sp(PL(None, "Janssen", 2025, pmid=40945523, doi="10.1016/S1470-2045(25)00363-8")) + ". First presented at ESMO 2023 (LBA83).",
    "Median follow-up 42.3 months. Median OS 21.9 months (17.7-27.0) with FOLFIRINOX vs 21.3 months (16.8-25.5) with chemoradiotherapy; HR 0.88 (0.69-1.13), p=0.32; 3-year OS 36% vs 33%.",
    "Resectable subgroup HR 0.93 (0.69-1.26); borderline resectable HR 0.80 (0.53-1.21). Median PFS 12.1 vs 11.9 months; HR 0.84 (0.67-1.06).",
    "Toxicity: grade 3 or higher adverse events 67% vs 60% (p=0.20); treatment-related deaths 2 vs 1.",
    "Conclusion: both neoadjuvant regimens may be considered.",
], read=[("ASCO Post", "https://ascopost.com/articles/2025/09-september/neoadjuvant-folfirinox-vs-gemcitabine-based-chemoradiotherapy-in-pdac/"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/neoadjuvant-folfirinox-shows-comparable-survival-vs-chemoradiation-in-pdac"),
         ("Medicom report of ESMO 2023", "https://conferences.medicom-publishers.com/specialisation/oncology/esmo-2023/folfirinox-equals-gemcitabine-based-chemoradiotherapy-in-neoadjuvant-setting-for-pancreatic-cancer/")],
   tags=["Figures from reports of the paper"])

A021501 = E("Alliance A021501 (USA)", "mFOLFIRINOX x8 then pancreatectomy vs mFOLFIRINOX x7 then SBRT 33-40 Gy in 5 fractions (or 25 Gy in 5 fractions) then pancreatectomy; both with postoperative FOLFOX, borderline resectable PDAC", [
    "Randomised phase II (each arm compared with a historical 18-month OS of 50%, not with each other), 126 registered, 120 evaluable (65 vs 55). The radiotherapy arm closed at interim analysis (R0 resection in 10 of the first 30 patients).",
    "Katz MHG, Shi Q, Meyers J, et al. Efficacy of preoperative mFOLFIRINOX vs mFOLFIRINOX plus hypofractionated radiotherapy for borderline resectable adenocarcinoma of the pancreas: the A021501 phase 2 randomized clinical trial. JAMA Oncol 2022;8(9):1263-1270."
    + sp(PL("Efficacy of Preoperative mFOLFIRINOX vs mFOLFIRINOX Plus Hypofractionated Radiotherapy for Borderline Resectable Adenocarcinoma of the Pancreas: The A021501 Phase 2 Randomized Clinical Trial", "Katz", 2022, pmid=35834226, doi="10.1001/jamaoncol.2022.2319")) + ".",
    "Median follow-up 42.9 months. Chemotherapy alone vs chemotherapy + RT: pancreatectomy 49% vs 35%; R0 among resected 88% vs 74%; 18-month OS 66.7% vs 47.3%; median OS 29.8 vs 17.1 months; median event-free survival 15.0 vs 10.2 months; pCR 0 vs 2 of 19 resected.",
    "Toxicity: grade 3 or higher treatment-related events during mFOLFIRINOX 57% vs 64%; grade 3 during RT in 3 patients (7%).",
    "Conclusion: 8 cycles of mFOLFIRINOX represent a reference neoadjuvant regimen for borderline resectable PDAC; the role of radiotherapy in this setting remains undefined.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9284408")], tags=["Randomised phase II"])

PANDAS = E("PANDAS-PRODIGE 44 (France)", "after 4 cycles of mFOLFIRINOX, 2 more cycles then surgery vs 2 more cycles then chemoradiotherapy 50.4 Gy in 28 fractions with capecitabine 825 mg/m2 twice daily, then surgery, borderline resectable PDAC", [
    "Randomised phase II, 130 enrolled, 110 randomised (54 vs 56). Primary endpoint R0 resection.",
    "Lambert A, Bouche O, Ayav A, et al. Preoperative modified FOLFIRINOX with or without chemoradiation in borderline resectable pancreatic cancer: results from the randomized phase II trial PANDAS/PRODIGE 44. ESMO Congress 2024, abstract LBA62; Ann Oncol 2024;35(suppl 2).",
    "Resection 69% vs 55%; R0 among resected 54.1% vs 58.1%; ypCR 8.1% vs 29%. Median OS 32.8 vs 30 months (p=0.988); PFS 12.1 vs 13.6 months (p=0.930).",
    "Conclusion: adding conventional chemoradiotherapy did not improve R0 resection or overall survival compared with mFOLFIRINOX alone.",
], read=[("ESMO OncologyPRO abstract", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/preoperative-modified-folfirinox-mfolfirinox-with-or-without-chemoradiation-crt-in-borderline-resectable-pancreatic-cancer-brpc-results-from"),
         ("Medicom report", "https://conferences.medicom-publishers.com/specialisation/oncology/esmo-2024/neoadjuvant-chemoradiation-does-not-improve-surgical-outcomes-or-survival-in-pancreatic-cancer/")],
   tags=["Randomised phase II", "Congress report only"])

ESPAC5 = E("ESPAC-5 (UK, Germany)", "immediate surgery vs short-course neoadjuvant gemcitabine + capecitabine (2 cycles), mFOLFIRINOX (4 cycles) or capecitabine chemoradiotherapy (50.4 Gy in 28 fractions), with adjuvant chemotherapy after resection, borderline resectable pancreatic cancer", [
    "Four-arm randomised phase II feasibility trial, 90 patients (33/20/20/17). Primary endpoints recruitment and resection rate.",
    "Ghaneh P, Palmer D, Cicconi S, et al. Immediate surgery compared with short-course neoadjuvant gemcitabine plus capecitabine, FOLFIRINOX, or chemoradiotherapy in patients with borderline resectable pancreatic cancer (ESPAC5): a four-arm, multicentre, randomised, phase 2 trial. Lancet Gastroenterol Hepatol 2023;8(2):157-168."
    + sp(PL("Immediate surgery compared with short-course neoadjuvant gemcitabine plus capecitabine, FOLFIRINOX, or chemoradiotherapy in patients with borderline resectable pancreatic cancer (ESPAC5): a four-arm, multicentre, randomised, phase 2 trial", "Ghaneh", 2023, doi="10.1016/S2468-1253(22)00348-X")) + ".",
    "Median follow-up 12.2 months. Resection 68% (immediate surgery) vs 55% (neoadjuvant), p=0.33; R0 14% vs 23%.",
    "1-year OS: immediate surgery 39%, gemcitabine + capecitabine 78%, FOLFIRINOX 84%, chemoradiotherapy 60% (p=0.0028); neoadjuvant arms combined 76%, HR 0.29 (0.14-0.60) vs surgery.",
    "Grade 3 or higher toxicity 7% vs 34%.",
    "Conclusion: short-course neoadjuvant chemotherapy gave a 1-year survival benefit over immediate surgery and did better than chemoradiotherapy, despite no difference in resection rate.",
], read=[("University of Dundee repository (PDF)", "https://discovery.dundee.ac.uk/ws/files/91509452/PIIS246812532200348X_1_.pdf")], tags=["Randomised phase II", "Early results only"])

JANG2018 = E("Korean neoadjuvant chemoradiation trial, borderline resectable (Jang 2018)", "neoadjuvant gemcitabine chemoradiation (45 Gy in 25 fractions + 9 Gy boost, total 54 Gy) then surgery vs upfront surgery then the same chemoradiation; maintenance gemcitabine in both", [
    "Randomised phase 2/3, 4 centres, 50 patients analysed (27 vs 23), 2012-2014. Stopped early at interim analysis for efficacy. Primary endpoint 2-year survival.",
    "Jang JY, Han Y, Lee H, et al. Oncological benefits of neoadjuvant chemoradiation with gemcitabine versus upfront surgery in patients with borderline resectable pancreatic cancer: a prospective, randomized, open-label, multicenter phase 2/3 trial. Ann Surg 2018."
    + sp(PL("Oncological Benefits of Neoadjuvant Chemoradiation With Gemcitabine Versus Upfront Surgery in Patients With Borderline Resectable Pancreatic Cancer: A Prospective, Randomized, Open-label, Multicenter Phase 2/3 Trial", "Jang", 2018, pmid=29462005, doi="10.1097/SLA.0000000000002705")) + ".",
    "Median OS 21 vs 12 months; 2-year survival 40.7% vs 26.1%, p=0.028 (the hazard ratio is given differently in the abstract and the results). R0 among resected 82.4% vs 33.3% (p=0.010).",
    "Conclusion: neoadjuvant treatment, rather than upfront surgery, should be considered for borderline resectable pancreatic cancer.",
], read=[("Rutgers CINJ-hosted PDF", "https://cinj.org/sites/cinj/files/documents/Oncological%20Benefits%20of%20Neoadjuvant%20Chemoradiation%20with%20Gemcitabine%20Versus%20Upfront%20Surgery%20in%20Patients%20with%20Borderline%20Resectable%20Pacreatic%20Cancer.pdf")],
   tags=["Randomised phase II/III, stopped early"])

GOLCHER = E("German neoadjuvant chemoradiation trial (Golcher 2015)", "neoadjuvant gemcitabine/cisplatin chemoradiation (55.8 Gy tumour, 50.4 Gy nodes) then surgery vs immediate surgery; adjuvant gemcitabine in both, resectable pancreatic cancer", [
    "Randomised phase II, 66 eligible patients (33 vs 33), 2003-2009; closed early for poor recruitment.",
    "Golcher H, Brunner TB, Witzigmann H, et al. Neoadjuvant chemoradiation therapy with gemcitabine/cisplatin and surgery versus immediate surgery in resectable pancreatic cancer: results of the first prospective randomized phase II trial. Strahlenther Onkol 2015."
    + sp(PL("Neoadjuvant chemoradiation therapy with gemcitabine/cisplatin and surgery versus immediate surgery in resectable pancreatic cancer: results of the first prospective randomized phase II trial", "Golcher", 2015, doi="10.1007/s00066-014-0737-7")) + ".",
    "Median follow-up 61 months. Median OS 14.4 (surgery) vs 17.4 months (chemoradiation), p=0.96; R0 48% vs 52%.",
    "Conclusion: neoadjuvant chemoradiation is safe; the trial was underpowered to show benefit.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4289008")], tags=["Randomised phase II"])

# ============================================================== neoadjuvant / perioperative chemotherapy

PREP02 = E("Prep-02/JSAP-05 (Japan)", "neoadjuvant gemcitabine + S-1 (2 cycles) then surgery vs upfront surgery; adjuvant S-1 advised in both, resectable PDAC", [
    "Randomised phase II/III, 364 patients (361 analysed), January 2013 - January 2016. Primary endpoint of phase III: overall survival.",
    "Unno M, Motoi F, Matsuyama Y, et al. Neoadjuvant chemotherapy with gemcitabine and S-1 versus upfront surgery for resectable pancreatic cancer: results of the randomized phase II/III Prep-02/JSAP05 trial. Ann Surg 2026;283(1):57-64 (online April 2025)."
    + sp(PL("Neoadjuvant Chemotherapy With Gemcitabine and S-1 Versus Upfront Surgery for Resectable Pancreatic Cancer: Results of the Randomized Phase II/III Prep-02/JSAP05 Trial", "Unno", 2025, pmid=40235447, doi="10.1097/SLA.0000000000006730")) + ".",
    "Median OS 37.0 vs 26.6 months; HR 0.73 (0.56-0.95), p=0.018; 3-year OS 50.2% vs 36.6%. Median relapse-free survival 14.3 vs 11.3 months; HR 0.77 (0.61-0.98), p=0.030. pN0 40.1% vs 18.6%.",
    "Toxicity: grade 3 adverse events 48.8% and grade 4 23.8% during neoadjuvant chemotherapy; surgical morbidity 45.9% vs 49.4%; no operative deaths.",
    "Conclusion: neoadjuvant gemcitabine + S-1 significantly extends survival compared with upfront surgery.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12695294")])

CISPD1 = E("CISPD-1 (China, single centre)", "neoadjuvant nab-paclitaxel + gemcitabine then modified FOLFIRINOX, surgery and 4 adjuvant cycles vs upfront surgery and 6 adjuvant cycles, resectable pancreatic cancer", [
    "Single-centre randomised phase III, 324 patients (162 vs 162). Primary endpoint event-free survival.",
    "Bai et al. Neoadjuvant nab-paclitaxel plus gemcitabine followed by modified FOLFIRINOX for resectable pancreatic cancer: a randomized phase 3 trial. Cancer Cell 2025;43(12):2259-2267."
    + sp(PL("Neoadjuvant nab-paclitaxel plus gemcitabine followed by modified FOLFIRINOX for resectable pancreatic cancer: A randomized phase 3 trial", "Bai", 2025, pmid=41072417, doi="10.1016/j.ccell.2025.09.009")) + ".",
    "Median EFS 15.3 vs 10.9 months; HR 0.71 (0.54-0.93), p=0.0136. Median OS 35.4 vs 27.2 months; HR 0.73 (0.53-1.00), nominal p=0.0477.",
    "Grade 3 or higher adverse events 47.6% vs 30.7%.",
    "Conclusion: the neoadjuvant regimen improves event-free survival with acceptable safety.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/41072417/"), ("Duse 2026 meta-analysis, PMC", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13304359/")], tags=["Abstract only"])

CASSANDRA = E("PACT-21 CASSANDRA (Italy)", "preoperative PAXG (cisplatin, nab-paclitaxel, capecitabine, gemcitabine) vs mFOLFIRINOX for 4 months, resectable or borderline resectable PDAC (first randomisation of a 2x2 factorial trial)", [
    "Open-label randomised phase III, 260 patients (132 vs 128), November 2020 - April 2024. Primary endpoint event-free survival.",
    "Reni M, Macchini M, Orsi G, et al. Preoperative mFOLFIRINOX versus PAXG for stage I-III resectable and borderline resectable pancreatic ductal adenocarcinoma (PACT-21 CASSANDRA): results of the first randomisation analysis of a randomised, open-label, 2x2 factorial phase 3 trial. Lancet 2025;406:2945-2956."
    + sp(PL("Preoperative mFOLFIRINOX versus PAXG for stage I-III resectable and borderline resectable pancreatic ductal adenocarcinoma", "Reni", 2025, doi="10.1016/S0140-6736(25)01685-X")) + ".",
    "Median follow-up 28.5 months. Median EFS 16.0 vs 10.2 months; HR 0.63 (0.47-0.84), p=0.0018; 3-year EFS 33% vs 13%. Node-negative 36% vs 23% (p=0.022). Overall survival immature (median 32.1 vs 26.4 months, no hazard ratio).",
    "Grade 3 or higher adverse events 66% vs 61%.",
    "Conclusion: PAXG significantly improved event-free survival compared with mFOLFIRINOX.",
], read=[("ASCO Post", "https://ascopost.com/articles/2025/12-december/preoperative-paxg-vs-mfolfirinox-in-pancreatic-ductal-adenocarcinoma/"),
         ("Hospital library copy of the paper (PDF)", "https://library.smh.com/sites/default/files/2026-04/Preoperative%20mFOLFIRNIOX%20versus%20PAXG%20for%20stage%20I-III%20resectable%20and%20borderline%20resectable%20pancreatic%20ductal%20adenocarcinoma.pdf")],
   tags=["Overall survival immature"])

NORPACT = E("NorPACT-1 (Norway, Sweden, Denmark, Finland)", "neoadjuvant FOLFIRINOX x4 then surgery vs upfront surgery; adjuvant chemotherapy in both, resectable pancreatic head cancer", [
    "Randomised phase II, 140 patients (77 vs 63), 2017-2021. Primary endpoint 18-month OS.",
    "Labori KJ, Bratlie SO, Andersson B, et al. Neoadjuvant FOLFIRINOX versus upfront surgery for resectable pancreatic head cancer (NORPACT-1): a multicentre, randomised, phase 2 trial. Lancet Gastroenterol Hepatol 2024;9(3):205-217."
    + sp(PL("Neoadjuvant FOLFIRINOX versus upfront surgery for resectable pancreatic head cancer (NORPACT-1): a multicentre, randomised, phase 2 trial", "Labori", 2024, pmid=38237621, doi="10.1016/S2468-1253(23)00405-3")) + ".",
    "18-month OS 60% vs 73% (p=0.032). Median OS 25.1 vs 38.5 months; HR 1.52 (1.00-2.33), p=0.050. Resection 82% vs 89%. 79% received neoadjuvant therapy.",
    "Grade 3 or higher adverse events 58% vs 40%.",
    "Conclusion: no survival benefit from neoadjuvant FOLFIRINOX compared with upfront surgery.",
], read=[("Lund University record", "https://lup.lub.lu.se/record/083de8c0-445d-4029-bde0-a6d6eee591c0"), ("ACTR commentary", "https://actr.amegroups.org/article/view/10241/html")], tags=["Randomised phase II"])

PANACHE = E("PANACHE01-PRODIGE 48 (France)", "neoadjuvant mFOLFIRINOX x4 vs neoadjuvant FOLFOX x4 vs upfront surgery (2:2:1), postoperative chemotherapy in all, resectable pancreatic adenocarcinoma", [
    "Randomised non-comparative phase II, 153 patients, 2017-2020. Dual primary endpoints: 1-year OS and completion of the treatment sequence. The FOLFOX arm stopped early for lack of efficacy.",
    "Schwarz L, et al. Neoadjuvant FOLF(IRIN)OX chemotherapy for resectable pancreatic adenocarcinoma: a multicenter randomized noncomparative phase II trial (PANACHE01-PRODIGE48 study). J Clin Oncol 2025;43(17):1984-1996."
    + sp(PL("Neoadjuvant FOLF(IRIN)OX Chemotherapy for Resectable Pancreatic Adenocarcinoma: A Multicenter Randomized Noncomparative Phase II Trial (PANACHE01-PRODIGE48 Study)", "Schwarz", 2025, pmid=40184561, doi="10.1200/JCO-24-01378")) + ".",
    "Sequence completion 70.8% (mFOLFIRINOX) and 68% (FOLFOX). 1-year OS 84.3% (mFOLFIRINOX) and 71.4% (FOLFOX). 1-year event-free survival 51.4% vs 43.1% vs 38.7% (upfront surgery).",
    "Grade 3 or higher toxicity 47% vs 37.8%.",
    "Conclusion: feasibility and efficacy of perioperative mFOLFIRINOX confirmed; further research is needed to identify who benefits from neoadjuvant chemotherapy.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/40184561/"), ("ASCO Post", "https://ascopost.com/articles/2025/04-april/neoadjuvant-chemotherapy-for-resectable-pancreatic-cancer/")], tags=["Randomised phase II"])

NEONAX = E("NEONAX (AIO, Germany)", "perioperative gemcitabine + nab-paclitaxel (2 cycles before, 4 after surgery) vs upfront surgery and 6 adjuvant cycles, resectable PDAC", [
    "Randomised phase II, 127 patients. Primary endpoint 18-month DFS (target 55%).",
    "Seufferlein T, Uhl W, Kornmann M, et al. Perioperative or only adjuvant gemcitabine plus nab-paclitaxel for resectable pancreatic cancer (NEONAX) - a randomized phase II trial of the AIO pancreatic cancer group. Ann Oncol 2023;34(1):91-101."
    + sp(PL("Perioperative or only adjuvant gemcitabine plus nab-paclitaxel for resectable pancreatic cancer (NEONAX)-a randomized phase II trial of the AIO pancreatic cancer group", "Seufferlein", 2023, pmid=36209981, doi="10.1016/j.annonc.2022.09.161")) + ".",
    "18-month DFS 33.3% vs 41.4% (target not reached in either arm). Median OS 25.5 vs 16.7 months (secondary; not powered). R0 88% vs 67%.",
    "Conclusion: neither arm reached the DFS target; perioperative therapy numerically favoured survival.",
], read=[("University of Cologne repository", "https://kups.ub.uni-koeln.de/69490")], tags=["Randomised phase II", "Abstract only"])

S1505 = E("SWOG S1505 (USA)", "perioperative mFOLFIRINOX vs perioperative gemcitabine + nab-paclitaxel (no upfront-surgery arm), resectable PDAC", [
    "Randomised phase II, 147 enrolled, 102 eligible on central review. Primary endpoint 2-year OS compared with a historical 40%.",
    "Sohal DPS, Duong M, Ahmad SA, et al. Efficacy of perioperative chemotherapy for resectable pancreatic adenocarcinoma: a phase 2 randomized clinical trial. JAMA Oncol 2021;7(3):421-427."
    + sp(PL("Efficacy of Perioperative Chemotherapy for Resectable Pancreatic Adenocarcinoma: A Phase 2 Randomized Clinical Trial", "Sohal", 2021, pmid=33475684, doi="10.1001/jamaoncol.2020.7328")) + ".",
    "2-year OS 47% vs 48% (neither significantly above 40%); median OS 23.2 vs 23.6 months; resection 73% vs 70%.",
    "Conclusion: no improvement in overall survival with perioperative chemotherapy compared with historical adjuvant data.",
], read=[("JAMA Oncology", "https://jamanetwork.com/journals/jamaoncology/fullarticle/2775174"), ("ASCO Post", "https://ascopost.com/articles/2021/03-march/mfolfirinox-or-gemcitabinenab-paclitaxel-for-resectable-pancreatic-cancer/")], tags=["Randomised phase II"])

PACT15 = E("PACT-15 (Italy)", "surgery then adjuvant gemcitabine vs surgery then adjuvant PEXG vs 3 cycles of PEXG before and 3 after surgery, resectable PDAC", [
    "Randomised phase 2 part of a phase 2-3 trial, 93 patients (88 analysed). Primary endpoint event-free at 1 year.",
    "Reni M, et al. Safety and efficacy of preoperative or postoperative chemotherapy for resectable pancreatic adenocarcinoma (PACT-15): a randomised, open-label, phase 2-3 trial. Lancet Gastroenterol Hepatol 2018."
    + sp(PL("Safety and efficacy of preoperative or postoperative chemotherapy for resectable pancreatic adenocarcinoma (PACT-15): a randomised, open-label, phase 2-3 trial", "Reni", 2018, pmid=29625841, doi="10.1016/S2468-1253(18)30081-5")) + ".",
    "Event-free at 1 year: 23% (gemcitabine), 50% (adjuvant PEXG), 66% (perioperative PEXG).",
    "Conclusion: evidence of efficacy for neoadjuvant chemotherapy.",
], read=[("cancer.fr summary of the abstract", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-369/tra102/safety-and-efficacy-of-preoperative-or-postoperative-chemotherapy-for-resectable-pancreatic-adenocarcinoma-pact-15-a-randomised-open-label-pha")],
   tags=["Randomised phase II", "Abstract only"])

ONGOING = ("<li><b>Ongoing phase III trials, no results as of December 2026:</b> Alliance A021806 (perioperative vs adjuvant mFOLFIRINOX) and PREOPANC-3 "
           "(perioperative vs adjuvant mFOLFIRINOX, 12 cycles in both arms), as described in a 2026 review "
           "(<a href=\"https://www.mdpi.com/2072-6694/18/22/3616\">Cancers 2026</a>).</li>")

# ============================================================== meta-analyses

VANDAM = E("Meta-analysis of randomised trials (van Dam 2021)", "neoadjuvant therapy vs upfront surgery, resectable and borderline resectable", [
    "Meta-analysis of 7 randomised trials, 938 patients.",
    "van Dam JL, et al. Neoadjuvant therapy or upfront surgery for resectable and borderline resectable pancreatic cancer: a meta-analysis of randomised controlled trials. Eur J Cancer (volume and pages not read)."
    + sp(PL(None, "van Dam", 2021, pmid=34838371)) + ".",
    "OS HR 0.66 (0.52-0.85), p=0.001; resectable HR 0.77 (0.53-1.12), p=0.18; borderline resectable HR 0.61 (0.44-0.85), p=0.004.",
    "Conclusion: neoadjuvant therapy improves overall survival in borderline resectable disease; more evidence is needed for resectable disease.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/34838371/")], tags=["Meta-analysis", "Abstract only"])

CLOYD = E("Meta-analysis of randomised trials (Cloyd 2020)", "neoadjuvant therapy vs surgery first", [
    "6 randomised trials, 850 patients.",
    "Cloyd JM, Heh V, Pawlik TM, et al. Neoadjuvant therapy for resectable and borderline resectable pancreatic cancer: a meta-analysis of randomized controlled trials. J Clin Med 2020;9(4):1129."
    + sp(PL("Neoadjuvant Therapy for Resectable and Borderline Resectable Pancreatic Cancer: A Meta-Analysis of Randomized Controlled Trials", "Cloyd", 2020, pmid=32326559, doi="10.3390/jcm9041129")) + ".",
    "OS HR 0.73 (0.61-0.86), I2 0%; resectable HR 0.73 (0.59-0.91); borderline HR 0.51 (0.28-0.93); chemoradiation trials HR 0.77 (0.61-0.98); chemotherapy-only trials HR 0.68 (0.54-0.87). R0 RR 1.51; pN0 RR 2.07; resection rate RR 0.93 (not significant).",
    "Conclusion: neoadjuvant therapy improved overall survival by intention to treat; most trials used outdated regimens.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7231310")], tags=["Meta-analysis"])

DICKERSON = E("Meta-analysis of 9 randomised trials (Dickerson 2025)", "neoadjuvant treatment vs upfront surgery", [
    "9 randomised trials, 1194 patients (including Prep-02/JSAP-05, PREOPANC, ESPAC-5, NEONAX and NorPACT-1).",
    "Dickerson LD, Gittens J, Brunning C, et al. Neoadjuvant treatment versus upfront surgery in borderline resectable and resectable pancreatic ductal adenocarcinoma: meta-analysis. BJS Open 2025;9(2):zrae172."
    + sp(PL("Neoadjuvant treatment versus upfront surgery in borderline resectable and resectable pancreatic ductal adenocarcinoma: meta-analysis", "Dickerson", 2025, pmid=40126570, doi="10.1093/bjsopen/zrae172")) + ".",
    "OS HR 0.73 (0.55-0.98), I2 55.8%; resectable HR 0.90 (0.63-1.28); borderline resectable HR 0.60 (0.38-0.96). Chemoradiotherapy trials HR 0.76 (0.56-1.04); chemotherapy trials HR 0.70 (0.38-1.29). Resection 72.6% vs 80.6%.",
    "Conclusion: neoadjuvant treatment improves survival in borderline resectable but not resectable disease; results are sensitive to excluding NorPACT-1.",
], read=[("BJS Open full text", "https://academic.oup.com/bjsopen/article/9/2/zrae172/8092242")], tags=["Meta-analysis"])

ALISEDA = E("Reconstructed patient-level meta-analysis, resectable only (Aliseda 2024)", "neoadjuvant therapy vs upfront surgery, resectable PDAC", [
    "5 randomised trials, 625 patients (NEONAX, NorPACT-1, PREOPANC resectable subgroup, PANACHE01, PACT-15).",
    "Aliseda D, Marti-Cruchaga P, Zozaya G, et al. Neoadjuvant therapy versus upfront surgery in resectable pancreatic cancer: reconstructed patient-level meta-analysis of randomized clinical trials. BJS Open 2024."
    + sp(PL("Neoadjuvant therapy versus upfront surgery in resectable pancreatic cancer: reconstructed patient-level meta-analysis of randomized clinical trials", "Aliseda", 2024, doi="10.1093/bjsopen/zrae087")) + ".",
    "OS HR 0.88 (0.72-1.08), p=0.223; 5-year OS 27.6% vs 18.8%.",
    "Conclusion: neoadjuvant treatment does not show a survival advantage over upfront surgery in resectable PDAC.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11428068/")], tags=["Meta-analysis"])

JSR = E("Meta-analysis of 10 randomised trials (J Surg Res 2025)", "neoadjuvant therapy vs upfront surgery", [
    "10 randomised trials, 1340 patients. Authors not read. Neoadjuvant therapy versus upfront surgery for resectable and borderline resectable pancreatic cancer: a systemic review and meta-analysis. J Surg Res 2025;311:221-231."
    + sp(PL("Neoadjuvant Therapy Versus Upfront Surgery for Resectable and Borderline Resectable Pancreatic Cancer: A Systemic Review and Meta-Analysis", "", 2025, pmid=40440879, doi="10.1016/j.jss.2025.04.042")) + ".",
    "OS HR 0.78 (0.61-0.99), p=0.04; resectable subgroup HR 0.86 (0.59-1.26), p=0.36.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/40440879/")], tags=["Meta-analysis", "Abstract only"])

DUSE = E("Meta-analysis of randomised trials, resectable only (Duse 2026)", "neoadjuvant treatment vs upfront surgery, resectable PDAC", [
    "8 randomised trials, 1184 patients with resectable PDAC (including CISPD-1).",
    "Duse TA, Ciocan A, Tiburca DE, et al. Neoadjuvant treatment versus upfront surgery for resectable pancreatic ductal adenocarcinoma: a systematic review and meta-analysis of randomized controlled trials. Medicina (Kaunas) 2026;62(6):1049."
    + sp(PL("Neoadjuvant Treatment Versus Upfront Surgery for Resectable Pancreatic Ductal Adenocarcinoma: A Systematic Review and Meta-Analysis of Randomized Controlled Trials", "Duse", 2026, pmid=42356062, doi="10.3390/medicina62061049")) + ".",
    "OS HR 0.80 (0.59-1.08), p=0.12; resection rate 77.0% vs 86.8% (RR 0.90, p=0.003); R0 RR 1.23 (p=0.06).",
    "Conclusion: current randomised evidence cannot establish a universal survival advantage for neoadjuvant treatment in resectable PDAC.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13304359/")], tags=["Meta-analysis"])

VERSTEIJNE18 = E("Meta-analysis by intention to treat, mostly non-randomised studies (Versteijne 2018)", "neoadjuvant treatment vs upfront surgery", [
    "38 studies, 3484 patients; only 3 randomised trials (the rest phase I/II and cohort studies).",
    "Versteijne E, Vogel JA, Besselink MG, et al. Meta-analysis comparing upfront surgery with neoadjuvant treatment in patients with resectable or borderline resectable pancreatic cancer. Br J Surg 2018."
    + sp(PL("Meta-analysis comparing upfront surgery with neoadjuvant treatment in patients with resectable or borderline resectable pancreatic cancer", "Versteijne", 2018, pmid=29708592, doi="10.1002/bjs.10870")) + ".",
    "Weighted median OS 18.8 vs 14.8 months (borderline 19.2 vs 12.8). Resection 66.0% vs 81.3%; R0 among resected 86.8% vs 66.9%.",
    "Conclusion: neoadjuvant treatment appears to improve overall survival by intention to treat; mostly retrospective evidence.",
], read=[("Erasmus University repository (PDF)", "https://repub.eur.nl/pub/106165/REPUB_106165-OA.pdf")], tags=["Meta-analysis", "Mostly non-randomised"])

IJROBP25 = E("Meta-analysis: neoadjuvant chemotherapy alone vs with chemoradiation (IJROBP 2025)", "pooled single arms of neoadjuvant chemotherapy (658 patients) and chemotherapy + chemoradiation (912 patients), resectable and borderline resectable", [
    "31 prospective studies (9 randomised); arms pooled separately, so not a randomised comparison. Role of neoadjuvant chemoradiation therapy for resectable and borderline resectable pancreatic adenocarcinoma: a systematic review and meta-analysis. Int J Radiat Oncol Biol Phys 2025;122(5):1257-1271 (authors not read).",
    "Pooled median OS 25.55 months with chemotherapy alone vs 17.55 months with chemoradiation added (p&lt;0.0001); R0 69.97% vs 83.43%. With 5 or more chemotherapy cycles: 21.85 vs 23.30 months (p=0.856).",
    "Conclusion: neoadjuvant chemotherapy gives longer overall survival; adding chemoradiation improves R0 resection.",
], read=[("Taipei Medical University repository", "https://hub.tmu.edu.tw/en/publications/role-of-neoadjuvant-chemoradiation-therapy-for-resectable-and-bor/")],
   tags=["Meta-analysis", "Arm-level pooling", "Abstract only"])

JANSSEN19 = E("Patient-level meta-analysis of FOLFIRINOX in borderline resectable disease (Janssen 2019)", "neoadjuvant FOLFIRINOX, single-arm series (no comparator)", [
    "24 studies (8 prospective, 16 retrospective), 313 patients.",
    "Janssen QP, Buettner S, Suker M, et al. Neoadjuvant FOLFIRINOX in patients with borderline resectable pancreatic cancer: a systematic review and patient-level meta-analysis. J Natl Cancer Inst 2019;111(8):782-794."
    + sp(PL("Neoadjuvant FOLFIRINOX in Patients With Borderline Resectable Pancreatic Cancer: A Systematic Review and Patient-Level Meta-Analysis", "Janssen", 2019, doi="10.1093/jnci/djz073")) + ".",
    "Median OS 22.2 months; resection 67.8%; R0 83.9% of resected.",
    "Conclusion: favourable results that need to be assessed in a randomised trial.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6695305")], tags=["Meta-analysis", "Non-randomised"])

# ============================================================== surgical technique

STENT = E("Metal-stent biliary drainage vs early surgery (international, 2026)", "preoperative biliary drainage with a self-expanding metal stent vs early surgery, resectable pancreatic or periampullary cancer with bilirubin 5.8 mg/dL or more", [
    "Randomised non-inferiority trial, 11 centres, 284 patients (144 vs 140). Primary endpoint serious adverse events by day 120.",
    "Preoperative biliary drainage with metal stent versus early surgery in patients with pancreatic cancer: a randomized clinical trial. 2026 (authors and journal not read)."
    + sp(PL(None, "", 2026, pmid=41951900, doi="10.1245/s10434-026-19546-9")) + ".",
    "Serious adverse events 29.0% vs 26.5% (difference 2.5%, upper 95% limit 11.7%; non-inferiority p=0.011). Curative resection 82.6% vs 88.5%; 10% of the early-surgery arm needed drainage.",
], read=[("Weill Cornell VIVO record", "https://vivo.weill.cornell.edu/display/pubid41951900"), ("ReachMD", "https://reachmd.com/news/metal-stent-drainage-early-surgery-pancreatic-cancer/2487043/")], tags=["Abstract only"])

LIN2023 = E("Extended pancreatoduodenectomy with nerve resection (Lin 2023, China)", "standard vs extended pancreatoduodenectomy (retroperitoneal nerve plexus and extra nodal stations), stage I-II pancreatic head cancer", [
    "Multicentre randomised trial, 400 patients (199 vs 201), 2012-2017. Primary endpoint overall survival.",
    "Lin Q, Zheng S, Yu X, et al. Standard pancreatoduodenectomy versus extended pancreatoduodenectomy with modified retroperitoneal nerve resection in patients with pancreatic head cancer: a multicenter randomized controlled trial. Cancer Commun (Lond) 2023;43(2):257-275."
    + sp(PL("Standard pancreatoduodenectomy versus extended pancreatoduodenectomy with modified retroperitoneal nerve resection in patients with pancreatic head cancer: a multicenter randomized controlled trial", "Lin", 2023, pmid=36579790, doi="10.1002/cac2.12399")) + ".",
    "Median OS 23.0 (extended) vs 20.2 months; HR 0.84 (0.68-1.04), p=0.100. DFS HR 0.80 (0.66-0.98), p=0.031. Locoregional recurrence 16.5% vs 35.2% (p&lt;0.001); peritoneal seeding 17.6% vs 8.9%.",
    "Morbidity 37.8% vs 34.2%; mortality 0.5% in each arm.",
    "Conclusion: extended resection did not significantly improve overall survival.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9926959")])

JANG2014 = E("Extended resection including nerve plexus (Jang 2014, Korea)", "standard vs extended resection with nerve plexus and additional nodal dissection, pancreatic head cancer", [
    "Randomised trial, 7 centres, 200 patients (167 evaluated).",
    "Jang JY, Kang MJ, Heo JS, et al. A prospective randomized controlled study comparing outcomes of standard resection and extended resection, including dissection of the nerve plexus and various lymph nodes, in patients with pancreatic head cancer. Ann Surg 2014;259(4):656-664."
    + sp(PL("A prospective randomized controlled study comparing outcomes of standard resection and extended resection, including dissection of the nerve plexus and various lymph nodes, in patients with pancreatic head cancer", "Jang", 2014)) + ".",
    "Median survival after R0 resection 18.0 (extended) vs 19.0 months, p=0.239.",
    "Conclusion: extended lymphadenectomy with nerve plexus dissection gives no significant survival benefit.",
], read=[("Jeonbuk National University repository", "https://pure.jbnu.ac.kr/en/publications/a-prospective-randomized-controlled-study-comparing-outcomes-of-s/")], tags=["Abstract only"])

XU2025 = E("Meta-analysis of randomised trials: extended vs standard lymphadenectomy (Xu 2025)", "extended vs standard lymphadenectomy in pancreatoduodenectomy", [
    "8 randomised trials, 1382 patients.",
    "Xu YC, Shi YH, Li XF. Outcomes of extended versus standard lymphadenectomy in pancreatoduodenectomy for pancreatic cancer: systematic review and meta-analysis. Front Oncol 2025;15:1622966."
    + sp(PL("Outcomes of extended versus standard lymphadenectomy in pancreatoduodenectomy for pancreatic cancer: systematic review and meta-analysis", "Xu", 2025, pmid=40657249, doi="10.3389/fonc.2025.1622966")) + ".",
    "OS HR 1.09 (0.90-1.33), p=0.384; DFS HR 1.08 (0.86-1.36). Lymph node recurrence 11.8% vs 17.1% (p=0.040).",
    "Conclusion: extended resection reduces nodal recurrence without improving survival; standard resection should remain the default.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12245783/")], tags=["Meta-analysis"])

BOXES = [
    (P, "after:Preoperative_Biliary_Drainage", "Biliary drainage: newer randomised trial (December 2026)", "", [STENT]),
    (P, "after:Extent_of_surgical_resection", "Extent of resection: newer randomised trials and meta-analysis", "", [LIN2023, JANG2014, XU2025]),
    (P, "after:Neoadjuvant_Chemo-RT", "Neoadjuvant chemoradiotherapy and SBRT: randomised trials (December 2026)",
     "Trials with a radiotherapy question in resectable or borderline resectable disease. Trials of neoadjuvant chemotherapy alone and the meta-analyses follow in the next boxes.",
     [PREOPANC, PREOPANC2, A021501, PANDAS, ESPAC5, JANG2018, GOLCHER]),
    (P, "after:Neoadjuvant_Chemo-RT", "Neoadjuvant and perioperative chemotherapy: randomised trials", "",
     [PREP02, CISPD1, CASSANDRA, NORPACT, PANACHE, NEONAX, S1505, PACT15, ONGOING]),
    (P, "after:Neoadjuvant_Chemo-RT", "Meta-analyses: neoadjuvant therapy vs upfront surgery",
     "Meta-analyses of randomised trials first; the last three pool non-randomised or single-arm data and are marked.",
     [DICKERSON, DUSE, JSR, ALISEDA, VANDAM, CLOYD, VERSTEIJNE18, IJROBP25, JANSSEN19]),
]

NAMES = {P: ["PREOPANC (2020 and 2022)", "PREOPANC-2", "Alliance A021501", "PANDAS-PRODIGE 44", "ESPAC-5", "Korean neoadjuvant CRT trial",
             "Golcher 2015", "Prep-02/JSAP-05", "CISPD-1", "PACT-21 CASSANDRA", "NorPACT-1", "PANACHE01-PRODIGE 48", "NEONAX", "SWOG S1505",
             "PACT-15", "neoadjuvant meta-analyses", "metal-stent drainage trial 2026", "extended lymphadenectomy trials and meta-analysis"]}

UNREADABLE = [
    "PREOPANC-2: the Lancet Oncology page could not be read; figures from news reports; R0, ypN0 and pCR not read.",
    "PANDAS-PRODIGE 44: congress report only, no full paper; toxicity not read.",
    "CISPD-1, NEONAX, PACT-15, van Dam 2021, J Surg Res 2025: abstract only.",
    "Alliance A021806 and PREOPANC-3: ongoing, no results.",
    "Nimura 2012 extended lymphadenectomy trial and three network meta-analyses of neoadjuvant regimens: not read.",
]
