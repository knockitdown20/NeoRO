"""Stomach update (December 2026), part E: advanced and metastatic gastric and GEJ adenocarcinoma
(first-line HER2-positive and HER2-negative systemic therapy, claudin 18.2 and FGFR2b, chemotherapy
backbone, second and later lines, surgery and HIPEC for limited metastatic disease, local RT for
oligometastases).

Every number comes from the research notes /mnt/project-files/neoro-notes/stomach/stomach_E_advanced.md
(23 Dec 2026), read at the sources listed in each entry's "Read at" line. Merged by gen_stomach.py.
"""
from neoro_lib import E, G, HTML, a, wiki
from stomach_common import PL, GR, refs, sp

P = "Stomach/Unresectable"
PLACE = "after:Advanced"

# ============================================================== First line, HER2-positive

TOGA = E("ToGA (122 centres, 24 countries; NCT01041404)", "trastuzumab plus chemotherapy (capecitabine or 5-FU plus cisplatin q3w x6) vs the same chemotherapy alone, HER2-positive advanced gastric or GEJ adenocarcinoma, first line", [
    "Open-label randomised phase III (1:1); 594 randomised (298 vs 296), 584 in the primary analysis (294 vs 290). Primary endpoint: OS. Trastuzumab dose not read.",
    "Bang YJ, Van Cutsem E, Feyereislova A, et al. Trastuzumab in combination with chemotherapy versus chemotherapy alone for treatment of HER2-positive advanced gastric or gastro-oesophageal junction cancer (ToGA): a phase 3, open-label, randomised controlled trial. Lancet 2010;376(9742):687-697."
    + sp(PL("Trastuzumab in combination with chemotherapy versus chemotherapy alone for treatment of HER2-positive advanced gastric or gastro-oesophageal junction cancer (ToGA): a phase 3, open-label, randomised controlled trial", "Bang", 2010, pmid=20728210, doi="10.1016/S0140-6736(10)61121-X")) + ".",
    ("Outcomes (trastuzumab vs chemotherapy alone), median follow-up 18.6 (IQR 11-25) vs 17.1 months (IQR 9-25):", [
        "Median OS 13.8 months (95% CI 12-16) vs 11.1 months (10-13); HR 0.74 (0.60-0.91), p=0.0046.",
    ]),
    "Toxicity: grade 3-4 AEs 68% vs 68%; cardiac AEs 6% vs 6%; nausea 67% vs 63%, vomiting 50% vs 46%, neutropenia 53% vs 57%.",
    "Conclusion: trastuzumab plus chemotherapy can be considered a new standard option for HER2-positive advanced gastric or GEJ cancer.",
], read=[("Europe PMC abstract", 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"10.1016/S0140-6736(10)61121-X"&resultType=core&format=json')],
   tags=["Abstract only"])

KN811 = E("KEYNOTE-811 (20 countries; NCT03615326)", "pembrolizumab 200 mg q3w vs placebo, both with trastuzumab and chemotherapy (CAPOX in 85%, otherwise 5-FU/cisplatin), HER2-positive advanced gastric or GEJ adenocarcinoma, first line", [
    "Randomised double-blind placebo-controlled phase III; 698 patients (350 vs 348), October 2018 - August 2021. Dual primary endpoints: PFS and OS (the first interim analysis gave ORR-based accelerated approval in May 2021).",
    "Janjigian YY, Kawazoe A, Bai Y, et al. Pembrolizumab plus trastuzumab and chemotherapy for HER2-positive gastric or gastro-oesophageal junction adenocarcinoma: interim analyses from the phase 3 KEYNOTE-811 randomised placebo-controlled trial. Lancet 2023;402(10418):2197-2208."
    + sp(PL("Pembrolizumab plus trastuzumab and chemotherapy for HER2-positive gastric or gastro-oesophageal junction adenocarcinoma: interim analyses from the phase 3 KEYNOTE-811 randomised placebo-controlled trial", "Janjigian", 2023, pmid=37871604, doi="10.1016/S0140-6736(23)02033-0")) + ".",
    "Final OS: Janjigian YY et al., ESMO Congress 2024, Abstract 1400O; published in N Engl J Med 13 September 2024 (volume and pages not read).",
    ("Second interim analysis (pembrolizumab vs placebo), median follow-up 28.3 vs 28.5 months:", [
        "All patients: PFS 10.0 vs 8.1 months, HR 0.72 (95% CI 0.60-0.87), p=0.0002; OS 20.0 vs 16.9 months, HR 0.87 (0.72-1.06), p=0.084.",
        "PD-L1 CPS 1 or more: PFS 10.8 vs 7.2 months, HR 0.70 (0.58-0.85); OS 20.5 vs 15.6 months, HR 0.79 (0.64-0.98).",
        "CPS less than 1 (52 per arm): PFS HR 1.17 (0.73-1.89); OS 16.1 vs 22.3 months, HR 1.61 (0.98-2.64).",
    ]),
    ("Final analysis, median follow-up 50.2 months (range 31.1-64.4), cut-off 20 March 2024:", [
        "OS 20.0 vs 16.8 months, HR 0.80 (95% CI 0.67-0.94), p=0.004; 36-month OS 28% vs 23%.",
        "CPS 1 or more (85% of patients): OS 20.1 vs 15.7 months, HR 0.79 (0.66-0.95), p=0.006. CPS less than 1: no benefit.",
        "PFS 10.0 vs 8.1 months, HR 0.73 (0.61-0.87). ORR 72.6% vs 60.1%; median duration of response 11.3 vs 9.5 months.",
        "OS HR in Asian patients 1.05 (0.77-1.43); non-Asian 0.72 (0.59-0.87).",
    ]),
    "Toxicity: interim, treatment-related grade 3 or higher AEs 58% vs 51%, serious 25% vs 23%, treatment-related deaths 4 (1%) vs 3 (1%). Final, grade 3-5 AEs 59% vs 51%; serious AEs 26% vs 23%; discontinuation 37% vs 34%.",
    "Conclusion: adding pembrolizumab to first-line trastuzumab and chemotherapy significantly improved PFS and, at the final analysis, OS, with benefit confined to PD-L1 CPS 1 or more.",
], read=[("ASCO Post (Lancet 2023 report)", "https://ascopost.com/articles/2023/11-november/adding-pembrolizumab-to-trastuzumab-and-chemotherapy-in-her2-positive-gastricgastroesophageal-junction-adenocarcinoma-keynote-811/"),
         ("MSK Synapse citation", "https://synapse.mskcc.org/synapse/works/212704"),
         ("ESMO news (final OS)", "https://esmo.org/oncology-news/adding-pembrolizumab-to-trastuzumab-and-chemotherapy-prolongs-os-in-first-line-treatment-for-unresectable-or-metastatic-her2-positive-gastric-gej-adenocarcinoma"),
         ("ASCO Post (ESMO 2024)", "https://ascopost.com/articles/2024/12-december/keynote-811-pembrolizumab-combination-in-first-line-setting-improves-overall-survival-in-gastric-cancer/")],
   tags=["Figures from a secondary report"])

HERIZON = E("HERIZON-GEA-01 (international)", "zanidatamab (HER2 bispecific; 1800 mg if less than 70 kg, 2400 mg if 70 kg or more, q3w) plus chemotherapy plus tislelizumab 200 mg q3w (n=302) vs zanidatamab plus chemotherapy (n=304) vs trastuzumab plus chemotherapy (n=308), CAPOX in 90%, HER2-positive advanced gastroesophageal adenocarcinoma, first line", [
    "Randomised open phase III (1:1:1); 914 patients. Primary endpoints: PFS by blinded central review and OS.",
    "Shitara K, Elimova E, Liu T, et al. N Engl J Med 2026;394(20):2002-2014 (title not read)."
    + sp(PL("HERIZON-GEA-01 zanidatamab plus chemotherapy with or without tislelizumab versus trastuzumab plus chemotherapy", "Shitara", 2026, doi="10.1056/NEJMoa2517729"))
    + ". Congress: Elimova E, Rha SY, Shitara K, et al. J Clin Oncol 2026;44(suppl 4):LBA285 (ASCO GI 2026). Update: Shitara K et al., ESMO 2026 abstract LBA79.",
    ("Primary analysis (triplet and doublet vs trastuzumab control), median follow-up 25.9 months (range 7.5-46.0):", [
        "PFS: triplet 12.4 (95% CI 9.8-18.5) vs control 8.1 (7.0-8.9) months, HR 0.63 (0.51-0.78), p less than 0.001; doublet 12.4 (9.8-14.5) months, HR 0.65 (0.52-0.81), p less than 0.001.",
        "Interim OS: triplet 26.4 (21.5-30.3) vs 19.2 (16.8-21.8) months, HR 0.72 (0.57-0.90), p=0.004; doublet 24.4 (20.4-30.0) months, HR 0.80 (0.64-1.01), p=0.06.",
        "ORR 70.7% (triplet), 69.6% (doublet), 65.7% (control).",
    ]),
    ("ESMO 2026 update (follow-up not read):", [
        "OS 27 vs 22.9 vs 19.6 months; HR vs trastuzumab: triplet 0.65 (0.52-0.80), doublet 0.76 (0.62-0.93); 3-year OS 39.8% vs 31.5% vs 22.9%.",
        "PFS HR 0.61 (0.50-0.76) and 0.65 (0.53-0.80). Triplet vs doublet not significant (not powered).",
    ]),
    "Toxicity: grade 3 or higher TRAEs 71.8-72.4% (triplet), 59% (doublet), 59.6-59.9% (control); diarrhoea most common (grade 3 or higher 25.2% vs 20% vs 12.9%); discontinuation for TRAEs 42.5-44.9% vs 34.4-35.1% vs 29.1%; TRAE deaths 2.4%, 0.3%, 1.3%.",
    "Conclusion: both zanidatamab regimens significantly improved PFS over trastuzumab-chemotherapy; the triplet with tislelizumab also significantly improved OS (doublet OS significant at the later update). No head-to-head comparison with the KEYNOTE-811 regimen.",
], read=[("OncLive", "https://www.onclive.com/view/zanidatamab-plus-chemo-tislelizumab-improves-survival-in-her2-gastroesophageal-adenocarcinoma"),
         ("ASCO Post (ASCO GI 2026)", "https://ascopost.com/articles/2026/02-february/novel-her2-targeted-bispecific-benefits-outcomes-in-gastroesophageal-cancer/"),
         ("Healio (ESMO 2026)", "https://www.healio.com/news/hematology-oncology/20261103/zanidatamab-regimens-confer-unprecedented-survival-for-gastroesophageal-adenocarcinoma")],
   tags=["Figures from a secondary report", "Congress report only (ESMO 2026 update)"])

# ============================================================== First line, HER2-negative: immunotherapy

CM649 = E("CheckMate 649 (175 sites, 29 countries; NCT02872116)", "nivolumab (360 mg q3w or 240 mg q2w) plus XELOX or FOLFOX vs chemotherapy alone (a third arm, nivolumab plus ipilimumab, n=409, not shown), previously untreated HER2-negative advanced gastric, GEJ or oesophageal adenocarcinoma", [
    "Randomised open-label phase III; March 2017 - April 2019; 1581 patients for nivolumab-chemotherapy vs chemotherapy (789 vs 792). Primary endpoints: OS and PFS in PD-L1 CPS 5 or more (473 vs 482).",
    "Janjigian YY, Shitara K, Moehler M, et al. First-line nivolumab plus chemotherapy versus chemotherapy alone for advanced gastric, gastro-oesophageal junction, and oesophageal adenocarcinoma (CheckMate 649): a randomised, open-label, phase 3 trial. Lancet 2021;398(10294):27-40."
    + sp(PL("First-line nivolumab plus chemotherapy versus chemotherapy alone for advanced gastric, gastro-oesophageal junction, and oesophageal adenocarcinoma (CheckMate 649): a randomised, open-label, phase 3 trial", "Janjigian", 2021, pmid=34102137, doi="10.1016/S0140-6736(21)00797-2")) + ".",
    "3-year update: Janjigian YY, et al. J Clin Oncol 2024 (page not read)."
    + sp(PL("CheckMate 649 3-year follow-up nivolumab plus chemotherapy advanced gastric gastroesophageal junction esophageal adenocarcinoma", "Janjigian", 2024, doi="10.1200/JCO.23.01601"))
    + ". 5-year update: Janjigian Y, Moehler M, Ajani J, et al. J Clin Oncol 2025;43(suppl 4):398 (ASCO GI 2025).",
    ("Primary report (nivolumab-chemotherapy vs chemotherapy), median follow-up 13.1 vs 11.1 months:", [
        "CPS 5 or more: OS 14.4 vs 11.1 months, HR 0.71 (98.4% CI 0.59-0.86), p less than 0.0001; PFS 7.7 vs 6.05 months, HR 0.68 (98% CI 0.56-0.81), p less than 0.0001.",
        "CPS 1 or more: OS HR 0.77 (99.3% CI 0.64-0.92), p less than 0.0001. All randomised: OS HR 0.80 (95% CI 0.68-0.94), p=0.0002.",
    ]),
    ("3-year update (minimum follow-up 36.2 months):", [
        "CPS 5 or more: OS HR 0.70 (95% CI 0.61-0.81), 36-month OS 21% vs 10%; PFS HR 0.70 (0.60-0.81); ORR 60% vs 45%.",
        "All patients: OS HR 0.79 (0.71-0.88), 36-month OS 17% vs 10%.",
    ]),
    ("5-year update (minimum follow-up 60.1 months, cut-off 28 May 2024):", [
        "CPS 5 or more: OS 14.4 (13.1-16.2) vs 11.1 (10.1-12.1) months, HR 0.71 (0.61-0.81); 5-year OS 16% vs 6%; PFS HR 0.71 (0.61-0.82).",
        "All randomised: OS 13.7 vs 11.6 months, HR 0.79 (0.71-0.88); 5-year OS 12% vs 6%.",
    ]),
    "Toxicity: grade 3-4 treatment-related AEs 59% vs 44%; treatment-related deaths 16 (2%) vs 4 (less than 1%); no new safety signals at 5 years.",
    "Conclusion: nivolumab plus chemotherapy gave superior OS and PFS with acceptable safety; benefit maintained at 3 and 5 years, largest at CPS 5 or more.",
], read=[("full text (PMC), primary", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8436782/"),
         ("ASCO Post (3-year JCO)", "https://ascopost.com/articles/2024/02-february/adding-first-line-nivolumab-to-chemotherapy-in-advanced-gastric-gastroesophageal-junction-and-esophageal-adenocarcinoma/"),
         ("Targeted Oncology (5-year)", "https://targetedonc.com/view/5-year-update-sustains-nivolumab-chemo-efficacy-in-frontline-gastric-gej-esophageal-cancer")],
   tags=["Figures from a secondary report (3- and 5-year)", "Congress report only (5-year)"])

KN859 = E("KEYNOTE-859 (33 countries)", "pembrolizumab 200 mg q3w (up to 35 cycles) vs placebo, both with investigator-choice chemotherapy (5-FU/cisplatin 108 vs 108; CAPOX 682 vs 681), HER2-negative advanced gastric or GEJ adenocarcinoma, first line", [
    "Randomised double-blind phase III; 1579 patients (790 vs 789), November 2018 - June 2021. Primary endpoint: OS.",
    "Rha SY, et al. Pembrolizumab plus chemotherapy versus placebo plus chemotherapy for HER2-negative advanced gastric cancer (KEYNOTE-859): a multicentre, randomised, double-blind, phase 3 trial. Lancet Oncol 2023 (volume and pages not read)."
    + sp(PL("Pembrolizumab plus chemotherapy versus placebo plus chemotherapy for HER2-negative advanced gastric cancer (KEYNOTE-859): a multicentre, randomised, double-blind, phase 3 trial", "Rha", 2023)),
    ("Outcomes (pembrolizumab vs placebo), median follow-up 31.0 months (IQR 23.0-38.3):", [
        "ITT: OS 12.9 (95% CI 11.9-14.0) vs 11.5 (10.6-12.1) months, HR 0.78 (0.70-0.87), p less than 0.0001; 24-month OS 28% vs 19%.",
        "CPS 1 or more: OS 13.0 vs 11.4 months, HR 0.74 (0.65-0.84), p less than 0.0001.",
        "CPS 10 or more: 15.7 vs 11.8 months, HR 0.65 (0.53-0.79), p less than 0.0001 (labelled PFS in the source read; the context suggests OS).",
        "CPS less than 1: OS HR 0.92 (0.73-1.17).",
    ]),
    "Toxicity: grade 3-4 treatment-related AEs 59% vs 49%; serious TRAEs 23% vs 19%; discontinuation 26% vs 20%; grade 3 or higher immune-mediated AEs 5%; treatment-related deaths 8 (1%) vs 16 (2%).",
    "Conclusion: significant and clinically meaningful OS improvement with manageable toxicity.",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/11-november/addition-of-first-line-pembrolizumab-to-chemotherapy-in-her2-negative-advanced-gastric-cancer/")],
   tags=["Figures from a secondary report"])

KN062 = E("KEYNOTE-062 (200 sites, 29 countries)", "pembrolizumab 200 mg q3w alone vs pembrolizumab plus chemotherapy vs chemotherapy (cisplatin 80 mg/m2 d1 plus 5-FU 800 mg/m2/d d1-5 or capecitabine 1000 mg/m2 bid d1-14, q3w), untreated advanced HER2-negative gastric or GEJ adenocarcinoma with PD-L1 CPS 1 or more", [
    "Randomised, partially blinded phase III (1:1:1); 763 patients (256 / 257 / 250), September 2015 - May 2017. Primary endpoints: OS (CPS 1 or more and 10 or more; non-inferiority margin 1.2 for pembrolizumab alone) and PFS.",
    "Shitara K, Van Cutsem E, Bang YJ, et al. Efficacy and safety of pembrolizumab or pembrolizumab plus chemotherapy vs chemotherapy alone for patients with first-line, advanced gastric cancer: the KEYNOTE-062 phase 3 randomized clinical trial. JAMA Oncol 2020;6(10) (print pages not read)."
    + sp(PL("Efficacy and safety of pembrolizumab or pembrolizumab plus chemotherapy vs chemotherapy alone for patients with first-line, advanced gastric cancer: the KEYNOTE-062 phase 3 randomized clinical trial", "Shitara", 2020, pmid=32880601, doi="10.1001/jamaoncol.2020.3370")) + ".",
    ("Outcomes, median follow-up 29.4 months (range 22.0-41.3):", [
        "Pembrolizumab vs chemotherapy, OS: CPS 1 or more 10.6 vs 11.1 months, HR 0.91 (99.2% CI 0.69-1.18), non-inferior; CPS 10 or more 17.4 vs 10.8 months, HR 0.69 (95% CI 0.49-0.97) (not formally tested).",
        "Pembrolizumab-chemotherapy vs chemotherapy, OS: CPS 1 or more 12.5 vs 11.1 months, HR 0.85 (95% CI 0.70-1.03), p=0.05; CPS 10 or more 12.3 vs 10.8 months, HR 0.85 (0.62-1.17), p=0.16.",
        "Pembrolizumab-chemotherapy vs chemotherapy, PFS (CPS 1 or more): 6.9 vs 6.4 months, HR 0.84 (0.70-1.02), p=0.04 (superiority threshold not met).",
    ]),
    "Toxicity: grade 3-5 treatment-related AEs 17% (pembrolizumab) vs 73% (pembrolizumab-chemotherapy) vs 69% (chemotherapy).",
    "Conclusion: pembrolizumab was non-inferior to chemotherapy for OS in CPS 1 or more with fewer AEs; neither pembrolizumab nor pembrolizumab-chemotherapy was superior to chemotherapy for OS or PFS; clinically meaningful benefit of pembrolizumab noted in CPS 10 or more and MSI-high tumours.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7489405/")])

ATT4 = E("ATTRACTION-4 (ONO-4538-37; Japan, South Korea, Taiwan)", "nivolumab 360 mg q3w vs placebo, both with oxaliplatin 130 mg/m2 d1 plus S-1 40 mg/m2 (SOX) or capecitabine 1000 mg/m2 bid d1-14 (CAPOX), q3w, HER2-negative unresectable advanced or recurrent gastric or GEJ cancer, Asian patients", [
    "Randomised double-blind phase II/III; 724 patients (362 vs 362), March 2017 - May 2018. Co-primary endpoints: centrally assessed PFS and OS.",
    "Kang YK, et al. Nivolumab plus chemotherapy versus placebo plus chemotherapy in patients with HER2-negative, untreated, unresectable advanced or recurrent gastric or gastro-oesophageal junction cancer (ATTRACTION-4): a randomised, multicentre, double-blind, placebo-controlled, phase 3 trial. Lancet Oncol 2022 (volume and pages not read)."
    + sp(PL("Nivolumab plus chemotherapy versus placebo plus chemotherapy in patients with HER2-negative, untreated, unresectable advanced or recurrent gastric or gastro-oesophageal junction cancer (ATTRACTION-4): a randomised, multicentre, double-blind, placebo-controlled, phase 3 trial", "Kang", 2022)),
    "3-year update: Boku N, Omori T, Shitara K, et al. Gastric Cancer 2024;27:1287-1301."
    + sp(PL("ATTRACTION-4 3-year update nivolumab plus chemotherapy HER2-negative gastric cancer", "Boku", 2024, doi="10.1007/s10120-024-01535-0")) + ".",
    ("Final analysis (nivolumab vs placebo), median follow-up 11.6 months (PFS interim) and 26.6 months (IQR 24.1-29.0; OS final):", [
        "PFS 10.5 (95% CI 8.4-14.8) vs 8.3 (7.0-9.4) months, HR 0.68 (98.51% CI 0.51-0.90), p=0.0007.",
        "OS 17.5 (15.7-20.8) vs 17.2 (15.2-19.7) months, HR 0.90 (95% CI 0.75-1.08), p=0.26.",
        "ORR 57% vs 48%; subsequent therapy 72% vs 73%.",
    ]),
    ("3-year update (cut-off 10 May 2021):", [
        "OS 17.45 vs 17.15 months, HR 0.89 (95% CI 0.75-1.05); 3-year OS 23.9% vs 19.4%.",
        "Central PFS 10.94 vs 8.48 months, HR 0.67 (0.55-0.82); 3-year PFS 27.4% vs 12.3%. ORR 57.5% vs 47.8%.",
    ]),
    "Toxicity: grade 3-4 AEs 57% vs 49%; treatment-related serious AEs 25% vs 14%; treatment-related deaths 3 vs 3; no new safety signals at 3 years.",
    "Conclusion: nivolumab plus oxaliplatin-based chemotherapy significantly improved PFS but not OS.",
], read=[("ASCO Post", "https://ascopost.com/articles/2022/01-january/addition-of-nivolumab-to-oxaliplatin-based-chemotherapy-for-her2-negative-unresectable-advanced-or-recurrent-gastric-or-gastroesophageal-junction-cancer/"),
         ("Springer full text (3-year)", "https://link.springer.com/article/10.1007/s10120-024-01535-0")],
   tags=["Figures from a secondary report (primary report)"])

ORIENT16 = E("ORIENT-16 (China, 62 hospitals; NCT03745170)", "sintilimab (3 mg/kg if less than 60 kg, otherwise 200 mg) q3w vs placebo, both with XELOX up to 6 cycles, then maintenance sintilimab or placebo plus capecitabine up to 24 months, unresectable HER2-negative gastric or GEJ adenocarcinoma, first line", [
    "Randomised double-blind phase III; 650 patients (327 vs 323), January 2019 - August 2020. Primary endpoint: OS (CPS 5 or more and all randomised).",
    "Xu J, Jiang H, Pan Y, et al. Sintilimab plus chemotherapy for unresectable gastric or gastroesophageal junction cancer: the ORIENT-16 randomized clinical trial. JAMA 2023;330(21):2064-2074."
    + sp(PL("Sintilimab plus chemotherapy for unresectable gastric or gastroesophageal junction cancer: the ORIENT-16 randomized clinical trial", "Xu", 2023, pmid=38051328, doi="10.1001/jama.2023.19918")) + ".",
    ("Outcomes (sintilimab vs placebo), median follow-up 18.8 months (IQR 13.8-22.6):", [
        "OS: CPS 5 or more 18.4 vs 12.9 months, HR 0.66 (95% CI 0.50-0.86), p=0.002; all randomised 15.2 vs 12.3 months, HR 0.77 (0.63-0.94), p=0.009.",
        "PFS: CPS 5 or more 7.7 vs 5.8 months, HR 0.63 (0.49-0.81); all 7.1 vs 5.7 months, HR 0.64 (0.52-0.77), p less than 0.001.",
    ]),
    "Toxicity: grade 3 or higher TRAEs 59.8% vs 52.5% (thrombocytopenia 24.7% vs 21.3%, neutropenia 20.1% vs 18.8%, anaemia 12.5% vs 8.8%).",
    "Conclusion: adding sintilimab to first-line chemotherapy significantly improved OS in all patients and in CPS 5 or more.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10698618/")])

RAT305 = E("RATIONALE-305 3-year follow-up (international)", "tislelizumab vs placebo, both with investigator-choice platinum/fluoropyrimidine chemotherapy, previously untreated HER2-negative advanced gastric or GEJ adenocarcinoma", [
    "Randomised double-blind placebo-controlled phase III; 997 patients (501 vs 496). Primary endpoint: OS in PD-L1 TAP 5% or more and ITT; 3-year analyses descriptive. (Primary report: see the separate entry below, read at the ESMO 2023 abstract.)",
    "Cruz-Correa M, Oh DY, Kato K, et al. Tislelizumab + chemotherapy in gastric cancer: long-term RATIONALE-305 randomized trial follow-up. Adv Ther 2025;43(1):165-183."
    + sp(PL("Tislelizumab + chemotherapy in gastric cancer: long-term RATIONALE-305 randomized trial follow-up", "Cruz-Correa", 2025, pmid=41251890, doi="10.1007/s12325-025-03415-0")) + ".",
    ("Outcomes (tislelizumab vs placebo), minimum follow-up 36.6 months (cut-off 28 February 2024):", [
        "TAP 5% or more: OS 16.4 (95% CI 13.6-19.1) vs 12.8 (12.0-14.5) months, HR 0.71 (0.59-0.86); PFS 7.2 vs 5.9 months, HR 0.69; 36-month OS 25.3% vs 14.3%.",
        "ITT: OS 15.0 (13.6-16.5) vs 12.9 (12.1-14.1) months, HR 0.79 (0.69-0.90); PFS 6.9 vs 6.2 months, HR 0.79 (0.68-0.91); 36-month OS 20.7% vs 13.4%.",
    ]),
    "Toxicity: grade 3 or higher TRAEs 54.0% vs 49.8%; serious TRAEs 22.7% vs 14.6%; grade 3 or higher immune-mediated AEs 7.6% vs 2.0%.",
    "Conclusion: durable, clinically meaningful OS and PFS benefit at 3 years, greater with PD-L1 TAP 5% or more.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12858542/")])

LEAP015 = E("LEAP-015 (global)", "lenvatinib 8 mg daily plus pembrolizumab 400 mg q6w plus CAPOX (4 cycles) or mFOLFOX6 (6 cycles), then lenvatinib plus pembrolizumab, vs CAPOX or mFOLFOX6 alone, untreated HER2-negative advanced gastroesophageal adenocarcinoma", [
    "Randomised open-label phase III (1:1); 880 patients (443 vs 437). Primary endpoints: OS and PFS (PD-L1 CPS 1 or more and all patients).",
    "Shitara K, Lorenzen S, Li J, et al. Lenvatinib plus pembrolizumab and chemotherapy versus chemotherapy in advanced metastatic gastroesophageal adenocarcinoma: the phase III, randomized LEAP-015 study. J Clin Oncol 2025;43(22):2502-2514."
    + sp(PL("Lenvatinib plus pembrolizumab and chemotherapy versus chemotherapy in advanced metastatic gastroesophageal adenocarcinoma: the phase III, randomized LEAP-015 study", "Shitara", 2025, pmid=40448579, doi="10.1200/JCO-25-00748")) + ".",
    ("Outcomes, median follow-up 32.2 months (CPS 1 or more) and 31.8 months (all):", [
        "OS (CPS 1 or more): 12.6 vs 12.9 months, HR 0.84 (95% CI 0.71-1.00), p=0.0244 (not significant against the 0.0204 boundary).",
        "PFS (interim): CPS 1 or more 7.3 vs 6.9 months, HR 0.75 (0.62-0.90), p=0.0012; all 7.2 vs 7.0 months, HR 0.78 (0.66-0.92). ORR 58.0% vs 43.9% (all).",
    ]),
    "Toxicity: grade 3 or higher drug-related AEs 65% vs 48-49%.",
    "Conclusion: PFS and ORR improved but OS did not; the PFS gain was clinically modest with more toxicity (the control arm had no PD-1 inhibitor).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12288889/")])

