"""Neuroendocrine update (December 2026): extrapulmonary poorly differentiated neuroendocrine carcinoma,
pulmonary large cell neuroendocrine carcinoma (gap check) and small cell lung cancer (gap check).

Numbers read on 25 December 2026 at the sources in each entry's "Read at" line; quotes in work/notes/ne_nec.md.
"""
from neoro_lib import E, S, G, HTML, a, wiki  # noqa: F401
from ne_common import PL, GR, refs, sp, META, ABS, CONG, RP2, SA2, RETRO, REG  # noqa: F401

NEC = "Extrapulmonary_high_grade_neuroendocrine_tumors"
PMC = "https://pmc.ncbi.nlm.nih.gov/articles/"

# ================================================================== first-line phase III
TOPIC = E("TOPIC-NEC / JCOG1213 (Japan; jRCTs031180005, UMIN000014795)", "etoposide-cisplatin (EP) vs irinotecan-cisplatin (IP), first-line, advanced neuroendocrine carcinoma of the digestive system", [
    "Randomised open-label phase III, 50 Japanese institutions, 8 Aug 2014 - 6 Mar 2020; 170 randomised (EP 84, IP 86). EP: etoposide 100 mg/m2 d1-3 and cisplatin 80 mg/m2 d1 every 3 weeks; IP: irinotecan 60 mg/m2 d1, 8, 15 and cisplatin 60 mg/m2 d1 every 4 weeks. Primary endpoint: overall survival (OS).",
    "Morizane C, Machida N, Honma Y, et al. Effectiveness of etoposide and cisplatin vs irinotecan and cisplatin therapy for patients with advanced neuroendocrine carcinoma of the digestive system: the TOPIC-NEC phase 3 randomized clinical trial. JAMA Oncol 2022;8(10):1447-1455."
    + sp(PL("Effectiveness of Etoposide and Cisplatin vs Irinotecan and Cisplatin Therapy for Patients With Advanced Neuroendocrine Carcinoma of the Digestive System: The TOPIC-NEC Phase 3 Randomized Clinical Trial", "Morizane", 2022, pmid=35980649, doi="10.1001/jamaoncol.2022.3395")),
    ("Outcomes (EP vs IP; 151 of 170 had died):", [
        "Median OS 12.5 vs 10.9 months, HR 1.04 (90% CI 0.79-1.37), p=0.80; 1-year OS 52.1% vs 41.8%.",
        "Median progression-free survival (PFS) 5.6 vs 5.1 months, HR 1.06 (95% CI 0.78-1.45); response 54.5% vs 52.5%.",
        "Post hoc, pancreatic primaries (n=23): median OS 18.6 vs 7.9 months, HR 4.10 (95% CI 1.26-13.31); the authors warn against over-interpretation.",
    ]),
    "Toxicity (grade 3-4, EP vs IP): neutropenia 91.5% vs 53.7%, febrile neutropenia 26.8% vs 12.2%; one treatment-related death (IP).",
    "Conclusion: no difference in OS; both regimens remain standard first-line options.",
], read=[("PMC full text", PMC + "PMC9389440/")])

# ================================================================== oesophagus
MENG = E("Tianjin and published cases (Meng 2013)", "radiotherapy plus chemotherapy vs surgery plus chemotherapy, limited-stage small cell carcinoma of the oesophagus", [
    "Retrospective pooled analysis of 127 patients (14 institutional, 113 from the literature), 1989-2012.",
    "Meng MB, Zaorsky NG, Jiang C, et al. Radiotherapy and chemotherapy are associated with improved outcomes over surgery and chemotherapy in the management of limited-stage small cell esophageal carcinoma. Radiother Oncol 2013;106(3):317-322."
    + sp(PL("Radiotherapy and chemotherapy are associated with improved outcomes over surgery and chemotherapy in the management of limited-stage small cell esophageal carcinoma", "Meng", 2013, doi="10.1016/j.radonc.2013.01.008")),
    "Outcomes: median OS 33.0 months with radiotherapy plus chemotherapy vs 17.5 months with surgery plus chemotherapy, p=0.02; all patients 21.0 months.",
    "Conclusion: radiotherapy plus chemotherapy should be considered as primary treatment.",
], read=[("abstract (Penn State)", "https://pure.psu.edu/en/publications/radiotherapy-and-chemotherapy-are-associated-with-improved-outcom/")], tags=[RETRO, ABS])

POURF = E("Meta-analysis of case series (Pourfaraji 2025)", "surgery, chemoradiotherapy and chemotherapy, neuroendocrine carcinoma of the oesophagus", [
    "Systematic review to May 2025; 24 articles with at least 5 cases each, 1618 patients; no randomised study.",
    "Pourfaraji SM, Jalaeefar A, Ojaghi Shirmard F, et al. Neuroendocrine carcinoma of esophagus: systematic review and meta-analysis of case series. BMC Gastroenterol 2025."
    + sp(PL("Neuroendocrine carcinoma of esophagus: systematic review and meta-analysis of case series", "Pourfaraji", 2025, doi="10.1186/s12876-025-04078-5")),
    "Outcomes: median OS 22.5 months; median 1-, 3- and 5-year survival 76%, 47% and 34%. Nodal and distant metastases carried a poor prognosis.",
    "Conclusion: survival after surgery for resectable tumours was comparable to definitive chemoradiotherapy, and both were better than chemotherapy alone or no treatment.",
], read=[("abstract (DOAJ library record)", "https://library.kab.ac.ug/Record/doaj-art-6f69658de9444a1280e720dc1382ee01/Description")], tags=[META, ABS])

CHISCEC = E("ChiSCEC (China, 14 institutions)", "chemotherapy plus surgery vs chemotherapy plus radiotherapy vs chemotherapy alone, limited-stage small cell carcinoma of the oesophagus", [
    "Multicentre retrospective cohort, 2000-2020; 458 patients (surgery 207, radiotherapy 167, chemotherapy alone 84), with propensity matching.",
    "Zhu J, Wang Y, Sun H, et al. Surgery versus radiotherapy for limited-stage small cell esophageal carcinoma: a multicenter, retrospective, cohort study in China (ChiSCEC). Int J Surg 2023;110(2):956-964."
    + sp(PL("Surgery versus radiotherapy for limited-stage small cell esophageal carcinoma: a multicenter, retrospective, cohort study in China (ChiSCEC)", "Zhu", 2023, doi="10.1097/JS9.0000000000000912")),
    ("Outcomes (OS):", [
        "Surgery vs radiotherapy, each with chemotherapy: multivariable HR 1.03 (95% CI 0.77-1.38), p=0.85; matched HR 1.07 (0.76-1.50), p=0.7.",
        "Vs chemotherapy alone: radiotherapy HR 0.57 (0.41-0.80); surgery HR 0.59 (0.42-0.83).",
        "Median OS of all patients 24.3 months (21.6-27.0).",
    ]),
    "Conclusion: surgery and radiotherapy were equally effective local treatments.",
], read=[("PMC full text", PMC + "PMC10871645")], tags=[RETRO])

NCDB_ESO = E("US National Cancer Database (Verma 2018)", "surgery-based treatment vs chemoradiotherapy vs chemotherapy alone, non-metastatic small cell carcinoma of the oesophagus", [
    "Registry cohort 2004-2014; 323 patients (chemoradiotherapy 211, surgery-based 64, chemotherapy alone 48); median follow-up 48 months.",
    "Verma V, Sleightholm RL, Fang P, Ryckman JM, Lin C. National Cancer Database report of nonmetastatic esophageal small cell carcinoma. Cancer Med 2018;7(12):6365-6373."
    + sp(PL("National Cancer Database report of nonmetastatic esophageal small cell carcinoma", "Verma", 2018, doi="10.1002/cam4.1712")),
    "Outcomes: median OS 21 months (95% CI 16-33) surgery-based, 18 (15-23) chemoradiotherapy, 10 (6-12) chemotherapy alone; chemotherapy alone vs local treatment HR 2.82 (1.71-4.66), p&lt;0.001; surgery vs chemoradiotherapy not significantly different.",
    "Conclusion: adding local treatment to chemotherapy was associated with longer survival.",
], read=[("PMC full text", PMC + "PMC6308049/")], tags=[REG])

YAN = E("China, 5 centres (Yan 2024)", "upfront surgery vs neoadjuvant chemotherapy and surgery vs chemoradiotherapy, limited-stage small cell carcinoma of the oesophagus", [
    "Retrospective, 2001-2020; 483 patients (upfront surgery 141, neoadjuvant chemotherapy 171, chemoradiotherapy 171), compared with a SEER cohort.",
    "Yan H, Zhu H, Cai Y, et al. Treatment strategies for limited-stage small cell carcinoma of the esophagus. J Thorac Dis 2024;16(11):7787-7796."
    + sp(PL("Treatment strategies for limited-stage small cell carcinoma of the esophagus", "Yan", 2024, doi="10.21037/jtd-24-1394")),
    "Outcomes: matched surgical vs non-surgical treatment HR 0.82 (95% CI 0.62-1.09), p=0.17; neoadjuvant chemotherapy vs chemoradiotherapy HR 0.93 (0.66-1.31), p=0.69. Over 60 years: median OS 36.0 months with chemoradiotherapy vs 20.9 with surgery-based treatment, HR 0.60 (0.41-0.87), p=0.007.",
    "Conclusion: neoadjuvant chemotherapy and surgery for patients aged 60 or younger, chemoradiotherapy preferred over 60.",
], read=[("PMC full text", PMC + "PMC11635257")], tags=[RETRO])

