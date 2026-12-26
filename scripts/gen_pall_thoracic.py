#!/usr/bin/env python3
"""NeoRO update files for palliative thoracic RT, lung metastases, SVC syndrome, head and neck
palliation, and a new NeoRO page on palliation of malignant dysphagia (December 2026).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (research notes B: thoracic, head and neck, oesophagus).
Run: python3 scripts/gen_pall_thoracic.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki
from hn_general_common import CIT
from hn_general_reirr import BOXES

D = "2026-12-22"
D_HN = "2026-12-26"   # head and neck page: gap check of 26 December 2026
HN_MORE = "\n".join(s for p, s in BOXES if p == "Head_&_Neck/Palliation")

NSCLC_PALL = wiki("NSCLC/Palliation", "NSCLC palliation")
LUNG_G = wiki("Palliation/Lung_tumor/Guidelines", "Palliative lung guidelines")
LUNG_T = wiki("Palliation/Lung_tumor", "Lung tumor palliation")
REIRR = wiki("Reirradiation/Lung", "Lung re-irradiation")
OLIGO = wiki("Palliation/Oligometastases", "Oligometastases")
LUNGMET = wiki("Palliation/Lung_metastases", "Lung metastases")
SVC = wiki("Palliation/SVC_Syndrome", "SVC syndrome")
DYSPH = wiki("Palliation/Dysphagia", "Dysphagia")
ESO_ADV = wiki("Esophagus/Advanced_Stage", "Esophagus: advanced stage")
HEMO = wiki("Palliation/Hemostatic_radiotherapy", "Hemostatic radiotherapy")
PALL_G = wiki("Palliation/Guidelines", "Palliative RT guidelines")
HN_PALL = wiki("Head_&_Neck/Palliation", "Head and neck palliation")

# ================================================================ thoracic RT: meta-analyses

COCHRANE15 = E("Cochrane review (Stevens 2015)", "palliative thoracic RT regimens (higher vs lower dose) in NSCLC", [
    "Systematic review and meta-analysis of 14 RCTs, 3708 patients randomised (3576 evaluable). No new trials since the 2006 version listed below, which it replaces. The survival meta-analysis used 1992 patients (3 published and 7 author-supplied datasets).",
    "Stevens R, Macbeth F, Toy E, Coles B, Lester JF. Palliative radiotherapy regimens for patients with thoracic symptoms from non-small cell lung cancer. Cochrane Database Syst Rev 2015;(1):CD002143. "
    + doi("10.1002/14651858.CD002143.pub4") + ", " + pm(25586198) + ".",
    ("Outcomes:", [
        "All 13 studies that assessed symptoms reported improvement of the main thoracic symptoms after RT; no regimen gave better or more durable palliation.",
        "1-year overall survival, any performance status, lower vs higher dose: RR 0.95 (95% CI 0.90-1.00) with random effects; RR 0.95 (0.90-0.99) with fixed effects (moderate quality), just significant in favour of the higher dose.",
        "PS 0-1: not pooled because of heterogeneity (I2 52%); mean 1-year survival 25.6% (lower dose) vs 33.3% (higher dose). PS 2-4: RR 0.96 (0.91-1.02), I2 0%; 14.6% vs 17.5%.",
        "Examples from single trials: Kramer 2005 1-year survival 19.6% (30 Gy in 10 fractions) vs 10.9% (16 Gy in 2); Reinfuss 1999 2-year survival 18% vs 6% (50 Gy in 25 vs 40 Gy in 10 split course); MRC 1996 median 9 vs 7 months; Bezjak 2002 median 6 vs 4.2 months (20 Gy in 5 vs 10 Gy x1).",
    ]),
    "Toxicity: grade 3-4 oesophagitis RR 1.23 (0.81-1.87), 8 studies, 1301 patients, low quality (range 0-56%); radiation myelopathy RR 1.29 (0.37-4.51), 11 studies, 2663 patients (incidence 0-1.61%); pneumonitis RR 0.62 (0.23-1.66), 3 studies.",
    "Conclusion: RT improves thoracic symptoms; higher-dose, more fractionated regimens do not improve palliation, and strong evidence does not support using them to prolong survival; the spinal cord dose should be controlled because of the risk of myelopathy.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7017846")], tags=["Meta-analysis"])

FAIRCHILD = E("Systematic review (Fairchild 2008)", "higher-dose vs lower-dose palliative thoracic RT in lung cancer", [
    "Systematic review and meta-analysis of 13 RCTs, 3473 patients.",
    "Fairchild A, Harris K, Barnes E, Wong R, Lutz S, Bezjak A, Cheung P, Chow E. Palliative thoracic radiotherapy for lung cancer: a systematic review. J Clin Oncol 2008;26(24):4001-4011. "
    + doi("10.1200/JCO.2007.15.3312") + ", " + pm(18711191) + ".",
    ("Outcomes:", [
        "Specific symptom endpoints similar. Total symptom score improved in 77.1% (higher dose) vs 65.4% (lower dose), p=0.003.",
        "1-year overall survival 26.5% vs 21.7%, p=0.002; in a sensitivity analysis the benefit was seen with schedules of 35 Gy10 BED or more.",
        "Re-irradiation 1.2 times more likely after a lower dose.",
    ]),
    "Toxicity: physician-assessed dysphagia 20.5% vs 14.9%, p=0.01.",
    "Conclusion: survival favoured higher doses; 35 Gy10 BED or more may be warranted in suitable patients, weighed against toxicity and treatment time.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/18711191/")], tags=["Meta-analysis", "Abstract only"])

# ================================================================ thoracic RT with chemotherapy

STROM = E("Norwegian Lung Cancer Study Group (Strøm 2013)", "palliative chemotherapy alone vs concurrent chemotherapy and thoracic RT 42 Gy in 15 fractions, poor-prognosis stage III NSCLC", [
    "Open multicentre phase III in 25 Norwegian hospitals, November 2006-November 2011; 191 randomised of 350 planned (closed early for slow accrual). Unresectable stage III NSCLC unsuitable for radical RT with at least one poor prognostic factor (tumour 8 cm or more, PS 2 or more, or weight loss over 10%). Carboplatin AUC5 day 1 and oral vinorelbine days 1 and 8, 4 cycles every 3 weeks, with or without thoracic RT 42 Gy in 15 fractions starting with cycle 2. Primary endpoint: overall survival.",
    "Strøm HH, Bremnes RM, Sundstrøm SH, et al. Concurrent palliative chemoradiation leads to survival and quality of life benefits in poor prognosis stage III non-small-cell lung cancer: a randomised trial by the Norwegian Lung Cancer Study Group. Br J Cancer 2013;109:1467-1475. "
    + doi("10.1038/bjc.2013.466") + ".",
    ("Outcomes:", [
        "Median overall survival 12.6 months (chemoradiation) vs 9.7 months (chemotherapy alone), p<0.001 in the text (p<0.01 in the abstract); 1-year 53.2% vs 34.0%; 2-year 27.7% vs 7.4% (p<0.01). No hazard ratio was reported.",
        "Time to progression 7.0 vs 4.2 months, p<0.001.",
        "PS 2 subgroup: median survival 7.8 vs 7.5 months, p=0.24.",
        "Quality of life: transient worsening during chemoradiation, then near baseline; clinically relevant decline in physical and social function and global quality of life after treatment with chemotherapy alone.",
    ]),
    "Toxicity: more oesophagitis with chemoradiation (p<0.01): over 85% any grade, about 30% grade 3, no grade 4. Toxicity-related admissions 45 vs 23 (p<0.01); grade 5 events similar.",
    "Conclusion: concurrent chemoradiation improved survival and quality of life at the cost of more admissions; patients with PS 2 showed no benefit.",
], read=[("full text (BJC)", "https://www.nature.com/articles/bjc2013466")], tags=["Closed early: 191 of 350 patients"])

TROG1103 = E("TROG 11.03 (Australia and New Zealand, 11 institutions)", "palliative RT 36 Gy in 12 fractions vs concurrent chemotherapy and palliative RT 40 Gy in 20 fractions, good-PS symptomatic stage III-IV NSCLC", [
    "Multicentre phase III, December 2012-January 2018; 76 randomised, 68 analysed (42.6% stage III, 57.4% stage IV). ECOG 0-1, stage III unsuitable for radical chemoradiation or stage IV, with at least one of cough, dyspnoea, haemoptysis or chest pain. The chemotherapy agent is not given in the abstract. Primary endpoint: change in the Intrathoracic Symptom Burden Index (ISBI) from baseline to 6 weeks after treatment.",
    "Lehman M, Bernard A, See A, King M, Michael M. A randomized phase 3 trial of palliative radiation therapy versus concurrent chemotherapy and palliative radiation therapy in patients with good performance status, locally advanced, or metastatic non-small cell lung cancer with symptoms due to intrathoracic disease who are not suitable for radical chemo-radiation therapy: results of the Trans-Tasman Radiation Oncology Group 11.03 trial. Pract Radiat Oncol 2021;11(4):252-263. "
    + doi("10.1016/j.prro.2020.11.009") + ".",
    ("Outcomes:", [
        "ISBI fell significantly in the whole cohort (adjusted mean difference -8.77, 95% CI -13.97 to -3.58, p<0.01), with no difference between arms (p=0.34); individual symptoms were palliated similarly.",
        "Quality of life during treatment was better with chemoradiation; overall change at 6 weeks no different.",
        "Non-significant median survival gain of 3 months with chemoradiation (medians not given in the abstract); progression-free survival no different.",
    ]),
    "Toxicity: no difference between arms.",
    "Conclusion: both regimens palliate effectively; adding chemotherapy did not give better symptom relief.",
], read=[("abstract (ScienceDirect)", "https://www.sciencedirect.com/science/article/abs/pii/S1879850020302988")],
   tags=["Abstract only", "Closed early: 76 patients"])

NAWROCKI = E("Poland (Nawrocki 2010)", "palliative RT 30 Gy in 10 fractions alone vs with concurrent platinum-based chemotherapy, stage IIIA-IIIB NSCLC not eligible for radical treatment", [
    "Randomised phase II; according to a secondary source the third chemotherapy cycle was given concurrently with RT. The number of patients was not read.",
    "Nawrocki S, Krzakowski M, Wasilewska-Tesluk E, Kowalski D, Rucinska M, Dziadziuszko R, Sowa A. Concurrent chemotherapy and short course radiotherapy in patients with stage IIIA to IIIB non-small cell lung cancer not eligible for radical treatment: results of a randomized phase II study. J Thorac Oncol 2010;5:1255-1262.",
    "Reported in a 2019 review (Jumeau et al., Transl Lung Cancer Res): 1-year overall survival 25% (RT alone) vs 57% (chemotherapy and RT); 2-year 6% vs 24%; grade 3-4 neutropenia 22% with chemotherapy vs 0%.",
], read=[("review with the figures (Jumeau 2019)", "https://cdn.amegroups.cn/journals/pbpc/files/journals/5/articles/31107/public/31107-PB1-8699-R2.pdf")],
   tags=["Randomised phase II", "Figures from a review; paper not read"])

# ================================================================ endobronchial brachytherapy

COCHRANE12 = E("Cochrane review (Reveiz 2012)", "palliative endobronchial brachytherapy (EBB) for NSCLC", [
    "Systematic review of 14 RCTs, 953 patients; update of the 2008 review.",
    "Reveiz L, Rueda JR, Cardona AF. Palliative endobronchial brachytherapy for non-small cell lung cancer. Cochrane Database Syst Rev 2012;(12):CD004284. " + doi("10.1002/14651858.CD004284.pub3")
    + ". Correction: NeoRO's first December 2026 version dated this review 2022; the abstract PDF prints 2012, Issue 12.",
    ("Findings (abstract; it gives no pooled effect estimates):", [
        "External beam RT alone was more effective for symptom palliation than EBB alone (small, heterogeneous trials).",
        "It is inconclusive whether adding EBB to external beam RT improves symptom relief over external beam RT alone.",
        "No survival benefit for EBB vs external beam RT, EBB vs Nd-YAG laser, or EBB plus chemotherapy.",
        "In one trial, twice-weekly 7.4 Gy was better than four-times-weekly 3.8 Gy for time to local control and fatal haemoptysis (the abstract's wording; see the Munich trial below); fatal haemoptysis as an adverse event of EBB did not differ significantly overall.",
    ]),
    "Conclusion: the evidence is insufficient to recommend EBB with external beam RT, or EBB over external beam RT; EBB may be considered for selected previously irradiated patients with symptomatic recurrent central endobronchial obstruction.",
], read=[("abstract (Cochrane Library PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD004284.pub3/pdf/CDSR/CD004284/CD004284_abstract.pdf"),
         ("summary (Cochrane)", "https://www.cochrane.org/CD004284")], tags=["Meta-analysis", "Abstract only"])

NIEMOELLER = E("Munich (Niemoeller 2013)", "endobronchial HDR brachytherapy 3.8 Gy x4 weekly vs 7.2 Gy x2 three weeks apart", [
    "Randomised (by coin flip), 142 patients (60 vs 82; the imbalance arose because the date randomisation stopped is unknown, so selection bias is possible). Malignant lung tumours with substantial luminal occlusion and no other options. Doses prescribed at 1 cm. Primary endpoint: survival.",
    "Niemoeller OM, Pöllinger B, Niyazi M, Corradini S, Manapov F, Belka C, Huber RM. Mature results of a randomized trial comparing two fractionation schedules of high dose rate endoluminal brachytherapy for the treatment of endobronchial tumors. Radiat Oncol 2013;8:8. "
    + doi("10.1186/1748-717X-8-8") + ", " + pm(23289530) + ".",
    ("Outcomes:", [
        "Local control significantly better with 7.2 Gy x2 (p=0.015); median response 12 vs 6 weeks (abstract).",
        "Median overall survival 19 vs 18 weeks (p=0.163); 1-year 11.4% (3.8 Gy x4) vs 21.1% (7.2 Gy x2).",
        "Fatal haemoptysis 18.3% vs 12.2% (p=0.345); higher with squamous histology (21.9% vs 9%, p=0.035).",
    ]),
    "Conclusion: 7.2 Gy x2 is recommended for palliation in patients with a limited prognosis and local symptoms.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3599644/")], tags=["Randomisation flaws"])

BJHM = E("Literature review (Br J Hosp Med 2019)", "RT for bleeding from primary and secondary lung tumours", [
    "Radiotherapy in the control of bleeding from primary and secondary lung tumours. Br J Hosp Med (Lond) 2019;80(4):211-215. " + pm(30951418) + ". Authors not read.",
    "PRISMA-based review of 78 articles: external beam RT more effective than EBB, with no evidence for combining them; different doses and fractionations similarly effective (higher doses with a possible survival gain in fit patients); external beam RT first line, EBB if it fails. No response rates were given in the abstract. See also " + HEMO + ".",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/e/mdl-30951418")], tags=["Abstract only", "Not a meta-analysis"])

# ================================================================ landmark MRC dose trials and technique (second pass)

MRC91 = E("MRC Lung Cancer Working Party 1991 (UK, 14 centres)", "17 Gy in 2 fractions one week apart vs 30 Gy in 10 or 27 Gy in 6 fractions, inoperable NSCLC with intrathoracic symptoms", [
    "Randomised (minimisation by histology and radiotherapist), March 1985-February 1988; 374 randomised, 369 analysed (17 Gy in 2: 184; multifraction: 185). Previously untreated inoperable NSCLC too advanced for curative or long-term palliative RT, life expectancy of 1 month or more. Endpoints: clinician-assessed palliation and its duration, performance status, patient diary cards, toxicity and survival.",
    "Medical Research Council Lung Cancer Working Party. Inoperable non-small-cell lung cancer (NSCLC): a Medical Research Council randomised trial of palliative radiotherapy with two fractions or ten fractions. Br J Cancer 1991;63:265-270. " + doi("10.1038/bjc.1991.62") + ".",
    ("Outcomes (17 Gy in 2 vs multifraction):", [
        "Palliation of cough 65% vs 56%, haemoptysis 81% vs 86%, chest pain 75% vs 80%, anorexia 68% vs 64%; median duration of palliation 50% or more of survival for all main symptoms.",
        "Complete response 7% vs 5%, partial response 22% vs 25%.",
        "Median survival 179 vs 177 days (log-rank p=0.8); 12-month survival 20% vs 23%.",
    ]),
    "Toxicity: patient-recorded grade 3 or worse dysphagia rose from about 5% to about 40% during treatment and resolved in about 2 weeks; one suspected radiation myelopathy after 17 Gy in 2 (estimated cord dose about 20 Gy).",
    "Conclusion: 17 Gy in 2 fractions gave equivalent palliation and survival with fewer visits. This adds the figures read at source to the wikibook's summary above.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC1971762/")])

MRC92 = E("MRC Lung Cancer Working Party 1992 (UK)", "10 Gy in 1 fraction vs 17 Gy in 2 fractions, inoperable NSCLC with poor performance status", [
    "Randomised, multicentre; 235 entered, 233 analysed (17 Gy in 2: 117; 10 Gy x1: 118). Poor performance status, inoperable NSCLC with intrathoracic symptoms. Endpoints: palliation of five symptoms (clinician and diary cards), its duration, and survival.",
    "Medical Research Council Lung Cancer Working Party. A Medical Research Council (MRC) randomised trial of palliative radiotherapy with two fractions or a single fraction in patients with inoperable non-small-cell lung cancer (NSCLC) and poor performance status. Br J Cancer 1992;65(6):934-941. "
    + doi("10.1038/bjc.1992.196") + ", " + pm(1377484) + ".",
    "Clinician-assessed palliation from 48% (cough) to 75% (haemoptysis) with 17 Gy in 2, and from 55% (anorexia) to 72% (haemoptysis and chest pain) with 10 Gy x1. Median survival 100 days (17 Gy in 2) vs 122 days (10 Gy x1).",
    "Toxicity: patient-recorded dysphagia 56% (17 Gy in 2) vs 23% (10 Gy x1), difference 33% (95% CI 17-48%).",
    "Conclusion: a single 10 Gy fraction is recommended for poor performance status (one visit, less dysphagia, no loss of palliation).",
], read=[("abstract (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1977779/")], tags=["Abstract only"])

PROACTIVE = E("PROACTIVE (Canada, 6 centres; NCT02752126)", "oesophagus-sparing IMRT vs standard palliative thoracic RT (20 Gy in 5 or 30 Gy in 10 fractions)", [
    "Multicentre open-label phase III, 1:1, stratified by intended dose, June 2016-March 2019; 90 patients (45 per arm), 80 analysable for the primary endpoint. Stage III-IV NSCLC not eligible for curative treatment, ECOG 0-3, life expectancy of 3 months or more, 5 cm or more of oesophagus in the standard field. In the oesophagus-sparing arm target coverage was compromised so that the oesophageal maximum dose was 80% of the prescription or less. Intended dose 20 Gy in 5 (40%) or 30 Gy in 10 fractions (60%). Primary endpoint: FACT-E oesophageal cancer subscale (ECS) 2 weeks after RT.",
    "Louie AV, Granton PV, Fairchild A, et al. Palliative radiation for advanced central lung tumors with intentional avoidance of the esophagus (PROACTIVE): a phase 3 randomized clinical trial. JAMA Oncol 2022;8(4):1-7 (as printed on PMC). "
    + doi("10.1001/jamaoncol.2021.7664") + ", " + pm(35201290) + ". Follow-up up to 1 year (median not given in the text read).",
    ("Outcomes:", [
        "ECS at 2 weeks 50.5 (standard) vs 54.3 (oesophagus-sparing), difference 3.8 (95% CI -0.2 to 7.8), p=0.06 (not significant). Post hoc: 30 Gy 51.1 vs 56.4 (p=0.06); 20 Gy 49.7 vs 50.9 (p=0.68).",
        "No differences in FACT-G, FACT-L or EQ-5D-5L. Median overall survival 8.6 months (95% CI 5.7-15.6) vs 8.7 months (5.1-10.2), p=0.62.",
    ]),
    "Toxicity: symptomatic (grade 2 or worse) oesophagitis 24% (11/45) standard vs 2% (1/45) oesophagus-sparing, p=0.002; post hoc 30 Gy 30% vs 0 (p=0.004), 20 Gy 17% vs 6% (p=0.60).",
    "Conclusion: oesophagus-sparing IMRT did not significantly improve oesophageal quality of life (the primary endpoint) but reduced symptomatic oesophagitis, mainly with 30 Gy in 10 fractions (post hoc).",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8874872/")], tags=["Primary endpoint not met"])

# ================================================================ thoracic RT with chemo-immunotherapy, ES-SCLC (second pass)

RT_SYS = wiki("Palliation/Radiotherapy_with_systemic_therapy", "Radiotherapy with systemic therapy")

TRIPLEX = E("TRIPLEX (Norway-led; Norway, Sweden, Estonia, Iceland, Netherlands; NCT05223647)", "concurrent thoracic RT 30 Gy in 10 fractions with carboplatin, etoposide and durvalumab vs chemo-immunotherapy alone, extensive-stage SCLC", [
    "Randomised 1:1 phase III, stratified by liver and brain metastases; 20 hospitals (one report says 23). ES-SCLC (stage III-IV not eligible for curative chemoradiotherapy), ECOG 0-1. All patients: carboplatin AUC 5, etoposide and durvalumab 1500 mg every 3 weeks x4, then durvalumab 1500 mg every 4 weeks. RT arm: 30 Gy in 10 fractions starting on day 21-28 after cycle 1 (between cycles 2 and 3). PCI considered for responders in both arms. 228 randomised (115 RT, 113 control) of 302 planned, January 2022-September 2025; stopped early on the independent data monitoring committee's advice (no survival signal, safety concern). Median age 68; 96.1% stage IV; 91.3% of the RT arm received RT. Primary endpoint: overall survival.",
    "Grønberg BH, et al. J Clin Oncol 2026;44(17 suppl):LBA8005 (ASCO 2026 Annual Meeting, late-breaking oral). No journal paper was found.",
    ("Outcomes (RT vs control), as given by the two news reports that agree with each other:", [
        "Median overall survival 10.0 vs 11.8 months, HR 1.14 (95% CI 0.84-1.56), p=0.40.",
        "Median PFS 5.1 vs 5.0 months, HR 1.10 (0.84-1.45), p=0.49. Objective response 79.1% vs 84.1% (p=0.34).",
        "No subgroup benefited, including patients who completed 4 cycles and patients without brain or liver metastases.",
        "Conflicting figures: a third news report gave a different control-arm median survival, hazard ratios, response and grade 3-4 rates. NeoRO lists only the figures on which two reports agree; they should be checked against the abstract or paper when available.",
    ]),
    "Toxicity (RT vs control): any adverse event 87.8% vs 69.9% (p=0.007); oesophagitis 47.8% vs under 1%; grade 3-4 events 40.9% vs 33.6% (p=0.26); grade 5 events 14.7% vs 3.5% (p=0.014). Non-SCLC deaths 14.8% vs 3.5% (p=0.003), or 9.6% vs 3.5% (p=0.067) after excluding deaths before RT was due. Deaths on treatment 15 vs 2 (6 of the 15 before RT was given), from causes including pneumonitis, encephalitis, infection, heart failure and intestinal perforation.",
    "Conclusion: concurrent thoracic RT added to first-line chemo-immunotherapy did not improve overall or progression-free survival and increased toxicity and non-cancer deaths; the investigators advise against routine use.",
], read=[("Targeted Oncology report", "https://www.targetedonc.com/view/adding-thoracic-radiotherapy-to-chemo-immunotherapy-fails-in-sclc"),
         ("HealthTalk report", "https://www.healthtalk.no/lungekreft/triplex-concurrent-thoracic-radiotherapy-should-not-be-used-routinely-with-chemoimmunotherapy-in-es-sclc/211875"),
         ("OncoDaily report (conflicting figures)", "https://oncodaily.com/radiotherapy/thoracic-radiotherapy-sclc")],
   tags=["Congress report only", "Numbers from a news report", "Stopped early"])

TREASURE = E("TREASURE (AIO-TRK-0320; Germany and Austria)", "consolidative thoracic RT 30 Gy in 10 fractions with atezolizumab maintenance vs atezolizumab maintenance alone, extensive-stage SCLC", [
    "Randomised 1:1 multicentre phase II; 68 patients with ES-SCLC and at least stable disease after induction carboplatin, etoposide and atezolizumab; thoracic RT 30 Gy in 10 fractions during maintenance atezolizumab. Primary endpoint: overall survival from randomisation. Recruitment was stopped early for safety. Arm sizes were not stated (the safety percentages imply about 31 vs 33).",
    "Bozorgmehr F, et al. Consolidative thoracic radiotherapy with atezolizumab maintenance in extensive-stage small cell lung cancer. JAMA Oncol 2026 (published online 9 July 2026). " + doi("10.1001/jamaoncol.2026.2330") + ".",
    ("Outcomes (RT vs control):", [
        "Median overall survival 6.7 vs 13.4 months, HR 1.55, p=0.34. Median PFS 2.4 vs 2.6 months, HR 0.92, p=0.85. 95% confidence intervals were not in the source read.",
    ]),
    "Toxicity: severe adverse events 19 (61.3%) vs 6 (18.2%), p<0.001; fatal events 6 (19.4%) vs 1 (3.0%), p=0.04, mainly infections and respiratory events; associated with radiation-induced lymphocyte depletion and lower baseline DLCO in the patients who died.",
    "Conclusion: in unselected patients, consolidative thoracic RT added to immunotherapy maintenance increased toxicity without survival benefit; the authors do not recommend it outside trials.",
], read=[("ASCO Post summary", "https://ascopost.com/articles/2026/07-july/can-consolidative-thoracic-radiotherapy-improve-outcomes-during-immunotherapy-maintenance-in-extensive-stage-sclc/"),
         ("JAMA press page (no figures)", "https://media.jamanetwork.com/10.1001/jamaoncol.2026.2330")],
   tags=["Randomised phase II", "Stopped early", "Numbers from a news report"])

# ================================================================ thoracic guidelines

ASTRO18 = G("top", "ASTRO 2018 update (and 2011 guideline): palliative thoracic RT for NSCLC", [
    ("2018: concurrent chemotherapy, stage III", "For incurable stage III NSCLC in patients who are candidates for chemotherapy, ECOG PS 0-2 and life expectancy of 3 months or more: a concurrent platinum-containing doublet with moderately hypofractionated palliative thoracic RT rather than either alone. The release gives the RT as 2.8-3.0 Gy per fraction to 30 Gy or 42 Gy, with unnecessary oesophageal dose kept low.", "Strong; quality of evidence moderate"),
    ("2018: stage IV", "Routine concurrent thoracic chemoradiation is not recommended; the evidence is insufficient outside trials or registries.", ""),
    ("2018: scope", "The update revisited only the 2011 question on concurrent chemotherapy (systematic review March 2010 to July 2016: 113 abstracts, 31 randomised trials, meta-analyses and prospective studies included) and reverses the 2011 statement that concurrent chemotherapy adds nothing to palliation. Endorsed by ESTRO and RANZCR.", ""),
    ("2011: dose", "Higher-dose regimens (30 Gy in 10 fractions or equivalent and above) may modestly improve survival and total symptom scores, mainly in good-PS patients, at the cost of more oesophagitis. Shorter courses (20 Gy in 5, 17 Gy in 2 weekly, 10 Gy x1) give good symptom control with fewer side effects and suit poor PS or patients who prefer a short course.", ""),
    ("2011: endobronchial brachytherapy", "No randomised or meta-analytic evidence supports routine first-line EBB for endobronchial obstruction; EBB with external beam RT may be considered for lung collapse from central endobronchial disease; EBB is reasonable for obstruction or haemoptysis after previous thoracic external beam RT.", ""),
], "From: Moeller B, Balagamwala EH, Chen A, Creach KM, Giaccone G, Koshy M, Zaky S, Rodrigues G. Palliative thoracic radiation therapy for non-small cell lung cancer: 2018 update of an American Society for Radiation Oncology (ASTRO) evidence-based guideline. Pract Radiat Oncol 2018;8(4):245-250 ("
   + doi("10.1016/j.prro.2018.02.009") + ", " + pm(29625898) + "; read in the " + a("https://mdanderson.elsevierpure.com/en/publications/palliative-thoracic-radiation-therapy-for-non-small-cell-lung-can", "abstract") + ", the "
   + a("https://www.eurekalert.org/news-releases/890066", "press release") + " and the " + a("https://guidelinecentral.com/guideline/8721", "Guideline Central summary") + " (strength and quality labels); full text not read). "
   + "Rodrigues G, Videtic GMM, Sur R, et al. Pract Radiat Oncol 2011;1(2):60-71 (" + doi("10.1016/j.prro.2011.01.005") + ", " + pm(25740118) + ", "
   + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC3808743", "full text") + "). NeoRO found no ASTRO update from 2023-2026. Summarised in NeoRO's words.")

NICE122 = G("top", "NICE NG122 (2019): lung cancer, palliative interventions", [
    ("Palliative RT [2005]", "Give palliative RT, either as symptoms arise or straight away, to eligible people who cannot have curative treatment.", ""),
    ("Endobronchial obstruction [2011]", "Monitor clinically and radiologically for endobronchial obstruction when a large airway is involved; offer external beam RT and/or endobronchial debulking or stenting for impending obstruction; cancer alliances should ensure rapid access to an interventional endobronchial team.", ""),
    ("SVC obstruction [2005]", "Offer chemotherapy and RT according to stage and performance status; consider a stent for immediate relief of severe symptoms or after earlier treatment has failed.", ""),
    ("Bone and brain metastases", "Single-fraction RT for bone metastases needing palliation when analgesia is inadequate [2005]; dexamethasone at the minimum dose for brain metastases [2011], with reference to the NICE brain tumours guideline [2019].", ""),
    ("Not covered", "The chapter has no haemoptysis-specific recommendation and gives no thoracic dose-fractionation.", ""),
], "From: National Institute for Health and Care Excellence. Lung cancer: diagnosis and management. NICE guideline NG122 (2019, later updates); the year after each recommendation is the year it was written ("
   + a("https://www.nice.org.uk/guidance/NG122/chapter/palliative-interventions-and-supportive-and-palliative-care", "palliative interventions chapter") + "). Summarised in NeoRO's words.")

ESMO23_SRC = ("From: Hendriks LE, Kerr KM, Menis J, et al.; ESMO Guidelines Committee. Non-oncogene-addicted metastatic non-small-cell lung cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2023;34(4):358-376 ("
              + doi("10.1016/j.annonc.2022.12.013") + ", " + a("https://scholarlypublications.universiteitleiden.nl/access/item%3A3750462/view", "full text")
              + "). The companion oncogene-addicted guideline (Ann Oncol 2023;34(4):339-357, " + doi("10.1016/j.annonc.2022.12.009")
              + ") defers RT recommendations to this document. Levels are [level of evidence, grade of recommendation] as ESMO gives them. Summarised in NeoRO's words.")

ESMO23 = G("top", "ESMO 2023 (metastatic NSCLC): palliative RT statements", [
    ("Haemoptysis and airway obstruction", "External beam RT is indicated for haemoptysis and symptomatic airway obstruction.", "[III, B]"),
    ("Symptom control", "RT can control symptoms in many settings, including haemoptysis, painful chest wall disease, bone metastases, SVC syndrome and soft-tissue or neural invasion.", "[II, B]"),
    ("Dose", "High-dose RT does not give greater palliation.", "[II, D]"),
    ("Endobronchial brachytherapy", "External beam RT alone is more effective for palliation than endobronchial brachytherapy alone [II, B]; endobronchial brachytherapy may be considered in selected cases of recurrent central obstruction after previous external beam RT [III, C].", ""),
    ("Spinal cord compression", "Early RT relieves neurological symptoms.", "[II, B]"),
    ("SVC syndrome", "Vascular stenting is recommended as a minimally invasive procedure for NSCLC-related SVC compression.", "[III, B]"),
], ESMO23_SRC)

RCR_LUNG = G("top", "RCR Radiotherapy Dose Fractionation, 4th edition (2024): palliative thoracic RT", [
    ("NSCLC, good performance status", "39 Gy in 13 fractions over 2.5 weeks with the cord limited to 36 Gy; 36 Gy in 12 fractions over 2.5 weeks; 30 Gy in 10 fractions over 2 weeks; 20 Gy in 5 fractions over 1 week.", "Grade A for each"),
    ("NSCLC, poor performance status", "17 Gy in 2 fractions over 8 days; 10 Gy in 1 fraction.", "Grade A for each"),
    ("Stage IV SCLC", "Consolidation thoracic RT 30 Gy in 10 fractions over 2 weeks.", "Grade A"),
    ("Not covered", "The lung chapter has no content on endobronchial treatment, SVC obstruction or haemoptysis.", ""),
], "From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition, lung cancer chapter (launched 5 January 2024; replaces the 3rd edition of 2019) ("
   + a("https://www.rcr.ac.uk/media/ji2p1gog/09-lung-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "chapter") + ", "
   + a("https://www.rcr.ac.uk/news-policy/latest-updates/fourth-edition-of-radiotherapy-dose-fractionation-guidance-launched/", "launch notice")
   + "). Grades are Oxford CEBM grades as the RCR gives them. Summarised in NeoRO's words.")

RCR_DRAFT_SRC = ("From: The Royal College of Radiologists. Palliative radiotherapy guidance, DRAFT for consultation (undated; its references were accessed 7 May 2026) ("
                 + a("https://www.rcr.ac.uk/media/j0kjog3a/draft-palliative-radiotherapy-guidance.pdf", "draft") + "). The document says it should not be treated as final RCR guidance; it has no formal evidence grades. NeoRO read the first part of the document only. Summarised in NeoRO's words.")

RCR_DRAFT_LUNG = G("top", "RCR palliative radiotherapy guidance: consultation DRAFT, not final (haemoptysis and airway obstruction)", [
    ("Status", "This is a draft for consultation, not RCR guidance. It is listed so readers know it is coming; its wording may change.", "Draft"),
    ("Haemoptysis (draft)", "The draft proposes RT for non-life-threatening tumour bleeding when haemostatic procedures are unsuitable or have failed, with the schedule chosen by prognosis: 8-10 Gy single fraction for WHO PS 2 or more and survival under 6 months; 20 Gy in 5 fractions for good PS and survival of 6-12 months; 30 Gy in 10 fractions for good PS, survival over 12 months and no significant metastatic burden. HDR endobronchial brachytherapy 10-15 Gy in one fraction may be considered. Re-irradiation after a durable response (over 3 months): 8 Gy single fraction or 20 Gy in 5.", "Draft"),
    ("Airway obstruction (draft)", "The same schedules; HDR brachytherapy (single 10-15 Gy) described as effective where available.", "Draft"),
], RCR_DRAFT_SRC)

# ================================================================ lung metastases

SAFRON = E("TROG 13.01 SAFRON II (Australia and New Zealand, 13 centres; NCT01965223)", "single-fraction SABR 28 Gy vs multifraction 48 Gy in 4 fractions for pulmonary oligometastases", [
    "Multicentre open-label randomised phase II, January 2015-December 2018; 90 patients (45 per arm), 87 treated, 133 lesions. 1-3 peripheral lung oligometastases of 5 cm or less, ECOG 0-1, controlled primary and extrathoracic disease. 28 Gy x1 vs 12 Gy x4 (48 Gy) on non-consecutive days over 2 weeks (BED10 106 vs 105 Gy). Primary endpoint: grade 3 or worse treatment-related adverse events within 1 year.",
    "Siva S, Bressel M, Mai T, et al. Single-fraction vs multifraction stereotactic ablative body radiotherapy for pulmonary oligometastases (SAFRON II): the Trans Tasman Radiation Oncology Group 13.01 phase 2 randomized clinical trial. JAMA Oncol 2021;7(10):1476-1485. "
    + doi("10.1001/jamaoncol.2021.2939") + ", " + pm(34455431) + ". Median follow-up 36.5 months (IQR 24.8-43.9).",
    ("Outcomes (2021):", [
        "Grade 3 or worse adverse events at 1 year 5% (single) vs 3% (multifraction), p=0.37; one grade 5 pneumonitis in the multifraction arm (unrecognised interstitial lung disease).",
        "Local failure HR 0.5 (95% CI 0.2-1.3), p=0.13 (multifraction vs single); freedom from local failure at 1 year 95% vs 93%, at 3 years 80% (multifraction) vs 64% (single).",
        "Overall survival HR 1.5 (0.6-3.7), p=0.44; 3-year survival 67% (multifraction) vs 81% (single). Disease-free survival HR 1.0 (0.6-1.6); median 13.2 vs 14.3 months.",
        "No difference in patient-reported outcomes. Any-grade dermatitis (7 vs 0) and oesophagitis (8 vs 1) were more frequent with multifraction treatment.",
    ]),
    ("Long-term update (J Clin Oncol 2023, " + doi("10.1200/JCO.23.00150") + "; read in a news report):", [
        "Median follow-up 5.4 years. Whole cohort: 5-year overall survival 51% (95% CI 39-61), 5-year disease-free survival 20%.",
        "Overall survival HR 1.1 (0.6-2.0), p=0.81; disease-free survival HR 1.0 (0.6-1.6), p=0.92. Local failure and toxicity at 5 years were not read.",
    ]),
    "Conclusion: no evidence that either schedule was safer, more effective or less burdensome; single fraction is more efficient. The trial was not powered for efficacy.",
    "Note: the wikibook entry above describes the multifraction arm as 48 Gy in 3 daily fractions; the 2021 paper describes 4 fractions of 12 Gy on non-consecutive days.",
], read=[("full text 2021 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8404145"),
         ("ASCO Post report on the 2023 update", "https://ascopost.com/articles/2023/05-may/long-term-outcomes-with-single-fraction-vs-multifraction-sabr-for-pulmonary-oligometastases/")],
   tags=["Randomised phase II"])

# ================================================================ SVC syndrome

ROWELL = E("Systematic review (Rowell and Gleeson 2002); Cochrane version withdrawn", "steroids, RT, chemotherapy and stents for SVC obstruction in lung cancer", [
    "Searches found 3 randomised and 98 non-randomised studies; 2 randomised and 44 non-randomised met the inclusion criteria.",
    "Rowell NP, Gleeson FV. Steroids, radiotherapy, chemotherapy and stents for superior vena caval obstruction in carcinoma of the bronchus: a systematic review. Clin Oncol (R Coll Radiol) 2002;14:338-351. " + doi("10.1053/clon.2002.0095")
    + ". The Cochrane version (CD001316, 2001) now carries a withdrawal notice: the authors are unable to update it and new authors are being sought.",
    ("Findings (abstract):", [
        "SVC obstruction at diagnosis in 10.0% of SCLC and 1.7% of NSCLC.",
        "Chemotherapy and/or RT relieved obstruction in 77% with SCLC (recurrence 17%) and 60% with NSCLC (recurrence 19%).",
        "Stents relieved obstruction in 95%; further obstruction in 11%, usually re-opened, giving long-term patency of 92%. Morbidity after stenting was higher with thrombolytics. The effect of steroids is uncertain.",
    ]),
    "Conclusion: chemotherapy and RT relieve obstruction in some patients; stents may relieve it in more patients and faster; the best timing of stenting is unclear.",
], read=[("abstract (University of Oxford)", "https://www.oncology.ox.ac.uk/publication/119960"),
         ("Cochrane withdrawal notice", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD001316.pub2")],
   tags=["Abstract only", "Mostly non-randomised studies"])

AUNG = E("Meta-analysis (Aung 2022)", "endovascular stenting in SVC syndrome", [
    "54 studies, 2249 patients (2015 with malignant disease).",
    "Aung EYS, Khan M, Williams N, Raja U, Hamady M. Endovascular stenting in superior vena cava syndrome: a systematic review and meta-analysis. Cardiovasc Intervent Radiol 2022;45(9):1236-1254. "
    + doi("10.1007/s00270-022-03178-z") + ", " + pm(35821122) + ".",
    "Pooled technical success 96.8% (95% CI 96.0-97.5); clinical success 92.8% (91.7-93.8); mean complication rate 5.78% (range 0-53.8%); 24-hour mortality 0.006%; patency 98.0%, 95.6%, 93.7% and 94.0% at 1, 3, 6 and 12 months; mean re-intervention rate 9.11%.",
    "The authors note that no published RCT compares stenting with chemotherapy, RT or surgery, so the view that stenting has replaced RT as first-line treatment rests on non-comparative data.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9458578/")], tags=["Meta-analysis", "Mostly retrospective series"])

AZIZI = E("Meta-analysis (Azizi 2021)", "endovascular therapy for SVC syndrome", [
    "39 studies, 2200 patients with malignant or benign disease.",
    "Azizi AH, Shafi I, Zhao M, et al. Endovascular therapy for superior vena cava syndrome: a systematic review and meta-analysis. EClinicalMedicine 2021;37:100970. " + doi("10.1016/j.eclinm.2021.100970") + ".",
    "Technical success 98.8% (95% CI 98.2-99.3); mean clinical success 91.7% (range 53-100%); complications 8.6% (7.3-9.9); deaths from complications 0.7%; restenosis 10.5% (8.4-12.6); recurrence 10.8% (8.1-13.5); 12-month primary patency 85.9% (82.3-89.4), secondary patency 95.4% (93.1-97.6).",
    "The review cites one comparative study with clinical success of 96% after stenting vs 56% after RT, with about 25% of RT patients initially worse (attributed to radiation oedema).",
    "Conclusion: endovascular therapy is effective and safe and supports first-line use; the data are mostly retrospective, heterogeneous and subject to publication bias.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8343254")], tags=["Meta-analysis", "Mostly retrospective series"])

SVC_NONRAND = HTML("after:Literature", """<h4>Stent vs RT, and RT dose: no randomised trial</h4>
<p>NeoRO searched in December 2026 and found no randomised trial comparing SVC stenting with RT, and none comparing RT doses for SVC obstruction; the 2022 meta-analysis and the CIRSE 2015 document say the same. The comparisons available are non-randomised:</p>
<ul>
<li><b>Nicholson 1997</b> (J Vasc Interv Radiol 1997;8:781-788, """ + doi("10.1016/S1051-0443(97)70660-2") + """): prospective stent group (76 patients) vs retrospective RT group (25): faster relief and greater improvement in obstruction score with stents (p<0.001) and fewer recurrences (p=0.0005). In the NICE interventional procedure overview: relief 100% vs 64%, onset immediately to 48 hours vs 2-3 weeks, recurrence 9% vs 88%.</li>
<li><b>Tanigawa 1998</b> (33 patients, stent vs RT or chemotherapy, as reported in the NICE overview): complete relief 78% vs 80%; effect within 1 day vs after 5 days; mean survival 145 vs 146 days.</li>
<li><b>Park and Lee 2023</b> (Radiat Oncol J 2023;41(3):178-185, """ + doi("10.3857/roj.2023.00626") + """): retrospective, 39 patients with lung cancer: 30 Gy in 10 fractions (24 patients) vs 20 Gy in 5 (15): symptom relief 85.7% vs 91.6% (p=0.581); recanalisation 62.5% vs 60.0%; median survival 3.7 vs 4.4 months.</li>
</ul>
<p class="src">Read at: """ + a("https://www.nice.org.uk/guidance/htg50/evidence/overview-pdf-302378797", "NICE interventional procedure overview") + "; "
                   + a("https://data.zhenzhi.com/details/1/895154536", "Nicholson abstract") + "; " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC10556839/", "Park and Lee (PMC)") + ". Not level 1 evidence.</p>")

CIRSE = G("after:Treatment", "CIRSE 2015: quality assurance guideline for SVC stenting in malignant disease", [
    ("Indications", "Symptomatic malignant SVC obstruction at presentation or after failed chemotherapy or RT; the evidence is insufficient for primary stenting in patients without symptoms. A malignancy with a good chance of early cure or remission is among the relative contraindications.", ""),
    ("Expected results", "Technical success 95-100%; clinical success 87-100%; re-obstruction 0-40%, usually re-treatable; major complications about 4%, minor 3.2%; mortality about 2% (from a review of 32 studies).", ""),
    ("Position", "The document states that SVC stenting has become the treatment of choice for SVC obstruction, while noting that no RCT compares stenting with RT or chemotherapy.", ""),
], "From: Uberoi R. CIRSE quality assurance guidelines for superior vena cava stenting in malignant disease. Cardiovasc Intervent Radiol 2006;29:319-322 (" + doi("10.1007/s00270-005-0284-9")
   + "), revised January 2015 (" + a("https://www.cirse.org/wp-content/uploads/2018/11/2015_-SVC-Stenting-in-Malignant-Disease_Revision_Uberoi.pdf", "2015 revision") + "). Summarised in NeoRO's words.")

SVC_G = G("after:Treatment", "NICE NG122 and ESMO 2023: SVC obstruction in lung cancer", [
    ("NICE NG122 [2005]", "Offer chemotherapy and RT according to stage and performance status; consider stent insertion for immediate relief of severe symptoms or after earlier treatment has failed.", ""),
    ("ESMO 2023, metastatic NSCLC", "Vascular stenting is recommended as a minimally invasive procedure for NSCLC-related SVC compression [III, B]; RT can control symptoms of SVC syndrome among other settings [II, B].", ""),
], "From: NICE guideline NG122, " + a("https://www.nice.org.uk/guidance/NG122/chapter/palliative-interventions-and-supportive-and-palliative-care", "palliative interventions chapter")
   + "; Hendriks LE, et al. Ann Oncol 2023;34(4):358-376 (" + doi("10.1016/j.annonc.2022.12.013") + ", "
   + a("https://scholarlypublications.universiteitleiden.nl/access/item%3A3750462/view", "full text") + "). Summarised in NeoRO's words.")

RCR_DRAFT_SVC = G("after:Treatment", "RCR palliative radiotherapy guidance: consultation DRAFT, not final (SVC obstruction)", [
    ("Status", "Draft for consultation, not RCR guidance; its wording may change.", "Draft"),
    ("SVC obstruction (draft)", "The draft describes RT as generally secondary, used when stenting is not feasible or has failed and the tumour is not chemosensitive (SCLC, lymphoma and germ cell tumours being chemosensitive). It quotes historical relief after RT of 30-90% within 3-30 days, against 80-95% within 0-72 hours after stenting.", "Draft"),
], RCR_DRAFT_SRC)

# ================================================================ head and neck palliation

ALMAMGANI = E("Netherlands, 6 centres (Al-Mamgani 2020; NCT02421458)", "36 Gy in 6 fractions twice weekly vs 50 Gy in 16 fractions four times weekly, incurable HNSCC", [
    "Multicentre phase III, 1:1; 300 patients planned, closed early after 34 (18 vs 14 analysed). Locally advanced or metastatic SCC of the oropharynx, hypopharynx or larynx, ECOG 0-2, no curative option. 6 Gy x6 twice weekly vs 3.125 Gy x16 four times weekly. Primary endpoint: time to locoregional progression.",
    "Al-Mamgani A, Kessels R, Verhoef CG, et al. Randomized controlled trial to identify the optimal radiotherapy scheme for palliative treatment of incurable head and neck squamous cell carcinoma. Radiother Oncol 2020;149:181-188. "
    + doi("10.1016/j.radonc.2020.05.020") + ", " + pm(32417345) + ".",
    ("Outcomes:", [
        "1-year locoregional control 57% (36 Gy in 6) vs 69% (50 Gy in 16), p=0.45; median time to locoregional progression not reached in either arm.",
        "Median progression-free survival 5 vs 8 months; median overall survival about 9 vs about 15 months, p=0.2. No major difference in quality of life.",
    ]),
    "Toxicity: grade 3 toxicity 17% vs 57% (significant; mainly mucositis); treatment stopped in 1 vs 4 patients (mucositis).",
    "Conclusion: the short course may be preferable for its lower toxicity, with non-significant differences in outcome; the trial is descriptive and hypothesis-generating and cannot show superiority.",
], read=[("commentary with the figures (Fabian, Krug, Dunst, Strahlenther Onkol 2020)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7581577/"),
         ("citation (Erasmus University)", "https://pure.eur.nl/en/publications/randomized-controlled-trial-to-identify-the-optimal-radiotherapy-/")],
   tags=["Closed early: 34 of 300 patients", "Figures from a commentary"])

MALIK = E("India, single centre (Malik 2025)", "QUAD shot vs Christie 50 Gy in 16 fractions vs split-course 20 Gy in 5 fractions x2, incurable locally advanced HNSCC", [
    "Prospective randomised, open-label, March 2023-March 2025; 105 patients (35 per arm), stage IV non-metastatic SCC unsuitable for definitive treatment. A: QUAD shot 14.8 Gy in 4 fractions twice daily over 2 days, repeated 3 times at 3-week intervals (44.4 Gy in 12); B: 50 Gy in 16 fractions over 3.1 weeks; C: 20 Gy in 5 fractions repeated once after 3 weeks (40 Gy in 10). The primary endpoint is not explicitly stated (sample size based on quality of life).",
    "Malik S, Arya AK, Singh R, Raj L, Uttam A. A prospective randomised comparative study of three palliative radiotherapy schedules in incurable locally advanced head and neck cancer. Ecancermedicalscience 2025;19:2021. " + doi("10.3332/ecancer.2025.2021") + ".",
    ("Outcomes:", [
        "Quality of life (UW-QOL) improved in all arms: A 22.54 to 68.78; B 21.89 to 71.48; C 22.65 to 68.64 (within-arm p<0.001).",
        "Partial response 92.8%, 92.8% and 96%. Median overall survival 4.0 (A), 6.0 (B) and 3.5 months (C); no between-arm tests were reported.",
        "Drop-outs 20%, 17.1% and 28.5%.",
    ]),
    "Toxicity: grade 3 mucositis in 1 (A), 4 (B) and 0 (C) patients; no grade 3 dermatitis.",
    "Conclusion: all regimens improved quality of life with little toxicity; the authors favour 50 Gy in 16 fractions, which no formal comparison in the paper supports. The abstract and text are not fully consistent.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12826779/")], tags=["Small single-centre randomised trial"])

UTTAM = E("India, single centre (Uttam 2023)", "palliative 40 Gy in 10 fractions (twice weekly) with or without weekly cisplatin, unresectable non-metastatic stage IV head and neck cancer", [
    "Randomised, 2020-2022; 40 patients (20 per arm), 36 completed. Arm A: 40 Gy in 10 fractions, 2 per week, with weekly cisplatin 50 mg/m2; arm B: the same RT alone.",
    "Uttam AK, Yadav AK, Jalota S, Singh R, Malik S, Arya AK. A prospective randomized comparative study to evaluate the effect of palliative hypo-fractionated radiotherapy with concurrent chemotherapy versus hypo-fractionated radiotherapy alone in advanced and unresectable head and neck cancer with no metastasis. Ecancermedicalscience 2023;17:1541. "
    + doi("10.3332/ecancer.2023.1541") + ", " + pm(37138956) + ".",
    "Partial response 77.8% vs 72.2% (no complete responses). Pain scores improved in both arms (between-arm p=0.5309), as did overall UW-QOL (between-arm p=0.5232). Survival was not reported.",
    "Toxicity: grade 3 mucositis at the end of treatment 5 vs 2 patients; grade 3 skin reactions 2 vs 0.",
    "Conclusion: adding cisplatin increased mucositis and dermatitis without a significant gain in response or quality of life.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10151081/")], tags=["Small single-centre randomised trial"])

JIPMER = E("JIPMER, India (ESTRO 2026 abstract 663)", "hypofractionated palliative RT 52.5 Gy in 15 fractions with or without concurrent capecitabine, head and neck cancer", [
    "Open-label 1:1 randomised trial, modified intention to treat. Age 18-75, ECOG 2-3, cT4a/b N1-3 M0 head and neck cancer treated with palliative intent. 100 randomised (51 chemoradiation, 49 RT); 35 per arm completed treatment (16 vs 12 died before treatment; 2 in the RT arm declined). Capecitabine 500 mg/m2 twice daily with the same RT.",
    "Shyama Prem S, Vinnoly T, Seenisamy R, Ramkumar G, Ganesan P, Harish M, Anusuya R, Nair SN. Concurrent capecitabine with hypofractionated palliative radiotherapy vs hypofractionated radiotherapy alone in head & neck cancer: a randomised trial. ESTRO 2026 Abstract Book, abstract 663 (mini-oral), p. S544.",
    "Progression-free survival HR 1.23 (95% CI 0.71-2.11), p=0.459; median 7.0 months (chemoradiation) vs 9.0 months (RT), p=0.957. Median overall survival 10.0 vs 11.0 months, p=0.440. Response, toxicity, feeding and compliance were shown in a figure that was not read.",
    "Conclusion: adding capecitabine did not significantly improve progression-free or overall survival.",
], read=[("abstract book p. S544", "https://online.flippingbook.com/view/701322381/552/"), ("title page", "https://online.flippingbook.com/view/701322381/551/")],
   tags=["Congress report only", "Abstract only"])

CHAKRABARTI = E("King George's Medical University, Lucknow, India (Prakash 2022)", "20 Gy in 5 fractions (1 week) vs 30 Gy in 10 fractions (2 weeks), advanced non-metastatic HNSCC with poor performance status", [
    "Randomised, single centre; 110 randomised, 95 analysed (30 Gy in 10: 49; 20 Gy in 5: 46). Stage IVA-B non-metastatic HNSCC, WHO performance status 2 or more. Primary endpoint: EORTC QLQ-C30 global health status; secondary endpoints functional and symptom scores, response and acute toxicity.",
    CIT("35428653"),
    "Global health status no different (p=0.82); functional and symptom scores improved in both arms (no significant difference). Treatment time shorter (p<0.01) and financial difficulty lower (p<0.001) with 20 Gy in 5. Median overall survival 7 months and median PFS 5 months overall, with no difference between arms.",
    "Toxicity: no figures in the text read.",
    "Conclusion: one-week 20 Gy in 5 fractions gives similar quality of life and clinical outcomes with less treatment time and financial toxicity.",
], read=[("abstract (BMJ Support Palliat Care)", "https://spcare.bmj.com/content/early/2022/04/14/bmjspcare-2021-002908.full"),
         ("article information", "https://spcare.bmj.com/content/early/2022/04/14/bmjspcare-2021-002908.info")],
   tags=["Abstract only", "Small single-centre randomised trial"])

APJCC = E("India (Asian Pac J Cancer Care 2023)", "40 Gy in 16 fractions vs 30 Gy in 10 fractions, locally advanced inoperable HNSCC", [
    "Prospective randomised 1:1, 62 patients; arm A 40 Gy in 16 fractions, arm B 30 Gy in 10 fractions. Endpoints: subjective response of pain, dysphagia and bleeding.",
    "A comparison of the subjective responses to two hypofractionated palliative radiotherapy regimens in patients with locally advanced inoperable head and neck cancer. Asian Pac J Cancer Care, June 2023. Authors and DOI were not shown on the page read.",
    "Mean pain score at the end of RT 4.69 (40 Gy in 16) vs 3.65 (30 Gy in 10), p<0.001; at 3 months 2.39 vs 3.61, p<0.001. Dysphagia scores at completion 1.95 vs 2.03 (not significant); bleeding not significantly different.",
    "Conclusion: 30 Gy in 10 fractions gave faster pain relief and 40 Gy in 16 more durable pain relief; dysphagia improved with both. The abstract is not internally consistent on dysphagia.",
], read=[("abstract (DOAJ)", "https://doaj.org/article/fb81d272d6134be5b655211e1c2ccb48")], tags=["Abstract only", "Small single-centre randomised trial"])

CORRY = E("Peter MacCallum (Corry 2005)", "QUAD SHOT: 3.5 Gy twice daily on 2 days per cycle, up to 3 cycles, incurable head and neck cancer", [
    "Single-arm phase II, 30 patients, all SCC, median age 73; 2D RT at 3.5 Gy per fraction, 2 fractions a day on 2 days per cycle, up to 3 cycles, with the spinal cord excluded or limited to 28 Gy in 8 fractions.",
    "Corry J, Peters LJ, D'Costa I, Milner AD, Fawns H, Rischin D, et al. The 'QUAD SHOT' - a phase II study of palliative radiotherapy for incurable head and neck cancer. Radiother Oncol 2005;77(2):137-142. " + doi("10.1016/j.radonc.2005.10.008") + ".",
    "Cycles completed: 1 (20%), 2 (27%), 3 (53%). Objective tumour response 53% (16 patients); symptom response 56%. Median overall survival 5.7 months, median PFS 3.1 months.",
    "Toxicity: grade 2 salivary toxicity 37%, no grade 3.",
    "Comparison series (same source): Toya R, Saito T, Yamaguchi K, et al. Radiat Oncol 2020;15:123, " + doi("10.1186/s13014-020-01548-w") + ": retrospective, 34 patients, VMAT 3.7 Gy twice daily on 2 days (14.8 Gy per cycle), up to 3 cycles (44.4 Gy); tumour response 85%, symptom relief 77%, overall response 94%; median overall survival 5.7 months, PFS 4.4 months; grade 2 acute toxicity 12%, no grade 3 or worse.",
], read=[("figures from Table 4 of Toya 2020 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7251877/")],
   tags=["Not randomised", "Figures from a later paper; primary abstract not read"])

PATIL = E("Tata Memorial, India (Patil 2026)", "physician's choice therapy (mostly triple metronomic chemotherapy) vs best supportive care, platinum-refractory recurrent or metastatic HNSCC with ECOG 2-3", [
    "Open-label phase III, 2:1, stratified by site and ECOG; 66 patients (physician's choice 44: 42 triple metronomic, i.e. weekly methotrexate, celecoxib twice daily and daily erlotinib, 2 docetaxel; best supportive care 22). Primary endpoint: overall survival. Not an RT trial; listed as systemic-therapy context for poor-performance-status patients.",
    "Patil V, Noronha V, Karpe A, Shetake A, Banavali S, Prabhash K. Phase III randomized study of physician's choice therapy versus best supportive care in second-line or later head and neck cancer with poor performance status. JCO Glob Oncol 2026;12:e2600167. " + doi("10.1200/GO-26-00167") + ".",
    "Median overall survival 223.0 days (95% CI 129-283) vs 77.5 days (58-110), p<0.01; HR 0.333 (0.187-0.593); 6-month overall survival 53.8% vs 9.09%.",
    "Toxicity: adverse events (any grade) 143 vs 18; grade 3 or worse 18 vs 3 (reported as not significant).",
    "Conclusion: low-cost metronomic therapy improved overall survival over best supportive care in poor-performance-status, platinum-refractory HNSCC.",
], read=[("journal page (JCO Global Oncology)", "https://ascopubs.org/doi/10.1200/GO-26-00167")], tags=["Abstract only", "Small open-label trial", "Not RT"])

HN_REIRR_G = G("top", "ReCOG, ESTRO re-irradiation focus group and ASTRO 2026: statements relevant to palliation (head and neck re-irradiation consensus)", [
    ("Early recurrence", "Avoid re-irradiation for a recurrence within 6 months of the first course except for urgent palliation; between 6 and 12 months, only in highly selected cases.", "High agreement, 100% and 88%"),
    ("SBRT dose", "SBRT of about 40 Gy in 5 fractions is generally recommended where SBRT is used for re-irradiation.", "Moderate agreement, 76%"),
    ("Carotid blowout", "Risk is higher with carotid encasement of more than 180 degrees and prior ulceration; avoid a cumulative carotid dose above 120-125 Gy EQD2 (alpha/beta 2) where feasible.", "High agreement, 100% and 94%"),
    ("Not addressed", "Palliative re-irradiation schedules such as the QUAD shot are not addressed in the text NeoRO read. The full set of statements, with cumulative dose limits, is on " + wiki("Reirradiation", "Reirradiation") + ".", ""),
], "From: Biau J, Beddok A, Sharma M, et al.; ReCOG and ESTRO Reirradiation Focus Group. Reirradiation for recurrent head and neck squamous cell carcinoma: international expert consensus recommendations endorsed by the Reirradiation Collaborative Group, the ESTRO Reirradiation Focus Group, and the American Society for Radiation Oncology. Lancet Oncol 2026;27(7):e350-e361 ("
   + doi("10.1016/S1470-2045(26)00174-9") + "; " + a("https://escholarship.org/content/qt4kq0x28z/qt4kq0x28z.pdf", "full text, author repository")
   + "). Structured expert consensus; labels are the agreement level and percentage as given. The consensus addresses mainly curative-intent re-irradiation. Summarised in NeoRO's words.")

VIANI = E("Meta-analysis (Viani 2023)", "palliative RT schedules for locally advanced HNSCC", [
    "Systematic review and meta-analysis, searches to July 2020: 28 studies, 1986 patients (30 arms); only 2 randomised studies (80 patients).",
    "Viani GA, Gouveia AG, Matsuura FK, Neves LVF, Marta GN, Chua MLK, Moraes FY. Assessing the efficacy of palliative radiation treatment schemes for locally advanced squamous cell carcinoma of the head and neck: a meta-analysis. Rep Pract Oncol Radiother 2023;28(2):137-146. " + doi("10.5603/RPOR.a2023.0021") + ".",
    ("Outcomes (random effects):", [
        "Median overall survival 6.5 months (95% CI 5.6-7.4); median progression-free survival 3.6 months (2.7-4.3).",
        "Overall response 72% (60-80); pain relief 83% (52-100); dysphagia relief 75% (52-100).",
        "Response 84.7% with BED above 60 Gy10 vs 36.5% with BED under 40 Gy10 (meta-regression p=0.001); short-course RT (p=0.01) and SBRT (p=0.02) were associated with better response.",
    ]),
    "Toxicity: grade 3 or worse mucositis 16.8% (9-24.4); dermatitis 3.4% (1.8-5).",
    "Conclusion: palliative RT gives tumour response and symptom relief; short-course RT with BED above 60 Gy10 delivered with IMRT or SBRT may improve the therapeutic ratio; hypothesis-generating.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10348333")], tags=["Meta-analysis", "Mostly non-randomised studies"])

IQBAL = E("Systematic review (Shahid Iqbal 2018)", "palliative RT for locally advanced non-metastatic head and neck cancer", [
    "Shahid Iqbal M, Kelly C, Kovarik J, Goranov B, Shaikh G, Morgan D, Dobrowsky W, Paleri V. Palliative radiotherapy for locally advanced non-metastatic head and neck cancer: a systematic review. Radiother Oncol 2018;126(3):558-567. "
    + doi("10.1016/j.radonc.2017.12.011") + ", " + pm(29370986) + ".",
    "Wide variation in dose-fractionation; high efficacy and few significant side effects except with higher doses; median overall survival 3.3-17 months (most about 6 months). No pooled figures.",
    "Conclusion: the ideal palliative course is as short as possible while palliating effectively; trials with quality-of-life endpoints are needed.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/29370986/")], tags=["Abstract only", "Not a meta-analysis"])

FABIAN = E("Systematic review (Fabian 2021)", "patient-reported outcomes after palliative RT for head and neck cancer", [
    "Fabian A, Domschikowski J, Hoffmann M, Weiner O, Schmalz C, Dunst J, Krug D. Patient-reported outcomes assessing the impact of palliative radiotherapy on quality of life and symptom burden in head and neck cancer patients: a systematic review. Front Oncol 2021;11:683042. " + doi("10.3389/fonc.2021.683042") + ". PROSPERO CRD42020166434.",
    "4 prospective non-randomised studies (about 116 patients); no meta-analysis was possible; median overall survival 5.7-6.5 months; GRADE low. The studies suggest a favourable effect on quality of life and symptoms.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2021.683042/full")], tags=["Low-quality evidence"])

QUAD24 = E("QUAD shot with VMAT (Oral Oncol 2024)", "RTOG 8502 regimen, 14.8 Gy in 4 fractions twice daily over 2 days, every 3-6 weeks, up to 3 cycles", [
    "Radiation Therapy Oncology Group 8502 \"QUAD shot\" regimen using volumetric modulated arc therapy for incurable head and neck cancer. Oral Oncol 2024;151:106752. " + doi("10.1016/j.oraloncology.2024.106752") + ". Authors not read.",
    "105 patients; 73% completed 3 cycles; tumour response 88%; symptom relief 71% (51/72); overall response 93%; median overall survival 6.8 months; grade 3 toxicity 2%, no acute grade 4 or late grade 3 or worse.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/38518555/")], tags=["Not randomised", "Abstract only"])

LOK = E("MSKCC (Lok 2015)", "RTOG 8502 QUAD shot, 3.7 Gy twice daily for 2 days per cycle, every 4 weeks, 3 cycles (44.4 Gy)", [
    "Lok BH, Jiang G, Gutiontov S, et al. Palliative head and neck radiotherapy with the RTOG 8502 regimen for incurable primary or metastatic cancers. Oral Oncol 2015;51(10):957-962. " + doi("10.1016/j.oraloncology.2015.07.011") + ".",
    "Retrospective, 75 patients (2005-2014): overall palliative response 65% (89% in those completing 3 or more cycles); median overall survival 5.67 months; acute grade 3 toxicity 5%, no late grade 3 or worse.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4758812")], tags=["Retrospective"])

ELAN = E("ELAN-RT (GORTEC, 30 centres in France and Monaco; NCT01864850)", "hypofractionated split-course 55 Gy in 20 fractions vs standard 70 Gy in 35 fractions in frail older patients (curative intent)", [
    "Non-inferiority, open-label randomised trial, October 2013-August 2018; 202 randomised (101 vs 100). Age 70 or over, frail on geriatric evaluation, stage II-IV unresectable HNSCC, treated with curative intent. 55 Gy in 20 fractions in two 2-week courses with a 2-week break vs 70 Gy in 35 fractions over 7 weeks. Primary endpoint: alive with complete locoregional response at 6 months; non-inferiority margin 16%.",
    CIT("41713468"),
    "Primary endpoint 35% vs 33%, difference +2% (95% CI -11 to 15): non-inferior. Median overall survival 13.0 vs 18.9 months, HR 1.32 (0.97-1.81).",
    "Toxicity: acute grade 3-5 adverse events 36% vs 47% (p=0.13); early deaths 5% vs 3%.",
    "Conclusion: the split course is an option for frail older patients judged unsuitable for standard RT after geriatric assessment, bearing in mind the survival signal.",
], read=[("abstract (INCa)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-675-du-23-fevrier-2026/hypofractionated-split-course-versus-standard-radiotherapy-in-frail-older-patients-with-head-and-neck-squamous-cell-carcinoma-elan-rt-trial-a-no")],
   tags=["Abstract only", "Curative-intent population"])

RCR_HN = G("top", "RCR Radiotherapy Dose Fractionation, 4th edition (2024): palliative head and neck RT", [
    ("Approach", "Palliative RT is heterogeneous, from a single fraction for bleeding or fungation to higher doses for longer control. Response is dose-related, so selected patients with good performance status and limited disease may benefit from more intensive schedules. There is no high-level evidence for any one schedule; use conformal techniques for higher-dose schedules.", ""),
    ("Example schedules", "8-10 Gy in 1 fraction (Grade D); 25 Gy in 5 fractions over 1 week (Grade C); 20 Gy in 5 fractions over 1 week (Grade D); 30 Gy in 10 fractions over 2 weeks (Grade D); 24 Gy in 3 fractions on days 1, 8 and 22 (Grade C); 40 Gy in 10 fractions over 4 weeks as a split course (Grade C); 14 Gy in 4 fractions, which may be repeated twice at 4-weekly intervals (Grade C).", ""),
], "From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition, head and neck chapter (edition launched 5 January 2024; the chapter's latest reference was accessed 28 November 2023) ("
   + a("https://www.rcr.ac.uk/media/2ahl12m4/07-head-neck-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "chapter")
   + "). Grades are Oxford CEBM grades as the RCR gives them. NeoRO found no 2020-2026 ASTRO, ESTRO or ASCO guideline on palliative head and neck RT, and the RCR draft palliative guidance has no head and neck section. Summarised in NeoRO's words.")

# ================================================================ dysphagia (new page)

ROCS = E("ROCS (UK, 23 centres)", "stent plus usual care vs stent plus palliative EBRT 20 Gy in 5 or 30 Gy in 10 fractions", [
    "Multicentre open-label phase III, December 2013-August 2018; 220 randomised (112 usual care, 108 EBRT), modified intention to treat 199 (102 vs 97). Incurable oesophageal carcinoma needing a stent for dysphagia, expected survival of 12 weeks or more, unsuitable for radical treatment; tumour over 12 cm, tracheo-oesophageal fistula and previous RT excluded. Primary endpoint: dysphagia deterioration (a drop of more than 11 points on QLQ-OG25 or a dysphagia-related event) or death by 12 weeks.",
    "Adamson D, Byrne A, Porter C, et al. Palliative radiotherapy after oesophageal cancer stenting (ROCS): a multicentre, open-label, phase 3 randomised controlled trial. Lancet Gastroenterol Hepatol 2021;6(4):292-303. "
    + doi("10.1016/S2468-1253(21)00004-2") + ", " + pm(33610215) + " (correction 2021;6(4):e3). Median follow-up among survivors 22.9 weeks (usual care) vs 22.1 weeks (EBRT).",
    ("Outcomes:", [
        "Primary endpoint 49% (36/74) usual care vs 45% (34/75) EBRT; adjusted OR 0.82 (95% CI 0.40-1.68), p=0.59.",
        "Dysphagia deterioration-free survival median 13.1 vs 14.7 weeks, HR 0.92 (0.68-1.26), p=0.62. Median overall survival 19.7 vs 18.9 weeks, HR 1.06 (0.78-1.45), p=0.70.",
        "Time to first bleed: median 49.0 vs 65.9 weeks, subdistribution HR 0.52 (0.28-0.97), p=0.038; one or more bleeding events 28% vs 16%. Further palliative RT 20% vs 9% (RR 0.47, 0.23-0.99, p=0.039).",
        "Planned chemotherapy delivered in 81% vs 44%.",
    ]),
    "Toxicity: grade 3-4 fatigue 19% vs 23%; vomiting 4% vs 11%; no treatment-related deaths. Dysphagia on QLQ was worse at week 4 with EBRT and equal by week 8; more pain and constipation at weeks 8-16 with EBRT.",
    "Cost: EBRT added GBP 1831.77 (387-3276) over 12 weeks, p=0.013; not cost-effective.",
    "Conclusion: adding EBRT to a stent did not reduce dysphagia deterioration or improve survival and should not be offered routinely; it may be considered where the risk of bleeding is high.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7955283")])

JAVED = E("AIIMS, New Delhi (Javed 2012)", "self-expanding metal stent (SEMS) alone vs SEMS followed by EBRT 30 Gy in 10 fractions", [
    "Randomised, April 2007-March 2009; 84 patients (42 per arm) with inoperable oesophageal carcinoma; Ultraflex SEMS alone vs SEMS then EBRT 30 Gy in 10 fractions over 2 weeks.",
    "Javed A, Pal S, Dash NR, Ahuja V, Mohanti BK, Vishnubhatla S, Sahni P, Chattopadhyay TK. Palliative stenting with or without radiotherapy for inoperable esophageal carcinoma: a randomized trial. J Gastrointest Cancer 2012. "
    + doi("10.1007/s12029-010-9206-4") + ", " + pm(20835926) + ".",
    "Duration of dysphagia relief 7 months (SEMS plus RT) vs 3 months (SEMS), p=0.002; mean dysphagia-free survival 118.6 ± 55.8 vs 96.8 ± 43.0 days, p=0.054; median overall survival 180 vs 120 days, p=0.009. Quality of life improved 1 week after stenting and fell immediately after RT.",
    "Toxicity: complications similar; no treatment-related deaths.",
    "Conclusion: RT after stenting prolongs dysphagia relief and improves survival.",
], read=[("abstract (QxMD)", "https://read.qxmd.com/read/20835926/palliative-stenting-with-or-without-radiotherapy-for-inoperable-esophageal-carcinoma-a-randomized-trial")],
   tags=["Abstract only", "Small single-centre randomised trial"])

SIREC = E("SIREC (Netherlands, 9 hospitals)", "single-dose intraluminal brachytherapy 12 Gy vs metal stent (Ultraflex)", [
    "Multicentre randomised, December 1999-June 2002; 209 patients (stent 108, brachytherapy 101) with dysphagia from inoperable oesophageal cancer.",
    "Homs MYV, Steyerberg EW, Eijkenboom WMH, et al. Single-dose brachytherapy versus metal stent placement for the palliation of dysphagia from oesophageal cancer: multicentre randomised trial. Lancet 2004;364(9444):1497-1504. "
    + doi("10.1016/S0140-6736(04)17272-3") + ", " + pm(15500894) + ".",
    ("Outcomes:", [
        "Dysphagia relieved faster after stenting; similar at 30 days; long-term relief better after brachytherapy. Days with no dysphagia 115 (brachytherapy) vs 82 (stent) (news report).",
        "Persistent or recurrent dysphagia p=0.81. Median survival 155 vs 145 days (p=0.23; median survival figures from a news report). Quality of life favoured brachytherapy. Total costs EUR 8135 vs 8215.",
    ]),
    "Toxicity: complications 33% (36/108) stent vs 21% (21/101) brachytherapy, p=0.02; late haemorrhage 13% vs 5%, p=0.05.",
    "Conclusion: single-dose brachytherapy is recommended as the primary palliation of dysphagia for its better long-term relief and fewer complications.",
], read=[("abstract (Nanyang Technological University)", "https://nanyangtechnologicaluniv.demo.elsevierpure.com/en/publications/single-dose-brachytherapy-versus-metal-stent-placement-for-the-pa"),
         ("citation (Erasmus University)", "https://repub.eur.nl/pub/57745"),
         ("news report (CancerConnect)", "https://news.cancerconnect.com/brachytherapy-superior-to-stents-for-dysphagia-in-esophageal-cancer/")],
   tags=["Abstract only", "Some figures from a news report"])

BERGQUIST = E("Sweden (Bergquist 2005)", "SEMS (Ultraflex) vs HDR endoluminal brachytherapy 7 Gy x3", [
    "Randomised, 65 patients (28 completed stent treatment, 24 brachytherapy); brachytherapy 7 Gy x3 over 2-4 weeks; quality of life (QLQ-C30, QLQ-OES, HADS) to 12 months; cancer of the oesophagus or gastro-oesophageal junction.",
    "Bergquist H, Wenger U, Johnsson E, Nyman J, Ejnell H, Hammerlid E, Lundell L, Ruth M. Stent insertion or endoluminal brachytherapy as palliation of patients with advanced cancer of the esophagus and gastroesophageal junction: results of a randomized, controlled clinical trial. Dis Esophagus 2005;18(3):131-139. " + pm(16045572) + ".",
    "Dysphagia better with the stent at 1 month (p<0.05); brachytherapy improved dysphagia scores by 3 months. Most other quality-of-life scales deteriorated after stenting and were more stable after brachytherapy. Median survival about 120 days in both arms.",
    "Health economic companion (60 patients; Eur J Gastroenterol Hepatol 2005;17(12):1369-1377, " + doi("10.1097/00042737-200512000-00017") + "): dysphagia favoured the stent at 1 month (p=0.03) but not at 3 months; median lifetime costs 17,690 (stent) vs 33,171 (brachytherapy), p=0.005; stenting was more cost-effective.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-16045572"), ("economic analysis (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/16292092/")],
   tags=["Abstract only"])

AMDAL = E("Norway (Amdal 2013; NCT00653107)", "SEMS then brachytherapy vs brachytherapy alone", [
    "Randomised phase III, 41 patients (21 SEMS then brachytherapy, 20 brachytherapy alone), closed early for slow recruitment. Brachytherapy 8 Gy x3 in both arms; patient-reported outcomes at 3 and 7 weeks.",
    "Amdal CD, Jacobsen AB, Sandstad B, Warloe T, Bjordal K. Palliative brachytherapy with or without primary stent placement in patients with oesophageal cancer, a randomised phase III trial. Radiother Oncol 2013;107(3):428-433. " + pm(23647761) + ".",
    "At 3 weeks (35 patients) dysphagia improved significantly more with SEMS plus brachytherapy; at 7 weeks both arms had less dysphagia; pain no different. No effect sizes or p values in the abstract.",
    "Toxicity: 4 manageable complications in the combined arm, none with brachytherapy alone.",
    "Conclusion: SEMS followed by brachytherapy is preferable and safe when immediate relief is needed; brachytherapy with or without a stent relieves dysphagia within weeks.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/es/mdl-23647761")], tags=["Abstract only", "Closed early: 41 patients"])

ZHU = E("China, 16 hospitals (Zhu 2014; NCT01054274)", "iodine-125 seed-loaded stent vs conventional covered SEMS", [
    "Multicentre single-blind phase III; 160 randomised (80 per arm), 148 stented. Unresectable oesophageal cancer. Primary endpoint: overall survival.",
    "Zhu H-D, Guo J-H, Mao A-W, et al. Conventional stents versus stents loaded with 125iodine seeds for the treatment of unresectable oesophageal cancer: a multicentre, randomised phase 3 trial. Lancet Oncol 2014;15(6):612-619. "
    + doi("10.1016/S1470-2045(14)70131-7") + ", " + pm(24742740) + ". Median follow-up 138 days (IQR 72-207).",
    "Median overall survival 177 days (95% CI 153-201) with the irradiation stent vs 147 days (124-170), p=0.0046. Recurrent dysphagia 28% vs 27%.",
    "Toxicity: severe chest pain 23% vs 20%; fistula 8% vs 7%; aspiration pneumonia 15% vs 19%; haemorrhage 7% vs 7%.",
    "Conclusion: the iodine-125 seed-loaded stent prolonged survival compared with a conventional covered SEMS.",
], read=[("abstract (PubMed)", "https://pubmed.ncbi.nlm.nih.gov/24742740/")], tags=["Abstract only"])

VANROSSUM = E("Netherlands (van Rossum 2021)", "EBRT 20 Gy in 5 fractions vs brachytherapy 12 Gy: patient-reported outcomes, matched comparison", [
    "Propensity-matched comparison of a prospective multicentre EBRT cohort (115 patients) and the SIREC brachytherapy arm (93); 69 matched pairs; QLQ-C30 and QLQ-OES18 at 3 months.",
    "van Rossum PSN, Jeene PM, Rozema T, Braam PM, Lips IM, Muller K, et al. Patient-reported outcomes after external beam radiotherapy versus brachytherapy for palliation of dysphagia in esophageal cancer: a matched comparison of two prospective trials. Radiother Oncol 2021;155:73-79.",
    "After brachytherapy, physical, role and social functioning, pain, appetite loss and taste deteriorated significantly; after EBRT only role functioning worsened, and trouble eating and pain improved. Between groups, nausea and vomiting, pain and appetite loss favoured EBRT. No figures in the abstract.",
    "Conclusion: short-course EBRT gives similar or better patient-reported outcomes at 3 months.",
], read=[("abstract (Maastricht University)", "https://cris.maastrichtuniversity.nl/en/publications/patient-reported-outcomes-after-external-beam-radiotherapy-versus/")],
   tags=["Not randomised", "Abstract only"])

SUR = E("IAEA (Sur 2002)", "HDR intraluminal brachytherapy alone, 6 Gy x3 vs 8 Gy x2", [
    "Multicentre prospective randomised trial (IAEA), inoperable squamous oesophageal cancer; 232 patients (A 112: 6 Gy x3 on alternate days; B 120: 8 Gy x2 on alternate days).",
    "Sur RK, Levin CV, Donde B, Sharma V, Miszczyk L, Nag S. Prospective randomized trial of HDR brachytherapy as a sole modality in palliation of advanced esophageal carcinoma: an International Atomic Energy Agency study. Int J Radiat Oncol Biol Phys 2002;53(1):127-133. " + doi("10.1016/s0360-3016(02)02702-5") + ".",
    "Dysphagia-free survival 7.1 months overall (7.8 vs 6.3, p>0.05); overall survival 7.9 months (9.1 vs 6.9, p>0.05).",
    "Toxicity: strictures 12 vs 13; fistulas 11 vs 12 (p>0.05).",
    "Conclusion: both schedules were equally effective; HDR brachytherapy alone gives effective palliation.",
], read=[("abstract (McMaster)", "https://experts.mcmaster.ca/scholarly-works/3456193")], tags=["Abstract only"])

ROSENBLATT = E("IAEA (Rosenblatt 2010)", "HDR brachytherapy alone vs HDR brachytherapy plus EBRT 30 Gy in 10 fractions, squamous oesophageal cancer", [
    "Prospective multicentre randomised trial (IAEA), 219 patients; HDR 8 Gy x2 at 1 cm within 1 week, alone or with EBRT 30 Gy in 10 fractions. Primary endpoint: dysphagia-relief experience.",
    "Rosenblatt E, Jones G, Sur RK, et al. Adding external beam to intra-luminal brachytherapy improves palliation in obstructive squamous cell oesophageal cancer: a prospective multi-centre randomized trial of the International Atomic Energy Agency. Radiother Oncol 2010;97(3):488-494. "
    + doi("10.1016/j.radonc.2010.09.001") + ", " + pm(20950882) + ". Median follow-up 197 days.",
    "Dysphagia-relief experience significantly better with combined treatment: absolute benefit 18% at 200 days (p=0.019). Longitudinal regression favoured the combination for dysphagia (p=0.00005), odynophagia (p=0.006), regurgitation (p=0.00005), chest pain (p=0.0038) and performance status (p=0.0015); weight not different. Median overall survival 188 days, 1-year 18%, no difference between arms.",
    "Toxicity: no difference between arms.",
    "Conclusion: adding EBRT to HDR brachytherapy improves symptom palliation and is well tolerated.",
], read=[("abstract (BVS)", "https://pesquisa.bvsalud.org/infofrontera/resource/en/mdl-20950882"), ("citation details (ROCS reference list)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7955283")],
   tags=["Abstract only"])

TROG0301 = E("TROG 03.01 / NCIC CTG ES.2 (Australia, New Zealand, Canada, UK; 22 hospitals)", "palliative RT alone vs chemoradiotherapy for dysphagia", [
    "Phase III, July 2003-March 2012; 220 randomised (111 chemoradiation, 109 RT); stratified by hospital, Mellow dysphagia score and metastases. RT 35 Gy in 15 fractions over 3 weeks (Australia and New Zealand) or 30 Gy in 10 fractions over 2 weeks (Canada and UK); chemoradiation added one cycle of cisplatin (80 mg/m2 day 1 or 20 mg/m2/day days 1-4) and 5-FU 800 mg/m2/day days 1-4 in week 1. Primary endpoint: dysphagia relief (1-point or greater Mellow improvement at 9 weeks, maintained 4 weeks later).",
    "Penniment MG, De Ieso PB, Harvey JA, Stephens S, Au HJ, O'Callaghan CJ, Kneebone A, Ngan SY, Ward IG, Roy R, Smith JG, Nijjar T, Biagi JJ, Mulroy LA, Wong R. Palliative chemoradiotherapy versus radiotherapy alone for dysphagia in advanced oesophageal cancer: a multicentre randomised controlled trial (TROG 03.01). Lancet Gastroenterol Hepatol 2018;3:114-124 (year, volume and pages from the Canadian Cancer Trials Group page). DOI not seen; NeoRO's first December 2026 version linked a PubMed number that could not be verified, so it has been removed.",
    "Dysphagia relief 45% (95% CI 36-55) chemoradiation vs 35% (26-44) RT; difference 10.6% (-2 to 23), p=0.13. Median dysphagia progression-free survival 4.1 vs 3.4 months, p=0.58. Median overall survival 6.9 vs 6.7 months, p=0.88.",
    "Toxicity: acute grade 3-4 36% vs 16%, p=0.0017 (more anaemia, thrombocytopenia, neutropenia, oesophagitis, diarrhoea, nausea and vomiting, and mucositis with chemoradiation).",
    "Conclusion: chemoradiation gave a modest, non-significant gain in dysphagia relief, little survival gain and more toxicity; short-course RT alone is a safe, well-tolerated option.",
], read=[("abstract (INCa)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-359/lut101/palliative-chemoradiotherapy-versus-radiotherapy-alone-for-dysphagia-in-advanced-oesophageal-cancer-a-multicentre-randomised-controlled-trial-tro"),
         ("citation (Canadian Cancer Trials Group)", "https://www.ctg.queensu.ca/node/714")],
   tags=["Abstract only"])

COCHRANE14 = E("Cochrane review (Yang 2014)", "interventions for dysphagia in oesophageal cancer", [
    "Systematic review of 53 RCTs, 3684 patients, searches to January 2014 (update of the 2009 version); last edited 2021 with no change to the conclusions. Interventions: rigid plastic tubes, SEMS, brachytherapy, EBRT, chemotherapy, bypass surgery, chemical and thermal ablation.",
    "Yang C, Li J, Fu W, Xu W, Yang S. Interventions for dysphagia in oesophageal cancer. Cochrane Database Syst Rev 2014;(10):CD005048. " + doi("10.1002/14651858.CD005048.pub4") + ", " + pm(25354795)
    + ". Correction: NeoRO's first December 2026 version said the review is also cited under the first author Dai; the Cochrane Library abstract names Yang C et al.",
    ("Findings (abstract; it gives no pooled effect sizes, only qualitative results):", [
        "SEMS are safer and more effective than rigid plastic tubes.",
        "High-dose intraluminal brachytherapy is a suitable alternative to SEMS, with a possible survival advantage and possibly better quality of life; brachytherapy combined with SEMS or EBRT is preferred to reduce re-interventions.",
        "Anti-reflux stents give comparable palliation, and some reduce reflux or complications; double-layered Niti-S stents are preferred (longer survival, fewer complications); thermal and chemical ablation give comparable palliation but more re-interventions and adverse effects.",
    ]),
    "Conclusion: SEMS are safe, effective and quicker; high-dose intraluminal brachytherapy is a suitable alternative that may add survival benefit and quality of life; rigid plastic tubes, dilatation alone or combined, and chemotherapy alone are not recommended.",
], read=[("abstract (Cochrane Library PDF)", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD005048.pub4/pdf/CDSR/CD005048/CD005048_abstract.pdf"),
         ("summary (Cochrane)", "https://www.cochrane.org/CD005048")],
   tags=["Meta-analysis", "Abstract only", "Forest-plot estimates not read"])

XU = E("Meta-analysis (Xu 2022)", "RT plus stent vs stent alone", [
    "9 studies (3 RCTs: ROCS, Javed and Chen; 6 observational), 851 patients (439 RT plus stent, 412 stent alone).",
    "Xu Z, Liu H, Li S, et al. Palliative radiotherapy combined with stent insertion to relieve dysphagia in advanced esophageal carcinoma patients: a systematic review and meta-analysis. Front Oncol 2022 (published 12 September 2022). " + doi("10.3389/fonc.2022.986828") + ".",
    "Median overall survival SMD 1.70 (95% CI 0.67-2.72), I2 95.5%, 6 studies; dysphagia score SMD -0.77 (-1.02 to -0.51), I2 40.3%, 4 studies. Bleeding RR 1.48 (0.63-3.49), pain RR 1.10 (0.89-1.35) and stent migration RR 0.80 (0.41-1.87) were not significant. There was no RCT-only or EBRT vs brachytherapy subgroup.",
    "Conclusion: RT plus stent may improve median survival and dysphagia score, with no advantage for bleeding, pain or migration; heterogeneity is high and more RCTs are needed.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9511165/")], tags=["Meta-analysis", "Mostly observational studies", "High heterogeneity"])

DOOSTI = E("Network meta-analysis (Doosti-Irani 2017)", "complications of stent placement in oesophageal cancer, including brachytherapy arms", [
    "Doosti-Irani A, Mansournia MA, Rahimi-Foroushani A, Haddad P, Holakouie-Naieni K. Complications of stent placement in patients with esophageal cancer: a systematic review and network meta-analysis. PLoS ONE 2017. " + doi("10.1371/journal.pone.0184784") + ".",
    "24 RCTs; networks for recurrent dysphagia, bleeding, migration, aspiration, pain and fistula, including brachytherapy, SEMS plus brachytherapy (Amdal), SEMS plus RT (Javed) and iodine-125 stents (Guo 2008, Zhu 2014). Most confidence intervals crossed 1 (sparse networks); brachytherapy ranked among the lower-risk options for recurrent dysphagia, bleeding and severe pain.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5624586")], tags=["Meta-analysis", "Sparse networks"])

ESGE = G("top", "ESGE 2021: oesophageal stenting for malignant dysphagia", [
    ("SEMS", "Partially or fully covered SEMS are recommended over laser therapy, photodynamic therapy and oesophageal bypass for malignant dysphagia.", "Strong recommendation, high quality evidence"),
    ("Brachytherapy", "Brachytherapy is recommended as a valid alternative, alone or in addition to stenting, in patients with malignant dysphagia and a longer expected survival.", "Strong recommendation, high quality evidence"),
    ("Patient selection", "Take patient characteristics into account when selecting patients for stent placement.", "Strong recommendation, low quality evidence"),
    ("Plastic stents", "Non-expandable and expandable plastic stents are not recommended for malignant strictures.", "Strong recommendation, high quality evidence"),
    ("RT with a stent", "Concurrent RT is not recommended when an oesophageal stent is in place (strong recommendation, low quality evidence); SEMS with concurrent single-dose brachytherapy is safe and effective for dysphagia relief (weak recommendation, low quality evidence).", ""),
    ("Text (ungraded)", "Brachytherapy may be preferred over SEMS when long survival is expected; short-course EBRT may be a valid alternative to brachytherapy.", ""),
], "From: Spaander MCW, van der Bogt RD, Baron TH, et al. Esophageal stenting for benign and malignant disease: European Society of Gastrointestinal Endoscopy (ESGE) Guideline - Update 2021. Endoscopy 2021;53(7):751-762 ("
   + doi("10.1055/a-1475-0063") + ", " + a("https://scholarlypublications.universiteitleiden.nl/access/item%3A3196181/view", "full text") + "). Summarised in NeoRO's words.")

NICE83 = G("top", "NICE NG83 (2018, updated 2023): oesophago-gastric cancer, palliative management", [
    ("1.5.2 [2018]", "When the cancer cannot be encompassed in a high-dose RT field, consider one or more of chemotherapy, local tumour treatment (stenting or palliative RT) and best supportive care.", ""),
    ("1.5.9-1.5.10 [2018]", "Offer self-expanding stents to people with oesophageal or oesophago-gastric junction cancer who need immediate relief of dysphagia; otherwise offer stents or RT depending on the degree of dysphagia, its effect on nutrition and quality of life, performance status and prognosis.", ""),
    ("1.5.11 [2023]", "Do not routinely offer external beam RT after stenting for oesophageal or oesophago-gastric junction cancer.", ""),
    ("1.5.12 [2023]", "Consider external beam RT after stenting for people with prolonged bleeding after the procedure or a known bleeding disorder.", ""),
    ("1.5.13 [2018]", "Gastric outflow obstruction: uncovered SEMS or palliative surgery. NG83 makes no recommendation on brachytherapy.", ""),
], "From: National Institute for Health and Care Excellence. Oesophago-gastric cancer: assessment and management in adults. NICE guideline NG83 (2018, updated 2023) ("
   + a("https://nice.org.uk/guidance/NG83/chapter/recommendations", "recommendations") + "); the year after each recommendation is the year it was written. The 2023 recommendations follow the ROCS trial. Summarised in NeoRO's words.")

RCR_GO = G("top", "RCR Radiotherapy Dose Fractionation, 4th edition (2024): palliative oesophageal RT", [
    ("Intraluminal brachytherapy", "12 Gy in 1 fraction; 12-16 Gy in 2 fractions.", "Grade B for each"),
    ("EBRT for dysphagia or bleeding", "30 Gy in 10 fractions (Grade C); 35 Gy in 15 fractions (Grade C); 20 Gy in 5 fractions (Grade C); 40 Gy in 15 fractions (Grade D); 8 Gy in 1 fraction (Grade D).", ""),
    ("Statements", "Palliative RT alone should be considered; concurrent chemoradiation showed no advantage in a phase III trial (TROG 03.01); intraluminal brachytherapy is a valid alternative to stenting when life expectancy is longer; after ROCS, RT added to a stent should not be offered routinely.", ""),
    ("Gastric bleeding", "6-8 Gy in 1 fraction (Grade D); 20 Gy in 5 fractions (Grade D); no clear evidence that any schedule is better, and a single fraction may be preferred. See " + HEMO + ".", ""),
], "From: The Royal College of Radiologists. Radiotherapy dose fractionation, fourth edition, gastro-oesophageal chapter (launched 5 January 2024) ("
   + a("https://www.rcr.ac.uk/media/0dvanjpu/05-gastrooesophageal-cancer-radiotherapy-dose-fractionation-fourth-edition.pdf", "chapter")
   + "). Grades are Oxford CEBM grades as the RCR gives them. Summarised in NeoRO's words.")

RCR_DRAFT_DYS = G("top", "RCR palliative radiotherapy guidance: consultation DRAFT, not final (oesophageal dysphagia)", [
    ("Status", "Draft for consultation, not RCR guidance; its wording may change.", "Draft"),
    ("Dysphagia (draft)", "The draft describes stenting or endoscopic ablation as the usual first line and RT as not routinely recommended after stenting (citing ROCS); it uses the same prognosis-based schedules as for other palliative thoracic RT (8-10 Gy single fraction, 20 Gy in 5 or 30 Gy in 10 fractions), with HDR brachytherapy (single 10-15 Gy) where expertise is available.", "Draft"),
], RCR_DRAFT_SRC)

ESMO22_HTML = HTML("top", "<p><b>ESMO 2022 oesophageal cancer guideline</b>: Obermannová R, Alsina M, Cervantes A, Leong T, Lordick F, Nilsson M, van Grieken NCT, Vogel A, Smyth EC. Oesophageal cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up. Ann Oncol 2022;33(10):992-1004 ("
                   + doi("10.1016/j.annonc.2022.07.003") + "; " + a("https://www.esmo.org/guidelines/gastrointestinal-cancers/oesophageal-cancer", "ESMO page")
                   + "). NeoRO could not read its graded recommendations on palliation of dysphagia, so they are not summarised here; the ESMO page lists no 2024-2026 update.</p>")


# ================================================================ pages

def lung_tumor():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Dose:</b> the 2015 Cochrane review (14 RCTs, 3708 patients) found that palliative thoracic RT relieves symptoms but no regimen palliates better than another; higher doses gave a small 1-year survival gain (RR 0.95, 95% CI 0.90-1.00), with more oesophagitis. The 2008 Fairchild review found 1-year survival 26.5% vs 21.7% with higher doses, and more dysphagia. The landmark MRC trials (17 Gy in 2 vs 30 Gy in 10; 10 Gy x1 vs 17 Gy in 2 for poor performance status) are listed with their figures on """ + NSCLC_PALL + """.</li>
<li><b>Adding chemotherapy:</b> in poor-prognosis stage III NSCLC, chemoradiation (42 Gy in 15 fractions) gave longer survival than chemotherapy alone (median 12.6 vs 9.7 months, Strøm 2013); in TROG 11.03 adding chemotherapy to palliative RT did not improve symptom relief. ASTRO 2018 recommends a concurrent platinum doublet with moderately hypofractionated RT for fit patients with incurable stage III disease.</li>
<li><b>Thoracic RT with chemo-immunotherapy (extensive-stage SCLC):</b> two 2026 randomised trials were negative and harmful. In TRIPLEX (phase III, ASCO 2026 congress report) concurrent 30 Gy in 10 fractions did not improve survival (median 10.0 vs 11.8 months, HR 1.14) and grade 5 events were more frequent (14.7% vs 3.5%); in TREASURE (randomised phase II) consolidative thoracic RT during atezolizumab maintenance increased fatal events (19.4% vs 3.0%). Box below; see also """ + RT_SYS + """.</li>
<li><b>Technique and endobronchial brachytherapy:</b> oesophagus-sparing IMRT (PROACTIVE) reduced symptomatic oesophagitis (2% vs 24%) without a significant gain in oesophageal quality of life. The 2012 Cochrane review found external beam RT alone more effective than brachytherapy alone; brachytherapy is mainly for recurrent central obstruction after previous external beam RT.</li>
<li><b>Guidelines:</b> ESMO 2023 states that high-dose RT does not give greater palliation [II, D]; the RCR 4th edition (2024) lists 39 Gy in 13 to 20 Gy in 5 fractions for good performance status and 17 Gy in 2 or 10 Gy in 1 for poor performance status. See """ + LUNG_G + """ and the overview at """ + PALL_G + """.</li>
<li>The trials are listed on """ + NSCLC_PALL + """; see also """ + SVC + """, """ + LUNGMET + """ and """ + REIRR + """ (ESTRO 2026 and American Radium Society 2025 re-irradiation guidance).</li>
</ul>""")
    sclc = S("top", "Thoracic RT with chemo-immunotherapy in extensive-stage SCLC", [TRIPLEX, TREASURE],
             intro="Both trials stopped early. They test thoracic RT added to first-line or maintenance immunotherapy and are listed as context for thoracic RT in metastatic disease; RT combined with systemic therapy more broadly is on " + RT_SYS + ".")
    write("Palliation/Lung_tumor",
          "Palliative thoracic RT: summary of Cochrane 2015 (Stevens), Fairchild 2008, MRC 1991/1992, Strøm 2013, TROG 11.03, PROACTIVE, Cochrane 2012 endobronchial brachytherapy; TRIPLEX (ASCO 2026) and TREASURE (JAMA Oncol 2026) in ES-SCLC; ASTRO 2018, ESMO 2023, NICE NG122 and RCR 2024 guidance",
          D, [top, sclc])