YOON = E("Yoon meta-analysis (17 phase III trials)", "immune checkpoint inhibitor (alone or with chemotherapy) vs chemotherapy or placebo in advanced gastroesophageal cancer; predictive value of PD-L1 CPS, MSI, histology and region", [
    "Systematic review and meta-analysis of 17 phase III randomised trials, 11,166 patients (first-line ICI-chemotherapy trials: CheckMate 648, ESCORT-1st, ORIENT-15, JUPITER-06, CheckMate 649, KEYNOTE-062, ATTRACTION-4, ORIENT-16, KEYNOTE-590).",
    "Yoon HH, Jin Z, Kour O, et al. Association of PD-L1 expression and other variables with benefit from immune checkpoint inhibition in advanced gastroesophageal cancer: systematic review and meta-analysis of 17 phase 3 randomized clinical trials. JAMA Oncol 2022;8(10):1456-1465."
    + sp(PL("Association of PD-L1 expression and other variables with benefit from immune checkpoint inhibition in advanced gastroesophageal cancer: systematic review and meta-analysis of 17 phase 3 randomized clinical trials", "Yoon", 2022, pmid=36006624, doi="10.1001/jamaoncol.2022.3707")) + ".",
    ("Outcomes:", [
        "Adenocarcinoma ICI-chemotherapy trials: OS HR 0.74 (95% CI 0.61-0.88) for CPS 10 or more vs 0.87 (0.76-0.99) for CPS less than 10.",
        "Pooled OS HR by histology: squamous 0.71 (0.67-0.77), adenocarcinoma 0.87 (0.80-0.96).",
        "MSI-high had the strongest predictive value, then PD-L1; small Asia vs non-Asia difference (12.9% favouring Asia in adenocarcinoma).",
    ]),
    "Conclusion: after MSI-high, tissue PD-L1 expression was the strongest predictor of ICI benefit; benefit was reduced with absent or low PD-L1.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9412834/")], tags=["Meta-analysis"])