HONMA = E("National Cancer Center Hospital, Tokyo (Honma 2019)", "definitive chemoradiotherapy, locally advanced neuroendocrine carcinoma of the oesophagus", [
    "Retrospective, 2001-2017; 22 patients: 60 Gy in 30 fractions with platinum-etoposide (17) or cisplatin-fluorouracil (5).",
    "Honma Y, Nagashima K, Hirano H, et al. Clinical outcomes of locally advanced esophageal neuroendocrine carcinoma treated with chemoradiotherapy. Cancer Med 2019 (volume and pages not read)."
    + sp(PL("Clinical outcomes of locally advanced esophageal neuroendocrine carcinoma treated with chemoradiotherapy", "Honma", 2019, doi="10.1002/cam4.2708")),
    "Outcomes: complete remission 77.3%; median PFS 12.7 and OS 37.5 months; 3-year OS 52.9%, 5-year 45.4%.",
    "Toxicity: febrile neutropenia of grade 3 or worse 47.1% with platinum-etoposide; two late deaths from pleural and pericardial effusion (cisplatin-fluorouracil group).",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6970034/")], tags=[RETRO])

# ================================================================== GEP registries, rectum and anus
DASARI = E("US National Cancer Database (Dasari 2022)", "surgery and radiotherapy, stage I-III gastroenteropancreatic high-grade neuroendocrine carcinoma", [
    "Registry cohort of 2314 patients (52.5% stage III).",
    "Dasari A, Shen C, Devabhaktuni A, Nighot R, Sorbye H. Survival according to primary tumor location, stage, and treatment patterns in locoregional gastroenteropancreatic high-grade neuroendocrine carcinomas. Oncologist 2022;27(4):299-306."
    + sp(PL("Survival According to Primary Tumor Location, Stage, and Treatment Patterns in Locoregional Gastroenteropancreatic High-grade Neuroendocrine Carcinomas", "Dasari", 2022, doi="10.1093/oncolo/oyab039")),
    ("Outcomes (median OS 20.7 months, 5-year 29.2%):", [
        "Radiotherapy vs none: stage I-II HR 0.74 (95% CI 0.59-0.91), stage III HR 0.70 (0.57-0.85). The association was confined to patients without surgery: HR 0.57 (0.46-0.69) vs 0.97 (p=0.76) after surgery.",
        "Within patients given chemoradiotherapy (n=719), surgery vs none: stage I-II HR 0.63 (0.44-0.91), stage III HR 0.77 (0.59-1.01).",
    ]),
    "Conclusion: surgery improved survival in stage I-II disease with a trend in stage III. Not randomised; confounding by indication is possible.",
], read=[("full text (Oncologist)", "https://academic.oup.com/oncolo/article/27/4/299/6533495")], tags=[REG])

LIU_RECT = E("SEER (Liu 2025)", "radiotherapy vs none in addition to surgery and chemotherapy, rectal neuroendocrine carcinoma", [
    "Registry cohort 1990-2020; 666 patients, 582 after 1:1 matching. Dose and volumes not recorded.",
    "Liu X, Li J, Benish F, Li S, Zhang W. Radiotherapy versus no radiotherapy for rectal neuroendocrine carcinoma patients treated with surgery and chemotherapy: a population-based cohort study. Discov Oncol 2025;16:1559."
    + sp(PL("Radiotherapy versus no radiotherapy for rectal neuroendocrine carcinoma patients treated with surgery and chemotherapy: a population-based cohort study", "Liu", 2025, pmid=40815435, doi="10.1007/s12672-025-03418-x")),
    "Outcomes (matched): median OS 18.0 vs 14.0 months, HR 0.71 (95% CI 0.59-0.86), p&lt;0.001; no difference in stage I, nor between pre- and postoperative radiotherapy.",
], read=[("PMC full text", PMC + "PMC12356808")], tags=[REG])

MODREK = E("SEER (Modrek 2015)", "radiotherapy vs none, locoregional small cell carcinoma of the rectum", [
    "Registry cohort of 71 patients (43 irradiated); no data on chemotherapy or dose.",
    "Modrek AS, Hsu HC, Leichman CG, Du KL. Radiation therapy improves survival in rectal small cell cancer: analysis of Surveillance Epidemiology and End Results (SEER) data. Radiat Oncol 2015 (volume and pages not read)."
    + sp(PL("Radiation therapy improves survival in rectal small cell cancer: Analysis of Surveillance Epidemiology and End Results (SEER) data", "Modrek", 2015, doi="10.1186/s13014-015-0411-y")),
    "Outcomes: median OS 26 vs 8 months; multivariable HR 0.39 (95% CI 0.21-0.75), p=0.005; surgery HR 0.53 (0.26-1.08), p=0.08.",
], read=[("PMC full text", PMC + "PMC4464878")], tags=[REG])

# ================================================================== bladder
MOSE = E("Meta-analysis (Mose 2025)", "cystectomy-based vs radiotherapy-based treatment, non-metastatic small cell carcinoma of the bladder", [
    "Meta-analysis of reconstructed Kaplan-Meier curves; 12 retrospective cohorts, 1814 patients; no randomised study.",
    "Mose L, Maitre P, Eberz P, et al. Treatment approaches for non-metastatic small cell bladder cancer: a meta-analysis of reconstructed Kaplan-Meier curves. Clin Transl Radiat Oncol 2025 (volume and pages not read)."
    + sp(PL("Treatment approaches for non-metastatic small cell bladder cancer: a meta-analysis of reconstructed Kaplan-Meier curves", "Mose", 2025, doi="10.1016/j.ctro.2025.101032")),
    ("Outcomes (OS):", [
        "Cystectomy vs radiotherapy HR 1.04 (95% CI 0.90-1.20), p=0.6; pooled median 21.6 months (14.7-31.8) vs 25.9 (15.4-43.6).",
        "Local treatment with vs without chemotherapy HR 0.53 (0.39-0.73), p&lt;0.0001; median 30.9 vs 19.7 months; chemotherapy alone 19.2 months.",
    ]),
    "Conclusion: no difference between cystectomy and radiotherapy; adding chemotherapy to local treatment appears to improve survival.",
], read=[("PMC full text", PMC + "PMC12392672/")], tags=[META])

NCDB_BL = E("US National Cancer Database (Fischer-Valuck 2018)", "chemoradiotherapy vs cystectomy plus chemotherapy vs chemotherapy alone, small cell carcinoma of the bladder", [
    "Registry cohort 2004-2013; 856 patients; median follow-up 18.3 months.",
    "Fischer-Valuck BW, et al. Treatment patterns and survival outcomes for patients with small cell carcinoma of the bladder. Eur Urol Focus 2018;4(6):900-906."
    + sp(PL("Treatment Patterns and Survival Outcomes for Patients with Small Cell Carcinoma of the Bladder", "Fischer-Valuck", 2018)),
    "Outcomes: median OS 34.1 months (95% CI 22.5-45.8) with chemoradiotherapy (n=203), 32.4 (20.8-44.1) with cystectomy plus chemotherapy (n=201), p=0.42; 18.4 (15.2-21.5) with chemotherapy alone (n=225).",
], read=[("abstract (Washington University)", "https://profiles.wustl.edu/en/publications/treatment-patterns-and-survival-outcomes-for-patients-with-small-/")], tags=[REG, ABS])

LIANG = E("SEER (Liang 2023)", "radiotherapy vs none after bladder-sparing surgery, small cell carcinoma of the bladder", [
    "Registry cohort 2010-2015; 416 patients (150 irradiated).",
    "Liang F, Zhou F, Qian X, et al. Association between radiotherapy and prognosis in patients with small cell carcinoma of the bladder undergoing bladder-sparing surgery. Front Oncol 2023;13:1275796."
    + sp(PL("Association between radiotherapy and prognosis in patients with small cell carcinoma of the bladder undergoing bladder-sparing surgery", "Liang", 2023, doi="10.3389/fonc.2023.1275796")),
    "Outcomes: cancer-specific mortality HR 0.70 (95% CI 0.53-0.92), p=0.010, with radiotherapy; chemotherapy HR 0.48 (0.36-0.64). Radiotherapy plus chemotherapy was also better than chemotherapy alone after matching (p=0.00017).",
], read=[("PMC full text", PMC + "PMC10616522")], tags=[REG])

# ================================================================== head and neck
POINTER = E("US National Cancer Database (Pointer 2017)", "treatment by stage, small cell carcinoma of the head and neck", [
    "Registry cohort 2004-2012; 1042 patients (larynx 35%, nasal cavity and sinuses 30%).",
    "Pointer KB, Ko HC, Brower JV, et al. Small cell carcinoma of the head and neck: an analysis of the National Cancer Database. Oral Oncol 2017 (volume and pages not read)."
    + sp(PL("Small cell carcinoma of the head and neck: An analysis of the National Cancer Database", "Pointer", 2017, pmid=28559027)),
    "Outcomes: median OS 36.4 months for nasal cavity and sinuses, 17.9 for larynx and hypopharynx. No survival difference by treatment in stage I-II (p=0.78); in locally advanced disease adding surgery to chemoradiotherapy made no difference (p=0.46); in metastatic disease adding radiotherapy to chemotherapy did not improve survival (p=0.14).",
], read=[("abstract (theMednet)", "https://themednet.org/publications/small-cell-carcinoma-of-the-head-and-neck-an-analysis-of-the-national-cancer-database")], tags=[REG, ABS])

LIN = E("US National Cancer Database (Lin 2019)", "definitive radiotherapy vs none, small cell carcinoma of the larynx", [
    "Registry cohort 2004-2014; 47 early-stage, 133 locally advanced, 53 metastatic; 66% received chemoradiotherapy.",
    "Lin AJ, Gabani P, Fischer-Valuck B, et al. Patterns of care and survival outcomes for laryngeal small cell cancer. Head Neck 2019;41(3):722-729."
    + sp(PL("Patterns of care and survival outcomes for laryngeal small cell cancer", "Lin", 2019, pmid=30785231, doi="10.1002/hed.25430")),
    "Outcomes: 5-year OS 34%, 26% and 9%; locally advanced disease, median OS 20 months with definitive radiotherapy vs 7 without (p=0.04). Doses of 40 Gy or more were associated with better OS (p&lt;0.001).",
], read=[("abstract (Washington University)", "https://profiles.wustl.edu/en/publications/patterns-of-care-and-survival-outcomes-for-laryngeal-small-cell-c/")], tags=[REG, ABS])

ISSA = E("US National Cancer Database (Issa 2021)", "single vs combined modality treatment, sinonasal carcinoma with neuroendocrine differentiation", [
    "Registry cohort 2004-2014; 415 patients, 67.7% T4.",
    "Issa K, Ackall F, Jung SH, et al. Survival outcomes in sinonasal carcinoma with neuroendocrine differentiation: a NCDB analysis. Am J Otolaryngol 2021;42(2):102851."
    + sp(PL("Survival outcomes in sinonasal carcinoma with neuroendocrine differentiation: A NCDB analysis", "Issa", 2021, pmid=33385873, doi="10.1016/j.amjoto.2020.102851")),
    "Outcomes (OS vs one modality): two modalities HR 0.65, p=0.009; three modalities HR 0.49, p=0.005. Definitive chemoradiotherapy (p=0.01) and surgery with adjuvant chemoradiotherapy (p=0.002) were both associated with longer OS.",
], read=[("abstract (Duke)", "https://scholars.duke.edu/publication/1470948")], tags=[REG, ABS])

MATSU = E("Japan, 10 institutions (Matsuyama 2022)", "chemoradiotherapy vs other treatment, small cell carcinoma of the head and neck", [
    "Retrospective, 2006-2015; 39 patients (69% stage IV; chemoradiotherapy 27, other active treatment 8).",
    "Matsuyama H, Ueki Y, Okamoto I, et al. Head and neck small-cell carcinoma: a multicenter study of 39 cases from 10 institutions. Front Surg 2022;9:1049116."
    + sp(PL("Head and neck small-cell carcinoma: A multicenter study of 39 cases from 10 institutions", "Matsuyama", 2022, pmid=36451679, doi="10.3389/fsurg.2022.1049116")),
    "Outcomes: 1-year OS 77.6% with chemoradiotherapy vs 31.3% (p=0.003); all patients, median OS 14 months.",
], read=[("PMC full text", PMC + "PMC9701733")], tags=[RETRO])

# ================================================================== brain metastases and PCI
NAIDOO = E("National Cancer Registry of Ireland (Naidoo 2013)", "incidence of brain metastases, extrapulmonary small cell carcinoma", [
    "Registry cohort 1995-2007; 280 patients.",
    "Naidoo J, et al. Should patients with extrapulmonary small cell carcinoma receive prophylactic cranial irradiation? J Thorac Oncol 2013 (pages 1215-1221)."
    + sp(PL("Should patients with extrapulmonary small-cell carcinoma receive prophylactic cranial irradiation?", "Naidoo", 2013, pmid=23945390)),
    "Outcomes: brain metastases in 18 patients (6.4%).",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/23945390/")], tags=[REG, ABS])

MORGAN = E("Pittsburgh (Morgan 2019)", "brain metastases and PCI, small cell carcinoma of the bladder", [
    "Single-centre series of 44 patients, 6 of whom received PCI, with a pooled analysis of published series.",
    "Morgan TN, Turner RM II, Baptiste J, et al. Small cell bladder cancer: should we consider prophylactic cranial irradiation? Int Braz J Urol 2019;45(2):299-305."
    + sp(PL("Small cell bladder cancer: should we consider prophylactic cranial irradiation?", "Morgan", 2019, pmid=30521161, doi="10.1590/S1677-5538.IBJU.2018.0242")),
    "Outcomes: brain metastases in 4 of 44 patients (9%); pooled incidence 10.5% (95% CI 7.5-14.1%).",
    "Conclusion: a benefit of PCI is unproven in bladder primaries; further research is needed, mainly in extensive disease responding to chemotherapy.",
], read=[("PMC full text", PMC + "PMC6541124")], tags=[RETRO])

# ================================================================== anorectal, second session
AGEO = E("AGEO (France; Brieau 2015)", "surgery vs chemotherapy with or without radiotherapy, non-metastatic anorectal neuroendocrine carcinoma", [
    "Multicentre retrospective study; 24 patients (surgery 9, chemotherapy with or without radiotherapy 15). Twelve were irradiated: 40-50 Gy to the pelvis with a boost in 10, mean total 58 Gy.",
    "Brieau B, Lep&egrave;re C, Walter T, et al. Radiochemotherapy versus surgery in nonmetastatic anorectal neuroendocrine carcinoma: a multicenter study by the Association des Gastro-Ent&eacute;rologues Oncologues. Medicine 2015."
    + sp(PL("Radiochemotherapy Versus Surgery in Nonmetastatic Anorectal Neuroendocrine Carcinoma: A Multicenter Study by the Association des Gastro-Enterologues Oncologues", "Brieau", 2015, doi="10.1097/MD.0000000000001864")),
    "Outcomes (surgery vs conservative treatment): median OS 49.1 vs 39.2 months (p=0.42); median PFS 13.0 vs 13.2 months (p=0.75).",
    "Conclusion: conservative treatment gave a similar outcome to surgery and is a reasonable option; the numbers are very small.",
], read=[("PMC full text", PMC + "PMC4620767")], tags=[RETRO])

NCDB_RECT = E("US National Cancer Database (2024)", "neoadjuvant treatment vs none, radically resected rectal neuroendocrine neoplasms", [
    "Registry cohort 2004-2019; 1837 patients with radical resection, all grades; the figures below are the high-grade subgroup and its neoadjuvant comparison. Regimens and recurrence not recorded.",
    "When is neoadjuvant chemotherapy indicated in rectal neuroendocrine tumors? An analysis of the National Cancer Database. Tech Coloproctol 2024 (first author Gefen). " + PL("When is neoadjuvant chemotherapy indicated in rectal neuroendocrine tumors? An analysis of the National Cancer Database", "Gefen", 2024, pmid=38772962, doi="10.1007/s10151-024-02927-1") + ".",
    "Outcomes: high-grade tumours, mean OS 30.9 months with neoadjuvant chemotherapy vs 15.9 without (p=0.006); neoadjuvant chemotherapy with radiotherapy 37.9 months vs chemotherapy alone 25.9 (p=0.024).",
], read=[("article page (Springer)", "https://link.springer.com/article/10.1007/s10151-024-02927-1")], tags=[REG])

# ================================================================== systemic treatment
SENECA = E("SENECA (Italy; NCT03387592)", "FOLFIRI vs capecitabine-temozolomide (CAPTEM), second-line, neuroendocrine carcinoma", [
    "Randomised non-comparative phase II; 53 of 112 planned patients, stopped for futility at the interim analysis. Primary measure: disease control at 12 weeks. Median follow-up 22.6 months.",
    "Bongiovanni A, Liverani C, Foca F, et al. A randomized phase II trial of Captem or Folfiri as second-line therapy in neuroendocrine carcinomas. Eur J Cancer 2024;208:114129."
    + sp(PL("A randomized phase II trial of Captem or Folfiri as second-line therapy in neuroendocrine carcinomas", "Bongiovanni", 2024, pmid=39002347, doi="10.1016/j.ejca.2024.114129")),
    "Outcomes (FOLFIRI vs CAPTEM): 12-week disease control 39.1% vs 28.0%; 12-month OS 28.4% (95% CI 12.7-46.5) vs 32.4% (14.9-51.3).",
    "Toxicity (grade 3-4): neutropenia 18.5% with FOLFIRI; thrombocytopenia 8.0% with CAPTEM.",
], read=[("abstract (University of Bologna)", "https://cris.unibo.it/handle/11585/1035065")], tags=[RP2, ABS])

NET02 = E("NET-02 (UK, 14 sites; NCT03837977)", "liposomal irinotecan with fluorouracil and folinic acid vs docetaxel, second-line, extrapulmonary neuroendocrine carcinoma", [
    "Randomised non-comparative phase II; 58 patients (29 per arm). Primary endpoint: 6-month PFS rate.",
    "McNamara MG, et al. NET-02: a randomised, non-comparative, phase II trial of nal-IRI/5-FU or docetaxel as second-line therapy in patients with progressive poorly differentiated extra-pulmonary neuroendocrine carcinoma. eClinicalMedicine 2023;60:102015."
    + sp(PL("NET-02: a randomised, non-comparative, phase II trial of nal-IRI/5-FU or docetaxel as second-line therapy in patients with progressive poorly differentiated extra-pulmonary neuroendocrine carcinoma", "McNamara", 2023, pmid=37287870, doi="10.1016/j.eclinm.2023.102015")),
    "Outcomes (liposomal irinotecan arm vs docetaxel): 6-month PFS 29.6% (lower 95% limit 15.7%, endpoint met) vs 13.8% (4.9%, not met); median PFS 3 vs 2 months; median OS 6 months in both arms; response 11.1% vs 10.3%.",
    "Toxicity: grade 3 or worse adverse events 51.7% vs 55.2%.",
], read=[("PMC full text", PMC + "PMC10242623")], tags=[RP2])

BEVANEC = E("PRODIGE 41-BEVANEC (France; NCT02820857)", "bevacizumab plus FOLFIRI vs FOLFIRI, after platinum-etoposide, neuroendocrine carcinoma", [
    "Randomised non-comparative phase II, September 2017 - February 2022; 133 randomised, 126 in the modified intention-to-treat population (59 vs 67). Primary endpoint: 6-month OS. Median follow-up 25.7 months.",
    "Walter T, et al. Bevacizumab plus FOLFIRI after failure of platinum-etoposide first-line chemotherapy in patients with advanced neuroendocrine carcinoma (PRODIGE 41-BEVANEC): a randomised, multicentre, non-comparative, open-label, phase 2 trial. Lancet Oncol 2023."
    + sp(PL("Bevacizumab plus FOLFIRI after failure of platinum-etoposide first-line chemotherapy in patients with advanced neuroendocrine carcinoma (PRODIGE 41-BEVANEC): a randomised, multicentre, non-comparative, open-label, phase 2 trial", "Walter", 2023, doi="10.1016/S1470-2045(23)00001-3")),
    "Outcomes (with vs without bevacizumab): 6-month OS 53% (80% CI 43-61) vs 60% (51-68); median OS 6.6 months (95% CI 4.5-9.9) vs 8.9 (5.7-10.6); median PFS 3.7 vs 3.5 months; response 25% vs 18%.",
    "Toxicity: grade 3 or worse treatment-related events 44% vs 21%.",
    "Conclusion: bevacizumab did not seem to add to FOLFIRI; the investigators regard FOLFIRI as a possible second-line standard.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2023/02-february/second-line-bevacizumab-plus-folfiri-for-advanced-gastroenteropancreatic-neuroendocrine-carcinoma/")], tags=[RP2, "Journal report read; paper not read"])

NICENEC = E("NICE-NEC (Spain; NCT03980925)", "nivolumab with platinum-etoposide, first-line, grade 3 neuroendocrine neoplasms of digestive or unknown origin", [
    "Single-arm phase II, 2019-2021; 37 patients (12 with grade 3 tumours, 25 with carcinoma). Primary endpoint: 12-month OS (target 72%).",
    "Riesco-Martinez MC, et al. Nivolumab plus platinum-doublet chemotherapy in treatment-naive patients with advanced grade 3 neuroendocrine neoplasms of gastroenteropancreatic or unknown origin: the multicenter phase 2 NICE-NEC trial (GETNE-T1913). Nat Commun 2024;15:6753. " + PL("NICE-NEC", "Riesco-Martinez", 2024, pmid=39117670, doi="10.1038/s41467-024-50969-8") + ".",
    "Outcomes: 12-month OS 54.1% (95% CI 40.2-72.8), below the target; median OS 13.9 and PFS 5.7 months; response 56.8%.",
], read=[("abstract (DOAJ)", "https://doaj.org/article/6981a3198f934da4bebd41d0dfe4b108")], tags=[SA2, ABS])

DLL3 = E("Obrixtamig (DLL3 x CD3 T-cell engager)", "extrapulmonary neuroendocrine carcinoma, monotherapy after platinum and with first-line chemotherapy", [
    "Phase I monotherapy (NCT04429087; ASCO 2025), 60 patients: response 22% (95% CI 13-34); 40% (25-58) with high and 3% (1-17) with low DLL3 expression; cytokine release syndrome 65%, very few high-grade.",
    "DAREON-7 (NCT06132113; phase Ib; NANETS 2026), with first-line platinum-etoposide, 44 patients: response 77.3% (DLL3-high 87.5%, DLL3-low 65.0%); median PFS 7.7 months, immature, at a median follow-up of 11.6 months; cytokine release syndrome all grade 1-2.",
    "Not randomised. The phase III DAREON-NEC-1 (NCT07544654; obrixtamig plus carboplatin-etoposide vs carboplatin-etoposide, DLL3-positive disease) was recruiting in September 2026.",
], read=[("monotherapy (OncLive)", "https://www.onclive.com/view/obrixtamig-leverages-dll3-targeting-to-offer-a-potential-treatment-option-in-extrapulmonary-neuroendocrine-carcinoma"),
         ("DAREON-7 (Targeted Oncology)", "https://www.targetedonc.com/view/obrixtamig-shows-activity-in-first-line-epnec-regardless-of-dll3-expression-level-nanets"),
         ("DAREON-NEC-1 (Cancer Council Victoria)", "https://trials.cancervic.org.au/details/vctl_nct07544654")], tags=["Phase I", CONG])

# ================================================================== guidelines, extrapulmonary NEC
_CHI = GR("ChiSCEC 2023", "Surgery versus radiotherapy for limited-stage small cell esophageal carcinoma: a multicenter, retrospective, cohort study in China (ChiSCEC)", "Zhu", 2023, doi="10.1097/JS9.0000000000000912")
_MEN = GR("Meng 2013", "Radiotherapy and chemotherapy are associated with improved outcomes over surgery and chemotherapy in the management of limited-stage small cell esophageal carcinoma", "Meng", 2013, doi="10.1016/j.radonc.2013.01.008")
_BRI = GR("Brieau 2015", "Radiochemotherapy Versus Surgery in Nonmetastatic Anorectal Neuroendocrine Carcinoma: A Multicenter Study by the Association des Gastro-Enterologues Oncologues", "Brieau", 2015, doi="10.1097/MD.0000000000001864")
_PTR = GR("Pointer 2017", "Small cell carcinoma of the head and neck: An analysis of the National Cancer Database", "Pointer", 2017, pmid=28559027)
_LIN = GR("Lin 2019", "Patterns of care and survival outcomes for laryngeal small cell cancer", "Lin", 2019, pmid=30785231, doi="10.1002/hed.25430")
_ISS = GR("Issa 2021", "Survival outcomes in sinonasal carcinoma with neuroendocrine differentiation: A NCDB analysis", "Issa", 2021, pmid=33385873, doi="10.1016/j.amjoto.2020.102851")
_MOS = GR("Mose 2025", "Treatment approaches for non-metastatic small cell bladder cancer: a meta-analysis of reconstructed Kaplan-Meier curves", "Mose", 2025, doi="10.1016/j.ctro.2025.101032")
_MOR = GR("Morgan 2019", "Small cell bladder cancer: should we consider prophylactic cranial irradiation?", "Morgan", 2019, pmid=30521161, doi="10.1590/S1677-5538.IBJU.2018.0242")
_TOP = GR("TOPIC-NEC 2022", "Effectiveness of Etoposide and Cisplatin vs Irinotecan and Cisplatin Therapy for Patients With Advanced Neuroendocrine Carcinoma of the Digestive System: The TOPIC-NEC Phase 3 Randomized Clinical Trial", "Morizane", 2022, pmid=35980649, doi="10.1001/jamaoncol.2022.3395")

GUIDE_RT = G("after:Official_guidelines", "Current guidelines: radiotherapy in extrapulmonary neuroendocrine carcinoma (ENETS 2023, NANETS 2023, ESMO 2024 and 2025, EAU 2026)", [
    ("Oesophagus and anus (ENETS 2023):", "initial chemoradiation is suggested for localised disease. The grade 4B is printed once, for the whole recommendation box on localised disease." + refs(_CHI, _MEN, _BRI), "4B"),
    ("Rectum (ENETS 2023):", "the benefit of chemoradiation for resectable disease is uncertain; elsewhere the paper says it may give long-term local control in anorectal disease." + refs(_BRI, GR("Dasari 2022", "Survival According to Primary Tumor Location, Stage, and Treatment Patterns in Locoregional Gastroenteropancreatic High-grade Neuroendocrine Carcinomas", "Dasari", 2022, doi="10.1093/oncolo/oyab039")), "4B"),
    ("Localised digestive and gynaecological disease (NANETS 2023):", "four to six cycles of platinum-etoposide with radiation included at some point; capecitabine is acceptable as the sensitiser for consolidation chemoradiation; adjuvant chemoradiation after resection with positive margins. No consensus on adjuvant chemoradiation after a margin-negative resection, nor on the role of surgery. The text notes that definitive chemoradiation may compare favourably with surgery for oesophageal and rectal primaries.", "expert consensus"),
    ("Head and neck (ESMO 2024):", "combining radiotherapy with chemotherapy is recommended [IV, A]; with isolated nodal metastases and no other metastatic site, radiotherapy may be discussed after chemotherapy [IV, B]." + refs(_PTR, _LIN), "IV, A; IV, B"),
    ("Sinonasal (ESMO-EURACAN 2025):", "after induction chemotherapy for high-grade tumours, definitive chemoradiotherapy for responders, surgery or chemoradiotherapy for stable or progressive disease [III, B]; response to be assessed after two cycles at the latest [IV, A]; postoperative radiotherapy for high-grade or poorly differentiated tumours [IV, A], with platinum considered [IV, C]; intensity-modulated radiotherapy as standard [IV, A]." + refs(_ISS), "III, B to IV, C"),
    ("Genitourinary, gynaecological and unknown primary (ESMO 2024):", "radiotherapy with chemotherapy could be discussed as definitive, neoadjuvant or adjuvant treatment. For the cervix see also " + wiki("Cervix", "Cervix") + ".", "V, C"),
    ("Bladder (CAGMO, Canada, 2013):", "limited disease: 60 Gy in 30 fractions starting with cycle 1-2 of four to six cycles of platinum-etoposide, or four cycles of neoadjuvant cisplatin-etoposide followed by cystectomy (each Level 3, Grade C)." + refs(_MOS), "Level 3, Grade C"),
    ("Prophylactic cranial irradiation:", "not recommended by NANETS 2023; the EAU 2026 guideline carries the EAU-ESMO consensus statement that muscle-invasive small cell bladder cancer should not receive preventive brain irradiation; the older CAGMO 2013 statement was that it may be considered and discussed (Level 4, Grade C). ENETS 2023 and the parts read of ESMO 2024 do not address it. Brain imaging only for symptoms (ENETS); not routine without symptoms (NANETS)." + refs(_MOR, GR("Naidoo 2013", "Should patients with extrapulmonary small-cell carcinoma receive prophylactic cranial irradiation?", "Naidoo", 2013, pmid=23945390)), ""),
    ("Radioligand therapy (PRRT):", "generally not recommended in neuroendocrine carcinoma (ENETS, with surgery of metastatic disease, grade 5D); no supporting data (NANETS).", "5D"),
],
    "ENETS: Sorbye H, et al. European Neuroendocrine Tumor Society (ENETS) 2023 guidance paper for digestive neuroendocrine carcinoma. J Neuroendocrinol 2023;35(3):e13249. " + a("https://doi.org/10.1111/jne.13249", "doi:10.1111/jne.13249")
    + ". Read at: " + a("https://uu.diva-portal.org/smash/get/diva2:1759116/FULLTEXT01.pdf", "full text (Uppsala University)") + ".<br>"
    "NANETS: Eads JR, Halfdanarson TR, Asmis T, et al. Expert consensus practice recommendations of the North American Neuroendocrine Tumor Society for the management of high grade gastroenteropancreatic and gynecologic neuroendocrine neoplasms. Endocr Relat Cancer 2023;30(8). " + a("https://doi.org/10.1530/ERC-22-0206", "doi:10.1530/ERC-22-0206")
    + ". Read at: " + a(PMC + "PMC10388681/", "full text (PMC)") + ".<br>"
    "ESMO 2024: Hadoux J, Lamarca A, Grande E, et al. Neuroendocrine neoplasms of head and neck, genitourinary and gynaecological systems, unknown primaries, parathyroid carcinomas and intrathyroid thymic neoplasms. ESMO Open 2024;9(10):103664. " + a("https://doi.org/10.1016/j.esmoop.2024.103664", "doi:10.1016/j.esmoop.2024.103664")
    + ". Read at: " + a(PMC + "PMC11549527", "full text (PMC)") + ".<br>"
    "ESMO-EURACAN 2025: Resteghini C, Baujat B, Bossi P, et al. Sinonasal malignancy: ESMO-EURACAN Clinical Practice Guideline. ESMO Open 2025;10(2):104121. " + a("https://doi.org/10.1016/j.esmoop.2024.104121", "doi:10.1016/j.esmoop.2024.104121")
    + ". Read at: " + a(PMC + "PMC11889493/", "full text (PMC)") + ".<br>"
    "EAU: Guidelines on Muscle-invasive and Metastatic Bladder Cancer 2026. Read at: " + a("https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Muscle-invasive-and-Metastatic-Bladder-Cancer-2026_2026-03-12-154326_cgak.pdf", "PDF (EAU), first part") + ".<br>"
    "CAGMO: Moretto P, et al. Management of small cell carcinoma of the bladder: consensus guidelines from CAGMO. Can Urol Assoc J 2013. " + a("https://doi.org/10.5489/cuaj.220", "doi:10.5489/cuaj.220")
    + ". Read at: " + a(PMC + "PMC3650822", "full text (PMC)") + ".")

GUIDE_SYS = G("after:Official_guidelines", "Current guidelines: surgery and systemic treatment (ENETS 2023, NANETS 2023, ESMO 2020 and 2024, EAU 2026)", [
    ("Surgery:", "consider resection of localised resectable digestive disease in fit patients, after FDG PET-CT (ENETS, 4B); upfront surgery is contraindicated in advanced disease (ESMO 2020 [IV, A]); no debulking of metastatic disease (NANETS consensus).", ""),
    ("Perioperative:", "neoadjuvant chemotherapy is an option (ENETS, 4B; ESMO 2024 for unknown, genitourinary and gynaecological primaries [V, C]); four to six cycles of adjuvant platinum-etoposide may be considered (ENETS, 4B; ESMO 2020 [V, C]; ESMO 2024, four cycles [V, B]). Bladder: the EAU text notes better survival and less non-organ-confined disease after neoadjuvant cisplatin-etoposide in neuroendocrine tumours.", ""),
    ("First line:", "platinum-etoposide (ENETS, 2bB; ESMO 2020 [III, A]; ESMO 2024 [IV, A]); irinotecan-cisplatin is an alternative (ENETS, 2bB; NANETS consensus). NANETS: immunotherapy should not be added at this time." + refs(_TOP), ""),
    ("Second line:", "FOLFIRI or FOLFOX (ESMO 2024 [V, B]; ESMO 2020 [IV, B], which also lists capecitabine-temozolomide with or without bevacizumab).", ""),
],
    "ESMO 2020: Pavel M, et al. Gastroenteropancreatic neuroendocrine neoplasms: ESMO Clinical Practice Guidelines. Ann Oncol 2020. " + a("https://doi.org/10.1016/j.annonc.2020.03.304", "doi:10.1016/j.annonc.2020.03.304")
    + ". Read at: " + a("https://repub.eur.nl/pub/127609/Repub_127609.pdf", "full text (Erasmus University)") + ". It has no recommendation on external beam radiotherapy for neuroendocrine carcinoma. EAU: " + a("https://uroweb.org/guidelines/muscle-invasive-and-metastatic-bladder-cancer/chapter/disease-management", "disease management chapter") + ". Other sources as in the box above.")

# ================================================================== LCNEC
LC = "NSCLC/LCNEC"
LO = E("US National Cancer Database (Lo 2020)", "surgery vs SBRT, early-stage LCNEC", [
    "Registry cohort 2004-2015; 3209 patients (surgery 2971, SBRT 238); 238 propensity-matched pairs.",
    "Lo H, Abel S, Finley G, et al. Surgical resection versus stereotactic body radiation therapy in early stage bronchopulmonary large cell neuroendocrine carcinoma. Thorac Cancer 2020;11(2):305-310."
    + sp(PL("Surgical resection versus stereotactic body radiation therapy in early stage bronchopulmonary large cell neuroendocrine carcinoma", "Lo", 2020, doi="10.1111/1759-7714.13260")),
    "Outcomes (matched, surgery vs SBRT): median overall survival (OS) 57.2 vs 34.6 months; 5-year 48% vs 25%. Multivariable HR for SBRT 1.61 (95% CI 1.36-1.92), p&lt;0.0001.",
    "Conclusion: survival was longer after resection; SBRT is an alternative for patients who are not surgical candidates. Fitness for surgery is likely to confound the comparison.",
], read=[("PMC full text", PMC + "PMC6997021/"), ("abstract (DOAJ)", "https://doaj.org/article/bfffdb41b6184452b1e06070bb764329")], tags=[REG])

WEGNER = E("US National Cancer Database (Wegner 2020)", "SBRT vs conventionally fractionated radiotherapy, early-stage LCNEC", [
    "Registry cohort 2004-2015; 754 patients (SBRT 238, conventional 516); 203 matched pairs.",
    "Wegner RE, Abel S, Colonias A. Stereotactic ablative body radiotherapy versus conventionally fractionated radiotherapy for early stage large cell neuroendocrine carcinoma of the lung. Lung Cancer Manag 2020;9(3):LMT32."
    + sp(PL("Stereotactic ablative body radiotherapy versus conventionally fractionated radiotherapy for early stage large cell neuroendocrine carcinoma of the lung", "Wegner", 2020, doi="10.2217/lmt-2020-0004")),
    "Outcomes: matched median OS 34.7 vs 23.7 months (p=0.02); conventional vs SBRT HR 1.21 (95% CI 1.00-1.46), p=0.046.",
    "Conclusion: SBRT was associated with longer survival.",
], read=[("PMC full text", PMC + "PMC7399604")], tags=[REG])

LIMON = E("US National Cancer Database (Limonnik 2020)", "chemoradiotherapy vs chemotherapy alone, stage III LCNEC", [
    "Registry cohort 2004-2015; 5797 patients (chemoradiotherapy 3153, chemotherapy alone 2644).",
    "Limonnik V, Abel S, Finley GG, et al. Factors associated with treatment receipt and overall survival for patients with locally advanced large cell neuroendocrine carcinoma of the lung: a National Cancer Database analysis. Lung Cancer 2020 (volume and pages not read)."
    + sp(PL("Factors associated with treatment receipt and overall survival for patients with locally advanced large cell neuroendocrine carcinoma of the lung: A National Cancer Database analysis", "Limonnik", 2020, pmid=33126090)),
    "Outcomes: median OS 16.1 months (95% CI 15.4-16.9) with chemoradiotherapy vs 11.9 (11.3-12.6), p&lt;0.0001; 1-, 3- and 5-year OS 60%, 27% and 18% vs 50%, 20% and 13%.",
    "Conclusion: chemoradiotherapy independently predicted longer survival.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/33126090/")], tags=[REG, ABS])

MAY = E("SEER (May 2021)", "surgery, radiotherapy, both or neither, stage I-III LCNEC", [
    "Registry cohort 2004-2013; 1523 patients (stage I 748, II 177, III 598).",
    "May MS, Kinslow CJ, Adams C, et al. Outcomes for localized treatment of large cell neuroendocrine carcinoma of the lung in the United States. Transl Lung Cancer Res 2021;10(1):71-79."
    + sp(PL("Outcomes for localized treatment of large cell neuroendocrine carcinoma of the lung in the United States", "May", 2021, doi="10.21037/tlcr-20-374")),
    "Outcomes (OS, radiotherapy alone vs no local treatment; figures from the table): stage I HR 0.39 (95% CI 0.23-0.66), stage II 0.51 (0.20-1.27), stage III 0.49 (0.39-0.61).",
    "Conclusion: non-metastatic LCNEC may be treated as other non-small cell lung cancer with respect to radiotherapy; prospective studies are needed.",
], read=[("PMC full text", PMC + "PMC7867769")], tags=[REG])

JIANG = E("SEER (Jiang 2019)", "radiotherapy vs none by stage and surgery, stage I-III LCNEC", [
    "Registry cohort 2000-2013; 1619 patients.",
    "Jiang Y, Lei C, Zhang X, et al. Double-edged role of radiotherapy in patients with pulmonary large-cell neuroendocrine carcinoma. J Cancer 2019;10:6422."
    + sp(PL("Double-edged role of radiotherapy in patients with pulmonary large-cell neuroendocrine carcinoma", "Jiang", 2019, doi="10.7150/jca.32446")),
    "Outcomes: radiotherapy was associated with longer OS in stage III (p&lt;0.001), not in stage I (p=0.719) or II (p=0.136); all stages, multivariable HR 0.77 (95% CI 0.64-0.92), p=0.004.",
    "Conclusion: radiotherapy improves survival in stage III; the authors do not recommend it after surgery, where survival may be worse. Not randomised, so confounding by indication is possible.",
], read=[("PMC full text", PMC + "PMC6856741/")], tags=[REG])

RIEBER = E("Heidelberg (Rieber 2015)", "multimodal treatment and brain metastases, LCNEC", [
    "Retrospective, 2001-2014; 70 patients, median follow-up 23 months. Thoracic radiotherapy for N2 disease or R1-2 resection (50-60 Gy) or as definitive chemoradiotherapy (66.0-70.5 Gy); PCI (30 Gy in 15 fractions) in 3.",
    "Rieber J, Schmitt J, Warth A, et al. Outcome and prognostic factors of multimodal therapy for pulmonary large-cell neuroendocrine carcinomas. Eur J Med Res 2015."
    + sp(PL("Outcome and prognostic factors of multimodal therapy for pulmonary large-cell neuroendocrine carcinomas", "Rieber", 2015, doi="10.1186/s40001-015-0158-9")),
    "Outcomes: OS 74% at 2 and 43% at 5 years; brain metastases in 17 patients (25%). After incomplete resection with postoperative radiotherapy, OS was 50% and 30%, not different from the rest (p=0.89).",
    "Conclusion: radiotherapy along non-small cell guidelines appears reasonable; PCI should not be a standard component.",
], read=[("PMC full text", PMC + "PMC4536693/")], tags=[RETRO])

ZHAO = E("Zhao 2018", "outcome and brain recurrence, LCNEC", [
    "Retrospective; 87 patients (stage I 24, II 14, III 23, IV 26), 52 treated with curative intent.",
    "Zhao Y, Castonguay M, Wilke D, et al. Treatment outcomes and incidence of brain metastases in pulmonary large cell neuroendocrine carcinoma. Curr Probl Cancer;43(1):54-65."
    + sp(PL("Treatment outcomes and incidence of brain metastases in pulmonary large cell neuroendocrine carcinoma", "Zhao", 2018, pmid=30107896, doi="10.1016/j.currproblcancer.2018.05.006")),
    "Outcomes (curative intent): OS 48.4% at 2 and 25.5% at 5 years; relapse in 38 of 52 (73%); cumulative incidence of brain recurrence 21.4% at 1 and 41.3% at 2 years.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/30107896/")], tags=[RETRO, ABS])

YONSEI = E("Yonsei (2021)", "brain metastases after resection without PCI, LCNEC vs small cell carcinoma", [
    "Retrospective, 2005-2018; 39 patients with resected stage I-III LCNEC, none given PCI, and 108 with small cell carcinoma.",
    "Clinical features and treatment outcomes of resected large cell neuroendocrine carcinoma of the lung. Radiat Oncol J 2021 (first author Moon)." + sp(PL("Clinical features and treatment outcomes of resected large cell neuroendocrine carcinoma of the lung", "Moon", 2021, pmid=34986550, doi="10.3857/roj.2021.00423")),
    "Outcomes: brain metastases 15% vs 24.1%; LCNEC by stage I, II, III: 6%, 23%, 25%.",
    "Conclusion: early PCI did not appear necessary in LCNEC.",
], read=[("PMC full text", PMC + "PMC8743456")], tags=[RETRO])

PRELAJ = E("Prelaj 2017", "consolidative thoracic radiotherapy and PCI after cisplatin-etoposide, advanced LCNEC", [
    "Retrospective; 28 patients with LCNEC (stage III 10, IV 18) and 44 with extensive small cell carcinoma.",
    "Prelaj A, Rebuzzi SE, Del Bene G, et al. ERJ Open Res 2017;3(1):00128-2016. " + a("https://doi.org/10.1183/23120541.00128-2016", "doi:10.1183/23120541.00128-2016") + ".",
    "Outcomes (LCNEC): median OS 28.3 months with thoracic radiotherapy vs 5 without (p=0.004); 33.4 with PCI vs 8.6 (p=0.05). Very small, non-randomised comparison open to selection bias.",
], read=[("PMC full text", PMC + "PMC5370316")], tags=[RETRO])

CHEN = E("Meta-analysis (Chen 2021)", "adjuvant chemotherapy vs surgery alone, and small cell vs non-small cell regimens in advanced LCNEC", [
    "Meta-analysis of non-randomised studies. The paper gives two totals (16 reports with 5916 patients in the abstract, 15 with 6457 in the results).",
    "Chen H, Ishihara M, Horita N, et al. Effect of adjuvant and palliative chemotherapy in large cell neuroendocrine carcinoma of the lung: a systematic review and meta-analysis. Cancers 2021;13(23):5948."
    + sp(PL("Effect of Adjuvant and Palliative Chemotherapy in Large Cell Neuroendocrine Carcinoma of the Lung: A Systematic Review and Meta-Analysis", "Chen", 2021, pmid=34885057, doi="10.3390/cancers13235948")),
    "Adjuvant chemotherapy, 5-year mortality: OR 0.73 (95% CI 0.59-0.89), p=0.002 in the abstract; 0.65 (0.53-0.80) in the results. Not significant in stage IA (0.88, 0.71-1.08); stage IB 0.49 (0.32-0.73).",
    "Advanced disease, small cell vs non-small cell regimen: mortality OR 0.52 (0.11-2.38) at 1 year and 0.32 (0.11-0.89), p=0.03, at 2 years.",
], read=[("PMC full text", PMC + "PMC8657002")], tags=[META, "Non-randomised studies"])

DERKS = E("Netherlands (Derks 2017)", "gemcitabine- or taxane-based vs pemetrexed-based vs etoposide-based platinum chemotherapy, advanced LCNEC", [
    "Retrospective cohort with panel-consensus pathology; 128 patients (60, 20 and 48).",
    "Derks JL, van Suylen RJ, Thunnissen E, et al. Chemotherapy for pulmonary large cell neuroendocrine carcinomas: does the regimen matter? Eur Respir J 2017;49:1601838."
    + sp(PL("Chemotherapy for pulmonary large cell neuroendocrine carcinomas: does the regimen matter?", "Derks", 2017, doi="10.1183/13993003.01838-2016")),
    "Outcomes: median OS 8.5 months (95% CI 7.0-9.9), 5.9 (5.0-6.9) and 6.7 (5.0-8.5); vs the first group, HR 2.51 (1.39-4.52) for pemetrexed and 1.66 (1.08-2.56), p=0.020, for etoposide.",
    ("Molecular subtypes (same group, ESMO 2017, abstract 431O):", [
        "RB1 mutated in 37 of 79 sequenced tumours (47%), mutually exclusive with STK11 mutations.",
        "RB1 wild type: gemcitabine- or taxane-based treatment 9.6 vs etoposide-based 5.8 months (p=0.026; 15 vs 13 patients). RB1 mutated: no difference between regimens.",
    ]),
    "Conclusion: the authors ask for a randomised trial. This finding and the 2021 meta-analysis point in opposite directions.",
], read=[("full text (Erasmus University)", "https://repub.eur.nl/pub/100347/REPUB_100347-OA.pdf"), ("congress report (ESMO)", "https://www.esmo.org/oncology-news/archive/improved-survival-demonstrated-with-nsclc-chemotherapy-in-pulmonary-large-cell-neuroendocrine-carcinoma-with-rb1-wild-type")], tags=[RETRO])

MEROLA = E("Systematic review of prospective trials (Merola 2026)", "first-line treatment, metastatic LCNEC", [
    "Four prospective non-randomised trials, 125 patients with confirmed LCNEC; no randomised trial found.",
    "Merola E, Dore MP, Fanciulli G. Interventional clinical trials in metastatic pulmonary large-cell neuroendocrine carcinoma: a systematic review of prospective, interventional trials. Cancers 2026;18(6):964."
    + sp(PL("Interventional Clinical Trials in Metastatic Pulmonary Large-Cell Neuroendocrine Carcinoma: A Systematic Review of Prospective, Interventional Trials", "Merola", 2026, doi="10.3390/cancers18060964")),
    ("Trials (response; median PFS; median OS):", [
        "GFPC 0302, cisplatin-etoposide (29 patients with LCNEC): 34%; 5.0; 8.0 months.",
        "Niho, irinotecan-cisplatin (30): 46.7%; 5.8; 12.6 months.",
        "Christopoulos, everolimus with carboplatin-paclitaxel (49): 45%; 4.4; 9.9 months.",
        "LANCE, carboplatin-etoposide with (10) or without (7) atezolizumab, not randomised: 50.0% vs 42.9%; OS not reached vs 8.2 months.",
    ]),
], read=[("PMC full text", PMC + "PMC13024530/")], tags=["Systematic review", "Non-randomised trials"])

# ================================================================== SCLC gaps
CC009 = E("NRG Oncology CC009 (42 US and Canadian centres; NCT04804644)", "SRS vs hippocampal-avoidance WBRT (30 Gy in 10 fractions) with memantine, SCLC brain metastases", [
    "Randomised phase III, February 2021 - June 2026; 151 randomised (75 vs 76). Largest metastasis up to 4 cm, total volume up to 30 cm3; median 2 metastases (up to 26). Primary endpoint: time to neurocognitive failure. Median follow-up of survivors 9.5 months.",
    "Rusthoven CG, et al. ASTRO 2026, abstract LBA-02; no journal publication found.",
    ("Outcomes (SRS vs hippocampal-avoidance WBRT):", [
        "Neurocognitive failure at 6 months 61.7% vs 59.2% (p=0.66); adjusted HR 0.83 (95% CI 0.53-1.28), p=0.39. Primary endpoint not met.",
        "Median overall survival (secondary) 17.4 vs 8.6 months, p=0.03; 1-year 58.9% vs 40.8%. The two reports give different adjusted figures: HR 0.60 (0.39-0.91), p=0.016 (ASTRO) and HR 0.52, p=0.0034 (ASCO Post).",
        "Intracranial failure at 12 months 27.9% vs 12.6% (p=0.0034); not significant after adjustment (HR 1.16, p=0.63). Local failure at 1 year 15.3% vs 12.6%.",
    ]),
    "Toxicity: grade 3-4 treatment-related events 8.7% vs 14.9% (p=0.26).",
    "Conclusion: SRS is a treatment option for selected patients; it did not preserve cognition better, and the survival difference needs longer follow-up. Full entry: " + wiki("Palliation/Brain_Metastases/SRS", "SRS page") + ".",
], read=[("congress report (ASTRO)", "https://www.astro.org/meetings-and-education/micro-sites/2026/annual-meeting/daily-news/tuesday/abstract-lba-02"),
         ("congress report (ASCO Post)", "https://ascopost.com/articles/2026/11-november/phase-iii-trial-supports-stereotactic-radiosurgery-as-treatment-option-for-brain-metastases-from-sclc/")], tags=[CONG, "Early results only"])

IMFORTE = E("IMforte (international; NCT05091567)", "maintenance lurbinectedin plus atezolizumab vs atezolizumab, extensive-stage SCLC without progression after atezolizumab-carboplatin-etoposide", [
    "Randomised open-label phase III; 660 enrolled in induction, 483 randomised (242 vs 241), May 2022 - April 2024. Primary endpoints: progression-free and overall survival, both counted from randomisation to maintenance. Stratified by earlier PCI among other factors. Median follow-up 15 months.",
    "Lancet 2025;405(10495):2129-2143." + sp(PL("Efficacy and safety of first-line maintenance therapy with lurbinectedin plus atezolizumab in extensive-stage small-cell lung cancer (IMforte): a randomised, multicentre, open-label, phase 3 trial", "Paz-Ares", 2025, pmid=40473449, doi="10.1016/S0140-6736(25)01011-6")),
    "Outcomes: median overall survival 13.2 vs 10.6 months, HR 0.73 (95% CI 0.57-0.95), p=0.017; median progression-free survival 5.4 vs 2.1 months, HR 0.54 (0.43-0.67), p&lt;0.0001.",
    "Toxicity: grade 3-4 adverse events 38% vs 22%; grade 5 5% vs 3%.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/40473449/"), ("report (ASCO Post)", "https://ascopost.com/articles/2025/06-june/maintenance-therapy-with-lurbinectedin-plus-atezolizumab-improves-survival-outcomes-in-extensive-stage-small-cell-lung-cancer/")], tags=[ABS])