def lung_tumor_guidelines():
    top = HTML("top", """<h3>Where the guidelines stand now (December 2026)</h3>
<ul>
<li><b>ASTRO 2018</b> updated the 2011 guideline listed below on one question: for fit patients (ECOG 0-2) with incurable stage III NSCLC it now recommends concurrent platinum doublet chemotherapy with moderately hypofractionated thoracic RT (strong; moderate quality), but not routinely for stage IV.</li>
<li><b>ESMO 2023</b>: external beam RT for haemoptysis and airway obstruction [III, B]; high-dose RT does not give greater palliation [II, D]; endobronchial brachytherapy only for selected recurrent central obstruction after external beam RT [III, C].</li>
<li><b>NICE NG122</b>: palliative RT as symptoms arise or straight away; external beam RT and/or endobronchial debulking or stenting for impending obstruction.</li>
<li><b>RCR 4th edition (2024)</b>: 39 Gy in 13, 36 Gy in 12, 30 Gy in 10 or 20 Gy in 5 fractions for good performance status; 17 Gy in 2 or 10 Gy in 1 for poor performance status (all Grade A). An RCR palliative guidance document is out as a consultation draft only.</li>
<li><b>Re-irradiation:</b> the ESTRO 2026 guideline on high-dose thoracic re-irradiation (42 statements; palliative re-irradiation generally safe for symptom control) and the American Radium Society 2025 appropriate use criteria, with composite EQD2 limits, are summarised on """ + REIRR + """. Trials: """ + NSCLC_PALL + """. All palliative guidelines: """ + PALL_G + """.</li>
</ul>""")
    write("Palliation/Lung_tumor/Guidelines",
          "Palliative lung guidelines: ASTRO 2018 update (with 2011), NICE NG122, ESMO 2023 metastatic NSCLC, RCR dose fractionation 4th edition (2024), RCR palliative guidance consultation draft; pointer to ESTRO 2026 and ARS 2025 thoracic re-irradiation guidance",
          D, [top, ASTRO18, ESMO23, NICE122, RCR_LUNG, RCR_DRAFT_LUNG])