# ============================================================== First line: claudin 18.2 and FGFR2b

SPOTLIGHT = E("SPOTLIGHT (20 countries)", "zolbetuximab 800 mg/m2 loading then 600 mg/m2 q3w plus mFOLFOX6 vs placebo plus mFOLFOX6, CLDN18.2-positive (at least 75% of tumour cells with moderate-strong membranous staining), HER2-negative advanced gastric or GEJ adenocarcinoma, first line", [
    "Randomised double-blind phase III; 565 patients (283 vs 282), June 2018 - April 2022. Primary endpoint: PFS by independent review.",
    "Shitara K, et al. Zolbetuximab plus mFOLFOX6 in patients with CLDN18.2-positive, HER2-negative, untreated, locally advanced unresectable or metastatic gastric or gastro-oesophageal junction adenocarcinoma (SPOTLIGHT): a multicentre, randomised, double-blind, phase 3 trial. Lancet 2023 (volume and pages not read)."
    + sp(PL("Zolbetuximab plus mFOLFOX6 in patients with CLDN18.2-positive, HER2-negative, untreated, locally advanced unresectable or metastatic gastric or gastro-oesophageal junction adenocarcinoma (SPOTLIGHT): a multicentre, randomised, double-blind, phase 3 trial", "Shitara", 2023)),
    ("Outcomes (zolbetuximab vs placebo), median follow-up 12.94 vs 12.65 months (PFS) and 22.14 vs 20.93 months (OS):", [
        "PFS 10.61 (95% CI 8.90-12.48) vs 8.67 (8.21-10.28) months, HR 0.75 (0.60-0.94), p=0.0066.",
        "OS 18.23 (16.43-22.90) vs 15.54 (13.47-16.53) months, HR 0.75 (0.60-0.94), p=0.0053; 24-month OS 39% vs 28%.",
    ]),
    "Toxicity: grade 3 or higher AEs 87% vs 78%; nausea 16% vs 6% and vomiting 16% vs 6% (grade not stated in the source); serious AEs 45% vs 44%; treatment-related deaths 5 (2%) vs 4 (1%).",
    "Conclusion: zolbetuximab plus mFOLFOX6 significantly prolonged PFS and OS in CLDN18.2-positive HER2-negative disease.",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/05-may/first-line-zolbetuximab-plus-mfolfox6-in-cldn182-positive-her2-negative-advanced-gastric-or-gastroesophageal-junction-adenocarcinoma/")],
   tags=["Figures from a secondary report"])

GLOW = E("GLOW (global; NCT03653507)", "zolbetuximab 800 mg/m2 then 600 mg/m2 plus CAPOX (capecitabine 1000 mg/m2 bid d1-14, oxaliplatin 130 mg/m2 d1, q21d x8) vs placebo plus CAPOX, CLDN18.2-positive HER2-negative advanced gastric or GEJ adenocarcinoma", [
    "Randomised double-blind phase III; 507 patients (254 vs 253), January 2019 - February 2022. Primary endpoint: PFS.",
    "Shah MA, Shitara K, Ajani JA, et al. Zolbetuximab plus CAPOX in CLDN18.2-positive gastric or gastroesophageal junction adenocarcinoma: the randomized, phase 3 GLOW trial. Nat Med 2023;29(8):2133-2141."
    + sp(PL("Zolbetuximab plus CAPOX in CLDN18.2-positive gastric or gastroesophageal junction adenocarcinoma: the randomized, phase 3 GLOW trial", "Shah", 2023, pmid=37524953, doi="10.1038/s41591-023-02465-7")) + ".",
    ("Outcomes (zolbetuximab vs placebo), median follow-up 12.62 vs 12.09 months (PFS) and 17.71 vs 18.43 months (OS):", [
        "PFS 8.21 vs 6.80 months, HR 0.687 (95% CI 0.544-0.866), p=0.0007.",
        "OS 14.39 vs 12.16 months, HR 0.771 (0.615-0.965), p=0.0118.",
    ]),
    "Toxicity: grade 3 or higher TEAEs 72.8% vs 69.9%; nausea 68.5% vs 50.2% (grade 3 or higher 8.7% vs 2.4%); vomiting 66.1% vs 30.9% (grade 3 or higher 12.2% vs 3.6%), mostly in cycle 1.",
    "Conclusion: zolbetuximab plus CAPOX is a potential new first-line therapy for CLDN18.2-positive HER2-negative disease, with manageable safety (mainly nausea and vomiting).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10427418/")])