D305 = E("DeLLphi-305 (international; NCT06211036)", "maintenance tarlatamab plus durvalumab vs durvalumab, extensive-stage SCLC after first-line chemo-immunotherapy", [
    "Randomised open-label phase III; 563 patients (282 vs 281). Primary endpoint: overall survival, met at a pre-specified interim analysis. Median follow-up 13.9 months in one report, about 16 in another.",
    "Sands J, et al. ESMO Congress 2026, abstract LBA3; N Engl J Med 2026. " + a("https://doi.org/10.1056/NEJMoa2609482", "doi:10.1056/NEJMoa2609482") + ".",
    "Outcomes: median overall survival 21.1 vs 12.7 months, HR 0.42 (95% CI 0.32-0.54), p&lt;0.001; median progression-free survival 7.4 vs 1.9 months, HR 0.34 (0.28-0.42), p&lt;0.001.",
    "Toxicity: grade 3 or worse treatment-related events 21% vs 11%; cytokine release syndrome 50% (one grade 3).",
    "The reports read do not say how many patients had thoracic RT or PCI.",
], read=[("congress report (Oncology News Central)", "https://www.oncologynewscentral.com/lung-cancer/tarlatamab-durvalumab-improves-os-pfs-sclc-dellphi-305"),
         ("news release (Dana-Farber)", "https://www.dana-farber.org/newsroom/news-releases/2026/immunotherapy-combo-extends-survival-for-patients-with-aggressive-small-cell-lung-cancer-based-on-trial-results-presented-by-dana-farber-at-esmo-congress-2026"),
         ("congress report (Targeted Oncology)", "https://www.targetedonc.com/view/tarlatamab-durvalumab-dellphi-305-new-standard-es-sclc")], tags=[CONG])

