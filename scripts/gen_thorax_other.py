#!/usr/bin/env python3
"""NeoRO update files for the Thorax section parent page, Thorax/Anatomy, mesothelioma, thymoma,
thymic carcinoma, and a new NeoRO page on lung carcinoids (December 2026).

Covers: Thorax (signpost box), Thorax/Anatomy (OAR and cardiac contouring atlases), Mesothelioma and
its Overview/Staging/Randomized/Guidelines subpages (MARS, SAKK 17/04, MARS 2, Aviano trial of
radical hemithoracic RT, SMART and PIT tract-RT trials, tract-RT meta-analysis, MAPS, CheckMate 743
5-year update, IND.227, BEAT-meso, DREAM3R; IASLC 9th-edition staging proposals; ESMO 2022, ASCO 2018
and 2025, ERS/ESTS/EACTS/ESTRO 2020 and BTS 2018 guidance), Thymoma and its subpages (PORT
meta-analyses, RADIORYTHMIC, IASLC 9th-edition proposals, ESMO 2015 and ITMIG guidance),
Thymic_Carcinoma, and NeoRO page Carcinoid/Lung (ESMO 2021 and ENETS 2025 guidance).
Pages left unchanged (nothing guideline-level found): Mediastinal_mass, Primary_Cardiac_Tumor,
Cardiac_metastasis, Tumors_of_the_Great_Vessels.

Numbers were read at the sources linked in each entry's "Read at" line during the December 2026
research session (notes: /home/claude/notes/thorax_other.md).
Run: cd scripts && python3 gen_thorax_other.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-23"

# ------------------------------------------------------------------ cross-links
NSCLC = wiki("NSCLC", "NSCLC")
SCLC = wiki("SCLC", "SCLC")
ESO = wiki("Esophagus", "Esophagus")
MESO = wiki("Mesothelioma", "Mesothelioma")
MESO_OV = wiki("Mesothelioma/Overview", "Mesothelioma overview")
MESO_RCT = wiki("Mesothelioma/Randomized", "Mesothelioma randomized evidence")
MESO_G = wiki("Mesothelioma/Guidelines", "Mesothelioma guidelines")
MESO_ST = wiki("Mesothelioma/Staging", "Mesothelioma staging")
THYM = wiki("Thymoma", "Thymoma")
THYM_OV = wiki("Thymoma/Overview", "Thymoma overview")
THYM_G = wiki("Thymoma/Guidelines", "Thymoma guidelines")
THYM_ST = wiki("Thymoma/Staging", "Thymoma staging")
THYM_RCT = wiki("Thymoma/Randomized", "Thymoma randomized evidence")
TC = wiki("Thymic_Carcinoma", "Thymic carcinoma")
LUNGMET = wiki("Palliation/Lung_metastases", "Lung metastases")
SVC = wiki("Palliation/SVC_Syndrome", "SVC syndrome")
AMYL = wiki("Benign/Amyloidosis", "Tracheobronchial amyloidosis")
ARR = wiki("Arrythmia", "Arrhythmia (cardiac radioablation)")
CARC = wiki("Carcinoid/Lung", "Lung carcinoid")
ANAT = wiki("Thorax/Anatomy", "Thoracic anatomy")

# ================================================================== MESOTHELIOMA: radical surgery and RT

MARS = E("MARS (UK, 12 hospitals; Treasure 2011)", "extrapleural pneumonectomy (EPP) followed by hemithoracic RT vs no EPP, after platinum chemotherapy", [
    "Randomised feasibility trial, October 2005-November 2008; 112 registered, 50 randomised (24 EPP, 26 no EPP). The EPP arm had EPP followed by postoperative hemithorax RT; the no-EPP arm continued local oncological management (chemotherapy, palliative RT or other surgery allowed). Analysis by intention to treat.",
    "Treasure T, Lang-Lazdunski L, Waller D, et al. Extra-pleural pneumonectomy versus no extra-pleural pneumonectomy for patients with malignant pleural mesothelioma: clinical outcomes of the Mesothelioma and Radical Surgery (MARS) randomised feasibility study. Lancet Oncol 2011;12(8):763-772. "
    + doi("10.1016/S1470-2045(11)70149-8") + ", " + pm(21723781) + ".",
    ("Outcomes:", [
        "Median overall survival 14.4 months (EPP; 95% CI 5.3-18.7) vs 19.5 months (no EPP; 13.4 to not reached). Unadjusted HR 1.90 (0.92-3.93), p=0.082; adjusted for sex, histology, stage and age HR 2.75 (1.21-6.26), p=0.016.",
        "12-month survival 52.2% vs 73.1%.",
        "Of 24 patients allocated EPP, 16 completed it and 8 received radical RT.",
        "Quality of life: no statistically significant differences (few questionnaires returned).",
    ]),
    "Toxicity: perioperative deaths 3 of 24 allocated EPP (12.5%); serious adverse events 10 (EPP) vs 2.",
    "Conclusion: no evidence of benefit from EPP within trimodal therapy; EPP may harm patients, and a larger trial was judged not feasible.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3148430")], tags=["Feasibility trial: 50 patients"])

SAKK1704 = E("SAKK 17/04 (Switzerland, Belgium, Germany; 14 hospitals)", "hemithoracic RT vs no RT after neoadjuvant chemotherapy and EPP", [
    "Two-part trial (NCT00334594). Part 1: neoadjuvant chemotherapy then EPP in 151 patients; 113 (75%) had EPP and 96 (64%) a complete macroscopic resection (R0-1). Part 2: 54 randomised 1:1 (27 per arm) to hemithoracic RT or no RT; 25 of 27 completed RT, median dose 55.9 Gy (IQR 46.8-56.0). Primary endpoint of part 2: locoregional relapse-free survival.",
    "Stahel RA, Riesterer O, Xyrafas A, et al. Neoadjuvant chemotherapy and extrapleural pneumonectomy of malignant pleural mesothelioma with or without hemithoracic radiotherapy (SAKK 17/04): a randomised, international, multicentre phase 2 trial. Lancet Oncol 2015;16(16):1651-1658. "
    + doi("10.1016/S1470-2045(15)00208-9") + ", " + pm(26538423) + ".",
    ("Outcomes:", [
        "Median locoregional relapse-free survival from surgery 7.6 months (no RT; 95% CI 4.5-10.7) vs 9.4 months (RT; 6.5-11.9); no hazard ratio in the abstract. Median follow-up 54.2 months.",
        "Median overall survival 20.8 months (no RT) vs 19.3 months (RT), as tabulated in the Cochrane review of radical multimodality therapy (CD012605.pub2).",
    ]),
    "Toxicity (RT arm): grade 3 or worse nausea or vomiting 11%, oesophagitis 7%, pneumonitis 7%; one death from pneumonitis.",
    "Conclusion: the findings do not support routine hemithoracic RT after neoadjuvant chemotherapy and EPP.",
], read=[("abstract (BORIS, University of Bern)", "https://boris.unibe.ch/75368"),
         ("Cochrane review tables", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD012605.pub2/references")],
   tags=["Randomised phase II", "Abstract only"])

MARS2 = E("MARS 2 (UK, 26 hospitals; NCT02040272)", "(extended) pleurectomy decortication plus chemotherapy vs chemotherapy alone, resectable pleural mesothelioma", [
    "Open-label pragmatic phase III superiority trial, June 2015-January 2021; 335 randomised 1:1 after two cycles of platinum-pemetrexed (169 surgery, 166 chemotherapy alone), then two to four further cycles in both arms. Primary endpoint: overall survival. RT was not part of the protocol (given during follow-up in 19% vs 18%).",
    "Lim E, Waller D, Lau K, et al. Extended pleurectomy decortication and chemotherapy versus chemotherapy alone for pleural mesothelioma (MARS 2): a phase 3 randomised controlled trial. Lancet Respir Med 2024;12(6):457-466. "
    + doi("10.1016/S2213-2600(24)00119-X") + ", " + pm(38740044) + ".",
    ("Outcomes (median follow-up 22.4 months):", [
        "Median overall survival 19.3 months (surgery) vs 24.8 months (chemotherapy alone); restricted mean survival difference at 2 years -1.9 months (95% CI -3.4 to -0.3), p=0.019; HR over the first 42 months 1.28 (1.02-1.60), p=0.032.",
        "2-year survival 41% vs 52%; 5-year survival 14% vs 13%.",
        "Median progression-free survival 10.6 vs 11.0 months, HR 0.90 (0.72-1.11), p=0.33.",
        "Quality of life (EORTC and EQ-5D) favoured chemotherapy alone; mean QALYs 1.02 vs 1.21.",
    ]),
    "Toxicity: 318 vs 169 grade 3 or worse serious adverse events (incidence rate ratio 3.6, 95% CI 2.3-5.5, p<0.0001); in-hospital and 30-day mortality after surgery 4% each.",
    "Conclusion: extended pleurectomy decortication was associated with worse survival to 2 years and more serious adverse events than chemotherapy alone.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/11136673")])

TROVO = E("Aviano, Italy (Trovo 2021)", "radical hemithoracic RT vs palliative RT after lung-sparing (non-radical) surgery and chemotherapy, non-metastatic pleural mesothelioma", [
    "Randomised phase III, 1:1, August 2014-May 2018; 108 patients (55 radical hemithoracic RT, 53 palliative RT). Radical arm: 50 Gy in 25 fractions to the involved pleural cavity with a simultaneous integrated boost to 60 Gy on gross residual disease. Control arm: 20-30 Gy in 5-10 fractions to symptomatic sites (as reported from the ESTRO 38 presentation). Primary endpoint: overall survival.",
    "Trovo M, Relevant A, Polesel J, et al. Radical hemithoracic radiotherapy versus palliative radiotherapy in non-metastatic malignant pleural mesothelioma: results from a phase III randomized clinical trial. Int J Radiat Oncol Biol Phys, published online 28 November 2020 (2021 issue; volume and pages not read). "
    + pm(33259933) + ".",
    ("Outcomes (median follow-up 14.6 months):", [
        "2-year overall survival 58% (radical) vs 28% (palliative); HR 0.54 (95% CI 0.31-0.95), p=0.031.",
    ]),
    "Toxicity (radical arm): grade 3 or worse acute toxicity in 11 patients; grade 3-4 late toxicity in 17; grade 2 or worse pneumonitis in 9, including one grade 5.",
    "Conclusion: radical hemithoracic RT significantly improved survival, at the cost of a not negligible toxicity profile. Single institution.",
], read=[("abstract (theMednet)", "https://themednet.org/publications/radical-hemithoracic-radiotherapy-vs-palliative-radiotherapy-in-non-metastatic-malignant-pleural-mesothelioma-results-from-a-phase-iii-randomized-clinical-trial"),
         ("ESTRO 38 report (ecancer)", "https://ecancer.org/en/news/15902-radiotherapy-doubles-survival-for-patients-with-mesothelioma")],
   tags=["Abstract only", "Single institution"])

COCHRANE_MESO = E("Cochrane review (Abdel-Rahman et al., CD012605.pub2)", "radical multimodality therapy for pleural mesothelioma", [
    "Systematic review that found two randomised trials: SAKK 17/04 (54 patients; EPP with or without postoperative hemithoracic RT) and MARS (50 patients; EPP plus RT vs non-radical care). MARS 2 was listed as ongoing at the time.",
    "Adding RT after EPP: median overall survival 20.8 vs 19.3 months (moderate-quality evidence), with frequent adverse events in the RT arm (anaemia 74%, nausea or vomiting 44%) and one RT-related death. Neither trial showed a significant difference in quality of life (low-quality evidence).",
    "NeoRO read only the review's tables page; the abstract and authors' conclusions were not read.",
], read=[("tables and references (Cochrane Library)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD012605.pub2/references")],
   tags=["Meta-analysis", "Partly read"])

# ------------------------------------------------------------------ tract RT

SMART = E("SMART (UK, 22 hospitals; Clive 2016)", "immediate vs deferred prophylactic RT 21 Gy in 3 fractions to procedure tracts after surgical or large-bore pleural procedures", [
    "Open-label phase III, December 2011-August 2014; 203 randomised (102 immediate, 101 deferred). Immediate RT within 42 days of the procedure; deferred RT (same dose) within 35 days of a procedure-tract metastasis. Primary endpoint: procedure-tract metastasis within 7 cm of the site within 12 months.",
    "Clive AO, Taylor H, Dobson L, et al. Prophylactic radiotherapy for the prevention of procedure-tract metastases after surgical and large-bore pleural procedures in malignant pleural mesothelioma (SMART): a multicentre, open-label, phase 3, randomised controlled trial. Lancet Oncol 2016;17(8):1094-1104. "
    + doi("10.1016/S1470-2045(16)30095-X") + ", " + pm(27345639) + ".",
    ("Outcomes:", [
        "Procedure-tract metastases (intention to treat) 9% (9/102) vs 16% (16/101); OR 0.51 (95% CI 0.19-1.32), p=0.14.",
        "Per protocol 6% vs 16%; OR 0.33 (0.09-1.00), p=0.037.",
        "No differences in chest pain, analgesia, quality of life or overall survival (median 357 vs 365 days).",
    ]),
    "Toxicity (immediate RT): grade 1 skin toxicity 54%, grade 2 4%; no treatment-related deaths.",
    "Conclusion: routine prophylactic RT after large-bore thoracic interventions is not justified; immediate RT was not cost-effective.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4961873")])

PIT = E("PIT (UK, 54 centres; Bayman 2019; NCT01604005)", "prophylactic RT 21 Gy in 3 fractions vs no RT to chest wall procedure sites", [
    "Open-label phase III, July 2012-December 2015; 375 randomised (186 RT, 189 no RT). Single electron field, started within 42 days of the chest wall procedure. Primary endpoint: ipsilateral chest wall metastasis within 6 months.",
    "Bayman N, Appel W, Ashcroft L, et al. Prophylactic irradiation of tracts in patients with malignant pleural mesothelioma: an open-label, multicenter, phase III randomized trial. J Clin Oncol 2019;37(14):1200-1208. "
    + doi("10.1200/JCO.18.01678") + ".",
    ("Outcomes:", [
        "Chest wall metastases at 6 months 3.2% (RT) vs 5.3%; OR 0.60 (95% CI 0.17-1.86), p=0.44.",
        "At 12 months 8.1% vs 10.1%; OR 0.79 (0.36-1.69), p=0.59. Competing-risks subdistribution HR 0.57 (0.31-1.03), p=0.06.",
    ]),
    "Toxicity (RT arm): radiation dermatitis grade 1 51.6%, grade 2 10.2%, grade 3 0.5%.",
    "Conclusion: no significant reduction in chest wall metastases; prophylactic RT should not be routine care.",
], read=[("accepted manuscript (White Rose)", "https://eprints.whiterose.ac.uk/150264/1/jco.18.01678.pdf")])

BERGAMIN = E("Meta-analysis (Bergamin 2018)", "prophylactic procedure-tract RT in pleural mesothelioma", [
    "Systematic review and meta-analysis of 5 RCTs, 737 patients (including SMART and PIT).",
    "Bergamin S, Tio M, Stevens MJ. Prophylactic procedure tract radiotherapy for malignant pleural mesothelioma: a systematic review and meta-analysis. Clin Transl Radiat Oncol 2018;13:38-43. "
    + doi("10.1016/j.ctro.2018.09.004") + ", " + pm(30302406) + ".",
    "Pooled relative risk of tract metastasis 0.69 (95% CI 0.33-1.43), p=0.32; moderate heterogeneity (I2 41%). All trials were at moderate or high risk of bias.",
    "Conclusion: no role for prophylactic procedure-tract RT; patients should be monitored and tract metastases treated promptly.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6174826")], tags=["Meta-analysis"])

# ------------------------------------------------------------------ systemic phase III (context)

MAPS = E("MAPS (IFCT-GFPC-0701, France)", "cisplatin-pemetrexed with or without bevacizumab, unresectable pleural mesothelioma", [
    "Open-label phase III; 448 randomised (223 with bevacizumab, 225 without).",
    "Zalcman G, Mazieres J, Margery J, et al. Bevacizumab for newly diagnosed pleural mesothelioma in the Mesothelioma Avastin Cisplatin Pemetrexed Study (MAPS): a randomised, controlled, open-label, phase 3 trial. Lancet 2016;387(10026):1405-1414. "
    + doi("10.1016/S0140-6736(15)01238-6") + ", " + pm(26719230) + ".",
    "Median overall survival 18.8 months (95% CI 15.9-22.6) vs 16.1 months (14.0-17.9); HR 0.77 (0.62-0.95), p=0.0167.",
    "Toxicity: grade 3-4 adverse events 71% vs 62%; grade 3 or worse hypertension 23% vs 0 and thrombotic events 6% vs 1% with bevacizumab.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/26719230/")], tags=["Abstract only"])

CM743 = E("CheckMate 743 (5-year update)", "nivolumab plus ipilimumab vs platinum-pemetrexed, first-line unresectable pleural mesothelioma", [
    "Open-label phase III; 605 randomised (303 nivolumab 3 mg/kg every 2 weeks plus ipilimumab 1 mg/kg every 6 weeks for up to 2 years; 302 chemotherapy up to six cycles). 24% of the chemotherapy arm later received immunotherapy.",
    "Scherpereel A, et al. Five-year outcomes of CheckMate 743. J Clin Oncol (reported by The ASCO Post in March 2026). " + doi("10.1200/JCO-25-01328") + ". The original 2021 Lancet report was not read for this update.",
    ("Outcomes (median follow-up 66.8 months):", [
        "5-year overall survival 14% vs 6%; HR 0.74 (95% CI 0.62-0.88); switching-adjusted HR 0.64 (0.53-0.78).",
        "Epithelioid: 5-year OS 14% vs 8%, HR 0.85 (0.69-1.03). Non-epithelioid: 12% vs 1%, HR 0.48 (0.33-0.68).",
    ]),
    "Conclusion: long-term, durable benefit, supporting nivolumab plus ipilimumab as standard first-line treatment.",
], read=[("journal summary (The ASCO Post)", "https://ascopost.com/articles/2026/03-march/five-year-outcomes-with-first-line-nivolumab-plus-ipilimumab-in-unresectable-pleural-mesothelioma/")],
   tags=["Figures from a secondary report"])

IND227 = E("IND.227/KEYNOTE-483 (CCTG, Canada, Italy, France)", "platinum-pemetrexed with or without pembrolizumab, previously untreated advanced pleural mesothelioma", [
    "Open-label phase III, January 2017-September 2020; 440 randomised (222 pembrolizumab 200 mg every 3 weeks for up to 2 years, 218 chemotherapy alone).",
    "Chu Q, et al. Lancet 2023 (volume and pages not read).",
    ("Outcomes (median follow-up 16.2 months):", [
        "Median overall survival 17.3 months (95% CI 14.4-21.3) vs 16.1 months (13.1-18.2); HR 0.79 (0.64-0.98), p=0.0324. 3-year OS 25% vs 17%.",
        "Progression-free survival HR 0.80 (0.65-0.99), p=0.0372 (medians 7.1 months in both arms).",
    ]),
    "Toxicity: grade 3-4 treatment-related adverse events 27% vs 15%.",
    "Conclusion: a new treatment option for previously untreated advanced pleural mesothelioma.",
], read=[("journal summary (The ASCO Post)", "https://ascopost.com/articles/2023/11-november/adding-pembrolizumab-to-chemotherapy-for-previously-untreated-advanced-pleural-mesothelioma/")],
   tags=["Figures from a secondary report"])

BEATMESO = E("BEAT-meso (ETOP 13-18)", "bevacizumab plus carboplatin-pemetrexed with or without atezolizumab, first-line advanced pleural mesothelioma", [
    "International open-label phase III, April 2019-March 2022; 400 randomised (200 per arm), stratified by histology and stage. Primary endpoint: overall survival.",
    "Felip E, Popat S, Dafni U, et al. A randomised phase III study of bevacizumab and carboplatin-pemetrexed chemotherapy with or without atezolizumab, as first-line treatment for advanced pleural mesothelioma: results of the ETOP 13-18 BEAT-meso trial. Ann Oncol 2025 (published online 13 January 2025). "
    + pm(39814199) + ".",
    ("Outcomes (median follow-up 35 months):", [
        "Median overall survival 20.5 vs 18.1 months; HR 0.84 (95% CI 0.66-1.06), p=0.14 (primary endpoint not met).",
        "Median progression-free survival 9.2 vs 7.6 months; HR 0.72 (0.59-0.89), p=0.0021.",
        "Non-epithelioid: OS HR 0.51 (0.32-0.80); epithelioid: HR 1.01 (0.77-1.32); interaction p=0.012.",
    ]),
    "Toxicity: grade 3 or worse treatment-related adverse events 55% vs 47%.",
], read=[("abstract (BORIS, University of Bern)", "https://boris-portal.unibe.ch/handle/20.500.12422/203572")], tags=["Abstract only"])

DREAM3R = E("DREAM3R (Australia/USA; NCT04334759)", "platinum-pemetrexed with or without durvalumab, first-line advanced pleural mesothelioma", [
    "Phase III, first randomised 2:1, later amended after CheckMate 743; 174 patients in the presented comparison (114 durvalumab plus chemotherapy, 60 chemotherapy). Presented by A. Nowak at ESMO 2025 (LBA104).",
    "Median overall survival 21 vs 18 months; HR 0.92 (95% CI 0.63-1.36), p=0.9. Progression-free survival HR 0.70 (0.5-0.98); response rate 58% vs 35%.",
    "Stopped early for slow accrual (COVID-19 and the change in practice after CheckMate 743); the result is inconclusive.",
], read=[("congress report (OncLive)", "https://www.onclive.com/view/durvalumab-plus-chemo-yields-inconclusive-results-in-advanced-pleural-mesothelioma")],
   tags=["Congress report only", "Closed early: 174 patients"])

# ------------------------------------------------------------------ mesothelioma guidelines

G_ESMO_MESO = G("top", "ESMO 2022: pleural mesothelioma", [
    ("Adjuvant RT", "RT can be considered after macroscopic complete resection to reduce the local failure rate; it is not standard treatment, and randomised trials are needed to establish hemithoracic IMRT after extended pleurectomy decortication.", "II, D"),
    ("Constraints", "When postoperative RT is given, strict dose constraints for thoracic organs must be followed.", "II, A"),
    ("Tract RT", "Prophylactic RT of tracts after diagnostic or therapeutic pleural procedures is not recommended.", "I, D"),
    ("Palliative RT", "RT can be considered for pain from local infiltration of thoracic structures.", "III, B"),
    ("Surgery", "Extended pleurectomy decortication, a lung-preserving procedure, is preferred over EPP (III, B); macroscopic complete resection combined with other modalities is recommended in selected patients at experienced centres.", "III, C"),
    ("First-line systemic", "Platinum-pemetrexed with vitamin supplementation, up to six cycles (I, A); adding bevacizumab is an option (I, A); nivolumab plus ipilimumab for up to 2 years is recommended for unresectable disease regardless of histology or PD-L1.", "I, A"),
    ("Staging", "Use the 8th UICC TNM edition for clinical and pathological staging.", "I, A"),
], "From: Popat S, Baas P, Faivre-Finn C, et al. Malignant pleural mesothelioma: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2022;33(2):129-142 ("
   + doi("10.1016/j.annonc.2021.11.005") + ", " + a("https://scholarlypublications.universiteitleiden.nl/access/item%3A3627585/view", "full text") + "). Summarised in NeoRO's words.")

G_ASCO18 = G("top", "ASCO 2018: radiation therapy in pleural mesothelioma", [
    ("Tract RT", "Prophylactic irradiation of intervention tracts should generally not be offered to prevent tract recurrence (evidence based; high quality; moderate strength); adjuvant RT is recommended for resected tracts that are histologically positive (intermediate; moderate).", ""),
    ("Palliation", "RT should be offered to palliate symptomatic disease (intermediate; strong), with standard regimens used in other diseases, such as 8 Gy x1, 4 Gy x5 or 3 Gy x10 (intermediate; strong).", ""),
    ("Recurrence", "RT may be offered for localised asymptomatic recurrence, with dose set by site and extent (informal consensus; moderate).", ""),
    ("Hemithoracic RT", "Adjuvant hemithoracic RT may be offered after non-lung-sparing cytoreductive surgery, at centres experienced in the technique (intermediate; strong). Neoadjuvant hemithoracic RT before non-lung-sparing surgery remains experimental and belongs in trials at highly experienced centres (intermediate; moderate).", ""),
], "From: Kindler HL, Ismaila N, Armato SG 3rd, et al. Treatment of malignant pleural mesothelioma: American Society of Clinical Oncology clinical practice guideline. J Clin Oncol 2018;36(13):1343-1373 ("
   + doi("10.1200/JCO.2017.76.6394") + ", " + pm(29346042) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC8058628", "full text") + "). Summarised in NeoRO's words; grades as evidence quality and strength of recommendation.")

G_ASCO25 = G("top", "ASCO 2025 update: pleural mesothelioma", [
    ("Radiation", "The 2025 update made no new radiation recommendations (the 2018 recommendations above stand).", ""),
    ("Surgery", "Surgical cytoreduction should not be offered routinely on anatomic resectability alone; it is reserved for highly selected patients with favourable features such as clinically early-stage epithelioid tumours, at high-volume centres. Neoadjuvant immunotherapy may be offered to surgical candidates; evidence is insufficient for adjuvant immunotherapy.", ""),
    ("Systemic", "Nivolumab plus ipilimumab is the recommended first-line option for non-epithelioid disease and may be offered for epithelioid disease; pembrolizumab with platinum-pemetrexed may be offered for any histology; platinum-pemetrexed with or without bevacizumab may be offered for epithelioid disease.", ""),
    ("Germline testing", "Germline genetic testing should be offered to all patients with mesothelioma; the term 'malignant' is dropped.", ""),
], "From: Kindler HL, Ismaila N, Bazhenova L, et al. Treatment of pleural mesothelioma: ASCO guideline update. J Clin Oncol 2025;43(8) ("
   + doi("10.1200/JCO-24-02425") + ", " + pm(39778125) + "). Read at " + a("https://www.guidelinecentral.com/insights/treatment-of-pleural-mesothelioma-guidelines-spotlight", "a Guideline Central summary") + " and " + a("https://synapse.mskcc.org/synapse/works/224108", "the abstract")
   + "; the full text and the grades were not readable. Summarised in NeoRO's words.")

G_ERS = G("top", "ERS/ESTS/EACTS/ESTRO 2020: pleural mesothelioma", [
    ("Palliative RT", "Palliative RT for pain relief should be considered for painful sites of disease (the supporting single-arm study used 20 Gy in 5 fractions).", "Moderate recommendation, low quality of evidence"),
    ("Tract RT", "Prophylactic drain-site RT is not recommended in routine care.", "Strong recommendation, moderate quality of evidence"),
    ("Adjuvant and neoadjuvant RT", "No recommendation: RT after pleurectomy with or without decortication or after EPP should only be considered in trials or registries; short neoadjuvant hemithoracic RT (25 Gy in 5 fractions) before EPP is experimental; hemithoracic IMRT with chemotherapy and pleurectomy decortication needs randomised trials.", ""),
    ("Surgery", "No graded recommendation; surgery, usually extended pleurectomy decortication rather than EPP, may suit carefully selected patients in expert centres within multimodality treatment.", ""),
    ("Systemic", "First-line platinum-pemetrexed with vitamin supplementation for fit patients (strong, low quality); adding bevacizumab where available for patients not eligible for macroscopic complete resection (weak, moderate quality).", ""),
], "From: Opitz I, Scherpereel A, Berghmans T, et al. ERS/ESTS/EACTS/ESTRO guidelines for the management of malignant pleural mesothelioma. Eur J Cardiothorac Surg 2020;58:1-24 ("
   + doi("10.1093/ejcts/ezaa158") + ", " + a("https://boris-portal.unibe.ch/server/api/core/bitstreams/7318836d-02a9-4123-9c6f-187ea925c46a/content", "full text") + "). Written before CheckMate 743 was published. Summarised in NeoRO's words.")

G_BTS = G("top", "BTS 2018: pleural mesothelioma", [
    ("Tract RT", "Do not offer prophylactic RT to chest wall procedure tracts routinely.", "Grade A"),
    ("Pre- and postoperative RT", "Do not offer preoperative or postoperative RT.", "Grade A"),
    ("Hemithorax RT", "Do not offer hemithorax RT.", "Grade D"),
    ("Palliative RT", "Consider palliative RT for localised pain where its distribution matches underlying disease.", "Grade D"),
    ("Surgery", "Do not offer EPP (grade B); do not offer extended pleurectomy decortication outside a clinical trial.", "Grade D"),
    ("Chemotherapy", "Offer first-line cisplatin and pemetrexed to patients with WHO performance status 0-1.", "Grade A"),
], "From: Woolhouse I, Bishop L, Darlison L, et al. BTS guideline for the investigation and management of malignant pleural mesothelioma. BMJ Open Respir Res 2018;5(1):e000266 ("
   + doi("10.1136/bmjresp-2017-000266") + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5844375", "full text") + "). Summarised in NeoRO's words.")

# ------------------------------------------------------------------ mesothelioma staging (IASLC, 9th edition)

MESO_STAGE9 = HTML("top", "<h4>IASLC proposals adopted in the 9th edition of TNM for pleural mesothelioma (2024)</h4><ul>"
    "<li><b>Database:</b> 7338 cases submitted from 38 sources; 3598 analysable (diagnosed 2013-2022). Median age 71; 77.8% epithelioid; 36.4% had curative-intent surgery (Wolf 2024, " + doi("10.1016/j.jtho.2024.01.018") + ").</li>"
    "<li><b>Clinical T (new, measurement-based):</b> Psum is the sum of the maximum pleural thickness at three prespecified CT levels; Fmax the maximum fissural thickness. "
    "cT1: ipsilateral pleura only, Psum 12 mm or less and Fmax 5 mm or less. "
    "cT2: Psum 12 mm or less with fissural involvement (Fmax over 5 mm), mediastinal fat invasion or a solitary focus of chest wall soft-tissue invasion; or Psum over 12 and up to 30 mm. "
    "cT3: Psum over 30 mm. cT4: unchanged (diffuse chest wall or rib invasion, mediastinal organs, extension through the diaphragm or pericardium, contralateral pleura, malignant pericardial effusion). "
    "Three descriptors CT cannot judge reliably were removed: non-transmural diaphragm invasion and lung parenchymal invasion (former cT2) and endothoracic fascia invasion (former cT3). Median OS by proposed cT1-cT4: 49.8, 27.5, 21.1 and 12.6 months. "
    "Pathological T descriptors are kept, except that fissural involvement moves to pT2 (Gill 2024, " + doi("10.1016/j.jtho.2024.03.007") + ", " + pm(38521202) + ", "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11380601", "full text") + ").</li>"
    "<li><b>N:</b> no change to the 8th-edition N categories. Median OS cN0 vs cN1 23.2 vs 18.5 months; pN0 vs pN1 33.8 vs 25.0 months; no difference between single- and multiple-station nodal disease (Bille 2024, "
    + doi("10.1016/j.jtho.2024.05.003") + ", " + pm(38734073) + ").</li>"
    "<li><b>Stage groups (clinical; pathological groups aligned with them):</b> I T1N0; II T1N1 or T2N0; IIIA T1N2, T2N1-2 or any T3; IIIB any T4; IV any M1. Based on 2192 cases analysable for clinical and 445 for pathological stage (Nowak 2024, "
    + doi("10.1016/j.jtho.2024.05.002") + ", " + pm(38734072) + ").</li>"
    "<li>A radiologist's guide to applying the 9th edition is available (Murphy 2025, Radiology 2025;316(3):e250531, " + doi("10.1148/radiol.250531") + ").</li>"
    "<li>The wikibook text below gives the AJCC 7th and 6th editions; the 8th edition (in use until the 9th) is not reproduced here.</li></ul>"
    "<p>Read at: " + a("https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/336248085/Wolf-2024-The-iaslc-pleural-mesothelioma-stag.pdf", "Wolf 2024 (full text)") + "; "
    + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC11380601", "Gill 2024 (PMC)") + "; " + a("https://synapse.mskcc.org/synapse/works/218310", "Bille 2024 (abstract)") + "; "
    + a("https://synapse.mskcc.org/synapse/works/218311", "Nowak 2024 (abstract)") + "; " + a("https://synapse.mskcc.org/synapse/works/228958", "Murphy 2025 (abstract)") + ".</p>")

# ------------------------------------------------------------------ mesothelioma summary (parent page)

MESO_TOP = HTML("top", "<h4>What NeoRO added to the mesothelioma pages (December 2026)</h4><ul>"
    "<li><b>Radical surgery:</b> MARS (EPP plus hemithoracic RT; feasibility trial, 50 patients) found no benefit and possible harm, and MARS 2 (extended pleurectomy decortication, 335 patients, Lancet Respir Med 2024) found worse survival with surgery than with chemotherapy alone (median OS 19.3 vs 24.8 months). See " + MESO_OV + " and " + MESO_RCT + ".</li>"
    "<li><b>Hemithoracic RT:</b> SAKK 17/04 (randomised phase II, 54 patients) did not support RT after EPP; a single-centre Italian phase III (108 patients) found 2-year OS 58% vs 28% with radical hemithoracic IMRT vs palliative RT after lung-sparing surgery.</li>"
    "<li><b>Prophylactic tract RT:</b> SMART and PIT (UK phase III trials) and a 5-trial meta-analysis showed no significant benefit; ESMO, ASCO, ERS/ESTS/EACTS/ESTRO and BTS advise against routine use.</li>"
    "<li><b>Systemic therapy:</b> MAPS (bevacizumab), CheckMate 743 (5-year OS 14% vs 6% with nivolumab plus ipilimumab), IND.227 (pembrolizumab plus chemotherapy) and BEAT-meso added briefly.</li>"
    "<li><b>Staging and guidelines:</b> IASLC 9th-edition proposals with measured pleural thickness on " + MESO_ST + "; ESMO 2022, ASCO 2018 and 2025, ERS/ESTS/EACTS/ESTRO 2020 and BTS 2018 on " + MESO_G + ".</li></ul>")

# ================================================================== THYMOMA

ZHOU = E("Meta-analysis (Zhou 2016)", "PORT vs surgery alone after complete resection of thymoma", [
    "14 retrospective studies, 3823 patients (2096 PORT). The authors state that no randomised trials address PORT.",
    "Zhou D, Deng XF, Liu QX, Zheng H, Min JX, Dai JG. The effectiveness of postoperative radiotherapy in patients with completely resected thymoma: a meta-analysis. Ann Thorac Surg 2016;101(1):305-310. "
    + doi("10.1016/j.athoracsur.2015.06.034") + ", " + pm(26363651) + ".",
    "Overall: OS HR 0.99 (95% CI 0.87-1.13), p=0.87; DFS HR 1.21 (0.97-1.51), p=0.09; disease-specific survival HR 0.66 (0.39-1.13), p=0.13.",
    "By stage: OS HR 0.57 (0.41-0.80), p=0.001 in Masaoka stage II; 0.73 (0.59-0.90), p=0.004 in stage III.",
    "Conclusion: no OS benefit overall, but benefit in completely resected stage II and III thymoma.",
], read=[("abstract (PubMed)", "https://www.pubmed.gov/26363651/"), ("full text (thymic.org)", "https://thymic.org/wp-content/uploads/2021/05/Postoperative-Radiotherapy.pdf")],
   tags=["Meta-analysis", "Observational studies only"])

IJROBP16 = E("Meta-analysis (Int J Radiat Oncol Biol Phys 2016)", "PORT in Masaoka stage II-IV thymoma (thymic carcinoma excluded)", [
    "7 retrospective series, 1724 patients.",
    "Survival impact of adjuvant radiation therapy in Masaoka stage II to IV thymomas: a systematic review and meta-analysis. Int J Radiat Oncol Biol Phys 2016;94(5). " + pm(27026316) + ". Authors and pages not read.",
    "OS overall HR 0.79 (95% CI 0.58-1.08); stage II HR 1.45 (0.83-2.55); stage III-IV HR 0.63 (0.40-0.99).",
    "Conclusion: a possible OS benefit after macroscopically complete resection of locally advanced (stage III-IV) thymoma, but not in stage II.",
], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/22645155"), ("abstract (QxMD)", "https://www.qxmd.com/r/27026316")],
   tags=["Meta-analysis", "Abstract only", "Observational studies only"])

TATEISHI = E("Meta-analysis (Tateishi 2021)", "PORT after complete resection of Masaoka/Masaoka-Koga stage II-III thymoma", [
    "5 studies (literature to June 2020), 4746 patients (2408 PORT).",
    "Tateishi Y, Horita N, Namkoong H, Enomoto T, Takeda A, Kaneko T. Postoperative radiotherapy for completely resected Masaoka/Masaoka-Koga stage II/III thymoma improves overall survival: an updated meta-analysis of 4746 patients. J Thorac Oncol 2021;16(4):677-685. "
    + doi("10.1016/j.jtho.2020.12.023") + ".",
    "OS HR 0.68 (95% CI 0.57-0.83), p<0.001, I2 0%; stage II HR 0.63 (0.44-0.91), p=0.01; stage III HR 0.72 (0.55-0.95), p=0.02.",
    "DFS HR 0.96 (0.70-1.33), p=0.83.",
    "Conclusion: observational evidence supports PORT for completely resected stage II-III thymoma; a randomised trial is needed.",
], read=[("abstract (cancer.fr Nota Bene)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-476/postoperative-radiotherapy-for-completely-resected-masaoka-masaoka-koga-stage-ii-iii-thymoma-improves-overall-survival-an-updated-meta-analysis-of"),
         ("bibliographic record", "https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_2483818091")],
   tags=["Meta-analysis", "Abstract only", "Observational studies only"])

HE24 = E("Meta-analysis (He 2024)", "PORT after complete resection of thymoma and thymic carcinoma", [
    "31 retrospective studies, 10,543 patients (4945 PORT); thymoma 17 studies (4763 patients), thymic carcinoma 7 studies (1045), mixed 7 studies.",
    "He T, Yao J, Chen J, Liu T, Dang J. Postoperative radiotherapy for completely resected thymoma and thymic carcinoma: a systematic review and meta-analysis. PLoS One 2024 (published 30 August 2024). " + doi("10.1371/journal.pone.0308111") + ".",
    ("Pooled HRs (random effects):", [
        "All patients: OS 0.73 (95% CI 0.59-0.91); DFS 0.62 (0.43-0.89); I2 55% and 78%.",
        "Thymoma: OS 0.73 (0.56-0.96); DFS 0.65 (0.46-0.93). Thymic carcinoma: OS 0.72 (0.49-1.07); DFS 0.38 (0.19-0.77).",
        "Stage 2: OS 0.81 (0.55-1.19); DFS 0.97 (0.51-1.83). Stage 3-4: OS 0.50 (0.34-0.74); DFS 0.44 (0.27-0.70).",
    ]),
    "Conclusion: PORT probably improves OS and DFS in completely resected stage 3-4 thymoma or thymic carcinoma; its value in stage 2 needs large studies.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11364254/")], tags=["Meta-analysis", "Observational studies only"])

QUE25 = E("Meta-analysis (Que 2025)", "PORT after thymoma resection", [
    "23 retrospective studies, 13,742 patients (6762 PORT). Pooled odds ratios of death at fixed times, not hazard ratios.",
    "Que C, Chen W, Tang X, et al. The effectiveness of adjuvant radiotherapy after thymoma resection: a systematic review and meta-analysis. Published 10 December 2025 (BioMed Central). " + doi("10.1186/s12957-025-04127-z") + ".",
    "5-year OS OR 0.66 (95% CI 0.58-0.75); 10-year 0.71 (0.57-0.88). 10-year OS in stage I-II OR 1.06 (0.45-2.47); in stage III-IV 0.68 (0.54-0.87). DFS effect inconsistent over time (5-year OR 0.61, 0.45-0.84; 10-year 0.70, 0.47-1.05).",
    "Conclusion: PORT was associated with better survival in retrospective series; its role in stage II-III remains controversial and needs prospective study.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12801928/")], tags=["Meta-analysis", "Observational studies only"])

RADIORYTHMIC = E("RADIORYTHMIC (French RYTHMIC network; NCT04731610)", "PORT vs surveillance after complete resection of Masaoka-Koga stage IIb-III thymoma", [
    "Open-label phase III, 1:1, stratified by histology (A/AB/B1 vs B2/B3), stage and preoperative chemotherapy; 314 patients planned. PORT 50.4-54 Gy in 1.8-2 Gy fractions with IMRT (protons in selected cases). Primary endpoint: recurrence-free survival. First patient planned January 2021; results expected about 2028.",
    "Basse C, Botticella A, Molina TJ, et al. RADIORYTHMIC: phase III, opened, randomized study of postoperative radiotherapy versus surveillance in stage IIb/III of Masaoka Koga thymoma after complete surgical resection. Clin Lung Cancer 2021;22(5):469-472. " + doi("10.1016/j.cllc.2021.01.020") + ".",
], read=[("protocol paper", "https://www.icm.unicancer.fr/sites/default/files/resources/Publication%202021%20RADIORYTHMIC.pdf")], tags=["Ongoing: no results"])

G_ESMO_TET = G("top", "ESMO 2015: thymic epithelial tumours, radiotherapy", [
    ("Thymoma stage I", "PORT is not indicated after complete resection of Masaoka-Koga stage I thymoma.", "II, E"),
    ("Thymoma stage II", "PORT is not recommended after complete resection of stage II thymoma (IV, C), but may be considered for aggressive histology (type B2, B3) or transcapsular invasion (stage IIB).", "IV, C"),
    ("Thymoma stage III-IVA", "PORT is recommended after complete resection.", "IV, B"),
    ("Thymic carcinoma", "PORT is optional for stage I (V, C), should be considered for stage II (IV, B) and is recommended for stage III-IVA.", "IV, B"),
    ("R1 and R2", "PORT is recommended after microscopically (R1) or macroscopically (R2) incomplete resection, whatever the histology.", "IV, B"),
    ("Dose", "45-50 Gy after complete resection, 50-54 Gy after R1 resection, and 60 Gy (a 10 Gy boost) after R2 resection, in 1.8-2 Gy daily fractions over 4-6 weeks.", "IV, B"),
    ("Technique", "3D-conformal RT or IMRT to the tumour bed; the CTV includes the whole thymic space, the tumour and its extensions (IV, A); start within 3 months of surgery (V, B); no prophylactic supraclavicular nodal irradiation.", "V, E"),
    ("Unresectable disease", "Primary cisplatin-based chemotherapy is standard (III, A); definitive RT is recommended as part of sequential chemoradiotherapy (III, A); concurrent platinum-etoposide with 60 Gy is an option, notably for thymic carcinoma.", "III, B"),
    ("Staging", "Masaoka-Koga remains the standard; the IASLC/ITMIG TNM system is optional (written before TNM 8 came into use).", "III, A"),
], "From: Girard N, Ruffini E, Marx A, Faivre-Finn C, Peters S. Thymic epithelial tumours: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2015;26(suppl 5):v40-v55 ("
   + doi("10.1093/annonc/mdv277") + ", " + a("https://core.ac.uk/download/77161197.pdf", "full text") + "). ESMO's guideline page still lists this 2015 version (checked December 2026). Summarised in NeoRO's words.")

G_ITMIG = G("top", "ITMIG 2011: radiation therapy definitions and reporting for thymic malignancies", [
    ("Dose", "Minimum 50 Gy after complete (R0) resection; 40-64 Gy for microscopically positive margins (R1); 54 Gy or more for gross residual disease (R2); 1.8-2.0 Gy per fraction.", ""),
    ("Terminology and timing", "'Postoperative' RT means no visible residual disease on imaging; R1-R2 RT should start within 3 months of resection.", ""),
    ("Volumes", "Elective nodal irradiation is not recommended; fields should be guided by the presurgical extent of disease.", ""),
], "From: Gomez D, Komaki R, Yu J, Ikushima H, Bezjak A. Radiation therapy definitions and reporting guidelines for thymic malignancies. J Thorac Oncol 2011;6(7):S1743-S1748 ("
   + doi("10.1097/JTO.0b013e31821ea60c") + "). NeoRO could not read the paper itself; these points are as summarised by two of its authors in "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3887269", "Komaki and Gomez, Front Oncol 2014;3:330") + ". Summarised in NeoRO's words.")

THYM_STAGE9 = HTML("top", "<h4>IASLC/ITMIG proposals for the 9th edition of TNM for thymic epithelial tumours (2023-2024)</h4><ul>"
    "<li><b>Database:</b> 11,347 patients submitted; 9147 eligible for overall survival analysis.</li>"
    "<li><b>T:</b> T1 is split by size: T1a 5 cm or less, T1b over 5 cm (in stage I thymoma, tumours over 5 cm had worse recurrence-free survival, HR 1.87, p=0.003; not significant in thymic carcinoma). Mediastinal pleural invasion is no longer a T descriptor and is recorded as a histological descriptor. "
    "T2 now includes lung and phrenic nerve invasion (formerly T3) as well as pericardium. T3: brachiocephalic vein, superior vena cava, chest wall, extrapericardial pulmonary arteries or veins. T4: aorta and arch vessels, intrapericardial pulmonary vessels, myocardium, trachea, oesophagus "
    "(Okumura 2023, J Thorac Oncol 2023;18(12):1638-1654, " + doi("10.1016/j.jtho.2023.08.024") + ", " + pm(37634808) + ").</li>"
    "<li><b>N and node map:</b> the N1 and N2 boundaries of the ITMIG/IASLC lymph node map are unchanged, with visual clarifications; only 19% of 6820 patients with assessable nodes had a clinical N category recorded (Marom 2023, J Thorac Oncol 2023;18(12):1672-1688). "
    "N and M proposals: Fang 2024, J Thorac Oncol 2024;19(1):52-70 (" + doi("10.1016/j.jtho.2023.09.1447") + "; not read by NeoRO).</li>"
    "<li><b>Stage groups unchanged from the 8th edition:</b> I T1a-b N0 M0; II T2 N0 M0; IIIA T3 N0 M0; IIIB T4 N0 M0; IVA any T N1 M0 or N0-1 M1a; IVB any T N2 M0-1a, or any M1b. Recurrence after complete resection 6% in stage I vs 26% in stage II "
    "(Ruffini 2023, J Thorac Oncol 2023;18(12):1655-1671, " + doi("10.1016/j.jtho.2023.09.002") + ", " + pm(37689391) + ").</li>"
    "<li>The wikibook text below predates TNM staging of thymic tumours; ESMO 2015 still used Masaoka-Koga as the routine standard (see " + THYM_G + ").</li></ul>"
    "<p>Read at: " + a("https://iris.unimore.it/retrieve/4dfd3f37-d12f-4513-88ff-238c6198c467/1-s2.0-S1556086423008043-main.pdf", "Ruffini 2023 (full text)") + "; "
    + a("https://iris.unimore.it/retrieve/c981c47e-1c66-425b-b8c0-fe1e6967ca3c/1-s2.0-S1556086423008031-main.pdf", "Marom 2023 (full text)") + "; "
    + a("https://synapse.mskcc.org/synapse/works/211855", "Okumura 2023 (record)") + "; " + a("https://synapse.mskcc.org/synapse/works/213644", "Fang 2024 (record)") + ".</p>")

THYM_TOP = HTML("top", "<h4>What NeoRO added to the thymoma pages (December 2026)</h4><ul>"
    "<li><b>Randomised evidence:</b> the 29-patient Peking trial in stage I remains the only randomised trial of PORT found; the French RADIORYTHMIC phase III (PORT vs surveillance in stage IIb-III, 314 patients planned) is under way, results expected about 2028. See " + THYM_RCT + ".</li>"
    "<li><b>Meta-analyses of PORT</b> (all observational data): no benefit overall or in stage I; results in stage II conflict (benefit in Zhou 2016 and Tateishi 2021, none in two others); stage III-IV results consistently favour PORT (e.g. OS HR 0.50 in He 2024). See " + THYM_OV + ".</li>"
    "<li><b>Staging:</b> IASLC 9th-edition proposals (T1a/T1b at 5 cm, mediastinal pleura removed from T) on " + THYM_ST + ".</li>"
    "<li><b>Guidelines:</b> ESMO 2015 (PORT by stage and histology, 45-50 / 50-54 / 60 Gy) and ITMIG reporting definitions on " + THYM_G + "; thymic carcinoma evidence on " + TC + ".</li></ul>")

THYM_RCT_NOTE = HTML("after:Surgery_+/-_Adjuvant_RT",
    "<h4>Randomised evidence: what exists (NeoRO, December 2026)</h4>"
    "<p>NeoRO found no randomised trial of PORT in thymoma or thymic carcinoma other than the 29-patient Peking trial above. The meta-analysis authors say the same (Zhou 2016: 'No randomized trials exist that address the efficacy of PORT'). "
    "All meta-analyses on " + THYM_OV + " pool retrospective series. One phase III trial is running:</p><ul>" + RADIORYTHMIC + "</ul>")

# ================================================================== THYMIC CARCINOMA

HAMAJI = E("Meta-analysis (Hamaji 2017)", "PORT after resection of thymic carcinoma", [
    "Meta-analysis of published series plus the authors' own SEER analysis, 973 patients.",
    "Hamaji M, Shah RM, Ali SO, Bettenhausen A, Lee HS, Burt BM. A meta-analysis of postoperative radiotherapy for thymic carcinoma. Ann Thorac Surg 2017;103(5):1668-1675.",
    "OS HR 0.66 (95% CI 0.54-0.80), p<0.001; PFS HR 0.54 (0.41-0.71), p<0.001.",
    "Conclusion: PORT after resection of thymic carcinoma is associated with better OS and PFS; the quality of evidence is low.",
], read=[("abstract (UT Health San Antonio)", "https://scholars.uthscsa.edu/en/publications/a-meta-analysis-of-postoperative-radiotherapy-for-thymic-carcinom/")],
   tags=["Meta-analysis", "Abstract only", "Observational studies only"])

TC_HE = E("Meta-analysis (He 2024), thymic carcinoma subgroup", "PORT after complete resection", [
    "7 retrospective studies, 1045 patients with thymic carcinoma (within 31 studies, 10,543 patients). Citation and full results on " + THYM_OV + ".",
    "Thymic carcinoma: OS HR 0.72 (95% CI 0.49-1.07); DFS HR 0.38 (0.19-0.77). Stage 3-4 (thymoma and carcinoma together): OS HR 0.50 (0.34-0.74).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11364254/")], tags=["Meta-analysis", "Observational studies only"])

G_ESMO_TC = G("top", "ESMO 2015: thymic carcinoma", [
    ("PORT", "Optional after complete resection of stage I thymic carcinoma (V, C); to be considered in stage II (IV, B); recommended in stage III-IVA (IV, B) and after R1 or R2 resection.", "IV, B"),
    ("Surgery", "Systematic lymphadenectomy (N1 and N2) is strongly recommended for thymic carcinoma.", "V, B"),
    ("Unresectable disease", "Primary chemoradiotherapy with platinum-etoposide is an option for thymic carcinoma (III, B); carboplatin-paclitaxel is an option for thymic carcinoma (III, B); sunitinib is a second-line option regardless of KIT status.", "III, A"),
], "From: Girard N, et al. Thymic epithelial tumours: ESMO Clinical Practice Guidelines. Ann Oncol 2015;26(suppl 5):v40-v55 (" + doi("10.1093/annonc/mdv277") + ", "
   + a("https://core.ac.uk/download/77161197.pdf", "full text") + "). Thymoma recommendations and doses are on " + THYM_G + ". Summarised in NeoRO's words.")

# ================================================================== THORAX/ANATOMY

G_ANAT = G("after:Graphic_depiction_of_nodal_stations", "Consensus contouring atlases for thoracic organs at risk and the heart", [
    ("RTOG thoracic OAR atlas (Kong)", "Defines lungs (minus GTV and proximal bronchial tree), the proximal bronchial tree (distal 2 cm of trachea, carina, main and lobar bronchi to the segmental bifurcation; a 2 cm expansion separates central from peripheral for SBRT), oesophagus (cricoid to GE junction, all muscular layers), spinal cord (bony canal), ribs/chest wall (2 cm expansion from lung) and brachial plexus (C5 root to the subclavian neurovascular bundle, second rib as inferomedial limit). Kong FM, Ritter T, Quint DJ, et al. Int J Radiat Oncol Biol Phys 81(5):1442-1457 (published online 2010), "
     + doi("10.1016/j.ijrobp.2010.07.1977") + ", " + pm(20934273) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3933280", "full text") + ".", ""),
    ("RTOG heart atlas (Feng)", "Whole heart (with pericardium) from just below the left pulmonary artery to where it blends with the diaphragm, plus chambers, coronary arteries, valves and the AV node. With the atlas, whole-heart overlap with expert contours rose from 79% to 91%; small coronary arteries stayed poorly reproducible. Developed in breast RT, not limited to it. Feng M, Moran JM, Koelling T, et al. Int J Radiat Oncol Biol Phys 79(1):10-18, "
     + doi("10.1016/j.ijrobp.2009.10.058") + ", " + pm(20421148) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC2937165", "full text") + ".", ""),
    ("Cardiac substructure atlas (Duane)", "Five left-ventricular segments and ten coronary artery segments (4 mm tubes) on non-contrast planning CT, built with cardiologists; inter-observer DICE 0.60-0.73 for LV and 0.10-0.53 for coronary segments. Duane F, Aznar MC, Bartlett F, et al. A cardiac contouring atlas for radiotherapy. Radiother Oncol 2017;122(3):416-422, "
     + doi("10.1016/j.radonc.2017.01.008") + ", " + pm(28233564) + ", " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5356506/", "full text") + ".", ""),
    ("Danish national cardiac guideline (Milo)", "Consensus of the RT committees of four Danish Multidisciplinary Cancer Groups for the heart, four chambers, four LV substructures and ten coronary segments; median DICE 0.78-0.96 for heart and chambers, 0.35-0.57 for LV substructures. Milo MLH, Offersen BV, Bechmann T, et al. Radiother Oncol 2020;150:121-127, "
     + doi("10.1016/j.radonc.2020.06.015") + ".", ""),
], "Read at the full texts linked above and the " + a("https://research.regionh.dk/en/publications/delineation-of-whole-heart-and-substructures-in-thoracic-radiatio/", "Milo 2020 abstract") + ". Target-volume guidance (ESTRO-ACROP for NSCLC and SCLC) is on the " + NSCLC + " and " + SCLC + " pages. Summarised in NeoRO's words.")

# ================================================================== THORAX parent page

THORAX_TOP = HTML("top", "<h4>NeoRO updates across the Thorax section (December 2026)</h4>"
    "<p>NeoRO has added marked evidence and guideline boxes to these thoracic pages: "
    + NSCLC + ", " + SCLC + ", " + ESO + ", " + MESO + " (MARS 2, radical hemithoracic RT, tract-RT trials, IASLC 9th-edition staging, ESMO/ASCO/ERS guidance), "
    + THYM + " and " + TC + " (PORT meta-analyses, RADIORYTHMIC, 9th-edition staging, ESMO/ITMIG guidance), " + ANAT + " (OAR and cardiac contouring atlases), and a new page on " + CARC
    + " (ESMO 2021 and ENETS 2025 guidance). Already updated: " + LUNGMET + ", " + SVC + ", " + AMYL + " and " + ARR + ". The wikibook's own text is unchanged.</p>")

# ================================================================== CARCINOID/LUNG (NeoRO page)

G_ESMO_CARC = G("top", "ESMO 2021: lung and thymic carcinoids", [
    ("Surgery", "Anatomic pulmonary resection (segmentectomy, lobectomy, bilobectomy) or bronchoplastic procedures with lymph node dissection for localised lung carcinoid.", "IV, B"),
    ("Adjuvant therapy", "No routine adjuvant therapy (IV, C for atypical; IV, D for typical carcinoid); chemotherapy (dacarbazine/temozolomide- or oxaliplatin-based) with or without RT may be considered in selected fit patients at particularly high relapse risk, such as atypical carcinoid with N2 nodes.", "IV, C"),
    ("Thymic carcinoid", "Case-by-case discussion of additional local and/or systemic treatment after R0 resection of stage III-IV or after R1/R2 resection; the literature suggests no benefit from adjuvant therapy.", "V, C"),
    ("Advanced disease", "Multiple locoregional therapies, including surgery, with or without somatostatin analogues, as first line for slowly progressing advanced disease (V, B); palliative surgery or locoregional procedures (radiofrequency ablation, cryoablation, endobronchial treatment) are occasionally considered for the primary at risk of local events.", "V, B"),
    ("PRRT", "Peptide receptor radionuclide therapy, if all RECIST targets take up on somatostatin receptor imaging, as an alternative second-line or mainly third-line option for progressive or high-burden disease. SBRT is not mentioned.", "IV, B"),
    ("Staging", "Use the 8th UICC TNM edition; WHO and pTNM classifications are the basis of prognosis.", "II, B"),
], "From: Baudin E, Caplin M, Garcia-Carbonero R, et al. Lung and thymic carcinoids: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2021;32(4):439-451 ("
   + doi("10.1016/j.annonc.2021.01.003") + ", " + a("https://iris.unito.it/retrieve/1517e8db-e864-466c-b1ec-488b22281ac8/ESMO%20guidelines%202021%20%20ann%20oncol.pdf", "full text") + "). Summarised in NeoRO's words.")

G_ENETS_CARC = G("top", "ENETS 2025 guidance: lung and thymic carcinoids, radiotherapy", [
    ("Surgery", "Anatomical resection with routine lymph node dissection for most patients (3, A); avoid pneumonectomy where possible (4, B).", "3, A"),
    ("Stage I typical carcinoid", "Watch-and-wait, lung-sparing resection or ablation are alternatives in selected cases (5, C); ablative therapy such as radiofrequency ablation or SBRT may be offered in specific situations (DIPNECH, MEN1, comorbidity).", "5, C"),
    ("After R1 resection", "SBRT is a therapeutic alternative for patients not fit for re-intervention.", "5, C"),
    ("Mediastinal nodes", "RT is not recommended for large incompletely resected mediastinal nodes because of the risk of cardiac, oesophageal and pulmonary complications.", "5, C"),
    ("Adjuvant RT", "No specific data exist on adjuvant RT in lung carcinoid and benefit is not expected (ungraded); SBRT for primary tumours has not been tested prospectively but may be preferred over conventionally fractionated RT (ungraded).", ""),
    ("Adjuvant systemic therapy", "Not indicated for most R0 localised disease (4, C); pN2 atypical carcinoid, especially with higher proliferation, is the target group, with platinum (oxaliplatin preferred) or alkylating regimens (4, C); adjuvant PRRT is not advised without residual disease.", "4, C"),
    ("Locoregional therapy", "Always consider locoregional therapy to treat or palliate hormonal or tumour-related symptoms or local complications, or to delay systemic therapy, decided by a multidisciplinary team.", "5, B"),
], "From: Baudin E, Durand A, Buikhuisen W, et al. ENETS 2025 guidance paper for lung and thymic carcinoids. J Neuroendocrinol 2026;38:e70174 ("
   + doi("10.1111/jne.70174") + ", " + a("https://iris.unimore.it/retrieve/725fb0cb-d1ab-4ed8-a81f-fad26659211c/J%20Neuroendocrinology%20-%202026%20-%20Baudin%20-%20European%20Society%20of%20Neuroendocrine%20Tumors%20%20ENETS%20%202025%20guidance%20paper%20for%20lung%20and.pdf", "full text")
   + "). Grades as printed (level of evidence, grade). Summarised in NeoRO's words.")

CARC_INTRO = ("<p>This page covers radiotherapy for bronchopulmonary (lung) carcinoids, typical and atypical. NeoRO wrote it in December 2026 because the wikibook's "
              + wiki("Thorax", "Thorax") + " page links to a lung carcinoid page that does not exist; it is not part of the wikibook. "
              "There are no randomised trials of radiotherapy in lung carcinoid; the guidance below is consensus based. Large cell neuroendocrine carcinoma is on "
              + wiki("NSCLC/LCNEC", "LCNEC") + " and small cell carcinoma on " + SCLC + "; other carcinoid sites are on " + wiki("Carcinoid", "Carcinoid") + ".</p>")

CARC_SUMMARY = HTML("top", "<h3>Where the guidance stands (December 2026)</h3><ul>"
    "<li><b>Localised disease:</b> anatomical resection with lymph node dissection is the standard; no routine adjuvant treatment after R0 resection.</li>"
    "<li><b>Radiotherapy:</b> no specific data support adjuvant RT; ENETS 2025 lists SBRT as an alternative after R1 resection in patients unfit for re-intervention, and as an ablative option in selected stage I typical carcinoids (both 5, C), and advises against RT to large incompletely resected mediastinal nodes.</li>"
    "<li><b>High-risk resected disease:</b> pN2 atypical carcinoid is the group in which adjuvant systemic therapy (ESMO: with or without RT) may be considered.</li>"
    "<li><b>Advanced disease:</b> locoregional treatment for symptoms or local complications; PRRT is a later-line option when somatostatin receptor imaging is positive.</li></ul>")

# ================================================================== write

if __name__ == "__main__":
    write("Thorax", "Signpost box listing the NeoRO updates across the Thorax section (NSCLC, SCLC, Esophagus, Mesothelioma, Thymoma, Thymic carcinoma, Anatomy, new Lung carcinoid page, and earlier palliation, amyloidosis and arrhythmia updates)", D, [THORAX_TOP])

    write("Thorax/Anatomy", "Consensus contouring atlases for thoracic organs at risk (RTOG, Kong) and the heart (RTOG, Feng; Duane 2017; Danish national guideline, Milo 2020)", D, [G_ANAT])

    write("Mesothelioma", "Summary of December 2026 mesothelioma additions: MARS 2, radical hemithoracic RT, tract-RT trials, systemic phase III trials, IASLC 9th-edition staging and current guidelines", D, [MESO_TOP])

    write("Mesothelioma/Overview",
          "SMART, PIT and the Bergamin 2018 meta-analysis (prophylactic tract RT); MARS, SAKK 17/04, MARS 2 and the Cochrane review (radical surgery and hemithoracic RT); Aviano phase III of radical hemithoracic RT after lung-sparing surgery; MAPS, CheckMate 743 (5-year), IND.227, BEAT-meso and DREAM3R (systemic therapy)", D, [
        S("after:Prophylactic_RT_After_Biopsy", "Prophylactic tract RT: phase III trials and meta-analysis", [SMART, PIT, BERGAMIN],
          intro="Two larger UK phase III trials and a meta-analysis followed the small Glasgow and Marseille trials above. Guidelines now advise against routine prophylactic tract RT (see " + MESO_G + ")."),
        S("after:Trimodality_Therapy", "Radical surgery and adjuvant hemithoracic RT: randomised evidence", [MARS, SAKK1704, MARS2, COCHRANE_MESO]),
        S("after:Intensity_Modulated_Radiation_Therapy", "Hemithoracic IMRT after lung-sparing surgery: randomised evidence", [TROVO],
          intro="The only randomised trial of hemithoracic RT after pleurectomy decortication or other lung-sparing surgery found."),
        S("after:Unresectable_disease", "First-line systemic therapy: phase III trials since 2016", [MAPS, CM743, IND227, BEATMESO, DREAM3R],
          intro="Included briefly for the combined-modality context; immunotherapy has replaced chemotherapy alone as the first-line reference for unresectable disease."),
    ])

    write("Mesothelioma/Randomized",
          "MARS, SAKK 17/04, MARS 2, Aviano radical hemithoracic RT trial, SMART, PIT, Bergamin 2018 and Cochrane meta-analyses; MAPS, CheckMate 743 (5-year), IND.227, BEAT-meso, DREAM3R", D, [
        S("top", "Resectable and non-metastatic disease: surgery and radiotherapy (randomised evidence added by NeoRO)", [MARS, MARS2, SAKK1704, TROVO, COCHRANE_MESO]),
        S("top", "Prophylactic tract RT: randomised evidence", [SMART, PIT, BERGAMIN],
          intro="The older Glasgow (2007) and Marseille (1995) trials are on " + MESO_OV + "."),
        S("after:Unresectable_disease", "First-line systemic therapy: phase III trials since 2016", [MAPS, CM743, IND227, BEATMESO, DREAM3R]),
    ])

    write("Mesothelioma/Staging", "IASLC proposals for the 9th edition of TNM for pleural mesothelioma: measurement-based clinical T (pleural thickness sum, fissural thickness), unchanged N, new stage groups", D, [MESO_STAGE9])

    write("Mesothelioma/Guidelines", "ESMO 2022, ASCO 2018 (radiation) and ASCO 2025 update, ERS/ESTS/EACTS/ESTRO 2020 and BTS 2018 guidance for pleural mesothelioma", D,
          [G_ESMO_MESO, G_ASCO18, G_ASCO25, G_ERS, G_BTS])

    write("Thymoma", "Summary of December 2026 thymoma additions: randomised evidence status and RADIORYTHMIC, PORT meta-analyses, IASLC 9th-edition staging, ESMO 2015 and ITMIG guidance", D, [THYM_TOP])

    write("Thymoma/Overview", "Meta-analyses of postoperative RT in thymoma (Zhou 2016, Int J Radiat Oncol Biol Phys 2016, Tateishi 2021, He 2024, Que 2025), the ongoing RADIORYTHMIC phase III, and ESMO 2015 PORT recommendations", D, [
        G_ESMO_TET.replace('data-place="top"', 'data-place="after:Treatment_Overview"', 1),
        S("after:Adjuvant_Radiation_Therapy", "Meta-analyses of PORT (all pool retrospective series)", [ZHOU, IJROBP16, TATEISHI, HE24, QUE25, RADIORYTHMIC],
          intro="No meta-analysis includes randomised data apart from the 29-patient Peking trial. Results agree that PORT does not help in stage I and favour PORT in stage III-IV, but conflict in stage II."),
    ])

    write("Thymoma/Staging", "IASLC/ITMIG proposals for the 9th edition of TNM for thymic epithelial tumours: T1a/T1b at 5 cm, mediastinal pleura removed from T, revised T2-T4, unchanged node map and stage groups", D, [THYM_STAGE9])

    write("Thymoma/Randomized", "Note that no randomised trial of PORT other than the Peking stage I trial was found, with the ongoing RADIORYTHMIC phase III (PORT vs surveillance, stage IIb-III)", D, [THYM_RCT_NOTE])

    write("Thymoma/Guidelines", "ESMO 2015 thymic epithelial tumour guideline (PORT by stage and histology, doses, technique) and ITMIG 2011 radiation therapy definitions", D, [G_ESMO_TET, G_ITMIG])

    write("Thymic_Carcinoma", "Hamaji 2017 meta-analysis and the thymic carcinoma subgroup of He 2024 (PORT), and ESMO 2015 recommendations for thymic carcinoma", D, [
        S("after:Pathology", "Postoperative RT: meta-analyses (observational data)", [HAMAJI, TC_HE],
          intro="No randomised trial of RT in thymic carcinoma was found."),
        G_ESMO_TC.replace('data-place="top"', 'data-place="after:Pathology"', 1),
    ])

    write_page("Carcinoid/Lung", "Radiation Oncology/Carcinoid/Lung",
               "Lung carcinoid (new page): ESMO 2021 and ENETS 2025 guidance on surgery, adjuvant treatment, SBRT and radiotherapy; no randomised RT evidence exists", D, [
        CARC_INTRO,
        CARC_SUMMARY,
        '<h2 id="Guidelines">Guidelines</h2>',
        G_ENETS_CARC,
        G_ESMO_CARC,
    ])