FORT101 = E("FORTITUDE-101 (global)", "bemarituzumab (anti-FGFR2b; 15 mg/kg q2w plus 7.5 mg/kg on cycle 1 day 8) plus mFOLFOX6 vs placebo plus mFOLFOX6, untreated non-HER2-positive advanced gastric or GEJ cancer with FGFR2b overexpression (at least 10% of tumour cells 2+/3+ by central IHC)", [
    "Randomised double-blind phase III; 547 enrolled; FGFR2b 10% or more primary analysis set 324 (159 vs 165). Primary endpoint: OS.",
    "Rha SY, Pazo Cid RA, Montes AF, et al. ESMO Congress 2025, Abstract LBA10 (presented 20 October 2025). No journal publication seen.",
    ("Outcomes (bemarituzumab vs placebo):", [
        "Primary analysis (median follow-up 11.8 months, cut-off 9 December 2024): OS 17.9 vs 12.5 months, HR 0.61, p=0.005 (CI not read).",
        "Descriptive update (median follow-up 19.4 months, cut-off 20 June 2025): OS 14.5 vs 13.2 months, HR 0.82 (benefit attenuated).",
        "PFS 8.6 vs 6.7 months, HR 0.71.",
    ]),
    "Toxicity: grade 3 or higher TEAEs 71.3% vs 64.8%, driven by corneal events (punctate keratitis, epithelial defects, reduced visual acuity, mostly reversible); withdrawal for bemarituzumab-related AEs 28%.",
    "Conclusion: OS benefit significant at the primary analysis but attenuated with longer follow-up; the discussant judged it not practice changing (no PD-1 blockade in the control arm); FORTITUDE-102 (with nivolumab) awaited.",
], read=[("ASCO Post", "https://ascopost.com/articles/2025/12-december/primary-analysis-shows-survival-benefit-with-bemarituzumab-plus-chemotherapy-in-gastric-or-gastroesophageal-junction-cancer/")],
   tags=["Congress report only", "Figures from a secondary report"])