D304 = E("DeLLphi-304 (international)", "tarlatamab vs topotecan, lurbinectedin or amrubicin, SCLC progressing after platinum-based chemotherapy", [
    "Randomised phase III; 509 patients (254 vs 255). Primary report: N Engl J Med 2025;393(4):349-361; update at ESMO 2026, abstract 3808O (median follow-up about 23 months).",
    "Outcomes (update): median overall survival 13.6 vs 8.4 months, HR 0.62 (95% CI 0.51-0.76); median progression-free survival 4.2 vs 3.2 months, HR 0.69 (0.57-0.84).",
    "Toxicity: grade 3 or worse treatment-related events 27.8% vs 62.7%.",
], read=[("congress report (OncLive)", "https://www.onclive.com/view/extended-dellphi-304-follow-up-durable-survival-tarlatamab-previously-treated-sclc")], tags=[CONG])

CTRT = E("Two meta-analyses in the immunotherapy era (Wrobel 2026; Canaslan 2026)", "consolidative thoracic RT vs none with first-line chemo-immunotherapy, extensive-stage SCLC", [
    "Almost entirely retrospective evidence; neither pooled a randomised trial.",
    "Wr&oacute;bel D, Wojewoda B, Zi&oacute;&#322;ek W, et al. Consolidative thoracic radiotherapy in the immunotherapy era for extensive-stage small cell lung cancer: a systematic review and meta-analysis with emphasis on brain and liver metastases. Radiother Oncol 2026;216:111328."
    + sp(PL("Consolidative thoracic radiotherapy in the immunotherapy era for extensive-stage small cell lung cancer: a systematic review and meta-analysis with emphasis on brain and liver metastases", "Wrobel", 2026, doi="10.1016/j.radonc.2025.111328")),
    "Canaslan K, Kahraman EG, &Ouml;ztop &#304;, G&uuml;ven DC. Consolidative thoracic radiotherapy following first-line chemo-immunotherapy in extensive-stage small-cell lung cancer: a systematic review and meta-analysis. Ther Adv Med Oncol 2026."
    + sp(PL("Consolidative thoracic radiotherapy following first-line chemo-immunotherapy in extensive-stage small-cell lung cancer: A systematic review and meta-analysis", "Canaslan", 2026, doi="10.1177/17588359261477612")),
    ("Outcomes:", [
        "Wrobel (20 studies, 5282 patients): overall survival HR 0.57 (95% CI 0.48-0.66), progression-free survival HR 0.53 (0.45-0.63). Brain metastases: HR 0.57 (0.39-0.84); liver metastases: 0.90 (0.61-1.32).",
        "Canaslan (17 studies, 2263 patients): overall survival HR 0.63 (0.56-0.71), progression-free survival HR 0.56 (0.46-0.68).",
    ]),
    "Toxicity: more pneumonitis of any grade: OR 17.38 (4.07-72.44) in Wrobel; absolute risk difference 12% (3-21%) in Canaslan.",
    "Reading: both conflict with the randomised trials on this page (TREASURE and TRIPLEX), which showed no survival gain and more deaths with RT; selection of responders and immortal-time bias may explain the difference.",
], read=[("article page (ScienceDirect)", "https://www.sciencedirect.com/science/article/pii/S0167814025053320"), ("article page (SAGE)", "https://journals.sagepub.com/doi/10.1177/17588359261477612")], tags=[META, "Non-randomised studies"])