def nsclc_palliation():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Dose:</b> the 2015 Cochrane review (Stevens; 14 RCTs, 3708 patients) replaces the 2006 version listed under RT: no regimen palliated better, and higher doses gave a small 1-year survival gain (RR 0.95, 0.90-1.00) mainly relevant to fit patients. The 2008 Fairchild review found the same direction, with more dysphagia after higher doses.</li>
<li><b>Landmark MRC trials, figures read at source:</b> 17 Gy in 2 fractions palliated as well as 30 Gy in 10 or 27 Gy in 6 (median survival 179 vs 177 days); for poor performance status, 10 Gy x1 gave similar palliation to 17 Gy in 2 with less dysphagia (23% vs 56%). Box under RT.</li>
<li><b>Chemoradiation:</b> Strøm 2013 (poor-prognosis stage III) found longer survival with chemotherapy plus 42 Gy in 15 fractions than with chemotherapy alone; TROG 11.03 found no better symptom relief from adding chemotherapy to palliative RT. Both closed early. These are in a box under RT.</li>
<li><b>Technique:</b> in PROACTIVE (phase III, 90 patients) oesophagus-sparing IMRT did not significantly improve oesophageal quality of life at 2 weeks (p=0.06) but reduced symptomatic oesophagitis (2% vs 24%). The 2012 Cochrane review favours external beam RT over endobronchial brachytherapy alone; in a Munich trial 7.2 Gy x2 gave better local control than 3.8 Gy x4. Boxes under RT Technique.</li>
<li>Thoracic RT added to chemo-immunotherapy in extensive-stage SCLC (TRIPLEX, TREASURE; both negative) is on """ + LUNG_T + """. Guidelines are summarised on """ + LUNG_G + """; SBRT for oligometastatic disease is covered on """ + OLIGO + """ and """ + LUNGMET + """.</li>
</ul>""")
    ma = S("after:RT", "Meta-analyses of palliative thoracic RT dose", [COCHRANE15, FAIRCHILD],
           intro="The 2015 Cochrane review replaces the 2006 version (Lester) listed below.")
    mrc = S("after:RT", "Landmark MRC dose trials: figures read at source", [MRC91, MRC92],
            intro="Both trials are listed in the wikibook text below; these entries add the figures NeoRO read in the papers.")
    crt = S("after:RT", "Palliative thoracic RT with concurrent chemotherapy", [STROM, TROG1103, NAWROCKI],
            intro="ASTRO 2018 recommends a concurrent platinum doublet with moderately hypofractionated thoracic RT for fit patients with incurable stage III NSCLC (see " + LUNG_G + ").")
    ebb = S("after:RT_Technique", "Endobronchial brachytherapy and haemoptysis", [COCHRANE12, NIEMOELLER, BJHM])
    tech = S("after:RT_Technique", "Oesophagus-sparing technique", [PROACTIVE])
    sbrt = HTML("after:SBRT_in_Advanced_Disease", "<p>Randomised trials of SBRT and local consolidative therapy for oligometastatic disease are collected on " + OLIGO
                + "; SABR fractionation for lung metastases (SAFRON II) is on " + LUNGMET + "; thoracic re-irradiation is on " + REIRR + "; RT combined with immunotherapy or targeted therapy is on " + RT_SYS + ".</p>")
    # Boxes with the same anchor appear in reverse order of listing, so the list is written bottom-up.
    write("NSCLC/Palliation",
          "NSCLC palliation: Cochrane 2015 (Stevens) and Fairchild 2008 meta-analyses; MRC 1991 and 1992 trials (figures at source); Strøm 2013, TROG 11.03 and Nawrocki 2010 (chemoradiation); PROACTIVE (oesophagus-sparing IMRT); Cochrane 2012 endobronchial brachytherapy, Niemoeller 2013, 2019 bleeding review",
          D, [top, crt, mrc, ma, ebb, tech, sbrt])


def lung_metastases():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li>In SAFRON II (randomised phase II, 90 patients), single-fraction SABR 28 Gy and 48 Gy in 4 fractions gave similar toxicity (grade 3 or worse 5% vs 3%), local control and survival; at 5.4 years overall survival was still no different (HR 1.1, 0.6-2.0).</li>
<li>The trial was not powered for efficacy, so it does not prove the two schedules equivalent for local control.</li>
<li>NeoRO found no meta-analysis of SABR fractionation for lung metastases; a 2022 systematic review without pooling exists (Bartl et al., Cancers 2022, """ + doi("10.3390/cancers14030790") + """).</li>
<li>Randomised trials of SABR for oligometastatic disease (survival endpoints) are on """ + OLIGO + """; thoracic re-irradiation is on """ + REIRR + """.</li>
</ul>""")
    write("Palliation/Lung_metastases",
          "Lung metastases: SAFRON II (TROG 13.01) 2021 primary results and 2023 long-term update; cross-links to oligometastases and lung re-irradiation",
          D, [top, S("top", "Randomised trial: SABR fractionation", [SAFRON])])