# ============================================================== First-line chemotherapy

REAL2 = E("REAL-2 (UK-led, 61 centres; ISRCTN51678883)", "2x2 factorial: ECF vs ECX vs EOF vs EOX (epirubicin with cisplatin or oxaliplatin, and infused 5-FU or capecitabine), previously untreated advanced oesophagogastric cancer", [
    "Randomised phase III, two-by-two factorial; 1002 patients. Primary endpoint: non-inferiority of OS for capecitabine vs 5-FU and for oxaliplatin vs cisplatin; predefined non-inferiority margin HR 1.23. Doses not read.",
    "Cunningham D, et al. Capecitabine and oxaliplatin for advanced esophagogastric cancer. N Engl J Med 2008;358(1):36-46 (author list not shown on the record read)."
    + sp(PL("Capecitabine and oxaliplatin for advanced esophagogastric cancer", "Cunningham", 2008, pmid=18172173)) + ".",
    ("Outcomes (follow-up not read):", [
        "HR for death, capecitabine vs 5-FU: 0.86 (95% CI 0.80-0.99); oxaliplatin vs cisplatin: 0.92 (0.80-1.10). Upper limits below the 1.23 margin, so non-inferiority was shown. The capecitabine CI is reproduced exactly as printed in the abstract record, although the point estimate is not centred in it.",
        "Median OS ECF 9.9, ECX 9.9, EOF 9.3, EOX 11.2 months; 1-year OS 37.7%, 40.8%, 40.4%, 46.8%.",
        "EOX vs ECF (secondary analysis): HR 0.80 (95% CI 0.66-0.97), p=0.02.",
        "PFS and response rates did not differ significantly between regimens.",
    ]),
    "Toxicity: capecitabine and 5-FU had similar toxicity; oxaliplatin vs cisplatin gave less grade 3-4 neutropenia, alopecia, renal toxicity and thromboembolism, and slightly more grade 3-4 diarrhoea and neuropathy.",
    "Conclusion: capecitabine and oxaliplatin are as effective as 5-FU and cisplatin; EOX is a first-line option over ECF.",
], read=[("Cancer Network summary", "https://www.cancernetwork.com/view/capecitabine-based-combination-proves-comparable-standard-therapy-esophagogastric-cancer"),
         ("BVS MEDLINE abstract record", "https://pesquisa.bvsalud.org/bvseps/resource/pt/mdl-18172173")],
   tags=["Abstract only"])

# ============================================================== Second and later lines