IOCRT = E("Meta-analysis (Wang 2026)", "immunotherapy added to chemoradiotherapy (concurrent or consolidation) vs chemoradiotherapy, limited-stage SCLC", [
    "Meta-analysis of 9 randomised trials, 1853 patients.",
    "Wang Y, Liu Y, Zhan N, et al. Efficacy and safety of immunotherapy combined with chemoradiotherapy in limited-stage small cell lung cancer: a systematic evaluation and meta-analysis of randomized controlled trials. Front Immunol 2026;17:1731036."
    + sp(PL("Efficacy and safety of immunotherapy combined with chemoradiotherapy in limited-stage small cell lung cancer: a systematic evaluation and meta-analysis of randomized controlled trials", "Wang", 2026, doi="10.3389/fimmu.2026.1731036")),
    "Outcomes: overall survival HR 0.85 (95% CI 0.74-0.98), progression-free survival HR 0.84 (0.74-0.95); the gain was greatest with consolidation.",
    "Toxicity: pneumonitis RR 1.43 (1.09-1.87), p=0.009; grade 3 or worse treatment-related events 1.16 (0.98-1.37).",
], read=[("PMC full text", PMC + "PMC13438153/")], tags=[META])

PCI_META = E("Two meta-analyses in MRI-staged limited disease (Li 2026; Shao 2025)", "PCI vs no PCI, limited-stage SCLC without brain metastases on MRI", [
    "Retrospective studies only: 11 studies with 1894 patients (Li) and 21 studies (Shao).",
    "Li S, Zheng X, et al. Prophylactic cranial irradiation in MRI-staged limited-stage small-cell lung cancer: a systematic review and meta-analysis of survival and neurocognitive outcomes. Cancers 2026;18(12):1970."
    + sp(PL("Prophylactic Cranial Irradiation in MRI-Staged Limited-Stage Small-Cell Lung Cancer: A Systematic Review and Meta-Analysis of Survival and Neurocognitive Outcomes", "Li", 2026, pmid=42352503, doi="10.3390/cancers18121970")),
    "Shao L, Dong Y, Jiang M, et al. Efficacy evaluation of prophylactic cranial irradiation for limited stage small-cell lung cancer in the magnetic resonance imaging era: a meta-analysis. Oncol Lett 2025;29(3):123."
    + sp(PL("Efficacy evaluation of prophylactic cranial irradiation for limited stage small-cell lung cancer in the magnetic resonance imaging era: A meta-analysis", "Shao", 2025, doi="10.3892/ol.2025.14870")),
    ("Outcomes:", [
        "Li: overall survival HR 0.69 (95% CI 0.61-0.78); brain metastases RR 0.64 (0.53-0.77).",
        "Shao: overall survival HR 0.61 (0.53-0.70); brain metastases HR 0.59 (0.50-0.70) in the abstract, 0.55 (0.46-0.67) in the results. With MRI surveillance after treatment, PCI reduced brain metastases without a significant survival gain.",
    ]),
    "Reading: observational data, open to selection bias; the randomised comparison in this setting is MAVERICK (above), and PRIMALung has not reported.",
], read=[("article page (MDPI)", "https://www.mdpi.com/2072-6694/18/12/1970"), ("full text (Spandidos)", "https://www.spandidos-publications.com/10.3892/ol.2025.14870?text=fulltext")], tags=[META, "Retrospective studies"])

