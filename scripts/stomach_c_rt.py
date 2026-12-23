"""Stomach update (December 2026), part C: radiotherapy in gastric cancer -- adjuvant chemoradiotherapy,
adjuvant chemotherapy vs chemoradiotherapy, preoperative (chemo)radiotherapy, target volumes and
palliative radiotherapy.

Every number comes from the research notes /mnt/project-files/neoro-notes/stomach/stomach_C_radiotherapy.md
(23 Dec 2026), read at the sources listed in each entry's "Read at" line. Merged by gen_stomach.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from stomach_common import PL, GR, refs, sp

R = "Stomach/Resectable"
U = "Stomach/Unresectable"

# ============================================================== adjuvant chemoradiotherapy

CALGB80101 = E("CALGB 80101 (Alliance; USA; NCT00052910) - full paper", "postoperative ECF before and after chemoradiotherapy vs postoperative bolus FU/LV before and after chemoradiotherapy (INT-0116 regimen), curatively resected stage IB-IV (M0) gastric or GEJ adenocarcinoma", [
    "Randomised phase III; 546 patients (FU/LV 280, ECF 266), accrual 30 April 2002 - 29 May 2009. Primary endpoint: overall survival. FU/LV: bolus FU 425 mg/m2/day plus LV 20 mg/m2/day days 1-5, CRT 28 days after cycle 1, then 2 further 5-day cycles 1 month apart. ECF: epirubicin 50 mg/m2 day 1, cisplatin 60 mg/m2 day 1, FU 200 mg/m2/day continuous infusion for 21 days; after RT 2 cycles of epirubicin 40, cisplatin 50 and FU 200 mg/m2/day continuous infusion. RT in both arms 45 Gy in 25 fractions of 1.8 Gy with continuous-infusion FU 200 mg/m2/day.",
    "Full report of the trial cited above as the ASCO 2011 abstract. Fuchs CS, Niedzwiecki D, Mamon HJ, et al. Adjuvant chemoradiotherapy with epirubicin, cisplatin, and fluorouracil compared with adjuvant chemoradiotherapy with fluorouracil and leucovorin after curative resection of gastric cancer: results from CALGB 80101 (Alliance). J Clin Oncol 2017;35(32):3671-3677. "
    + PL("Adjuvant Chemoradiotherapy With Epirubicin, Cisplatin, and Fluorouracil Compared With Adjuvant Chemoradiotherapy With Fluorouracil and Leucovorin After Curative Resection of Gastric Cancer: Results From CALGB 80101 (Alliance)", "Fuchs", 2017, pmid=28976791, doi="10.1200/JCO.2017.74.2130") + ".",
    ("Outcomes (ECF vs FU/LV), median follow-up 6.5 years:", [
        "5-year OS 44% in both arms; log-rank p=0.69; multivariable HR (ECF vs FU/LV) 0.98 (95% CI 0.78-1.24); 322 deaths.",
        "5-year DFS 39% (FU/LV) vs 37% (ECF); p=0.94; HR 0.96 (95% CI 0.77-1.20); 358 events.",
    ]),
    "Toxicity: grade 3 or higher diarrhoea, mucositis and dehydration more common with FU/LV (percentages not read); grade 3 or higher neutropenia comparable; grade 4 or higher neutropenia 34% (FU/LV) vs 19% (ECF); any-grade AEs 98% vs 94%; treatment-related deaths 7 (3%) with FU/LV vs 1 (less than 1%) with ECF.",
    "Conclusion: postoperative ECF given before and after chemoradiotherapy did not improve survival compared with standard FU/LV before and after chemoradiotherapy.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5678342")])

VALENTINI = E("Valentini meta-analysis", "radiotherapy (preoperative, postoperative and/or intraoperative) vs surgery alone or surgery plus chemotherapy, resectable gastric cancer", [
    "Systematic review and meta-analysis of randomised trials (number of trials and patients not stated in the abstract read).",
    "Valentini V, Cellini F, Minsky BD, et al. Survival after radiotherapy in gastric cancer: systematic review and meta-analysis. Radiother Oncol 2009;92(2):176-183."
    + sp(PL("Survival after radiotherapy in gastric cancer: systematic review and meta-analysis", "Valentini", 2009)) + ".",
    ("Outcomes (RT vs no RT):", [
        "5-year survival, intention-to-treat: RR 1.26 (95% CI 1.08-1.48), number needed to treat 17.",
        "5-year survival, per protocol: RR 1.31 (95% CI 1.04-1.66), number needed to treat 13. No clear publication bias.",
    ]),
    "Conclusion: adding RT gave a statistically significant 5-year survival benefit in resectable gastric cancer; new randomised trials with modern conformal techniques are needed.",
], read=[("Universita Cattolica research portal abstract", "https://publires.unicatt.it/it/publications/survival-after-radiotherapy-in-gastric-cancer-systematic-review-a-7/")],
   tags=["Meta-analysis", "Abstract only"])

OHRI = E("Ohri meta-analysis", "adjuvant RT (with or without chemotherapy) vs no RT, resected gastric cancer", [
    "Meta-analysis of 13 randomised trials, 2811 patients; subgroups by chemotherapy use, RT timing, region, type of nodal dissection and nodal status.",
    "Ohri N, Garg M, Aparo S, et al. Who benefits from adjuvant radiotherapy for gastric cancer? A meta-analysis. Int J Radiat Oncol Biol Phys 2013;86(2) (pages not read). "
    + PL("Who Benefits from Adjuvant Radiotherapy for Gastric Cancer? A Meta-Analysis", "Ohri", 2013, pmid=23523184, doi="10.1016/j.ijrobp.2013.02.008") + ".",
    ("Outcomes (adjuvant RT vs no RT):", [
        "OS HR 0.78 (95% CI 0.70-0.86), p less than 0.001; DFS HR 0.71 (0.63-0.80), p less than 0.001.",
        "Chemoradiotherapy vs chemotherapy (5 studies): OS HR 0.83 (0.67-1.03), p=0.087; DFS HR 0.77 (95% CI printed as 0.91-0.65), p=0.002.",
    ]),
    "Conclusion: adjuvant RT gave about a 20% improvement in both DFS and OS; no subgroup was identified that clearly did not benefit; patient selection and integration with systemic therapy need further study.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3817859"), ("OSTI record", "https://www.osti.gov/biblio/22224480")],
   tags=["Meta-analysis"])

WANGMJ = E("Wang MJ meta-analysis", "adjuvant chemoradiotherapy vs control (surgery alone, surgery plus chemotherapy, surgery plus RT), gastric cancer", [
    "Meta-analysis of 15 randomised trials, 3347 patients according to the abstract (the per-arm totals in the results sum to 3116).",
    "Wang M-J, Li C, Sun Y, et al. Prognostic effect of adjuvant chemoradiotherapy for patients with gastric cancer: an updated evidence of randomized controlled trials. Oncotarget 2017 (published 24 October 2017). "
    + PL("Prognostic effect of adjuvant chemoradiotherapy for patients with gastric cancer: an updated evidence of randomized controlled trials", "Wang", 2017, doi="10.18632/oncotarget.21983") + ".",
    ("Outcomes (as labelled in the paper; RR and HR labelling is inconsistent there):", [
        "5-year OS (10 trials) RR 1.05 (95% CI 0.88-1.25), I2 55.7%.",
        "5-year DFS/RFS (6 trials) RR 0.89 (0.81-0.98), I2 0%, favouring chemoradiotherapy.",
        "Chemoradiotherapy vs chemotherapy subgroup (4 trials) RR 1.05 (95% CI printed as 0.88-1.02). Trials enrolling after 2000: 0.94 (0.85-1.03). RT 45 Gy subgroup: 0.91 (0.83-1.00).",
    ]),
    "Conclusion: no strong evidence for a 5-year survival benefit of adjuvant chemoradiotherapy over chemotherapy alone; the DFS/RFS signal is limited by the small number of trials.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5732696/")],
   tags=["Meta-analysis"])

# ============================================================== adjuvant chemotherapy vs chemoradiotherapy

ARTIST2 = E("ARTIST 2 (Korea) - final publication", "adjuvant S-1 for 1 year vs S-1 plus oxaliplatin (SOX) for 6 months vs SOX plus chemoradiotherapy (SOXRT), stage II-III node-positive gastric cancer after D2 gastrectomy", [
    "Randomised phase III (1:1:1); 546 enrolled (S-1 182, SOX 181, SOXRT 183); 900 planned, stopped early on the recommendation of the independent data monitoring committee at the interim analysis (ASCO 2019: 538 analysed, 145 events, cutoff 27 December 2018). Primary endpoint: 3-year DFS. S-1 40-60 mg twice daily, 4 weeks on and 2 off, for 1 year; SOX = S-1 2 weeks on and 1 off plus oxaliplatin 130 mg/m2 for 6 months; SOXRT = SOX plus 45 Gy chemoradiotherapy.",
    "Park SH, Lim DH, Sohn TS, et al. A randomized phase III trial comparing adjuvant single-agent S1, S-1 with oxaliplatin, and postoperative chemoradiation with S-1 and oxaliplatin in patients with node-positive gastric cancer after D2 resection: the ARTIST 2 trial. Ann Oncol 2021;32(3):368-374. "
    + PL("A randomized phase III trial comparing adjuvant single-agent S1, S-1 with oxaliplatin, and postoperative chemoradiation with S-1 and oxaliplatin in patients with node-positive gastric cancer after D2 resection: the ARTIST 2 trial", "Park", 2021, pmid=33278599, doi="10.1016/j.annonc.2020.11.017")
    + ". Interim report: Park SH, et al. J Clin Oncol 37, 2019 (suppl; abstr 4001).",
    ("Outcomes (S-1 vs SOX vs SOXRT), median follow-up 47 months, 178 DFS events:", [
        "3-year DFS 64.8% vs 74.3% vs 72.8%.",
        "DFS HR S-1 vs SOX 0.692, p=0.042; S-1 vs SOXRT 0.724, p=0.074; SOX vs SOXRT 0.971, p=0.879. 95% CIs not read. OS not read.",
        "Interim analysis (ASCO 2019): 3-year DFS 65% vs 78% vs 73%; HR S-1 vs SOX 0.617 (p=0.016), S-1 vs SOXRT 0.686 (p=0.057), SOX vs SOXRT 0.910 (p=0.667).",
    ]),
    "Toxicity: adverse events as anticipated, generally well tolerated and manageable (grade 3 or higher rates not read).",
    "Conclusion: adjuvant SOX or SOXRT prolonged DFS compared with S-1 alone in stage II-III node-positive gastric cancer after D2 resection; adding RT to SOX did not significantly reduce recurrence.",
], read=[("Europe PMC abstract", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33278599&resultType=core&format=json"),
         ("INCa Nota Bene abstract summary", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-471/a-randomized-phase-iii-trial-comparing-adjuvant-single-agent-s1-s-1-with-oxaliplatin-and-postoperative-chemoradiation-with-s-1-and-oxaliplatin-in"),
         ("ASCO 2019 abstract", "https://ace.asco.org/content/253033/abstract/173188")],
   tags=["Abstract only", "Stopped early"])

CRITICS = E("CRITICS (Netherlands/Sweden/Denmark; NCT00407186)", "after 3 cycles of preoperative ECC/EOC and gastrectomy, 3 further cycles of postoperative chemotherapy vs postoperative chemoradiotherapy, stage Ib-IVa resectable gastric or oesophagogastric adenocarcinoma (randomisation before preoperative chemotherapy)", [
    "Randomised phase III, open-label; 788 patients (chemotherapy 393, CRT 395), 56 hospitals, accrual 11 January 2007 - 17 April 2015. Primary endpoint: overall survival. Chemotherapy: epirubicin 50 mg/m2 day 1 plus cisplatin 60 mg/m2 day 1 plus capecitabine 1000 mg/m2 twice daily days 1-14, or epirubicin 50 plus oxaliplatin 130 mg/m2 day 1 plus capecitabine 625 mg/m2 twice daily days 1-21, every 21 days. CRT: 45 Gy in 25 fractions of 1.8 Gy over 5 weeks with capecitabine 575 mg/m2 twice daily on RT days and weekly cisplatin 20 mg/m2.",
    "Chemotherapy versus chemoradiotherapy after surgery and preoperative chemotherapy for resectable gastric cancer (CRITICS): an international, open-label, randomised phase 3 trial. Lancet Oncol 2018 (authors, volume, pages and DOI not seen on the pages read)."
    + sp(PL("Chemotherapy versus chemoradiotherapy after surgery and preoperative chemotherapy for resectable gastric cancer (CRITICS): an international, open-label, randomised phase 3 trial", "Cats", 2018))
    + ". First results: Verheij M, et al. World Congress on GI Cancer 2016, LBA-02.",
    ("Outcomes (chemotherapy vs CRT), median follow-up 61.4 months (IQR 43.3-82.8):", [
        "Median OS 43 months (95% CI 31-57) vs 37 months (30-48); stratified HR 1.01 (0.84-1.22), p=0.90.",
        "2016 congress report: 5-year OS 40.8% vs 40.9%, p=0.99; 5-year PFS 38.5% vs 39.5%.",
        "Compliance: proceeded to surgery 372/393 (95%) vs 369/395 (93%); potentially curative resection 310 (79%) vs 326 (83%); started postoperative treatment 233 (59%) vs 245 (62%).",
    ]),
    "Toxicity (safety population 781): grade 3 AEs 368 (47%), grade 4 130 (17%); postoperative grade 3 / grade 4 AEs 113 (48%) / 22 (9%) of 233 with chemotherapy vs 101 (41%) / 10 (4%) of 245 with CRT; 13 (2%) deaths during preoperative treatment, none postoperatively. 2016 congress report: grade 3 or higher haematological toxicity 44% vs 34%, p=0.01; gastrointestinal 37% vs 42%, p=0.14.",
    "Conclusion: postoperative CRT did not improve overall survival compared with postoperative chemotherapy after adequate preoperative chemotherapy and surgery; postoperative compliance was poor in both arms, and future studies should optimise preoperative treatment.",
], read=[("INCa Nota Bene abstract summary", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-370/tra301/chemotherapy-versus-chemoradiotherapy-after-surgery-and-preoperative-chemotherapy-for-resectable-gastric-cancer-critics-an-international-open-l"),
         ("OncLive 2016 congress report", "https://www.onclive.com/view/outcomes-similar-with-chemo-only-vs-chemoradiation-after-surgery-for-gastric-adenocarcinoma")],
   tags=["Abstract only", "Figures from a secondary report"])

CRITICS_PP = E("CRITICS per-protocol analysis", "postoperative chemotherapy vs postoperative chemoradiotherapy, restricted to CRITICS patients who started protocol postoperative treatment", [
    "Secondary per-protocol analysis of the randomised phase III trial: 478 of 788 patients (chemotherapy 233 [59%], CRT 245 [62%]); adjusted Cox regression and inverse-probability-weighted (IPW) analyses. This is a non-randomised comparison within a randomised trial.",
    "CRITICS investigators (individual authors not shown on the page read). Adjuvant chemotherapy is superior to chemoradiation after D2 surgery for gastric cancer in the per-protocol analysis of the randomized CRITICS trial. Ann Oncol 2021;32(3):360-367 (DOI not read)."
    + sp(PL("Adjuvant chemotherapy is superior to chemoradiation after D2 surgery for gastric cancer in the per-protocol analysis of the randomized CRITICS trial", "de Steur", 2021)) + ".",
    ("Outcomes (chemotherapy vs CRT), median follow-up 6.7 years from the start of postoperative treatment:", [
        "5-year OS 57.9% (95% CI 51.4-64.3) vs 45.5% (39.2-51.8); adjusted HR (CRT vs chemotherapy) 1.62 (1.24-2.12), p=0.0004; IPW analysis gave similar HRs.",
    ]),
    "Toxicity: not read.",
    "Conclusion: after adjustment for known confounders, postoperative chemotherapy gave significantly better 5-year OS than postoperative CRT in patients who started postoperative treatment.",
], read=[("Princess Maxima Center research portal abstract", "https://pure.prinsesmaximacentrum.nl/en/publications/adjuvant-chemotherapy-is-superior-to-chemoradiation-after-d2-surg/")],
   tags=["Abstract only", "Non-randomised comparison"])

ZHU2012 = E("Zhu 2012 (China, multicentre)", "postoperative IMRT 45 Gy over 5 weeks with concurrent FU/LV (IMRT-C) vs FU/LV alone, gastric cancer after D2 resection", [
    "Randomised controlled multicentre trial (phase III according to a meta-analysis listing); 351 patients (CRT 186, chemotherapy 165, numbers from the Huang 2013 meta-analysis; not in the abstract). FU 400 mg/m2/day plus LV 20 mg/m2/day for 5 days before RT, FU/LV during the first 4 and last 3 days of RT, then 2 further 5-day cycles from 4 weeks after IMRT; the same regimens in the chemotherapy arm.",
    "Zhu WG, Xua DF, Pu J, et al. A randomized, controlled, multicenter study comparing intensity-modulated radiotherapy plus concurrent chemotherapy with chemotherapy alone in gastric cancer patients with D2 resection. Radiother Oncol 2012;104(3):361-366. "
    + PL("A randomized, controlled, multicenter study comparing intensity-modulated radiotherapy plus concurrent chemotherapy with chemotherapy alone in gastric cancer patients with D2 resection", "Zhu", 2012, pmid=22985776) + ".",
    ("Outcomes (IMRT-C vs chemotherapy; follow-up not read; HRs as printed, in the chemotherapy-alone vs IMRT-C direction):", [
        "Median OS 58 vs 48 months; HR for death 1.24 (95% CI 0.94-1.65), p=0.122.",
        "Median RFS 50 vs 36 months; HR for recurrence 1.35 (1.03-1.78), p=0.029.",
        "Nodal metastasis and TNM stage were independent prognostic factors.",
    ]),
    "Toxicity: all-grade adverse event rates similar between groups.",
    "Conclusion: IMRT with concurrent chemotherapy improved RFS but not OS significantly and was feasible and well tolerated after D2 resection.",
], read=[("LILACS/BVS MEDLINE abstract record", "https://pesquisa.bvsalud.org/nicaragua/resource/es/mdl-22985776"),
         ("patient numbers from the Huang meta-analysis", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3715514/")],
   tags=["Abstract only"])

KIM2012 = E("Kim 2012 (Korea: National Cancer Center Goyang / Samsung)", "postoperative FL chemotherapy alone (5 cycles) vs chemoradiotherapy (1 cycle FL, 45 Gy with 2 cycles FL, then 2 cycles FL), stage III-IV gastric cancer after R0 gastrectomy with D2 dissection", [
    "Randomised phase III; 90 patients (chemotherapy 44, CRT 46).",
    "Kim et al. (initials not seen). Phase 3 trial of postoperative chemotherapy alone versus chemoradiation therapy in stage III-IV gastric cancer treated with R0 gastrectomy and D2 lymph node dissection. Int J Radiat Oncol Biol Phys 2012;84(5) (pages not read; published online 2011)."
    + sp(PL("Phase 3 Trial of Postoperative Chemotherapy Alone Versus Chemoradiation Therapy in Stage III-IV Gastric Cancer Treated With R0 Gastrectomy and D2 Lymph Node Dissection", "Kim", 2012)) + ".",
    ("Outcomes (follow-up not read):", [
        "Overall: DFS not significantly different; locoregional recurrence-free survival (LRRFS) significantly improved with RT (values not given).",
        "Stage III: 5-year DFS 73.5% vs 54.6%, p=0.056; 5-year LRRFS 93.2% vs 66.8%, p=0.014 (presumably CRT vs chemotherapy; the arm order is not stated explicitly in the summaries read).",
        "OS not read.",
    ]),
    "Toxicity: not read; treatment completed as planned 93.2% (chemotherapy) vs 87.0% (CRT).",
    "Conclusion: adding RT to chemotherapy could improve LRRFS in stage III gastric cancer after R0 D2 gastrectomy.",
], read=[("OSTI abstract record", "https://www.osti.gov/biblio/22149676"),
         ("INCa Nota Bene", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-151/phase-3-trial-of-postoperative-chemotherapy-alone-versus-chemoradiation-therapy-in-stage-iii-iv-gastric-cancer-treated-with-r0-gastrectomy-and-d2-l")],
   tags=["Abstract only"])

XIE2018 = E("Xie 2018 (China; NCT01711242)", "XELOX x6 (chemotherapy) vs 2 cycles XELOX, then 45 Gy with concurrent capecitabine, then 4 cycles XELOX (CRT), gastric cancer after D2 gastrectomy", [
    "Randomised (phase not stated on the abstract page; listed among randomised trials in the Lu 2026 meta-analysis); 144 protocol-eligible patients (chemotherapy 74, CRT 70).",
    "Xie C, Jin X, Chen D, et al. Capecitabine plus oxaliplatin versus capecitabine plus oxaliplatin with concurrent radiotherapy in the treatment of gastric cancer after D2 gastrectomy. J Clin Oncol 36, 2018 (suppl; abstr 4059), ASCO 2018 poster.",
    ("Outcomes (chemotherapy vs CRT; follow-up not read; HRs not reported):", [
        "3-year DFS 76.3% vs 72.8%, p=0.868; 3-year OS 79.6% vs 70.9%, p=0.683.",
        "Local recurrence-free survival p=0.281; distant metastasis p=0.606; DFS in node-positive patients p=0.920.",
    ]),
    "Toxicity: the most common grade 3-4 AEs were leukopenia, neutropenia and thrombocytopenia; 5 cycles completed by 82.1% vs 75.5%.",
    "Conclusion: adding chemoradiotherapy gave no significant DFS or OS benefit and did not significantly reduce local recurrence; larger studies are needed.",
], read=[("ASCO 2018 abstract", "https://ace.asco.org/content/222657/abstract/160160")],
   tags=["Abstract only", "Congress report only"])

QIAO2025 = E("Qiao 2025 (China; NCT02648841)", "adjuvant SOX x8 vs SOX with IMRT 45 Gy in 25 fractions and concurrent S-1, locally advanced gastric cancer after D2 resection", [
    "Randomised phase III (1:1); 312 patients (chemotherapy 157, CRT 155; a news report gives 315). Chemotherapy arm: S-1 40-60 mg twice daily days 1-14 plus oxaliplatin 130 mg/m2 day 1 every 21 days, 8 cycles. CRT arm: 4-6 cycles of SOX plus IMRT 45 Gy in 25 fractions of 1.8 Gy with concurrent S-1 40-60 mg twice daily (6 SOX cycles in total according to the Lu 2026 table). Primary endpoint: DFS.",
    "Qiao X-X, Jiang H-G, Tang Y, et al. Long-term prognostic analysis of chemoradiation therapy versus chemotherapy after D2 resection for high-risk gastric cancer: results from a prospective randomized control study. Int J Radiat Oncol Biol Phys 2025;123(1):238-248. "
    + PL("Long-Term Prognostic Analysis of Chemoradiation Therapy Versus Chemotherapy after D2 Resection for High-Risk Gastric Cancer: Results From a Prospective Randomized Control Study", "Qiao", 2025, doi="10.1016/j.ijrobp.2025.03.044") + ".",
    ("Outcomes (CRT vs chemotherapy), median follow-up 47.1 months (IQR 20.8-64.6):", [
        "3-year DFS 70.7% vs 66.7%; 5-year DFS 69.4% vs 63.8%; HR 0.82 (95% CI 0.54-1.25), p=0.35.",
        "OS HR 1.17 (0.74-1.87), p=0.50. Local recurrence-free survival HR 0.59 (0.26-1.33), p=0.20; distant metastasis-free survival HR 0.81 (0.51-1.28), p=0.36.",
        "Post hoc high-risk subgroup (pN2 or more with extraperigastric nodal metastases): 3-year DFS 71.0% vs 53.0%, HR 0.53 (0.29-0.97), p less than 0.05; local recurrence-free survival HR 0.21 (0.05-0.94); distant metastasis-free survival HR 0.52 (0.27-1.00).",
    ]),
    "Toxicity: grade 3-4 acute toxicity 18.5% (28 patients) vs 26.1% (41 patients), p=0.11; any grade 69.5% vs 65.6%; grade 3-4 leukopenia 7.9% vs 9.6%, thrombocytopenia 7.3% vs 9.3%.",
    "Conclusion: adding concurrent chemoradiotherapy gave no further survival benefit overall but was well tolerated; high-risk patients (pN2 or more with extraperigastric nodes) may benefit (subgroup analysis).",
], read=[("ScienceDirect abstract", "https://www.sciencedirect.com/science/article/abs/pii/S0360301625003049"),
         ("CancerNetwork report", "https://www.cancernetwork.com/view/chemoradiation-shows-long-term-clinical-benefit-in-high-risk-gastric-cancer")],
   tags=["Abstract only", "Figures from a secondary report"])

WANG2026 = E("Wang 2026 (Sichuan University-led, 5 Chinese centres; ChiCTR-TRC-12002919)", "adjuvant SOX x6 vs 1 cycle SOX, then RT 50.4 Gy in 28 fractions with concurrent S-1, then 3 cycles SOX (SOXRT), pT4 and/or node-positive gastric adenocarcinoma after R0 D2 gastrectomy, age 18-70", [
    "Randomised phase III, open-label (1:1); 620 patients (SOXRT 309, SOX 311), accrual 1 December 2012 - 30 August 2022; pT4 44.2%, node-positive 95.2%. SOX: S-1 30-40 mg/m2 days 1-14 plus oxaliplatin 130 mg/m2 day 1 every 3 weeks; concurrent S-1 50 mg (wording of the ASTRO abstract); RT 1.8 Gy per fraction. Primary endpoint: 3-year DFS.",
    "Wang X, Yan O, Zhou J, et al. Adjuvant chemoradiotherapy or chemotherapy after D2 gastrectomy in gastric cancer: a randomized clinical trial. JAMA Netw Open 2026;9(6):e2616154. "
    + PL("Adjuvant Chemoradiotherapy or Chemotherapy After D2 Gastrectomy in Gastric Cancer: A Randomized Clinical Trial", "Wang", 2026, doi="10.1001/jamanetworkopen.2026.16154")
    + ". First presented at ASTRO 2024 (Int J Radiat Oncol Biol Phys 2024; authors not read).",
    ("Outcomes (SOXRT vs SOX), median follow-up 63 months (IQR 36-92):", [
        "3-year DFS 70.5% vs 69.3%, p=0.93; 5-year DFS 60.0% vs 57.3%, p=0.76; HR 0.98 (95% CI 0.73-1.33).",
        "3-year OS 80.8% vs 78.4%, p=0.41; 5-year OS 73.7% vs 71.4%, p=0.55; HR 0.86 (0.60-1.23).",
        "Exploratory T4a subgroup: OS HR 0.65 (0.43-0.98), interaction p=0.11 (hypothesis-generating). Post hoc per-protocol: DFS HR 1.04 (0.77-1.39), OS HR 1.13 (0.80-1.61).",
        "ASTRO 2024 abstract (median follow-up 64 months for DFS, 69 months for OS): 3-year DFS 71.7% vs 71.4%, 5-year DFS 60.2% vs 59.2%, HR 0.930, p=0.56; 3-year OS 81.1% vs 79.8%, 5-year OS 74.9% vs 73.2%, HR 1.003, p=0.99.",
    ]),
    "Toxicity: any-grade treatment-related AEs 73.8% vs 67.8%, no significant differences (grade 3 or higher breakdown in the supplement, not read).",
    "Conclusion: adding adjuvant chemoradiotherapy to SOX did not significantly improve DFS or OS after D2 R0 gastrectomy for T4 and/or node-positive gastric cancer; routine addition was not supported.",
], read=[("JAMA Netw Open full text", "https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2850250"),
         ("ASCO Post", "https://ascopost.com/articles/2026/07-july/no-survival-benefit-from-chemoradiotherapy-after-d2-gastrectomy-in-gastric-cancer/"),
         ("INCa Nota Bene abstract", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-689-du-22-juin-2026/adjuvant-chemoradiotherapy-or-chemotherapy-after-d2-gastrectomy-in-gastric-cancer-a-randomized-clinical-trial"),
         ("GI Oncology Now (ASTRO 2024 abstract)", "https://www.gioncologynow.com/post/dfa-os-rates-similar-after-gastric-cancer-treatment-with-sox-sox-plus-radiotherapy")])

HUANG2013 = E("Huang meta-analysis", "postoperative chemoradiotherapy vs postoperative chemotherapy after D2 resection", [
    "Meta-analysis of 3 Asian randomised trials (ARTIST 2012, n=458; Kim 2012, n=90; Zhu 2012, n=351); 895 patients reported (457 CRT, 438 chemotherapy); random effects.",
    "Huang YY, Yang Q, Zhou SW, et al. Postoperative chemoradiotherapy versus postoperative chemotherapy for completely resected gastric cancer with D2 lymphadenectomy: a meta-analysis. PLoS One 2013 (published 18 July 2013). "
    + PL("Postoperative Chemoradiotherapy versus Postoperative Chemotherapy for Completely Resected Gastric Cancer with D2 Lymphadenectomy: A Meta-Analysis", "Huang", 2013, doi="10.1371/journal.pone.0068939") + ".",
    ("Outcomes (CRT vs chemotherapy; abstract values):", [
        "Locoregional recurrence-free survival HR 0.53 (95% CI 0.32-0.87), p=0.01; DFS HR 0.72 (0.59-0.89), p=0.002.",
        "Distant metastasis-free survival HR 0.86 (0.66-1.11), p=0.25; OS HR 0.79 (0.61-1.03), p=0.08. (The results section gives DFS p=0.001, DMFS p=0.26 and OS p=0.07.) No significant heterogeneity.",
    ]),
    "Toxicity: no significant difference in grade 3-4 toxicity (mainly nausea/vomiting and neutropenia).",
    "Conclusion: after D2 resection, postoperative chemoradiotherapy improved locoregional recurrence-free survival and DFS over chemotherapy but may not improve OS.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3715514/")],
   tags=["Meta-analysis"])

KHAN2025 = E("Khan meta-analysis", "chemoradiotherapy (postoperative or perioperative) vs chemotherapy, resectable gastric cancer", [
    "Systematic review and meta-analysis of 29 studies (11 randomised, 18 observational), 20,794 patients (includes ARTIST, ARTIST 2, CRITICS, TOPGEAR, Zhu 2012, Kim 2012, Kwon 2010, HeCOG and others).",
    "Khan A, Rath S, Fatima M, et al. Efficacy and safety of chemoradiotherapy versus chemotherapy for resectable gastric cancer: a systematic review and meta-analysis. Published 22 July 2025 (Annals of Medicine and Surgery by the DOI prefix; journal name not printed on the page read). "
    + PL("Efficacy and safety of chemoradiotherapy versus chemotherapy for resectable gastric cancer: a systematic review and meta-analysis", "Khan", 2025, doi="10.1097/MS9.0000000000003608") + ".",
    ("Outcomes (CRT vs chemotherapy):", [
        "OS, all studies: HR 0.85 (95% CI 0.73-1.00), p=0.05, I2 86% (the overall OS HR is also printed as 0.88 in the paper); randomised trials only: HR 1.00 (0.89-1.13), p=0.96, I2 0%; observational studies: HR 0.79 (0.64-0.97).",
        "RFS, all studies: HR 0.79 (0.69-0.91); randomised trials: HR 0.92 (0.82-1.03), p=0.16; observational: HR 0.67 (0.55-0.81).",
        "Locoregional recurrence OR 0.60 (0.43-0.82), p=0.001; distant metastasis OR 0.90 (0.77-1.04), p=0.15.",
        "Postoperative setting: OS HR 0.78 (0.69-0.90), RFS HR 0.74 (0.64-0.85). Perioperative setting: OS HR 1.01 (0.74-1.38), RFS HR 0.99 (0.86-1.14).",
    ]),
    "Toxicity: neutropenia OR 1.54 (1.29-1.84); gastrointestinal side effects OR 1.30 (1.01-1.69), p=0.04.",
    "Conclusion: chemoradiotherapy was associated with better RFS and lower locoregional recurrence; the modest OS benefit came from observational studies, while randomised trials showed no OS difference; more neutropenia and gastrointestinal toxicity.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12401422")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

LU2026 = E("Lu meta-analysis (randomised trials only)", "postoperative chemoradiotherapy vs postoperative chemotherapy after R0 D2 gastrectomy", [
    "Meta-analysis of 8 randomised comparisons: Kwon 2010 (n=61), Kim 2012 (90), Zhu 2012 (404 randomised, 351 analysed), ARTIST (458), Xie 2018 (144), ARTIST 2 (364, SOX vs SOXRT contrast), Qiao 2025 (312), Wang 2026 (620). DFS/RFS pooled from 7 trials (2256 participants).",
    "Lu HH, Xie JH, Li XR. Adjuvant chemoradiotherapy vs chemotherapy after R0 D2 gastrectomy for gastric cancer: meta-analysis of randomized trials. World J Gastrointest Surg 2026;18(10):124385 (published online 27 October 2026). "
    + PL("Adjuvant chemoradiotherapy vs chemotherapy after R0 D2 gastrectomy for gastric cancer: Meta-analysis of randomized trials", "Lu", 2026, doi="10.4240/wjgs.124385") + ".",
    ("Outcomes (CRT vs chemotherapy):", [
        "DFS/RFS, all eras: HR 0.82 (95% CI 0.69-0.98), I2 0%; oral fluoropyrimidine-platinum doublet subgroup (4 trials, 1754 patients) HR 0.88 (0.66-1.18); excluding two legacy secondary reconstructions (5 trials, 2105 patients) HR 0.84 (0.68-1.03).",
        "OS (5 trials, 1580 patients) HR 0.89 (0.69-1.15).",
        "Exploratory: locoregional recurrence OR 0.50 (0.26-0.94; four legacy trials); distant recurrence OR 0.81 (0.50-1.29). Severe toxicity and treatment completion not pooled.",
    ]),
    "Conclusion: the randomised evidence is insufficient to establish a consistent DFS or OS benefit of postoperative chemoradiotherapy over chemotherapy after R0 D2 gastrectomy; equivalence is not established; the possible local-control benefit rests mainly on low-certainty legacy evidence.",
], read=[("WJGS abstract", "https://www.wjgnet.com/1948-9366/abstract/v18/i10/124385.htm"),
         ("WJGS Table 1", "https://www.wjgnet.com/1948-9366/tables/v18/i10/124385.htm")],
   tags=["Meta-analysis", "Abstract only"])

# ============================================================== preoperative (chemo)radiotherapy

TOPGEAR = E("TOPGEAR (AGITG/TROG/EORTC/CCTG intergroup) - final results", "perioperative chemotherapy (3 cycles ECF or 4 cycles FLOT before and after surgery) vs the same with one fewer preoperative chemotherapy cycle replaced by preoperative chemoradiotherapy, resectable gastric or GEJ adenocarcinoma, D2 surgery", [
    "Randomised phase III; 574 patients (perioperative chemotherapy 288, preoperative CRT 286), 70 sites in 15 countries, accrual September 2009 - May 2021. Preoperative CRT 45 Gy in 25 fractions with infusional 5-FU. Primary endpoint: overall survival; secondary pCR, PFS, safety, quality of life.",
    "Leong T, Smithers BM, Michael M, et al. Preoperative chemoradiotherapy for resectable gastric cancer. N Engl J Med 2024;391:1810-1821 (DOI not read). "
    + PL("Preoperative Chemoradiotherapy for Resectable Gastric Cancer", "Leong", 2024, pmid=39282905) + ". Presented at ESMO 2024 (LBA58).",
    ("Outcomes (preoperative CRT vs perioperative chemotherapy), median follow-up 66.7 months:", [
        "Median OS 46.4 vs 49.4 months; HR 1.05 (95% CI 0.83-1.31); 5-year OS about 45% in both arms.",
        "Median PFS 31.4 vs 31.8 months (ESMO abstract; 31 vs 32 months in the ASCO Post and EORTC reports).",
        "pCR 16.7% vs 8.0%; major pathological response (less than 10% residual tumour) 49.5% vs 29.3%; downstaging to T1-T2 32% vs 25% (ASCO Post).",
        "Postoperative chemotherapy completed by 47.7% in the CRT arm. Lower-third tumours: possible trend to poorer survival with CRT; no subgroup clearly benefited (ASCO Post report).",
    ]),
    "Toxicity (ASCO Post figures, CRT arm first): gastrointestinal toxicity 28% vs 25%; haematological 46% vs 42%; grade 3 or higher acute surgical complications 18% vs 16%; no difference in 30- and 90-day operative mortality.",
    "Conclusion: although pathological response improved, adding preoperative CRT to perioperative chemotherapy did not improve overall or progression-free survival in resectable gastric or GEJ adenocarcinoma.",
], read=[("ESMO 2024 LBA58 abstract", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/a-randomized-phase-iii-trial-of-perioperative-chemotherapy-periop-ct-with-or-without-preoperative-chemoradiotherapy-preop-crt-for-resectable-ga"),
         ("EORTC news", "https://www.eortc.org/blog/2024/09/24/topgear-trial-results/"),
         ("ASCO Post", "https://ascopost.com/issues/december-10-2024/adding-chemoradiation-in-perioperative-gastric-cancer-treatment-improves-pathologic-response-rates-without-survival-benefit")],
   tags=["Figures from a secondary report"])

NEOCRAG = E("Neo-CRAG (China, 13 hospitals, Sun Yat-sen led; NCT01815853) - first report", "3 cycles of preoperative XELOX vs preoperative XELOX with chemoradiotherapy, both followed by D2 gastrectomy and adjuvant XELOX, cT3N2-3M0, cT4aN+M0 or cT4bNanyM0 gastric or EGJ adenocarcinoma", [
    "Randomised phase III, multicentre (1:1); 620 patients (310 per arm), enrolled 2013-2022; EGJ tumours 225 (36.3%); safety population 603. CRT arm: one cycle of XELOX, then RT 45 Gy in 25 fractions (starting after the first XELOX cycle), with concurrent oxaliplatin and capecitabine at reduced doses (oxaliplatin reduced from 130 to 100 mg/m2, capecitabine from 1000 to 825 mg/m2). Primary endpoint: DFS.",
    "Xu R-H, Zhou Z-W, et al. Neoadjuvant chemoradiotherapy versus neoadjuvant chemotherapy followed by D2 gastrectomy and adjuvant chemotherapy for locally advanced gastric cancer (Neo-CRAG): a randomized, multicenter, phase 3 trial. J Clin Oncol 2026;44(17_suppl):LBA4075 (ASCO 2026). "
    + PL("Neoadjuvant chemoradiotherapy versus neoadjuvant chemotherapy followed by D2 gastrectomy and adjuvant chemotherapy for locally advanced gastric cancer (Neo-CRAG): A randomized, multicenter, phase 3 trial", "Xu", 2026, doi="10.1200/JCO.2026.44.17_suppl.LBA4075")
    + ". The figures below were read in secondary reports of the ASCO 2026 abstract (an abstract aggregator, congress news reports and a peer-reviewed review table); the ASCO/JCO abstract page itself was not read (publisher page returned an error; the ASCO disclosure page shows title and authors only) and no full publication was seen (December 2026). The HRs, p values, patient numbers and rates agree across these sources; the 95% CIs appear only in the abstract aggregator record.",
    ("Outcomes (CRT vs chemotherapy), median follow-up 69.7 months (IQR 49.6-97.4):", [
        "DFS HR 0.750 (95% CI 0.607-0.928), p=0.008; 3-year DFS 55.6% (50.1-61.1) vs 42.4% (36.9-47.9); median DFS 52.7 vs 24.4 months.",
        "OS HR 0.781 (0.628-0.970), p=0.025; 5-year OS 50.1% vs 44.2%; median OS 67.5 vs 37.6 months.",
        "448 patients underwent D2 gastrectomy. pCR 33/223 (14.8%) vs 14/225 (6.2%); ypN0 56.1% vs 36.4%; ypT0-2 42.6% vs 23.6%. Locoregional recurrence after R0 resection 20/213 (9.4%) vs 38/208 (18.3%).",
    ]),
    "Toxicity: grade 3 or higher haematological toxicity 44/302 (14.6%) vs 31/301 (10.3%); grade 3 or higher postoperative complications 20/223 (9.0%) vs 17/225 (7.6%), similar between arms.",
    "Conclusion: intensifying perioperative chemotherapy with preoperative RT improved DFS and OS in locally advanced (high-risk) gastric cancer.",
], read=[("JCO abstract record (Synapse Social aggregator)", "https://synapsesocial.com/papers/W7163425344"),
         ("touchONCOLOGY ASCO 2026 report", "https://touchoncology.com/insight/gastrointestinal-oncology-at-asco-2026-six-key-late-breakers/"),
         ("PMC review (Table 2 and ref 19)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13836113"),
         ("OncoDaily ASCO 2026 GI report", "https://oncodaily.com/oncolibrary/gastrointestinal-oncology/asco-2026-gi"),
         ("GI Oncology Now (ASTRO 2026 subset report)", "https://www.gioncologynow.com/post/preoperative-chemoradiation-improves-disease-control-in-locally-advanced-gastric-cancer-updated-neo-crag-trial-findings"),
         ("ASCO disclosure page (title and authors only)", "https://coi.asco.org/Report/ViewAbstractCOI?id=537234"),
         ("ascopubs DOI page (error page, not readable)", "https://ascopubs.org/doi/10.1200/JCO.2026.44.17_suppl.LBA4075")],
   tags=["Congress report only", "Figures from a secondary report", "Early results only"])

PREACT = E("PREACT (China, 4 centres)", "preoperative chemoradiotherapy (1 cycle SOX, then IMRT 45 Gy in 25 fractions to the primary and regional nodes with concurrent S-1 on days 1-5 of each RT week, then 1 cycle SOX, surgery, 3 postoperative SOX) vs preoperative chemotherapy (3 SOX, surgery, 3 postoperative SOX), stage III-IVA gastric or GEJ (Siewert II-III) adenocarcinoma", [
    "Randomised phase III, open-label (1:1), stratified by Lauren type; T3-T4a N+ or T4b N-/+, ECOG 0-1, mandatory staging laparoscopy, D2 preferred; accrual December 2016 - June 2022; 682 planned, terminated early after 204 enrolled; modified ITT 194 (CRT 100, chemotherapy 94). SOX: oxaliplatin 130 mg/m2 day 1 plus S-1 twice daily days 1-14 every 3 weeks. Primary endpoint: 3-year DFS.",
    "Liu X, Jin J, Zhou M, et al. Preoperative chemoradiotherapy versus chemotherapy for locally advanced gastric cancer or gastroesophageal junction adenocarcinoma: a phase III randomized controlled trial from China. Cancer Commun (Lond) 2026;46:0006. "
    + PL("Preoperative Chemoradiotherapy versus Chemotherapy for Locally Advanced Gastric Cancer or Gastroesophageal Junction Adenocarcinoma: A Phase III Randomized Controlled Trial from China", "Liu", 2026, pmid=41625476, doi="10.34133/cancomm.0006") + ".",
    ("Outcomes (CRT vs chemotherapy), median follow-up 42.4 months:", [
        "3-year DFS 53.6% vs 53.9%; HR 1.02 (95% CI 0.70-1.50), p=0.913.",
        "3-year OS 62.8% vs 60.5%; HR 0.97 (95% CI 0.63-1.47 in the abstract, 0.64-1.47 in the results), p=0.874.",
        "R0 resection 81.0% vs 74.5% (p=0.052). pCR (ypT0N0) 12.0% (12/100) vs 2.1% (2/94), p=0.011. ypN0 42.0% vs 21.3%, p=0.005.",
        "Post hoc R0 subgroup: 3-year DFS 64.5% vs 65.7% (HR 1.10, 0.66-1.83).",
    ]),
    "Toxicity: grade 3 or higher gastrointestinal 14.0% vs 10.6% (p=0.519); haematological 31.0% vs 28.7% (p=0.756); severe anaemia 2.0% vs 9.6% (p=0.029); grade 3 or higher surgical complications 16.7% (15/90) vs 13.1% (11/84), p=0.532; anastomotic leak 3.3% vs 1.2%.",
    "Conclusion: preoperative CRT increased pCR and nodal downstaging but did not improve survival over preoperative SOX chemotherapy (trial closed early and underpowered).",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12857758/")],
   tags=["Closed early"])

CRITICS2 = E("CRITICS-II (Netherlands, DCCG/NKI) - first results", "3 preoperative strategies before D2 gastrectomy: arm 1 chemotherapy (DOC: docetaxel 50 mg/m2 plus oxaliplatin 100 mg/m2 day 1 plus capecitabine 850 mg/m2 days 1-14, every 3 weeks x4); arm 2 the same chemotherapy (number of cycles not read) followed by CRT 45 Gy in 25 fractions with weekly paclitaxel 50 mg/m2 plus carboplatin AUC 2; arm 3 CRT alone; stage IB-IIIC resectable gastric or GEJ adenocarcinoma with negative staging laparoscopy", [
    "Randomised phase II, 3-arm pick-the-winner design; 201 patients (68 / 65 / 68). Primary endpoint: 1-year event-free survival (EFS; efficacy threshold 75%, futility 60%).",
    "Verheij M, et al. CRITICS-II. J Clin Oncol 2026;44(suppl 2):283 (ASCO GI 2026). Protocol: Slagter AE, Jansen EPM, van Laarhoven HWM, et al. BMC Cancer 2018 (citation from search metadata only) "
    + PL("CRITICS-II: a multicentre randomised phase II trial of neo-adjuvant chemotherapy followed by surgery versus neo-adjuvant chemotherapy and subsequent chemoradiotherapy followed by surgery versus neo-adjuvant chemoradiotherapy followed by surgery in resectable gastric cancer", "Slagter", 2018, doi="10.1186/s12885-018-4770-2") + ".",
    ("Outcomes (arm 1 vs arm 2 vs arm 3; follow-up not read):", [
        "1-year EFS 68% (95% CI 58-80) vs 84% (CI printed as 75-84) vs 78% (69-88).",
        "1-year OS 74% (64-85) vs 89% (81-97) vs 84% (76-93).",
        "pCR 8% vs 20% vs 13%. R0 98% vs 91% vs 93%. pN0 55% vs 59% vs 57%. Median nodes examined 31 vs 23 vs 21.",
        "Preoperative compliance 81% vs 65% vs 84%; all treatment completed 79% vs 63% vs 78%.",
    ]),
    "Toxicity: grade 3-5 preoperative toxicity 56% vs 55% vs 43%; grade 3-4 AEs 49% overall; 4 grade 5 AEs (3 in arm 1, 1 in arm 2, none in arm 3); surgical complications 21% vs 15% vs 21%.",
    "Conclusion: chemotherapy alone (arm 1) did not meet the 75% 1-year EFS threshold; considering survival, surgical complications and pCR, total neoadjuvant chemotherapy followed by CRT was chosen as the regimen for further (phase III) study.",
], read=[("OncLive report of ASCO GI 2026", "https://www.onclive.com/view/data-support-further-research-for-neoadjuvant-chemo-plus-crt-in-resectable-gastric-adenocarcinoma")],
   tags=["Randomised phase II", "Congress report only", "Early results only", "Figures from a secondary report"])

ZHANG1998 = E("Zhang 1998 (China)", "preoperative RT 40 Gy (2 Gy per fraction) plus surgery vs surgery alone, adenocarcinoma of the gastric cardia", [
    "Randomised; 370 patients (preoperative RT 171, surgery alone 199), 1978-1989.",
    "Randomized clinical trial on the combination of preoperative irradiation and surgery in the treatment of adenocarcinoma of gastric cardia (AGC): report on 370 patients. Int J Radiat Oncol Biol Phys 1998;42(5):929-934 (authors not shown on the page read)."
    + sp(PL("Randomized clinical trial on the combination of preoperative irradiation and surgery in the treatment of adenocarcinoma of gastric cardia (AGC): report on 370 patients", "Zhang", 1998)) + ".",
    ("Outcomes (preoperative RT vs surgery alone), median follow-up more than 10 years:", [
        "Resectability 153 (90%) vs 158 (80%); radical resection 80% vs 62%.",
        "5- and 10-year OS, all patients: 30% and 20% vs 20% and 13%, p=0.0094; resected patients: 33% and 25% vs 22.5% and 16.6%, p=0.15.",
        "Nodal positivity 64% vs 85%. Among failures, locoregional recurrence 66% vs 75%; distant metastasis 24% in both arms.",
    ]),
    "Toxicity: 30-day operative mortality 0.6% vs 2.5%; anastomotic leak 2% vs 4%.",
    "Conclusion: preoperative RT improved resectability and survival in adenocarcinoma of the gastric cardia (the reviewer cautioned against extrapolating to all gastric cancers and queried the stratification and the definition of radical resection).",
], read=[("OncoLink journal scan", "https://oncolink.org/oncolink-library/journal-scans/gastrointestinal-cancer/randomized-clinical-trial-on-the-combination-of-preoperative-irradiation-and-surgery-in-the-treatment-of-adenocarcinoma-of-gastric-cardia-agc-report-on-370-patients")],
   tags=["Figures from a secondary report"])

CHEN2022 = E("Chen meta-analysis", "neoadjuvant chemoradiotherapy (NACRT) vs neoadjuvant chemotherapy (NACT), resectable gastric cancer", [
    "Meta-analysis of 7 randomised trials (5 phase II, 2 phase III), 601 patients (302 NACRT, 299 NACT); published before the final TOPGEAR results and PREACT.",
    "Chen J, Guo Y, Fang M, et al. Neoadjuvant chemoradiotherapy for resectable gastric cancer: a meta-analysis. Front Oncol 2022 (published 5 August 2022). "
    + PL("Neoadjuvant chemoradiotherapy for resectable gastric cancer: A meta-analysis", "Chen", 2022, doi="10.3389/fonc.2022.927119") + ".",
    ("Outcomes (NACRT vs NACT; no HR pooled):", [
        "1-year survival OR 3.51 (95% CI 1.40-8.81), p=0.007; 3-year survival OR 2.14 (1.30-3.50), p=0.003.",
        "pCR OR 4.39 (1.59-12.14), p=0.004 (3 studies); R0 OR 2.21 (1.39-3.50), p=0.0008 (5 studies).",
    ]),
    "Toxicity: gastrointestinal reactions more frequent with NACRT, OR 1.76 (1.09-2.85), p=0.02; no significant difference in anastomotic leak or abdominal infection.",
    "Conclusion: NACRT had advantages in efficacy and safety over NACT, but the trials were small and heterogeneous and long-term data were needed.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9388908/")],
   tags=["Meta-analysis"])

ZHUY2023 = E("Zhu Y meta-analysis", "neoadjuvant chemoradiotherapy (NACRT) vs neoadjuvant chemotherapy (NACT), locally advanced gastric cancer (including a GEJ subgroup)", [
    "Meta-analysis of 7 randomised trials plus retrospective studies (abstract: 17 studies, 6831 patients; results: 18 studies, 7075 patients - the counts are inconsistent in the paper); no analysis of randomised trials alone; published before the final TOPGEAR results, PREACT and Neo-CRAG.",
    "Zhu Y, Chen J, Sun X, et al. Survival and complications after neoadjuvant chemoradiotherapy versus neoadjuvant chemotherapy for locally advanced gastric cancer: a systematic review and meta-analysis. Front Oncol 2023 (published 9 May 2023). "
    + PL("Survival and complications after neoadjuvant chemoradiotherapy versus neoadjuvant chemotherapy for locally advanced gastric cancer: a systematic review and meta-analysis", "Zhu", 2023, doi="10.3389/fonc.2023.1177557") + ".",
    ("Outcomes (NACRT vs NACT):", [
        "3-year OS HR 0.89 (95% CI 0.82-0.96), p=0.002; 5-year OS HR 1.03 (0.99-1.07), p=0.839.",
        "pCR RR 3.39 (2.17-5.30); R0 RR 1.18 (1.09-1.29).",
        "3-year OS by site: gastric HR 0.90 (0.83-0.97); GEJ HR 1.03 (0.92-1.15), p=0.63.",
    ]),
    "Toxicity: oesophagitis RR 14.98 (3.82-58.69); no significant difference in anastomotic leak, chest infection or wound infection.",
    "Conclusion: NACRT might bring more survival benefit without significantly more adverse reactions, but the OS findings remain controversial (no 5-year OS difference; limited follow-up).",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10203550/")],
   tags=["Meta-analysis", "Includes non-randomised studies"])

RONELLENFITSCH = E("Ronellenfitsch network meta-analysis (oesophagogastric junction)", "preoperative chemoradiotherapy plus surgery vs pre- or perioperative chemotherapy plus surgery vs surgery alone, adenocarcinoma of the oesophagogastric junction (AEG)", [
    "Network meta-analysis of 17 randomised trials, 2549 patients with AEG (individual patient data from 14 trials, aggregate data from 3).",
    "Ronellenfitsch U, Friedrichs J, Barbier E, et al. Preoperative chemoradiotherapy vs chemotherapy for adenocarcinoma of the esophagogastric junction: a network meta-analysis. JAMA Netw Open 2024;7(8):e2425581. "
    + PL("Preoperative Chemoradiotherapy vs Chemotherapy for Adenocarcinoma of the Esophagogastric Junction: A Network Meta-Analysis", "Ronellenfitsch", 2024, pmid=39093560, doi="10.1001/jamanetworkopen.2024.25581") + ".",
    ("Outcomes:", [
        "OS, CRT vs chemotherapy: HR 1.04 (95% credible interval 0.83-1.28), not significant (about 15 fewer deaths per 1000 at 3 years with CRT).",
        "OS vs surgery alone: CRT HR 0.75 (0.62-0.90); chemotherapy HR 0.78 (0.64-0.91).",
        "R0 resection: CRT vs surgery OR 4.09 (2.26-8.48); chemotherapy vs CRT OR 0.41 (0.16-0.80).",
        "Postoperative mortality: CRT vs surgery OR 2.50 (0.66-10.56); chemotherapy vs CRT OR 0.44 (0.08-2.00). pCR not pooled.",
    ]),
    "Conclusion: both preoperative CRT and pre- or perioperative chemotherapy improved survival over surgery alone, with no difference between the two modalities, so the authors considered either acceptable for AEG.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11297377")],
   tags=["Meta-analysis"])

POET = E("POET (Germany) - long-term results", "preoperative chemotherapy alone vs induction chemotherapy followed by chemoradiotherapy, then surgery, locally advanced adenocarcinoma of the oesophagogastric junction", [
    "Randomised phase III, closed early because of poor accrual; 119 randomised and eligible patients. Primary endpoint: 3-year OS. Long-term report of the trial cited above (Stahl JCO 2009).",
    "Stahl M, Walz MK, Riera-Knorrenschild J, et al. Preoperative chemotherapy versus chemoradiotherapy in locally advanced adenocarcinomas of the oesophagogastric junction (POET): long-term results of a controlled randomised trial. Eur J Cancer 2017;81:183-190. "
    + PL("Preoperative chemotherapy versus chemoradiotherapy in locally advanced adenocarcinomas of the oesophagogastric junction (POET): Long-term results of a controlled randomised trial", "Stahl", 2017, pmid=28628843, doi="10.1016/j.ejca.2017.04.027") + ".",
    ("Outcomes (CRT vs chemotherapy; median follow-up not stated in the abstract):", [
        "3-year OS 46.7% vs 26.1%; 5-year OS 39.5% vs 24.4%; HR 0.65 (95% CI 0.42-1.01), p=0.055.",
        "Local progression-free survival HR 0.37 (0.16-0.85), p=0.01; patients free of local progression at 5 years 20 vs 12, p=0.03.",
    ]),
    "Toxicity: postoperative in-hospital mortality 10.2% vs 3.8%, p=0.26.",
    "Conclusion: the primary endpoint was not met, but the long-term data suggest that adding RT to preoperative chemotherapy improves local progression-free survival in locally advanced oesophagogastric junction adenocarcinoma.",
], read=[("Europe PMC abstract", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:28628843&resultType=core&format=json")],
   tags=["Abstract only", "Closed early"])

# ============================================================== target volumes

MATZINGER = E("EORTC-ROG expert opinion (Matzinger 2009)", "radiotherapy volume and treatment guidelines for neoadjuvant RT of adenocarcinomas of the gastro-oesophageal junction and the stomach", [
    "Expert consensus of the EORTC Radiation Oncology Group GI Working Party (not a trial). The CTV is based on a MEDLINE review (to August 2008) of the location and frequency of local recurrence and nodal involvement; prescription, planning and delivery by working-party consensus.",
    "Matzinger O, Gerber E, Bernstein Z, et al. EORTC-ROG expert opinion: radiotherapy volume and treatment guidelines for neoadjuvant radiation of adenocarcinomas of the gastroesophageal junction and the stomach. Radiother Oncol 2009;92(2):164-175. "
    + PL("EORTC-ROG expert opinion: Radiotherapy volume and treatment guidelines for neoadjuvant radiation of adenocarcinomas of the gastroesophageal junction and the stomach", "Matzinger", 2009, doi="10.1016/j.radonc.2009.03.018") + ".",
    "Content read: an individualised preoperative volume according to tumour location, covering the primary tumour and the draining regional nodes; nodal stations defined with the Japanese Classification of Gastric Carcinoma (2nd English edition), which assigns GEJ and gastric tumours to sub-sites with distinct lymphatic spread; the aim is to reduce variability in trials. The station-by-site tables and dose were not read.",
], read=[("ORBi (Universite de Liege) abstract record", "https://orbi.uliege.be/handle/2268/150877")],
   tags=["Abstract only"])

# ============================================================== palliative RT

TEY2017 = E("Tey meta-analysis (palliative RT)", "palliative RT (with or without chemotherapy) for bleeding, pain or obstruction from gastric cancer; non-comparative", [
    "Systematic review and meta-analysis of 7 retrospective observational studies, 291 patients; no randomised or prospective studies were found.",
    "Tey J, Soon YY, Koh WY, et al. Palliative radiotherapy for gastric cancer: a systematic review and meta-analysis. Oncotarget 2017 (published 20 February 2017). "
    + PL("Palliative radiotherapy for gastric cancer: a systematic review and meta-analysis", "Tey", 2017, doi="10.18632/oncotarget.15554") + ".",
    ("Outcomes (pooled response rates, as printed):", [
        "Bleeding 74% (95% CI 0.64-0.85), I2 68%; pain 67% (CI printed as 0.36-1.23); obstruction 68% (CI printed as 0.45-1.03).",
        "BED subgroup (122 patients): no significant difference in bleeding response between BED at least 39 Gy and less than 39 Gy (p=0.39; an RR printed as 1.53, 1.20-1.95, is inconsistent with this).",
        "Median survival in the individual studies about 2.1-5.3 months.",
    ]),
    "Toxicity: grade 3-4 acute toxicity up to 15% with RT alone and up to 25% with chemoradiotherapy.",
    "Conclusion: about two-thirds of patients benefit, most often for haemostasis; lower-BED regimens appear adequate; the optimal fractionation is unclear and prospective quality-of-life studies are needed.",
], read=[("PMC full text", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5421969/")],
   tags=["Meta-analysis", "Non-randomised studies only"])

VIANI2020 = E("Viani meta-analysis (dose-response for bleeding)", "palliative external beam RT for bleeding from gastric cancer, by dose (BED) and technique", [
    "Systematic review and meta-analysis (PRISMA/MOOSE) of 11 non-comparative studies (10 retrospective, 1 prospective), 409 patients.",
    "Viani GA, Arruda CV, Hamamura AC, et al. Palliative radiotherapy for gastric cancer: is there a dose relationship between bleeding response and radiotherapy? Clinics (Sao Paulo) 2020;75:e1644. "
    + PL("Palliative radiotherapy for gastric cancer: Is there a dose relationship between bleeding response and radiotherapy?", "Viani", 2020, doi="10.6061/clinics/2020/e1644") + ".",
    ("Outcomes:", [
        "Pooled bleeding response 0.77 (95% CI 0.73-0.81), I2 0%.",
        "By BED (Gy10): at least 40, 0.79 (0.7-0.8); 30-39, 0.79 (0.71-0.86); less than 30, 0.64 (0.5-0.7); p=0.0001 (abstract). Meta-regression of BED against response p less than 0.001.",
        "3D-RT 0.79 (0.74-0.84) vs 2D-RT 0.65 (0.56-0.75), p=0.021.",
        "Mean OS 3.31 months (2.73-3.9); time without bleeding 2.26 months (1.5-2.9); responders lived 75.8 days longer (51-99), p less than 0.0001 (4 studies, n=230).",
    ]),
    "Conclusion: palliative RT was highly effective for gastric bleeding, with a dose-response relationship with BED; the authors suggest a BED of more than 30 Gy10 and a 3D technique; no ideal cut-off was identified, and the retrospective studies carry bias.",
], read=[("SciELO full text", "https://www.scielo.br/j/clin/a/v59LdRs55WDNXbmWthBSJMv/?lang=en")],
   tags=["Meta-analysis", "Non-randomised studies only"])

TEY2019 = E("Tey 2019 phase II (Singapore; NCT01341756)", "palliative RT alone, 36 Gy in 12 daily fractions, symptomatic locally advanced gastric cancer (single arm, not randomised)", [
    "Prospective phase II; 52 enrolled, 50 treated; RT over about 2.5 weeks. Primary endpoint: symptom response (bleeding, pain, obstruction); the planned sample size was not reached because of slow accrual. Included because no randomised trial of palliative gastric RT was found.",
    "Tey J, Zheng H, Soon YY, et al. Palliative radiotherapy in symptomatic locally advanced gastric cancer: a phase II trial. Cancer Med 2019;8(4):1447-1458. "
    + PL("Palliative radiotherapy in symptomatic locally advanced gastric cancer: A phase II trial", "Tey", 2019, pmid=30790469, doi="10.1002/cam4.2021") + ".",
    ("Outcomes:", [
        "Bleeding response 40/50 (80%); pain 1/1; obstruction 2/2.",
        "Median survival 85 days (abstract; 83 days in the results).",
    ]),
    "Toxicity: grade 1-2 nausea 40%, fatigue 12%; grade 3 events in 2 patients (gastritis, anorexia).",
    "Conclusion: 36 Gy in 12 fractions was effective and well tolerated, improving fatigue, dysphagia and pain in a significant proportion of patients.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6488108/")],
   tags=["Non-randomised phase II"])

UNRES_CRT_NOTE = HTML("after:Chemo-RT",
    "<h4>Chemoradiotherapy for unresectable non-metastatic gastric cancer: randomised evidence 2000-2026</h4>"
    "<p>No randomised trials of chemoradiotherapy for unresectable, non-metastatic locally advanced gastric cancer published 2000-2026 were found in the December 2026 searches "
    "(only reviews, the neoadjuvant trials PREACT and Neo-CRAG on the " + wiki("Stomach/Resectable", "Resectable page")
    + ", and the ASTRO 2026 guideline recommendation of definitive RT with concurrent chemotherapy for patients who decline or are unfit for surgery, which is on the NeoRO page "
    + wiki("Stomach/Guidelines", "Gastric cancer guidelines") + ").</p>")

# ============================================================== boxes

BOXES = [
    (R, "after:Adjuvant_Chemo-RT",
     "Adjuvant chemoradiotherapy: CALGB 80101 full report and meta-analyses of adjuvant RT", "",
     [CALGB80101, VALENTINI, OHRI, WANGMJ]),
    (R, "after:Adjuvant_chemo_vs_Adjuvant_chemo-RT",
     "Adjuvant chemotherapy vs adjuvant chemoradiotherapy: newer randomised trials and meta-analyses", "",
     [ARTIST2, CRITICS, CRITICS_PP, WANG2026, QIAO2025, XIE2018, ZHU2012, KIM2012, LU2026, KHAN2025, HUANG2013]),
    (R, "after:Neoadjuvant_Chemo-RT",
     "Preoperative (chemo)radiotherapy: newer randomised trials and meta-analyses", "",
     [TOPGEAR, NEOCRAG, PREACT, CRITICS2, ZHANG1998, RONELLENFITSCH, ZHUY2023, CHEN2022]),
    (R, "after:Neoadjuvant_Chemo_versus_neoadjuvant_Chemo-RT",
     "POET: long-term results", "",
     [POET]),
    (R, "after:Guidelines",
     "Target volumes for preoperative RT",
     "The ASTRO 2026 clinical practice guideline on radiation therapy for gastric cancer and the other current guidelines are on the NeoRO page "
     + wiki("Stomach/Guidelines", "Gastric cancer guidelines") + ".",
     [MATZINGER]),
    (U, "after:Advanced",
     "Palliative radiotherapy for bleeding, pain or obstruction",
     "No randomised trials of palliative RT or of its dose-fractionation in gastric cancer were found; the evidence is retrospective series and one single-arm phase II trial.",
     [TEY2017, VIANI2020, TEY2019]),
    (U, None, None, None, [UNRES_CRT_NOTE]),
]

NAMES = {
    R: ["CALGB 80101 (full paper)", "Valentini MA", "Ohri MA", "Wang MJ MA",
        "ARTIST 2", "CRITICS", "CRITICS per-protocol analysis", "Wang 2026 (SOX vs SOX-CRT)", "Qiao 2025", "Xie 2018",
        "Zhu 2012", "Kim 2012", "Lu MA", "Khan MA", "Huang MA",
        "TOPGEAR", "Neo-CRAG", "PREACT", "CRITICS-II", "Zhang 1998", "Ronellenfitsch NMA", "Zhu Y MA", "Chen MA",
        "POET long-term", "EORTC-ROG target volumes (Matzinger 2009)"],
    U: ["Tey MA (palliative RT)", "Viani MA (palliative RT)", "Tey 2019 phase II"],
}

UNREADABLE = [
    "Sindelar 1993 (NCI randomised trial of intraoperative RT, Am J Surg 1993): no abstract or results read.",
    "Skoropad (preoperative RT 20 Gy plus surgery with or without IORT, Russia; long-term report J Surg Oncol 2002): no results read.",
    "ESTRO ACROP guidelines for delineation of lymph nodal areas in upper GI malignancies (Valentini, Radiother Oncol 2021): content not read.",
    "TOPGEAR NEJM 2024 full text: not read (PubMed browser check, Europe PMC rate-limited); figures from the ESMO abstract and news reports; DOI and toxicity tables not read.",
    "ARTIST 2: OS not reported in the abstract and full paper not readable; 95% CIs not read.",
    "Neo-CRAG: ASCO meeting abstract page (cookie error) and SSRN preprint not read; figures agree across an aggregator, news reports and a review on PMC; the 95% CIs appear only in the aggregator.",
    "Kwon 2010 (adjuvant FP/capecitabine-RT vs FP, n=61): not searched or read.",
    "JROSG 17-3 (prospective observational study of single-fraction palliative RT for gastric bleeding): not read.",
]