REGARD = E("REGARD (international)", "ramucirumab 8 mg/kg q2w plus best supportive care vs placebo plus BSC, advanced gastric or GEJ adenocarcinoma progressing after first-line chemotherapy", [
    "Randomised double-blind placebo-controlled phase III (2:1); 355 patients (238 vs 117). Primary endpoint: OS.",
    "Fuchs CS, Tomasek J, Yong CJ, et al. Ramucirumab monotherapy for previously treated advanced gastric or gastro-oesophageal junction adenocarcinoma (REGARD): an international, randomised, multicentre, placebo-controlled, phase 3 trial. Lancet 2014 (online 3 October 2013; volume and pages not read)."
    + sp(PL("Ramucirumab monotherapy for previously treated advanced gastric or gastro-oesophageal junction adenocarcinoma (REGARD): an international, randomised, multicentre, placebo-controlled, phase 3 trial", "Fuchs", 2014, doi="10.1016/S0140-6736(13)61719-5")) + ".",
    ("Outcomes (ramucirumab vs placebo):", [
        "OS 5.2 vs 3.8 months, HR 0.776 (95% CI 0.603-0.998), p=0.047.",
        "PFS 2.1 vs 1.3 months, HR 0.483 (0.376-0.620), p less than 0.0001. ORR 3.4% vs 2.6%; disease control 48.7% vs 23.1%.",
    ]),
    "Toxicity: grade 3 AEs 57% vs 58%; hypertension 16% vs 8% (grade 3 in 3 patients).",
    "Conclusion: single-agent ramucirumab significantly improved OS and PFS; toxicity similar to placebo apart from hypertension.",
], read=[("OncLive", "https://www.onclive.com/view/ramucirumab-improves-survival-in-advanced-gastric-cancer")],
   tags=["Figures from a secondary report"])

RAINBOW = E("RAINBOW (international)", "ramucirumab 8 mg/kg d1,15 plus paclitaxel 80 mg/m2 d1,8,15 q4w vs placebo plus paclitaxel, advanced gastric or GEJ adenocarcinoma progressing on or after first-line platinum/fluoropyrimidine", [
    "Randomised double-blind phase III; 665 patients (330 vs 335). Primary endpoint: OS.",
    "Wilke H, et al. Ramucirumab plus paclitaxel versus placebo plus paclitaxel in patients with previously treated advanced gastric or gastro-oesophageal junction adenocarcinoma (RAINBOW): a double-blind, randomised phase 3 trial. Lancet Oncol 2014 (volume and pages not read). First presented ASCO GI 2014, LBA7."
    + sp(PL("Ramucirumab plus paclitaxel versus placebo plus paclitaxel in patients with previously treated advanced gastric or gastro-oesophageal junction adenocarcinoma (RAINBOW): a double-blind, randomised phase 3 trial", "Wilke", 2014, doi="10.1016/S1470-2045(14)70420-6")),
    ("Outcomes (ramucirumab-paclitaxel vs placebo-paclitaxel; 95% CIs not read):", [
        "OS 9.6 vs 7.4 months, HR 0.807, p=0.0169.",
        "PFS 4.4 vs 2.9 months, HR 0.635, p less than 0.0001. ORR 28% vs 16%, p=0.0001; disease control 80% vs 64%.",
    ]),
    "Toxicity: grade 3 or higher AEs 82% vs 63%; grade 3 neutropenia 22% vs 16%, grade 4 19% vs 3%; more hypertension and fatigue (figures not read).",
    "Conclusion: ramucirumab plus paclitaxel significantly improved OS, PFS and response.",
], read=[("ASCO Post (ASCO GI 2014)", "https://ascopost.com/issues/february-15-2014/ramucirumab-plus-paclitaxel-improves-overall-survival-after-first-progression-in-metastatic-gastric-cancer.aspx"),
         ("Nat Rev Gastroenterol Hepatol commentary", "https://www.nature.com/articles/nrgastro.2014.174")],
   tags=["Congress report only", "Figures from a secondary report"])

COUGAR02 = E("COUGAR-02 (UK, 30 sites)", "docetaxel 75 mg/m2 q3w up to 6 cycles plus active symptom control (ASC) vs ASC alone, oesophagogastric adenocarcinoma progressing after first-line chemotherapy", [
    "Open-label randomised phase III; 168 patients (84 vs 84), April 2008 - April 2012. Primary endpoint: OS.",
    "Ford HER, Marshall A, Bridgewater JA, et al. Docetaxel versus active symptom control for refractory oesophagogastric adenocarcinoma (COUGAR-02): an open-label, phase 3 randomised controlled trial. Lancet Oncol 2014;15(1):78-86."
    + sp(PL("Docetaxel versus active symptom control for refractory oesophagogastric adenocarcinoma (COUGAR-02): an open-label, phase 3 randomised controlled trial", "Ford", 2014, doi="10.1016/S1470-2045(13)70549-7")) + ".",
    ("Outcomes (docetaxel vs ASC), median follow-up 12 months (IQR 10-21):", [
        "OS 5.2 (95% CI 4.1-5.9) vs 3.6 (3.3-4.4) months, HR 0.67 (0.49-0.92), p=0.01.",
        "Global quality of life similar (p=0.53); less pain (p=0.0008) and less dysphagia (p=0.02) with docetaxel.",
    ]),
    "Toxicity: grade 3-4 neutropenia 15% vs 0, infection 19% vs 3%, febrile neutropenia 7% vs 0; any grade 4 event 21% vs 4%.",
    "Conclusion: the authors recommended docetaxel as second-line treatment for refractory oesophagogastric adenocarcinoma.",
], read=[("University of Birmingham repository PDF", "https://research.birmingham.ac.uk/files/57128393/1_s2.0_S1470204513705497_main.pdf")])

ATT2 = E("ATTRACTION-2 2-year update (ONO-4538-12; Japan, South Korea, Taiwan, 49 sites)", "nivolumab 3 mg/kg q2w vs placebo, advanced gastric or GEJ cancer after at least 2 prior regimens", [
    "Randomised double-blind placebo-controlled phase III (2:1); 493 patients (330 vs 163); Asian patients only. Primary endpoint: OS.",
    "Primary report: Kang YK, Boku N, Satoh T, et al. Lancet 2017;390:2461-2471 (abstract figures in the separate entry for the primary report below)."
    + sp(PL("ATTRACTION-2 nivolumab in previously treated advanced gastric or gastro-oesophageal junction cancer", "Kang", 2017, doi="10.1016/S0140-6736(17)31827-5")) + ".",
    "Chen LT, Satoh T, Ryu MH, et al. A phase 3 study of nivolumab in previously treated advanced gastric or gastroesophageal junction cancer (ATTRACTION-2): 2-year update data. Gastric Cancer 2020;23(3):510-519."
    + sp(PL("A phase 3 study of nivolumab in previously treated advanced gastric or gastroesophageal junction cancer (ATTRACTION-2): 2-year update data", "Chen", 2020, pmid=31863227, doi="10.1007/s10120-019-01034-7")) + ".",
    ("Outcomes (nivolumab vs placebo), median follow-up 27.3 months (range 24.1-36.3):", [
        "OS 5.26 (95% CI 4.60-6.37) vs 4.14 (3.42-4.86) months, HR 0.62 (0.51-0.76), p less than 0.0001; 12-month OS 27.3% vs 11.6%; 24-month OS 10.6% vs 3.2%.",
        "PFS 1.61 vs 1.45 months, HR 0.60 (0.49-0.75); ORR 11.9% vs 0%.",
    ]),
    "Toxicity: grade 3-4 TRAEs 11.8% vs 4.3%; no major late-onset immune-related AEs.",
    "Conclusion: clinically meaningful long-term OS improvement with nivolumab in heavily pretreated Asian patients.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7165140/")])