_CV = GR("ADRIATIC 2024", "Durvalumab after Chemoradiotherapy in Limited-Stage Small-Cell Lung Cancer", "Cheng", 2024, pmid=39268857, doi="10.1056/NEJMoa2404873")
ESTRO26 = G("after:Consensus_guidelines", "ESTRO-EORTC 2026: target delineation and radiotherapy for stage I-III SCLC (more recent than ESTRO-ACROP 2020)", [
    ("Dose:", "45 Gy in 1.5 Gy twice-daily fractions over 3 weeks is standard; 66 Gy in 33 once-daily fractions is an option. Twice-daily doses above 45 Gy and moderate hypofractionation remain investigational; 45 Gy in 15 once-daily fractions is described as a shorter option for selected or frail patients.", ""),
    ("Timing:", "start with cycle 1 or 2 in fit patients; concurrent rather than sequential; do not delay chemotherapy only to allow this.", ""),
    ("Volumes:", "GTV from the post-chemotherapy tumour; CTV about 5 mm around the GTV; PTV 4-8 mm depending on positioning and image guidance; no elective nodal irradiation; the nodal CTV covers the craniocaudal extent of nodes involved before chemotherapy.", ""),
    ("Stage I:", "SBRT is an emerging and recommended option for inoperable peripheral T1-2 N0 disease, on retrospective evidence; concurrent chemoradiotherapy is preferred for central and ultracentral tumours.", ""),
    ("After surgery:", "adjuvant radiotherapy is conditionally recommended for R1 resection, pN2 or inadequate nodal sampling.", ""),
    ("PCI:", "standard for responders to concurrent chemoradiotherapy, with increasingly selective use, mainly in stage I and with a higher risk of cognitive decline; MRI surveillance and hippocampal avoidance are described as under investigation.", ""),
    ("Immunotherapy:", "consolidation durvalumab, started within 42 days of concurrent chemoradiotherapy, for patients without progression." + refs(_CV), ""),
],
    "Levy A, Le P&eacute;choux C, Gr&oslash;nberg B, et al. ESTRO-EORTC expert guideline on target delineation and radiotherapy details for stage I-III small cell lung cancer. Radiother Oncol 2026;219:111516. "
    + a("https://doi.org/10.1016/j.radonc.2026.111516", "doi:10.1016/j.radonc.2026.111516") + ". The paper prints no levels of evidence or consensus percentages. Read at: "
    + a("https://www.sciencedirect.com/science/article/pii/S0167814026001556", "article page (ScienceDirect)") + ".")