def svc():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>No randomised trial</b> compares stenting with RT for SVC obstruction, and none compares RT doses; NeoRO checked again in December 2026.</li>
<li><b>Stenting:</b> two meta-analyses of mostly retrospective series (Aung 2022, 2249 patients; Azizi 2021, 2200 patients) report clinical success of about 92% and 12-month patency of 86-94%. In the older systematic review (Rowell and Gleeson 2002) chemotherapy and/or RT relieved obstruction in 77% with SCLC and 60% with NSCLC, against 95% after stenting; its Cochrane version has been withdrawn.</li>
<li><b>Guidelines:</b> CIRSE 2015 calls stenting the treatment of choice for symptomatic malignant obstruction; ESMO 2023 recommends stenting for NSCLC-related SVC compression [III, B]; NICE NG122 offers chemotherapy and RT according to stage and performance status, with a stent for severe symptoms or failure. Boxes under Treatment.</li>
<li>Chemosensitive tumours (SCLC, lymphoma, germ cell tumours) are still treated first with chemotherapy, as the text below says. See also """ + LUNG_T + """.</li>
</ul>""")
    write("Palliation/SVC_Syndrome",
          "SVC syndrome: stenting meta-analyses (Aung 2022, Azizi 2021), Rowell and Gleeson 2002 (Cochrane version withdrawn), non-randomised stent vs RT and RT dose studies; CIRSE 2015, NICE NG122, ESMO 2023 and RCR consultation draft",
          D, [top,
              RCR_DRAFT_SVC, SVC_G, CIRSE,
              SVC_NONRAND,
              S("after:Literature", "Systematic reviews and meta-analyses", [AUNG, AZIZI, ROWELL],
                intro="The Rowell and Gleeson review is listed below; this entry adds its stent results and the withdrawal of its Cochrane version.")])


def head_neck():
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>Schedules:</b> the largest phase III trial (OpRAH, 2025, 305 patients analysed) found no gain in progression-free or overall survival from 30 Gy over 20 Gy, both in 5 fractions. A Dutch phase III trial (Al-Mamgani 2020, closed after 34 of 300 patients) found less grade 3 toxicity with 36 Gy in 6 twice-weekly fractions than with 50 Gy in 16 fractions (17% vs 57%) and no significant difference in locoregional control. Small Indian randomised trials found that 20 Gy in 5 fractions gave the same quality of life as 30 Gy in 10 in poor-performance-status patients (Prakash 2022), that 30 Gy in 10 relieved pain faster and 40 Gy in 16 more durably (Asian Pac J Cancer Care 2023), and that QUAD shot, 50 Gy in 16 and a 20 Gy in 5 split course all improved quality of life (Malik 2025).</li>
<li><b>Adding chemotherapy:</b> the results differ. A randomised phase II trial in 114 patients found longer survival with low-dose cisplatin (Kumar 2015, median 10.1 vs 5.9 months). Two smaller trials found no gain: weekly cisplatin with 40 Gy in 10 fractions (Uttam 2023) added mucositis, and capecitabine with 52.5 Gy in 15 fractions (JIPMER, ESTRO 2026 abstract) did not improve progression-free or overall survival. As systemic context, a Tata Memorial phase III trial found longer survival with metronomic chemotherapy than with supportive care in poor-performance-status, platinum-refractory disease (median 223 vs 77.5 days).</li>
<li><b>Meta-analysis:</b> Viani 2023 (28 studies, mostly non-randomised) found response 72% overall and higher with BED above 60 Gy10; median survival about 6.5 months.</li>
<li><b>Guidance:</b> no society guideline on palliative head and neck RT was found; the RCR 4th edition (2024) lists example schedules from 8 Gy x1 to 40 Gy in 10 fractions split course and QUAD shot, with no schedule shown to be best. The 2026 ReCOG/ESTRO/ASTRO re-irradiation consensus advises against re-irradiation within 6 months of the first course except for urgent palliation (box below; full statements on """ + wiki("Reirradiation", "Reirradiation") + """).</li>
<li><b>QUAD shot:</b> the original phase II study (Corry 2005, 30 patients; figures from a later paper) reported tumour response in 53% and symptom response in 56%; later series are in the context box at the end, with ELAN-RT for frail older patients treated with curative intent.</li>
</ul>""")
    trials = S("top", "Randomised trials", [ALMAMGANI, CHAKRABARTI, APJCC, MALIK, UTTAM, JIPMER])
    meta = S("top", "Meta-analyses and systematic reviews", [VIANI, IQBAL, FABIAN])
    syst = S("top", "Systemic-therapy context for poor performance status", [PATIL],
             intro="Not an RT trial: listed because it defines what systemic therapy offers patients who are often referred for palliative RT.")
    ctx = S("top", "Context: QUAD shot studies and frail older patients", [CORRY, QUAD24, LOK, ELAN],
            intro="Not level 1 evidence for palliation: the original QUAD shot phase II study and later series, and a randomised trial in frail older patients treated with curative intent.")
    write("Head_&_Neck/Palliation",
          "Head and neck palliation: OpRAH 2025, Kumar 2015, Al-Mamgani 2020, Prakash 2022, Asian Pac J Cancer Care 2023, Malik 2025, Uttam 2023 and JIPMER (ESTRO 2026 abstract) randomised trials; Tata Memorial metronomic chemotherapy phase III (context); Viani 2023 meta-analysis, Shahid Iqbal 2018 and Fabian 2021 reviews; Corry 2005 QUAD shot and later series, ELAN-RT; RCR 4th edition; ReCOG/ESTRO/ASTRO 2026 re-irradiation consensus (palliative points)",
          D_HN, [top, HN_MORE, trials, meta, syst, RCR_HN, HN_REIRR_G, ctx])