TAGS = E("TAGS (international)", "trifluridine/tipiracil 35 mg/m2 bid d1-5 and 8-12 q28d plus BSC vs placebo plus BSC, metastatic gastric or GEJ cancer after at least 2 prior regimens", [
    "Randomised double-blind placebo-controlled phase III (2:1); 507 patients (337 vs 170). Primary endpoint: OS.",
    "Shitara K, Doi T, Dvorkin M, et al. Trifluridine/tipiracil versus placebo in patients with heavily pretreated metastatic gastric cancer (TAGS): a randomised, double-blind, placebo-controlled, phase 3 trial. Lancet Oncol 2018;19(11):1437-1448."
    + sp(PL("Trifluridine/tipiracil versus placebo in patients with heavily pretreated metastatic gastric cancer (TAGS): a randomised, double-blind, placebo-controlled, phase 3 trial", "Shitara", 2018, pmid=30355453, doi="10.1016/S1470-2045(18)30739-3")) + ".",
    ("Outcomes (trifluridine/tipiracil vs placebo):", [
        "OS 5.7 vs 3.6 months, HR 0.69 (95% CI 0.56-0.85), one-sided p=0.0003; 12-month OS 21.2% vs 13.0%.",
        "PFS 2.0 vs 1.8 months, HR 0.57 (0.47-0.70), p less than 0.0001.",
    ]),
    "Toxicity: grade 3 or higher AEs 79.4% vs 57.7%; grade 3-4 neutropenia 38.1% and anaemia 18.6% with trifluridine/tipiracil.",
    "Conclusion: trifluridine/tipiracil is an effective option in heavily pretreated metastatic gastric cancer.",
], read=[("ESMO news (ESMO World GI 2018)", "https://www.esmo.org/oncology-news/ESMO-World-GI-Congress-2018-Trifluridine-Tipiracil-Effective-in-Patients-with-Heavily-Pretreated-Metastatic-Gastric-Cancer"),
         ("MSK Synapse citation", "https://synapse.mskcc.org/synapse/works/134824")],
   tags=["Congress report only"])

DG04 = E("DESTINY-Gastric04 (Asia, Europe, South America)", "trastuzumab deruxtecan (T-DXd) 6.4 mg/kg q3w vs ramucirumab 8 mg/kg q2w plus paclitaxel 80 mg/m2 weekly, HER2-positive (IHC 3+ or IHC 2+/ISH-positive) metastatic gastric or GEJ adenocarcinoma progressing on trastuzumab-containing first-line therapy", [
    "Randomised open-label phase III (1:1); 494 patients. Primary endpoint: OS.",
    "Shitara K, van Cutsem E, Gumus M, et al. Trastuzumab deruxtecan or ramucirumab plus paclitaxel in gastric cancer. N Engl J Med 2025;393(4):336-348."
    + sp(PL("Trastuzumab deruxtecan or ramucirumab plus paclitaxel in gastric cancer", "Shitara", 2025, pmid=40454632, doi="10.1056/NEJMoa2503119")) + ".",
    ("Outcomes (T-DXd vs ramucirumab-paclitaxel):", [
        "OS 14.7 vs 11.4 months, HR 0.70 (95% CI 0.55-0.90), p=0.0044; 12-month OS 57.6% vs 48.9%.",
        "PFS 6.7 vs 5.6 months, HR 0.74 (0.59-0.92), p=0.0074. Confirmed ORR 44.3% vs 29.1%, p=0.0006.",
    ]),
    "Toxicity: grade 3 or higher AEs similar (rates not read); interstitial lung disease or pneumonitis 13.9% vs 1.3%, mostly low grade, no grade 4-5.",
    "Conclusion: T-DXd significantly improved OS, PFS and ORR over ramucirumab-paclitaxel in second-line HER2-positive disease.",
], read=[("ASCO Post (ASCO 2025 / NEJM)", "https://ascopost.com/articles/2025/06-june/in-second-line-setting-t-dxd-improves-survival-outcomes-in-her2-positive-gastric-or-gastroesophageal-junction-cancer/"),
         ("MSK Synapse citation", "https://synapse.mskcc.org/synapse/works/228139")],
   tags=["Figures from a secondary report"])

# ============================================================== Limited metastatic disease: surgery and HIPEC

REGATTA = E("REGATTA (JCOG0705/KGCA01; Japan and Korea; UMIN000001012)", "D1 gastrectomy (no resection of metastases except perigastric nodes) followed by chemotherapy vs chemotherapy alone (S-1 80 mg/m2/d d1-21 plus cisplatin 60 mg/m2 d8, q5w), advanced gastric cancer with a single non-curable factor (liver, peritoneum or para-aortic nodes)", [
    "Open-label randomised phase III; 175 patients (89 vs 86), February 2008 - September 2013. Primary endpoint: OS. Stopped early for futility at the first interim analysis (144 of 294 expected events).",
    "Fujitani K, Yang HK, Mizusawa J, et al. Gastrectomy plus chemotherapy versus chemotherapy alone for advanced gastric cancer with a single non-curable factor (REGATTA): a phase 3, randomised controlled trial. Lancet Oncol 2016;17(3):309-318."
    + sp(PL("Gastrectomy plus chemotherapy versus chemotherapy alone for advanced gastric cancer with a single non-curable factor (REGATTA): a phase 3, randomised controlled trial", "Fujitani", 2016, doi="10.1016/S1470-2045(15)00553-7")) + ".",
    ("Outcomes (chemotherapy alone vs gastrectomy plus chemotherapy), median follow-up 14.5 months (range 0.5-78.2):", [
        "2-year OS 31.7% (95% CI 21.7-42.2) vs 25.1% (16.2-34.9); median OS 16.6 (13.7-19.8) vs 14.3 (11.8-16.3) months; HR 1.09 (0.78-1.52), one-sided p=0.70.",
    ]),
    "Toxicity (chemotherapy alone vs gastrectomy plus chemotherapy): grade 3-4 leucopenia 3% vs 18%, neutropenia 32% vs 42%, anorexia 12% vs 29%, nausea 5% vs 15%; one treatment-related death per arm.",
    "Conclusion: gastrectomy gave no survival benefit; chemotherapy alone remained the standard for advanced gastric cancer with a single non-curable factor.",
], read=[("full-text PDF (Rutgers CINJ copy)", "https://cinj.org/sites/cinj/files/documents/Gastrectomy%20plus%20chemotherapy%20versus%20chemotherapy%20alone%20for%20advanced%20gastric%20cancer%20with%20a%20single%20non-curable%20factor%20%28REGATTA%29.pdf")])

RENAISSANCE = E("RENAISSANCE (AIO-FLOT5 / IKF-575; Germany)", "after 4 cycles of FLOT (with trastuzumab if HER2-positive, nivolumab if PD-L1-positive) without progression: resection of primary and metastases followed by further FLOT vs further FLOT alone, treatment-naive limited-metastatic gastric or GEJ adenocarcinoma (retroperitoneal nodes only, or at most one potentially resectable extra-abdominal or organ site)", [
    "Randomised phase III; 183 registered, recruitment halted for slow accrual; 141 randomised, ITT 139 (67 vs 72). Primary endpoint: OS (ITT), not met.",
    "Al-Batran SE, et al. ASCO Annual Meeting 2024 (abstract number not read; no journal publication found). Protocol: BMC Cancer 2017.",
    ("Outcomes (surgery vs chemotherapy alone; HR, CI and p not read):", [
        "Median OS 10 vs 14 months; curves crossed because of early surgical mortality.",
        "Exploratory: retroperitoneal-node-only disease 30 vs 17 months (5-year OS 38% vs 19%); peritoneal disease 12 vs 19 months; non-responders 13 vs 22 months.",
    ]),
    "Toxicity: surgery performed in 91% of the surgery arm, R0 82%; 30-day mortality 3%, 90-day 8%; postoperative FLOT completed by 42% vs 71%.",
    "Conclusion: limited benefit from surgery after FLOT in the overall limited-metastatic population; possible benefit in retroperitoneal-node-only disease needs further study.",
], read=[("GI Oncology Now", "https://www.gioncologynow.com/post/phase-3-ikf-575-renaissance-trial-surgery-after-flot-in-limited-metastatic-gastric-cancer")],
   tags=["Congress report only", "Figures from a secondary report", "Early results only"])