# ================================================================== module interface
_T = "after:Treatment_Overview"
_G = "after:Official_guidelines"
BOXES = [
    (NEC, HTML("top", "<h4>Radiotherapy in extrapulmonary neuroendocrine carcinoma: where the evidence stands (NeoRO, December 2026)</h4><ul>"
        "<li>No randomised trial of radiotherapy, of surgery vs chemoradiotherapy, or of prophylactic cranial irradiation in extrapulmonary neuroendocrine carcinoma was found; the evidence is retrospective or from registries.</li>"
        "<li>Oesophagus and bladder: in most comparisons survival was similar after radiotherapy-based and surgery-based treatment, each combined with chemotherapy.</li>"
        "<li>One phase III trial of first-line chemotherapy has reported (TOPIC-NEC): etoposide-cisplatin and irinotecan-cisplatin gave the same survival.</li>"
        "<li>For the cervix see " + wiki("Cervix", "Cervix") + "; for the lung see " + wiki("NSCLC/LCNEC", "large cell neuroendocrine carcinoma") + " and " + wiki("SCLC", "small cell lung cancer") + "; for the skin see " + wiki("Merkel", "Merkel cell carcinoma") + ".</li></ul>")),
    (NEC, GUIDE_RT),
    (NEC, GUIDE_SYS),
    (NEC, S(_G, "Oesophagus: radiotherapy vs surgery", [POURF, CHISCEC, MENG, YAN, NCDB_ESO, HONMA])),
    (NEC, S(_G, "Rectum, anus and other digestive primaries: radiotherapy", [DASARI, LIU_RECT, NCDB_RECT, MODREK, AGEO])),
    (NEC, S(_G, "Bladder: radiotherapy vs cystectomy", [MOSE, NCDB_BL, LIANG])),
    (NEC, S(_G, "Head and neck: radiotherapy", [POINTER, LIN, ISSA, MATSU])),
    (NEC, S(_G, "Brain metastases and prophylactic cranial irradiation (PCI)", [NAIDOO, MORGAN], intro="No randomised trial of PCI in extrapulmonary disease was found. The series below report brain metastases in 6-11% of patients.")),
    (NEC, S(_G, "Systemic treatment: phase III, then randomised phase II and new agents", [TOPIC, SENECA, NET02, BEVANEC, NICENEC, DLL3],
            intro="Phase III trials without results: SWOG S2012 (phase II/III; platinum-etoposide with or without atezolizumab; NCT05058651), SURTORI-01 (surufatinib plus toripalimab; NCT05015621) and DAREON-NEC-1 (see obrixtamig). A Japanese trial (JCOG2107E) had enrolled 66 of 74 planned patients in July 2026.")),
    (LC, S(_T, "Stage I: stereotactic radiotherapy (SBRT)", [LO, WEGNER], intro="No prospective trial of SBRT in LCNEC was found.")),
    (LC, S(_T, "Stage II-III: chemoradiotherapy and postoperative radiotherapy", [LIMON, MAY, JIANG], intro="Registry data only. They favour radiotherapy in unresected stage III disease and do not show a benefit of routine postoperative radiotherapy.")),
    (LC, S(_T, "Brain metastases and prophylactic cranial irradiation (PCI)", [RIEBER, ZHAO, YONSEI, PRELAJ], intro="No randomised trial of PCI in LCNEC was found; brain relapse is frequent, and the series disagree on PCI.")),
    (LC, S(_T, "Systemic treatment: meta-analysis, regimen and molecular subtype", [CHEN, DERKS, MEROLA], intro="The original text says that there was no definite survival advantage for adjuvant chemotherapy; later non-randomised data suggest one beyond stage IA. The randomised adjuvant trial JCOG1205/1206 is described in the other box.")),
    ("SCLC/Extensive_Stage", S("top", "Systemic context: phase III trials of maintenance and second-line treatment since chemo-immunotherapy", [IMFORTE, D305, D304])),
    ("SCLC/Extensive_Stage", S("after:Consolidation_Thoracic_Radiotherapy", "Consolidation RT with immunotherapy: meta-analyses of observational studies", [CTRT],
        intro="NRG LU007 (RAPTOR) had no results in December 2026; NRG Oncology lists it as temporarily closed to accrual since 1 September 2026, target 324 (" + a("https://www.nrgoncology.org/Clinical-Trials/Protocol/nrg-lu007/", "NRG Oncology") + ").")),
    ("SCLC/Limited_Stage", ESTRO26),
    ("SCLC/Limited_Stage", S("after:Current_trials", "Immunotherapy with chemoradiotherapy: meta-analysis", [IOCRT],
        intro="KEYLYNK-013 (pembrolizumab with chemoradiotherapy, then pembrolizumab with or without olaparib; NCT04624204) has no results; a 2026 review gives its primary completion as 2027 (" + a(PMC + "PMC13078959/", "PMC") + ").")),
    ("SCLC/PCI", S(_T, "PCI in MRI-staged limited disease: newer meta-analyses", [PCI_META])),
    ("SCLC/Brain_Metastases", S("after:Stereotactic_Radiosurgery", "SRS vs hippocampal-avoidance WBRT: first phase III trial in SCLC", [CC009],
        intro="Presented in September 2026. This is the first phase III comparison of SRS with WBRT in SCLC to report.")),
    ("SCLC/Overview", HTML("after:Extrapulmonary_small_cell_carcinoma_(EPSCC)", "<p>Trials, radiotherapy series and current guidelines for extrapulmonary small cell and other high-grade neuroendocrine carcinoma are on the page " + wiki(NEC, "Extrapulmonary high-grade neuroendocrine tumours") + ".</p>")),
]