def dysphagia():
    intro = ("<p>This page covers palliation of malignant dysphagia from oesophageal and gastro-oesophageal junction cancer: external beam RT, intraluminal brachytherapy, stents and their combinations, "
             "and chemoradiation for patients who cannot have curative treatment. NeoRO wrote it in December 2026; it is not part of the wikibook. Older trials and curative treatment are on " + ESO_ADV
             + ", and bleeding from upper gastrointestinal tumours on " + HEMO + ".</p>")
    top = HTML("top", """<h3>Where the evidence stands now (December 2026)</h3>
<ul>
<li><b>RT after a stent:</b> in ROCS (220 patients) adding 20 Gy in 5 or 30 Gy in 10 fractions after a stent did not reduce dysphagia deterioration (45% vs 49%) or improve survival, but delayed bleeding (subdistribution HR 0.52). NICE NG83 (2023) does not routinely offer RT after stenting, but considers it with prolonged bleeding or a bleeding disorder. A smaller Indian trial and a 2022 meta-analysis (mostly observational data) were more positive.</li>
<li><b>Brachytherapy vs stent:</b> in SIREC (209 patients) a single 12 Gy brachytherapy gave slower but more durable relief than a metal stent, with fewer complications (21% vs 33%). ESGE 2021 recommends brachytherapy, alone or with a stent, for patients with a longer expected survival (strong; high quality).</li>
<li><b>Adding EBRT to brachytherapy</b> improved dysphagia relief in an IAEA trial (absolute benefit 18% at 200 days); 6 Gy x3 and 8 Gy x2 worked equally as sole brachytherapy.</li>
<li><b>Chemoradiation vs RT:</b> in TROG 03.01 adding cisplatin and 5-FU gave a non-significant gain in dysphagia relief (45% vs 35%) with more grade 3-4 toxicity (36% vs 16%).</li>
<li><b>Doses:</b> the RCR 4th edition (2024) lists brachytherapy 12 Gy x1 or 12-16 Gy in 2 (Grade B) and EBRT 30 Gy in 10, 35 Gy in 15 or 20 Gy in 5 fractions (Grade C).</li>
<li><b>Meta-analyses:</b> the 2014 Cochrane review (Yang et al.; 53 RCTs, 3684 patients) gives no pooled effect sizes in its abstract, but judges high-dose intraluminal brachytherapy a suitable alternative to SEMS and prefers brachytherapy combined with a stent or EBRT to reduce re-interventions. A NeoRO second pass in December 2026 corrected its author list and the TROG 03.01 citation (Lancet Gastroenterol Hepatol 2018;3:114-124).</li>
</ul>""")
    parts = [
        intro, top,
        '<h2 id="Guidelines">Guidelines</h2>',
        ESGE, NICE83, RCR_GO, RCR_DRAFT_DYS, ESMO22_HTML,
        '<h2 id="External_beam_RT_with_or_without_a_stent">External beam RT with or without a stent</h2>',
        S("top", "", [ROCS, JAVED]),
        '<h2 id="Brachytherapy_and_stents">Brachytherapy vs stent, and stent with brachytherapy</h2>',
        S("top", "", [SIREC, BERGQUIST, AMDAL, ZHU, VANROSSUM],
          intro="Zhu 2014 tested a stent loaded with iodine-125 seeds. The van Rossum comparison is not randomised and is listed for context."),
        '<h2 id="Brachytherapy_dose_and_adding_EBRT">Brachytherapy dose, and adding EBRT to brachytherapy</h2>',
        S("top", "", [ROSENBLATT, SUR]),
        '<h2 id="Chemoradiation_vs_RT">Chemoradiation vs RT</h2>',
        S("top", "", [TROG0301]),
        '<h2 id="Meta-analyses">Meta-analyses</h2>',
        S("top", "", [COCHRANE14, XU, DOOSTI]),
        '<h2 id="Related_pages">Related pages</h2>',
        "<ul><li>" + ESO_ADV + "</li><li>" + HEMO + "</li><li>" + PALL_G + "</li></ul>",
    ]
    write_page("Palliation/Dysphagia", "Radiation Oncology/Palliation/Dysphagia",
               "Palliation of malignant dysphagia (new page): ROCS, Javed 2012, SIREC, Bergquist 2005, Amdal 2013, Zhu 2014, IAEA trials (Rosenblatt 2010, Sur 2002), TROG 03.01; Cochrane 2014 (Yang), Xu 2022 and Doosti-Irani 2017 meta-analyses; ESGE 2021, NICE NG83, RCR 2024 guidance (second pass: Cochrane authors and TROG 03.01 citation corrected)",
               D, parts)


def main():
    lung_tumor()
    lung_tumor_guidelines()
    nsclc_palliation()
    lung_metastases()
    svc()
    head_neck()
    dysphagia()


if __name__ == "__main__":
    main()