GASTRIPEC = E("GASTRIPEC-I (Germany)", "cytoreductive surgery (CRS) plus HIPEC (mitomycin C 15 mg/m2 plus cisplatin 75 mg/m2, 60 min, 42 C) vs CRS alone, both with perioperative chemotherapy, gastric cancer with synchronous biopsy-proven peritoneal metastases, age 18-75", [
    "Randomised open-label phase III; 105 patients (52 vs 53), March 2014 - June 2018; stopped early for slow accrual. Primary endpoint: OS.",
    "Rau B, Lang H, Koenigsrainer A, et al. Effect of hyperthermic intraperitoneal chemotherapy on cytoreductive surgery in gastric cancer with synchronous peritoneal metastases: the phase III GASTRIPEC-I trial. J Clin Oncol 2024;42(2):146-156."
    + sp(PL("Effect of hyperthermic intraperitoneal chemotherapy on cytoreductive surgery in gastric cancer with synchronous peritoneal metastases: the phase III GASTRIPEC-I trial", "Rau", 2024, pmid=37906724, doi="10.1200/JCO.22.02867")) + ".",
    ("Outcomes (CRS plus HIPEC vs CRS alone), follow-up 30 months after randomisation or death:", [
        "Median OS 14.9 months in both arms (97.2% CI 8.7-17.7 vs 7.0-19.4), p=0.1647; Cox HR 0.72 (95% CI 0.39-1.32).",
        "PFS 7.1 vs 3.5 months, p=0.047; other distant metastasis-free survival 10.2 vs 9.2 months, p=0.0286.",
        "Complete cytoreduction 53.8% vs 41.5%; more than half of patients never reached surgery.",
    ]),
    "Toxicity: grade 3 or higher AEs 43.6% vs 38.1% (p=0.79); one treatment-related death (renal failure) with HIPEC.",
    "Conclusion: HIPEC added to CRS did not improve OS; PFS and metastasis-free survival were better without more toxicity. Underpowered (closed early).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10824373/")])

PERISCOPE2 = E("PERISCOPE II (Netherlands-led European multicentre)", "gastrectomy plus CRS plus HIPEC vs continued systemic therapy alone, after at least 3 cycles of systemic therapy without progression, gastric adenocarcinoma with limited peritoneal metastases (PCI less than 7) and/or positive peritoneal cytology", [
    "Randomised controlled phase III; 102 patients (51 vs 51). Primary endpoint: OS. Closed early for futility after an unplanned commissioned interim analysis.",
    "Quik JSE, Vollebergh MA, Retel VP, et al.; PERISCOPE II consortium. Systemic therapy, gastrectomy, cytoreductive surgery, and hyperthermic intraperitoneal chemotherapy versus systemic therapy alone for gastric cancer with limited peritoneal metastases (PERISCOPE II): final results of a multicentre, randomised, controlled, phase 3 trial after an unplanned commissioned interim analysis. Lancet Oncol 2026;27(8):1031-1042."
    + sp(PL("Systemic therapy, gastrectomy, cytoreductive surgery, and hyperthermic intraperitoneal chemotherapy versus systemic therapy alone for gastric cancer with limited peritoneal metastases (PERISCOPE II): final results of a multicentre, randomised, controlled, phase 3 trial after an unplanned commissioned interim analysis", "Quik", 2026, doi="10.1016/S1470-2045(26)00144-0"))
    + ". First presented ESMO 2025.",
    ("Outcomes (systemic therapy vs surgery plus HIPEC):", [
        "Median OS 16.6 months (95% CI 14.1-21.9) vs 15.7 months (11.4-25.5); HR 1.10 (0.69-1.74), p=0.70.",
        "Per protocol (ESMO 2025): 17.3 vs 15.2 months, HR 0.65, p=0.12. PFS not significantly different.",
    ]),
    "Toxicity: grade 3 or higher AEs 20% vs 42%; serious AEs 6% vs 44% (ileus 17%, anastomotic leak 13% in the surgery arm); 3 treatment-related deaths by day 100, all in the surgery arm.",
    "Conclusion: gastrectomy, CRS and HIPEC gave no survival benefit over systemic therapy alone and caused considerably more serious toxicity.",
], read=[("EM-Consulte abstract (Lancet Oncol)", "https://www.em-consulte.com/article/1831234/resume/systemic-therapy-gastrectomy-cytoreductive-surgery"),
         ("NKI news", "https://www.nki.nl/news-events/news/results-of-the-periscope-ii-study-published"),
         ("OncoDaily (ESMO 2025)", "https://oncodaily.com/oncolibrary/periscope-ii-trial-gastric-cancer-esmo25")],
   tags=["Abstract only"])

OLIGO_RT = E("Radiotherapy or SBRT for oligometastatic gastric cancer", "no published randomised results", [
    "No published phase III results of RT or SBRT for oligometastatic gastric cancer were found. A 2024 review (Yasufuku et al., Cancers 2024) stated that no randomised evidence yet shows a benefit of local therapy over chemotherapy for gastric oligometastases."
    + sp(PL("Yasufuku review local therapy gastric cancer oligometastases", "Yasufuku", 2024, doi="10.3390/cancers16030673")) + ".",
    "Ongoing: SOCRATE (NCT06922279; IRCCS, Italy), phase III, 108 patients planned: systemic therapy with or without RT to the primary GTV and SBRT to oligometastases; endpoint aimed at the proportion of asymptomatic patients; status active, not recruiting.",
    "SURGIGAST (NCT03042169; gastrectomy plus chemotherapy vs chemotherapy for oligometastatic stage IV) was terminated after 6 patients, without results.",
], read=[("SOCRATE registry listing (ctv.veeva.com)", "https://ctv.veeva.com/study/first-line-gastroesophageal-metastatic-cancer-primary-and-distant-if-oligometastatic-lesions-direc"),
         ("Yasufuku review (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10854838/"),
         ("SURGIGAST registry listing (ctv.veeva.com)", "https://ctv.veeva.com/study/surgical-resection-plus-chemotherapy-versus-chemotherapy-alone-in-oligometastatic-stage-iv-gastric-c")])

BOXES = [
    (P, PLACE, "First-line HER2-positive disease", "",
     [TOGA, KN811, HERIZON]),
    (P, PLACE, "First-line HER2-negative disease: immunotherapy", "",
     [CM649, KN859, KN062, ATT4, ORIENT16, RAT305, LEAP015, YOON]),
    (P, PLACE, "First-line: claudin 18.2 and FGFR2b", "",
     [SPOTLIGHT, GLOW, FORT101]),
    (P, PLACE, "First-line chemotherapy", "",
     [REAL2]),
    (P, PLACE, "Second and later lines", "",
     [REGARD, RAINBOW, COUGAR02, ATT2, TAGS, DG04]),
    (P, PLACE, "Limited metastatic disease: surgery and HIPEC", "",
     [REGATTA, RENAISSANCE, GASTRIPEC, PERISCOPE2, OLIGO_RT]),
]

NAMES = {P: [
    "ToGA", "KEYNOTE-811 (incl. final OS)", "HERIZON-GEA-01",
    "CheckMate 649 (incl. 3- and 5-year)", "KEYNOTE-859", "KEYNOTE-062", "ATTRACTION-4 (incl. 3-year)",
    "ORIENT-16", "RATIONALE-305 3-year", "LEAP-015", "Yoon MA",
    "SPOTLIGHT", "GLOW", "FORTITUDE-101",
    "REAL-2",
    "REGARD", "RAINBOW", "COUGAR-02", "ATTRACTION-2 2-year", "TAGS", "DESTINY-Gastric04",
    "REGATTA", "RENAISSANCE", "GASTRIPEC-I", "PERISCOPE II",
]}

UNREADABLE = [
    "KEYNOTE-859 longer follow-up: not searched.",
    "RAINBOW journal abstract and HR 95% CIs: not read; congress figures used.",
    "REGARD journal abstract: not read; secondary report figures used.",
    "RENAISSANCE hazard ratio and abstract: not found; no journal publication; secondary report used.",
    "HERIZON-GEA-01 NEJM 2026 paper: not read directly (title not seen); figures from OncLive, ASCO Post and Healio.",
    "CheckMate 649 nivolumab plus ipilimumab arm: no efficacy figures read; not added.",
    "SOCRATE (NCT06922279) clinicaltrials.gov entry: reCAPTCHA; read via a registry listing instead.",
]