NAMES = {
    NEC: ["TOPIC-NEC", "SENECA", "NET-02", "BEVANEC", "NICE-NEC", "obrixtamig (DAREON-7)", "ChiSCEC", "bladder meta-analysis (Mose 2025)", "oesophageal meta-analysis (Pourfaraji 2025)", "ENETS 2023", "NANETS 2023", "ESMO 2020 and 2024", "ESMO-EURACAN sinonasal 2025", "EAU 2026", "CAGMO 2013"],
    LC: ["SBRT and chemoradiotherapy registry studies", "PCI and brain metastasis series", "chemotherapy meta-analysis (Chen 2021)", "RB1 and chemotherapy choice (Derks)", "review of prospective trials (Merola 2026)"],
    "SCLC/Extensive_Stage": ["IMforte", "DeLLphi-305", "DeLLphi-304", "consolidation RT meta-analyses 2026"],
    "SCLC/Limited_Stage": ["ESTRO-EORTC 2026", "immunotherapy meta-analysis (Wang 2026)"],
    "SCLC/PCI": ["PCI meta-analyses (Li 2026, Shao 2025)"],
    "SCLC/Brain_Metastases": ["NRG CC009"],
    "SCLC/Overview": ["link to extrapulmonary page"],
}
UNREADABLE = [
    "NCCN (Neuroendocrine and Adrenal; Bladder; Head and Neck; Small Cell; NSCLC): need a log-in; only an outdated 2022 patient version was open, without radiotherapy statements for neuroendocrine carcinoma",
    "ENETS 2023 localised-disease box: one grade (4B) printed for the whole box, not one per sentence",
    "EAU 2026 bladder guideline: only the first 120,000 characters of the PDF; no graded recommendation on small cell cancer seen in that part or in the web chapter (first 100,000 characters)",
    "ESMO 2024 and ESMO-EURACAN 2025 guidelines: first 100,000 of 120,000 characters read",
    "DeLLphi-305 (NEJM 2026) and DeLLphi-304 update (Ann Oncol 2026): papers not read, congress reports only; BEVANEC paper not read, ASCO Post report only",
    "ESTRO-EORTC 2026: Green Journal pages refused; read on ScienceDirect",
    "Anorectal chemoradiotherapy series (J Cancer Res Clin Oncol 2024, 10.1007/s00432-024-05635-3), PCI meta-analysis in extensive stage with immunotherapy (Clin Transl Oncol 2026, 10.1007/s12094-026-04493-4), PCI vs MRI meta-analysis (Liu, J Med Imaging Radiat Oncol 2026, 10.1111/1754-9485.70131) and PCI in limited stage meta-analysis (PMID 38576291): pages could not be fetched",
    "LCNEC: no guideline with an LCNEC-specific radiotherapy recommendation could be read (ESMO metastatic NSCLC 2023 names LCNEC only in a pathology table)",
]
NO_RESULTS = [
    "SWOG S2012 (NCT05058651; phase II/III, platinum-etoposide with or without atezolizumab): open in the hospital listing read, no results found",
    "DAREON-NEC-1 (NCT07544654; phase III obrixtamig plus carboplatin-etoposide): recruiting, listing updated 29 September 2026",
    "SURTORI-01 (NCT05015621; phase III surufatinib plus toripalimab, second line, China): no results found; registry page unreadable",
    "FOLFIRINEC (randomised phase II mFOLFIRINOX vs platinum-etoposide): no results found",
    "JCOG2107E: 66 of 74 enrolled in July 2026 (protocol paper)",
    "NRG LU007 RAPTOR (NCT04402788): temporarily closed to accrual 1 September 2026, no results",
    "KEYLYNK-013 (NCT04624204): results pending, primary completion 2027 (estimated)",
    "PRIMALung EORTC-1901 (NCT04790253): no results found",
    "ADRIATIC: no final overall survival analysis found beyond the 2024 report already on the page",
]
ERRORS = [
    "NSCLC/LCNEC (Histology): says LCNEC was reassigned by WHO in 1999 to the large cell carcinoma group. True then, but WHO 2015 moved it from large cell carcinoma to neuroendocrine carcinoma, kept in 2021 (https://www.por-journal.com/journals/pathology-and-oncology-research/articles/10.3389/pore.2022.1610730/full)",
    "NSCLC/LCNEC (Histology): 'atypical carcinoid (LCNEC)' equates two separate entities",
    "updates/SCLC/Brain_Metastases.html (NeoRO box, not the original): says no phase III trial of SRS vs WBRT in SCLC has reported; NRG CC009 reported at ASTRO 2026 (it is already on the Palliation SRS page). Both sentences need correcting",
    "updates/SCLC/Extensive_Stage.html and Limited_Stage.html (NeoRO boxes): 'RAPTOR still accruing in November 2025' and 'ESTRO-ACROP 2020' as the current volumes guide are now out of date",
]
