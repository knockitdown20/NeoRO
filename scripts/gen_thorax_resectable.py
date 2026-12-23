#!/usr/bin/env python3
"""NeoRO update files for operable and resectable NSCLC (December 2026):
NSCLC/Early_Stage_Operable and NSCLC/Locally_Advanced_Resectable.

Covers postoperative RT (PORT-C, Lung ART figures read at source, the 2016 Cochrane PORT IPD
meta-analysis, a 2022 meta-analysis of modern PORT trials), extent of surgery (JCOG0802/WJOG4607L,
CALGB 140503), trimodality and induction RT questions (ESPATUE, SAKK 16/00, meta-analyses),
preoperative chemotherapy (NSCLC Meta-analysis Collaborative Group 2014), adjuvant targeted and
immune therapy (ADAURA OS, ALINA, IMpower010 5-year, PEARLS/KEYNOTE-091, BR.31, ANVIL),
neoadjuvant/perioperative chemo-immunotherapy (CheckMate 816 OS, KEYNOTE-671 OS, AEGEAN,
CheckMate 77T, Neotorch, RATIONALE-315, NADIM II) and guidelines (ASCO stage III 2022/2023,
ESMO 2021 eUpdate, Pan-Asian adaptation of the ESMO 2025 guideline).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (notes: /home/claude/notes/thorax_resectable.md).
Run: cd scripts && python3 gen_thorax_resectable.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-23"

ESO = wiki("NSCLC/Early_Stage_Operable", "Early stage operable NSCLC")
LAR = wiki("NSCLC/Locally_Advanced_Resectable", "Locally advanced resectable NSCLC")
LAU = wiki("NSCLC/Locally_Advanced_Unresectable", "Locally advanced unresectable NSCLC")
ESI = wiki("NSCLC/Early_Stage_Inoperable", "Early stage inoperable NSCLC")

# ======================================================================= PORT

PORTC = E("PORT-C (China, NCT00880971)", "PORT 50 Gy in 25 fractions vs observation, completely resected pIIIA-N2 NSCLC after adjuvant chemotherapy", [
    "Open-label randomised phase III (China), January 2009-December 2017; 394 randomised, 364 eligible for the modified intention-to-treat analysis (PORT 184, observation 180). pIIIA-N2, lobectomy or bilobectomy with complete resection, 4 cycles of adjuvant platinum doublet without recurrence, age 18-70, ECOG 0-1. PORT 50 Gy in 2 Gy fractions (3D-CRT or IMRT; IMRT in 89.3% of protocol-adherent PORT patients). Primary endpoint: disease-free survival (DFS).",
    "Hui Z, Men Y, Hu C, Kang J, Sun X, et al. Effect of postoperative radiotherapy for patients with pIIIA-N2 non-small cell lung cancer after complete resection and adjuvant chemotherapy: the phase 3 PORT-C randomized clinical trial. JAMA Oncol 2021;7(8):1-8. "
    + doi("10.1001/jamaoncol.2021.1910") + ", PMID 34165501.",
    ("Outcomes (median follow-up 46.0 months):", [
        "DFS (mITT): median 22.1 vs 18.6 months; 3-year 40.5% vs 32.7%; HR 0.84 (95% CI 0.65-1.09), p=0.20. Stratified analysis (exploratory) HR 0.75 (0.58-0.98), p=0.04. Per protocol (310 patients): 3-year 42.8% vs 30.6%, HR 0.75 (0.57-1.00), p=0.05.",
        "Overall survival: 3-year 78.3% vs 82.8%, HR 1.02 (0.68-1.52), p=0.93.",
        "Locoregional recurrence-free survival: 3-year 66.5% vs 59.7%, HR 0.71 (0.51-0.97), p=0.03. Distant metastasis-free survival 42.0% vs 38.2%, HR 0.94 (0.72-1.22), p=0.62.",
        "Adherence: 23.9% of patients assigned PORT refused it; 5.6% of the observation arm received PORT.",
    ]),
    "Toxicity: no RT-related grade 4-5 events; grade 3 radiation pneumonitis in 1 patient (0.7%); no grade 3 oesophagitis.",
    "Conclusion: PORT did not improve DFS but improved locoregional recurrence-free survival; further work should identify which patients benefit.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8227450")])

LUNGART = E("Lung ART (64 centres in 5 European countries)", "PORT 54 Gy in 27-30 fractions vs no PORT, completely resected NSCLC with proven N2 involvement: figures read at source", [
    "Open-label randomised phase III, 501 patients. 3D-CRT mandatory, IMRT allowed in expert centres. Primary endpoint DFS. The wikibook summarises the trial above; these are the figures read in the full paper.",
    "Le Péchoux C, et al. Postoperative radiotherapy versus no postoperative radiotherapy in patients with completely resected non-small-cell lung cancer and proven mediastinal N2 involvement (Lung ART): an open-label, randomised, phase 3 trial. Lancet Oncol 2022;23(1):104-114 (volume and pages as cited in the wikibook). "
    + doi("10.1016/S1470-2045(21)00606-9") + ".",
    ("Outcomes (median follow-up 4.8 years):", [
        "DFS adjusted HR 0.86 (95% CI 0.68-1.08), p=0.18; 3-year DFS 47% vs 44%.",
        "3-year overall survival 67% vs 69%.",
        "Mediastinal relapse as share of DFS events: 25% (36/144) with PORT vs 46% (70/152) without.",
    ]),
    "Toxicity: early grade 3-4 adverse events 12% vs 8%; late grade 3-4 cardiopulmonary toxicity 11% (26/241) vs 5% (12/246). Cardiopulmonary causes accounted for 16 of 99 deaths (16%) with PORT vs 2 of 102 (2%) without.",
    "Conclusion: conformal PORT cannot be recommended as standard of care in stage IIIA-N2 NSCLC.",
], read=[("full text (Gustave Roussy/Unicancer copy)", "https://www.icm.unicancer.fr/sites/default/files/resources/Publication%202021%20LUNGART.pdf")])

COCHRANE16 = E("PORT Meta-analysis Trialists Group / Cochrane review (Burdett 2016)", "surgery plus PORT vs surgery alone, completely resected NSCLC (IPD update)", [
    "Individual participant data meta-analysis of 11 randomised trials, 2343 participants (1511 deaths). Update of the 2005 version described above.",
    "Burdett S, Rydzewska L, Tierney J, Fisher D, Parmar MKB, Arriagada R, Pignon JP, Le Péchoux C. Postoperative radiotherapy for non-small cell lung cancer. Cochrane Database Syst Rev 2016;(10):CD002142. "
    + doi("10.1002/14651858.CD002142.pub4") + ", PMID 27727451.",
    ("Outcomes:", [
        "Overall survival HR 1.18 (95% CI 1.07-1.31), p=0.001, favouring surgery alone: absolute 2-year detriment about 5% (95% CI 2-9%), from 58% to 53%.",
        "Local recurrence-free survival HR 1.12 (1.01-1.23), p=0.03; distant recurrence-free survival HR 1.13 (1.02-1.24), p=0.02; overall recurrence-free survival HR 1.10 (0.99-1.21), p=0.07.",
        "No clear interaction with nodal status (7 trials, interaction HR 0.92, 0.76-1.11, p=0.39).",
        "By delivery: cobalt-60 only (1 trial) HR 1.48 (1.09-2.02); cobalt plus linear accelerator (6 trials) HR 1.18 (1.05-1.33); linear accelerator only (4 trials) HR 1.02 (0.80-1.31); interaction p=0.18.",
    ]),
    "Conclusion: PORT is detrimental in completely resected NSCLC and should not be used routinely; trials of modern PORT in N2 disease (Lung ART) might clarify its role.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5642866")], tags=["Meta-analysis"])

WANG22 = E("Meta-analysis of PORT after adjuvant chemotherapy (Wang 2022)", "PORT vs observation, completely resected pIIIA-N2 NSCLC after adjuvant chemotherapy", [
    "Meta-analysis of 3 randomised phase III trials (CALGB 9734, Lung ART, PORT-C), 902 patients (455 PORT, 447 observation). No individual patient data; no subgroup analyses.",
    "Wang SF, Mao NQ, Zhao WH, Pan XB. Postoperative radiotherapy in pIIIA-N2 non-small cell lung cancer after complete resection and adjuvant chemotherapy: a meta-analysis. Medicine (Baltimore) 2022;101(28):e29550. "
    + doi("10.1097/MD.0000000000029550") + ", PMID 35839025.",
    ("Pooled results (PORT vs observation):", [
        "DFS HR 0.84 (95% CI 0.71-1.00); overall survival HR 1.02 (0.68-1.52).",
        "Local recurrence OR 0.56 (0.40-0.76); distant metastasis OR 1.03 (0.78-1.36).",
        "Grade 3 or worse treatment-related adverse events OR 1.81 (1.17-2.82).",
    ]),
    "Conclusion: PORT reduced local recurrence but did not improve DFS or overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC11132350")], tags=["Meta-analysis"])

# ======================================================================= extent of surgery

JCOG0802 = E("JCOG0802/WJOG4607L (Japan, 70 institutions)", "segmentectomy vs lobectomy, small peripheral clinical stage IA NSCLC", [
    "Open-label randomised phase III non-inferiority trial; 1106 patients (lobectomy 554, segmentectomy 552). Clinical stage IA, tumour 2 cm or less, consolidation-to-tumour ratio over 0.5, peripheral. Non-inferiority margin: upper 95% CI of the HR 1.54. Primary endpoint: overall survival.",
    "Saji H, Okada M, Tsuboi M, Nakajima R, Suzuki K, Aokage K, et al. Segmentectomy versus lobectomy in small-sized peripheral non-small-cell lung cancer (JCOG0802/WJOG4607L): a multicentre, open-label, phase 3, randomised, controlled, non-inferiority trial. Lancet 2022;399(10335):1607-1617. "
    + pm(35461558, "PMID 35461558") + ".",
    ("Outcomes (median follow-up 7.3 years):", [
        "5-year overall survival 94.3% (segmentectomy) vs 91.1% (lobectomy); HR 0.663 (95% CI 0.474-0.927); one-sided p<0.0001 for non-inferiority, p=0.0082 for superiority.",
        "5-year relapse-free survival 88.0% vs 87.9%, HR 0.998 (0.753-1.323), p=0.9889.",
        "Local relapse 10.5% vs 5.4%, p=0.0018.",
        "FEV1 difference at 1 year 3.5% in favour of segmentectomy (p<0.0001), below the predefined 10% threshold.",
    ]),
    "Conclusion: segmentectomy should be the standard procedure for this population.",
], read=[("abstract (BVS/MEDLINE record)", "https://pesquisa.bvsalud.org/oncologiauy/resource/en/mdl-35461558")], tags=["Abstract only"])

CALGB140503 = E("CALGB/Alliance 140503 (83 institutions in the US, Canada and Australia)", "sublobar resection vs lobectomy, peripheral NSCLC 2 cm or less, node negative at frozen section", [
    "Randomised phase III non-inferiority trial; 697 randomised (sublobar 340, lobar 357) of 1080 preregistered. Peripheral solid nodule 2 cm or less, clinical T1aN0; N0 confirmed by intraoperative frozen section before randomisation. Sublobar arm: wedge resection 59.1%, anatomical segmentectomy 37.9%. Non-inferiority margin HR 1.306. Primary endpoint: DFS. (The wikibook above lists this trial as accruing.)",
    "Altorki N, Wang X, Kozono D, et al. Lobar or sublobar resection for peripheral stage IA non-small-cell lung cancer. N Engl J Med 2023;388(6):489-498. "
    + doi("10.1056/NEJMoa2212083") + ", PMID 36780674.",
    ("Outcomes (median follow-up 7 years):", [
        "5-year DFS 63.6% (sublobar) vs 64.1% (lobar); HR 1.01 (90% CI 0.83-1.24), non-inferior.",
        "5-year overall survival 80.3% vs 78.9%; HR 0.95 (95% CI 0.72-1.26).",
        "Locoregional recurrence 13.4% vs 10.0%; regional-only 1.8% vs 2.6%; distant 15.2% vs 16.8%.",
        "FEV1 (% predicted) change at 6 months -4.0% vs -6.0%.",
    ]),
    "Conclusion: sublobar resection was not inferior to lobectomy for DFS in patients with peripheral NSCLC 2 cm or less and pathologically confirmed node-negative hilar and mediastinal nodes; overall survival was similar.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/10036605")])

# ======================================================================= adjuvant targeted / immunotherapy

ADAURA = E("ADAURA (international)", "adjuvant osimertinib for up to 3 years vs placebo, resected EGFR-mutated (exon 19 deletion or L858R) stage IB-IIIA NSCLC: overall survival", [
    "Double-blind randomised phase III, November 2015-February 2019; 682 patients (osimertinib 339, placebo 343). Adjuvant chemotherapy allowed but not required. The primary endpoint was DFS; this is the overall survival analysis.",
    "Tsuboi M, et al. Adjuvant osimertinib in resected EGFR-mutant NSCLC: overall survival analysis of the ADAURA trial. N Engl J Med 2023. " + doi("10.1056/NEJMoa2304594") + ".",
    ("Outcomes:", [
        "Stage II-IIIA (233 vs 237; median follow-up about 60 months): 5-year overall survival 85% vs 73%; HR 0.49 (95.03% CI 0.33-0.73), p<0.001.",
        "Stage IB-IIIA: 5-year overall survival 88% vs 78%; HR 0.49 (95.03% CI 0.34-0.70), p<0.001.",
        "Subsequent anticancer therapy 22% vs 54% (mostly EGFR TKIs).",
    ]),
    "Conclusion: adjuvant osimertinib gave a significant overall survival benefit in completely resected EGFR-mutated stage IB-IIIA NSCLC.",
], read=[("congress/journal report (ASCO Post)", "https://ascopost.com/articles/2023/07-july/adjuvant-osimertinib-in-resected-egfr-mutant-nsclc-overall-survival-analysis-of-the-adaura-trial/")],
   tags=["Figures from a secondary report"])

ALINA = E("ALINA (26 countries)", "adjuvant alectinib 600 mg twice daily for 24 months vs platinum-based chemotherapy (4 cycles), resected ALK-positive stage IB (4 cm or more)-IIIA NSCLC", [
    "Open-label randomised phase III, August 2018-December 2021; 257 patients (alectinib 130, chemotherapy 127). Primary endpoint: DFS.",
    "Wu YL, et al. Alectinib in resected ALK-positive non-small-cell lung cancer. N Engl J Med 2024. " + doi("10.1056/NEJMoa2310532") + ".",
    ("Outcomes:", [
        "Stage II-IIIA: 2-year DFS 93.8% vs 63.0%; HR 0.24 (95% CI 0.13-0.45), p<0.001.",
        "Whole population: 2-year DFS 93.6% vs 63.7%; HR 0.24 (0.13-0.43), p<0.001.",
        "CNS disease-free survival HR 0.22 (0.08-0.58). Overall survival immature.",
    ]),
    "Conclusion: adjuvant alectinib significantly improved DFS compared with platinum-based chemotherapy.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2024/04-april/alk-positive-nsclc-adjuvant-alectinib-vs-platinum-based-chemotherapy/")],
   tags=["Figures from a secondary report", "Early results only"])

IMPOWER010 = E("IMpower010 (international)", "adjuvant atezolizumab for 1 year vs best supportive care after adjuvant cisplatin-based chemotherapy, resected stage IB-IIIA NSCLC: 5-year results", [
    "Open-label randomised phase III; 1005 patients randomised after adjuvant chemotherapy; primary endpoint DFS. Clinical cutoff 26 January 2024 (at least 5 years of follow-up).",
    "Felip E, Altorki NK, Zhou C, et al. Five-year survival outcomes with atezolizumab after chemotherapy in resected stage IB-IIIA non-small cell lung cancer (IMpower010): an open-label, randomized, phase III trial. J Clin Oncol 2025;43(21). "
    + doi("10.1200/JCO-24-01681") + ", PMID 40446184.",
    ("Outcomes (HR, 95% CI):", [
        "DFS: stage II-IIIA PD-L1 1% or more (476 patients) 0.70 (0.55-0.91); all stage II-IIIA (882) 0.83 (0.69-1.00); ITT (1005) 0.85 (0.71-1.01), p=0.07; stage II-IIIA PD-L1 50% or more (229, unstratified) 0.48 (0.32-0.72).",
        "Overall survival: stage II-IIIA PD-L1 1% or more 0.77 (0.56-1.06); all stage II-IIIA 0.94 (0.75-1.19); ITT 0.97 (0.78-1.22); PD-L1 50% or more 0.47 (0.28-0.77); PD-L1 50% or more without EGFR/ALK alterations (209) 0.44 (0.26-0.74).",
    ]),
    "No new safety signals. Conclusion: atezolizumab continued to show benefit after adjuvant chemotherapy in resected stage II-IIIA PD-L1-selected NSCLC.",
], read=[("abstract (Weill Cornell VIVO record)", "https://vivo.weill.cornell.edu/display/pubid40446184")], tags=["Abstract only"])

PEARLS = E("PEARLS/KEYNOTE-091 (international)", "adjuvant pembrolizumab 200 mg every 3 weeks (up to 18 cycles) vs placebo, resected stage IB-IIIA NSCLC", [
    "Triple-blind randomised phase III; 1177 patients (pembrolizumab 590, placebo 587), any PD-L1. Adjuvant chemotherapy optional (received by 86% in both arms). Dual primary endpoints: DFS in the whole population and in PD-L1 TPS 50% or more. Second interim analysis, data cutoff September 2021.",
    "O'Brien M, et al. Adjuvant pembrolizumab in completely resected stage IB-IIIA NSCLC (PEARLS/KEYNOTE-091), second interim analysis. Lancet Oncol 2022. "
    + doi("10.1016/S1470-2045(22)00518-6") + ".",
    ("Outcomes (median follow-up 35.6 months):", [
        "DFS, whole population: median 53.6 vs 42.0 months; HR 0.76 (95% CI 0.63-0.91), p=0.0014.",
        "DFS, PD-L1 TPS 50% or more: HR 0.82 (0.57-1.18), p=0.14 (not significant).",
        "Overall survival (immature): deaths 17% vs 19%, HR 0.87 (0.67-1.15), p=0.17.",
    ]),
    "Toxicity: grade 3 or worse adverse events 34% vs 26%; 4 treatment-related deaths with pembrolizumab, none with placebo.",
    "Conclusion: pembrolizumab is potentially a new adjuvant option for completely resected stage IB-IIIA NSCLC regardless of PD-L1 expression.",
], read=[("journal report (ASCO Post)", "https://www.ascopost.com/articles/2022/09-september/adjuvant-pembrolizumab-in-patients-with-completely-resected-stage-ib-to-iiia-nsclc/")],
   tags=["Figures from a secondary report", "Early results only"])

BR31 = E("CCTG BR.31 (international)", "adjuvant durvalumab 20 mg/kg every 4 weeks for 12 cycles vs placebo, completely resected NSCLC without EGFR/ALK alterations", [
    "Double-blind randomised phase III, 2:1; 1219 patients (durvalumab 815, placebo 404). Adjuvant platinum chemotherapy optional, PORT optional for N2. Primary endpoint: investigator-assessed DFS in PD-L1 TC 25% or more (316 vs 161).",
    "Goss GD, et al. Adjuvant durvalumab in completely resected early-stage NSCLC (CCTG BR.31). J Clin Oncol, published online January 2026. " + doi("10.1200/JCO-25-01828") + ".",
    ("Outcomes:", [
        "DFS, PD-L1 25% or more: median 69.9 vs 60.2 months; HR 0.93 (95% CI 0.71-1.25), p=0.64.",
        "DFS, all EGFR/ALK-negative patients: median 60.0 vs 53.9 months; HR 0.89 (0.75-1.07), p=0.21. PD-L1 1% or more: HR 0.99 (0.79-1.25).",
    ]),
    "Toxicity: grade 3-4 adverse events 26% vs 20%; 6 treatment-related deaths with durvalumab, none with placebo.",
    "Conclusion: adjuvant durvalumab did not improve DFS, regardless of PD-L1 status.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2026/01-january/adjuvant-durvalumab-in-resected-early-stage-nsclc/")],
   tags=["Figures from a secondary report"])

ANVIL = E("ANVIL (ECOG-ACRIN EA5142; 378 US centres; NCT02595944)", "adjuvant nivolumab 480 mg every 4 weeks for 1 year vs observation, resected NSCLC 4 cm or more or node positive", [
    "Open-label randomised phase III; 935 analysed (nivolumab 466, observation 469). EGFR/ALK wild type if non-squamous; after standard adjuvant therapy. Primary endpoint: DFS.",
    "Chaft JE, Sun Z, Rudin CM, et al. Adjuvant nivolumab vs observation in resected non-small cell lung cancer. JAMA 2026;336(6) (Research Summary e269032). " + doi("10.1001/jama.2026.9032") + ".",
    ("Outcomes (median follow-up 72.6 months):", [
        "DFS: median 71.3 vs 68.8 months, no significant improvement; PD-L1 50% or more: 89.8 vs 78.5 months, no significant benefit.",
        "Overall survival similar between arms. (Hazard ratios were not given in the summary read.)",
    ]),
    "Toxicity: grade 3-5 treatment-related toxicity in 25% of nivolumab-treated patients, including 2 deaths.",
    "Conclusion: adjuvant nivolumab after surgery and standard therapy did not further reduce the risk of recurrence.",
], read=[("JAMA research summary (PDF)", "https://jamanetwork.com/journals/jama/articlepdf/2849808/jama_2026_rs_260030_1779896672.44973.pdf")],
   tags=["Research summary only"])

# ======================================================================= trimodality / induction

ESPATUE = E("ESPATUE (multicentre, Germany)", "surgery vs definitive chemoradiation boost after induction chemotherapy and concurrent chemoradiation, resectable stage IIIA(N2) and selected IIIB NSCLC", [
    "Randomised phase III; 500 planned, 246 enrolled (75 IIIA, 171 IIIB, TNM 6th edition), closed early after the second interim analysis (slow accrual, end of funding). All received cisplatin 50 mg/m2 days 1 and 8 plus paclitaxel 175 mg/m2 every 21 days for 3 cycles, then concurrent chemoradiation 45 Gy in 1.5 Gy twice-daily fractions with cisplatin and vinorelbine. 161 (65.4%) were then randomised: surgery (81) vs risk-adapted chemoradiation boost to 65-71 Gy (80). Primary endpoint: overall survival.",
    "Eberhardt WEE, Pöttgen C, Gauler TC, Friedel G, Veit S, Heinrich V, et al. Phase III study of surgery versus definitive concurrent chemoradiotherapy boost in patients with resectable stage IIIA(N2) and selected IIIB non-small-cell lung cancer after induction chemotherapy and concurrent chemoradiotherapy (ESPATUE). J Clin Oncol 2015;(35):4194-4201.",
    ("Outcomes (median follow-up 78 months):", [
        "5-year overall survival 44% (surgery) vs 40% (chemoradiation boost), log-rank p=0.34; 5-year PFS 32% vs 35%, p=0.75.",
        "R0 resection 81% in the surgery arm. 5-year overall survival of all 246 enrolled 34.1% (95% CI 27.6-40.8%).",
    ]),
    "Conclusion: both treatments gave excellent 5-year survival and are acceptable strategies for this good-prognosis group (the trial is underpowered).",
], read=[("abstract (Maastricht University record)", "https://cris.maastrichtuniversity.nl/en/publications/phase-iii-study-of-surgery-versus-definitive-concurrent-chemoradi/")],
   tags=["Abstract only", "Closed early: 246 of 500 patients"])

MCELNAY = E("Meta-analysis of surgery vs radiotherapy after induction (McElnay 2015)", "surgery vs radiotherapy-based treatment after induction therapy, N2 NSCLC", [
    "Systematic review and meta-analysis of randomised trials (Medline and Embase 1980-2013, meeting abstracts): 6 trials, 868 patients; 4 trials used induction chemotherapy, 2 induction chemoradiation.",
    "McElnay PJ, Choong A, Jordan E, Song F, Lim E. Outcome of surgery versus radiotherapy after induction treatment in patients with N2 disease: systematic review and meta-analysis of randomised trials. Thorax 2015;70(8):764.",
    ("Outcomes (overall survival):", [
        "All trials: HR 0.92 (95% CI 0.81-1.04), p=0.179.",
        "Surgery after induction chemotherapy: HR 1.01 (0.82-1.23), p=0.954. Surgery after induction chemoradiation: HR 0.87 (0.74-1.02), p=0.078.",
    ]),
    "Conclusion: surgery as part of bimodality or trimodality treatment did not significantly improve overall survival over radiotherapy-based treatment.",
], read=[("abstract (Thorax)", "https://thorax.bmj.com/content/70/8/764")], tags=["Meta-analysis", "Abstract only"])

SAKK1600 = E("SAKK 16/00 (Switzerland, Germany, Serbia; 23 centres)", "induction chemotherapy plus sequential RT 44 Gy in 22 fractions vs induction chemotherapy alone, followed by surgery, stage IIIA/N2 NSCLC", [
    "Randomised phase III, 2001-2012; 232 patients (chemoradiation 117, chemotherapy 115). Cisplatin 100 mg/m2 plus docetaxel 85 mg/m2 for 3 cycles in both arms, then 44 Gy in 22 fractions over 3 weeks or no RT; all scheduled for surgery. Primary endpoint: event-free survival.",
    "Pless M, Stupp R, Ris HB, Stahel RA, Weder W, Thierstein S, et al. Induction chemoradiation in stage IIIA/N2 non-small-cell lung cancer: a phase 3 randomised trial. Lancet 2015;386(9998):1049-1056. "
    + doi("10.1016/S0140-6736(15)60294-X") + ", PMID 26275735.",
    ("Outcomes:", [
        "Median event-free survival 12.8 months (95% CI 9.7-22.9) with RT vs 11.6 months (8.4-15.2) without, p=0.67.",
        "Median overall survival 37.1 months (22.6-50.0) vs 26.2 months (19.9-52.1).",
    ]),
    "Toxicity: 91% completed 3 chemotherapy cycles; grade 3 radiation dysphagia in 7 patients (7%); 3 deaths within 30 days of surgery in the chemotherapy-alone arm.",
    "Conclusion: RT did not add any benefit to induction chemotherapy followed by surgery; one definitive local modality with neoadjuvant chemotherapy is adequate.",
], read=[("abstract (BORIS, University of Bern)", "https://boris.unibe.ch/77232")], tags=["Abstract only"])

CHEN18 = E("Meta-analysis of induction chemoradiation vs chemotherapy (Chen 2018)", "preoperative chemoradiation vs preoperative chemotherapy, resectable stage IIIA/N2 NSCLC", [
    "Meta-analysis of 3 randomised trials (Girard 2010, WJTOG9903/Katakami 2012, SAKK 16/00/Pless 2015), 334 patients (chemotherapy 157, chemoradiation 177). The German GLCCG trial described above was not included.",
    "Chen Y, Peng X, Zhou Y, Xia K, Zhuang W. Comparing the benefits of chemoradiotherapy and chemotherapy for resectable stage III A/N2 non-small cell lung cancer: a meta-analysis. World J Surg Oncol 2018;16:8. "
    + doi("10.1186/s12957-018-1313-x") + ", PMID 29338734.",
    ("Pooled results (odds ratios; no pooled hazard ratio given):", [
        "Overall survival: 2-year OR 0.82 (p=0.39), 4-year 0.98 (p=0.94), 6-year 1.14 (p=0.71). PFS likewise not different.",
        "Tumour response OR 0.51 (p=0.003) and mediastinal nodal clearance (N2 to N0) OR 0.50 (p=0.05) favoured chemoradiation; primary tumour pCR OR 0.32 (p=0.08).",
        "No excess peri-interventional mortality with chemoradiation.",
    ]),
    "Conclusion: adding RT to induction chemotherapy increased response and downstaging but did not improve long-term survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5771204")], tags=["Meta-analysis"])

NSCLCMCG14 = E("NSCLC Meta-analysis Collaborative Group (2014)", "preoperative chemotherapy plus surgery vs surgery alone, resectable NSCLC (IPD meta-analysis)", [
    "Individual participant data from 15 randomised trials, 2385 patients (92% of those randomised), mainly stage IB-IIIA (93%). Updates the 2007 Cochrane review above.",
    "NSCLC Meta-analysis Collaborative Group. Preoperative chemotherapy for non-small-cell lung cancer: a systematic review and meta-analysis of individual participant data. Lancet 2014;383(9928):1561-1571. "
    + doi("10.1016/S0140-6736(13)62159-5") + ", PMID 24576776.",
    ("Outcomes:", [
        "Overall survival HR 0.87 (95% CI 0.78-0.96), p=0.007: absolute 5-year gain 5%, from 40% to 45%.",
        "Recurrence-free survival HR 0.85 (0.76-0.94), p=0.002; time to distant recurrence HR 0.69 (0.58-0.82), p<0.001; time to locoregional recurrence HR 0.88 (0.73-1.07), p=0.20.",
        "No clear difference in effect by stage (interaction p=0.83); heterogeneity between trials p=0.18, I2 25%. Toxicity could not be assessed.",
    ]),
    "Conclusion: preoperative chemotherapy significantly improves overall survival, time to distant recurrence and recurrence-free survival; it is a valid treatment option for most of these patients.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4022989")], tags=["Meta-analysis"])

# ======================================================================= neoadjuvant / perioperative chemo-immunotherapy

CM816 = E("CheckMate 816 (international)", "neoadjuvant nivolumab plus platinum doublet (3 cycles) vs chemotherapy alone, then surgery, resectable stage IB-IIIA NSCLC: final overall survival", [
    "Open-label randomised phase III; 358 patients (described above in the wikibook). This is the final preplanned overall survival analysis.",
    "Forde PM, Spicer JD, Provencio M, et al. Overall survival with neoadjuvant nivolumab plus chemotherapy in lung cancer. N Engl J Med 2025;393:741-752. "
    + doi("10.1056/NEJMoa2502931") + ", PMID 40454642. Also presented as ASCO 2025 LBA8000.",
    ("Outcomes (median follow-up 68.4 months):", [
        "Overall survival HR 0.72 (95% CI 0.523-0.998), p=0.048; 5-year 65% vs 55%; median not reached vs 73.7 months.",
        "Earlier analysis: EFS HR 0.63 (97.38% CI 0.43-0.91), p=0.005; pCR 24.0% vs 2.2%.",
        "Exploratory: 5-year overall survival 95% with pCR vs 56% without (HR 0.11, 0.04-0.36); PD-L1 1% or more HR 0.51 (5-year 78% vs 58%), PD-L1 below 1% HR 0.89; stage IB-II HR 0.77, stage III HR 0.70.",
    ]),
    "Conclusion: neoadjuvant nivolumab plus chemotherapy significantly improved overall survival.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2025/09-september/overall-survival-benefit-shown-for-neoadjuvant-nivolumab-plus-chemotherapy-in-non-small-cell-lung-cancer/"),
         ("citation and HR with CI (reference list, PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12858404")],
   tags=["Figures from a secondary report"])

KN671 = E("KEYNOTE-671 (international)", "perioperative pembrolizumab (neoadjuvant with cisplatin-based chemotherapy for 4 cycles, then up to 13 adjuvant cycles) vs placebo, resectable stage II, IIIA or IIIB (N2) NSCLC: overall survival", [
    "Double-blind randomised phase III, 1:1; 797 patients.",
    "Spicer JD, Garassino MC, Wakelee H, et al., for the KEYNOTE-671 Investigators. Overall survival analysis of KEYNOTE-671. Lancet 2024 (published online 14 September 2024). "
    + doi("10.1016/S0140-6736(24)01756-2") + ".",
    ("Outcomes (median follow-up 36.6 months):", [
        "Overall survival HR 0.72 (95% CI 0.56-0.93), one-sided p=0.0052; 36-month 71% vs 64%; median not reached vs 52.4 months.",
        "EFS HR 0.59 (0.48-0.72); median 47.2 vs 18.3 months.",
        "From the first interim analysis: pCR 18% vs 4%, major pathological response 30% vs 11%.",
    ]),
    "Toxicity: grade 3 or worse treatment-related adverse events 45% vs 38%.",
    "Conclusion: the overall survival benefit and manageable safety support perioperative pembrolizumab as a treatment option for resectable early-stage NSCLC.",
], read=[("full text (University of Turin repository)", "https://iris.unito.it/retrieve/b8f79d3e-520a-4ccc-bbcc-4bd265c7ab1c/1-s2.0-S0140673624017562-main.pdf")])

AEGEAN = E("AEGEAN (28 countries)", "perioperative durvalumab (1500 mg with platinum chemotherapy for 4 cycles, then 12 adjuvant cycles) vs placebo, resectable stage II-IIIB NSCLC", [
    "Double-blind randomised phase III, January 2019-April 2022; 802 patients (durvalumab 400, placebo 402); modified ITT excluding documented EGFR/ALK alterations 366 vs 374. Primary endpoints EFS and pCR.",
    "Heymach JV, et al. Perioperative durvalumab for resectable non-small-cell lung cancer. N Engl J Med 2023. " + doi("10.1056/NEJMoa2304875") + ".",
    ("Outcomes (first interim EFS analysis):", [
        "EFS: median not reached vs 25.9 months; HR 0.68 (95% CI 0.53-0.88), p=0.004; 12-month 73.4% vs 64.5%; 24-month 63.3% vs 52.4%.",
        "pCR 17.2% vs 4.3% (difference 13.0 percentage points, 8.7-17.6).",
    ]),
    ("Update (Heymach JV et al. J Clin Oncol 2026;44(35):3406-3413, " + doi("10.1200/JCO-25-02659") + "):", [
        "EFS second interim analysis (cutoff 10 May 2024) HR 0.69 (0.55-0.88); DFS in resected patients HR 0.66 (0.47-0.92).",
        "Overall survival HR 0.89 (0.70-1.14), not statistically significant at this analysis; median follow-up 25.9 months in censored patients.",
    ]),
    "Toxicity: grade 3-4 adverse events 42.4% vs 43.2%; treatment-related deaths 1.7% vs 0.5%.",
    "Conclusion: perioperative durvalumab plus neoadjuvant chemotherapy gave significantly longer EFS and more pCR than chemotherapy alone.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2023/11-november/perioperative-durvalumab-in-resectable-nsclc-aegean-trial/"),
         ("update abstract (Duke Scholars)", "https://scholars.duke.edu/publication/1916663")],
   tags=["Figures from a secondary report", "Overall survival immature"])

CM77T = E("CheckMate 77T (international)", "perioperative nivolumab (360 mg with platinum doublet for 4 cycles, then 480 mg every 4 weeks for 1 year) vs placebo, resectable stage IIA-IIIB NSCLC", [
    "Double-blind randomised phase III, November 2019-April 2022; 461 patients (nivolumab 229, placebo 232). Primary endpoint: EFS.",
    "Cascone T, et al. Perioperative nivolumab in resectable lung cancer. N Engl J Med 2024. " + doi("10.1056/NEJMoa2311926") + ".",
    ("Outcomes (interim analysis, median follow-up 25.4 months):", [
        "EFS: median not reached vs 18.4 months; 18-month 70.2% vs 50.0%; HR 0.58 (97.36% CI 0.42-0.81), p<0.001.",
        "pCR 25.3% vs 4.7% (OR 6.64, 95% CI 3.40-12.97); major pathological response 35.4% vs 12.1%.",
    ]),
    "Toxicity: grade 3-4 treatment-related adverse events 32.5% vs 25.2%.",
    "Conclusion: perioperative nivolumab significantly prolonged EFS compared with chemotherapy alone.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2024/05-may/adding-perioperative-nivolumab-to-neoadjuvant-chemotherapy-in-resectable-nsclc-checkmate-77t/")],
   tags=["Figures from a secondary report", "Early results only"])

NEOTORCH = E("Neotorch (China, 50 hospitals)", "perioperative toripalimab (240 mg with platinum chemotherapy for 3 preoperative and 1 postoperative cycle, then up to 13 cycles) vs placebo, resectable stage II-III NSCLC without EGFR/ALK alterations", [
    "Double-blind randomised phase III, March 2020-June 2023. Interim analysis of the stage III population: 404 patients (202 per arm); 97 stage II patients not included.",
    "Lu S, Zhang W, Wu L, et al. Perioperative toripalimab plus chemotherapy for patients with resectable non-small cell lung cancer: the Neotorch randomized clinical trial. JAMA 2024;331(3):201-211. "
    + doi("10.1001/jama.2023.24735") + ", PMID 38227033.",
    ("Outcomes (stage III, median follow-up 18.3 months):", [
        "EFS: median not estimable vs 15.1 months; HR 0.40 (95% CI 0.28-0.57), p<0.001.",
        "Major pathological response 48.5% vs 8.4%; pCR 24.8% vs 1.0%.",
        "Overall survival (interim): HR 0.62 (0.38-1.00), p=0.05, not significant.",
    ]),
    "Toxicity: grade 3 or worse adverse events 63.4% vs 54.0%; fatal adverse events 3.0% vs 2.0%.",
    "Conclusion: toripalimab added to perioperative chemotherapy significantly improved EFS in resectable stage III NSCLC.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10792477")], tags=["Early results only"])

RAT315 = E("RATIONALE-315 (China)", "perioperative tislelizumab (200 mg with platinum doublet for 3-4 cycles, then 400 mg every 6 weeks for up to 8 cycles) vs placebo, resectable stage II-IIIA NSCLC without EGFR/ALK alterations", [
    "Double-blind randomised phase III; 453 patients. Primary endpoints: major pathological response (blinded independent review) and EFS.",
    "Primary analysis reported in February 2024; final analysis presented at the IASLC World Conference on Lung Cancer 2025 (abstract MA04.08). The journal paper was not read.",
    ("Outcomes:", [
        "Major pathological response 56.2% vs 15.0%; pCR 40.7% vs 5.7% (both p<0.0001). At median follow-up 22 months: 24-month EFS 68.3% vs 51.8%, HR 0.56, p=0.0003.",
        "Final analysis: overall survival HR 0.65 (95% CI 0.45-0.93), p=0.009; 48-month 72.3% vs 62.2%. EFS HR 0.58 (0.43-0.79); median not reached vs 30.6 months; 48-month 61.2% vs 41.1%.",
    ]),
    "Toxicity (final analysis): grade 3 or worse treatment-related adverse events 73.0% vs 67.3%; grade 3 or worse immune-mediated adverse events 9.3% vs 3.1%.",
], read=[("report of the primary analysis (ASCO Post)", "https://ascopost.com/articles/2024/02-february/perioperative-tislelizumab-plus-chemotherapy-in-resectable-nsclc/"),
         ("report of the final analysis (OncLive)", "https://www.onclive.com/view/final-analysis-of-perioperative-tislelizumab-plus-chemotherapy-shows-sustained-os-and-efs-improvement-in-resectable-nsclc")],
   tags=["Congress report only"])

NADIM2 = E("NADIM II (Spanish Lung Cancer Group)", "perioperative nivolumab (360 mg with paclitaxel-carboplatin for 3 cycles, then 480 mg every 4 weeks for 6 months after R0 resection) vs chemotherapy alone, resectable stage IIIA-IIIB NSCLC", [
    "Open-label randomised phase II, 2:1, June 2019-February 2021; 86 patients (nivolumab 57, control 29). Primary endpoint: pCR.",
    "Provencio M, et al. Perioperative nivolumab and chemotherapy in stage III non-small-cell lung cancer. N Engl J Med 2023. " + doi("10.1056/NEJMoa2215530") + ".",
    ("Outcomes (median follow-up 26.1 months):", [
        "pCR 37% vs 7%; RR 5.34 (95% CI 1.34-21.23), p=0.02. Surgery performed in 93% vs 69%.",
        "24-month PFS 67.2% vs 40.9%, HR 0.47 (0.25-0.88); 24-month overall survival 85.0% vs 63.6%, HR 0.43 (0.19-0.98).",
    ]),
    "Toxicity: grade 3-4 adverse events during neoadjuvant treatment 19% vs 10%.",
    "Conclusion: perioperative nivolumab plus chemotherapy gave a higher pCR rate and longer survival than chemotherapy alone.",
], read=[("journal report (ASCO Post)", "https://ascopost.com/articles/2023/07-july/addition-of-neoadjuvant-nivolumab-to-platinum-based-chemotherapy-in-stage-iii-nsclc/")],
   tags=["Randomised phase II", "Figures from a secondary report"])

# ======================================================================= guidelines

ASCO_SRC = ("Daly ME, Singh N, Ismaila N, et al. Management of stage III non-small-cell lung cancer: ASCO guideline. J Clin Oncol 2022;40:1356-1384 ("
            + doi("10.1200/JCO.21.02528") + "), with the 2023 rapid recommendation update. Read at: "
            + a("https://old-prod.asco.org/sites/new-www.asco.org/files/content-files/practice-patients/documents/2023-Stage-III-NSCLC-Rapid-Update-Slides.pdf", "ASCO 2023 rapid update slide set")
            + ". The 2024 rapid update on perioperative immunotherapy could not be read.")

PANASIA_SRC = ("Hayashi H, Zer A, Kenmotsu H, et al. Pan-Asian adapted ESMO Clinical Practice Guidelines for the diagnosis, treatment and follow-up of patients with early and locally advanced non-small-cell lung cancer. ESMO Open 2026;11(11):108533 ("
               + doi("10.1016/j.esmoop.2026.108533") + "), adapting the ESMO guideline published in August 2025 (Ann Oncol 2025;36(11):1245-1262; its full text could not be read). Read at: "
               + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC13839690", "PMC full text") + ".")

ESMO21_SRC = ("Remon J, Soria JC, Peters S, on behalf of the ESMO Guidelines Committee. Early and locally advanced non-small-cell lung cancer: an update of the ESMO Clinical Practice Guidelines focusing on diagnosis, staging, systemic and local therapy (eUpdate, 1 September 2021). Read at: "
              + a("https://esmo.org/guidelines/lung-and-chest-tumours/early-stage-and-locally-advanced-non-metastatic-non-small-cell-lung-cancer/eupdate-early-and-locally-advanced-non-small-cell-lung-cancer-nsclc-treatment-recommendations2", "esmo.org")
              + ". Superseded by the 2025 guideline, whose text could not be read.")

G_ASCO_EARLY = G("after:Guidelines", "ASCO 2022 (stage III, with 2023 update): postoperative RT", [
    ("PORT after resected N2:", "for completely resected N2 disease without extracapsular extension, after neoadjuvant or adjuvant platinum chemotherapy, postoperative RT should not be routinely offered (Rec 4.3).", "Moderate quality; weak"),
    ("Adjuvant chemotherapy:", "patients who did not receive neoadjuvant systemic therapy should be offered adjuvant platinum-based chemotherapy (Rec 4.1).", "High; strong"),
    ("Adjuvant osimertinib:", "resected stage III with EGFR exon 19 deletion or exon 21 L858R should be offered adjuvant osimertinib after platinum-based chemotherapy (Rec 4.2, 2023).", "High; strong"),
], ASCO_SRC)

G_PANASIA_EARLY = G("after:Guidelines", "ESMO 2025 as adapted by the Pan-Asian panel (2026): surgery, PORT and adjuvant therapy", [
    ("Extent of surgery:", "sublobar resection is recommended for a peripheral, resectable tumour of 2 cm or less without nodal metastases on CT and PET; it can be recommended for pure ground-glass lesions [III, B]; anatomical resection is preferred over wedge resection [I, A].", "I, A"),
    ("PORT after R0:", "after complete resection with negative margins PORT cannot be routinely recommended.", "I, D"),
    ("PORT after R1:", "PORT (60 Gy in 30 fractions) may be recommended after R1 resection, after multidisciplinary discussion.", "III, C"),
    ("Adjuvant targeted therapy:", "osimertinib for 3 years (after chemotherapy as appropriate) for completely resected EGFR exon 19 deletion or L858R stage IB-IIIA; alectinib for 2 years for completely resected ALK-positive stage II-IIIA (T 4 cm or more).", "I, A"),
    ("Adjuvant immunotherapy:", "atezolizumab for 1 year after cisplatin-based chemotherapy for resected stage II-IIIA (T 5 cm or more) with PD-L1 TC 1% or more and no EGFR/ALK alteration; pembrolizumab for 1 year for resected stage II-IIIA without EGFR/ALK alteration, regardless of PD-L1.", "I, A"),
], PANASIA_SRC)

G_ESMO21_EARLY = G("after:Guidelines", "ESMO 2021 eUpdate: postoperative RT", [
    ("PORT, stage I-IIIA:", "PORT in completely resected early-stage I-IIIA NSCLC is not recommended.", "I, E"),
    ("PORT, stage III N2:", "PORT is not beneficial for patients with completely resected stage III N2 NSCLC (Lung ART: late grade 3-4 cardiopulmonary toxicity 10.8% vs 4.9%).", "I, E"),
    ("Residual disease:", "PORT should only be considered for residual microscopic or macroscopic disease; after R1 resection (positive margin, chest wall) PORT should be considered.", "IV, B"),
], ESMO21_SRC)

G_ASCO_LA = G("after:Practice_Guideline", "ASCO 2022 (stage III, with 2023 update): multimodality treatment", [
    ("Staging and MDT:", "mediastinal nodal status should be confirmed pathologically in curative-intent candidates, with endoscopic techniques first (Rec 1.3-1.5); multidisciplinary discussion should occur before any treatment plan (Rec 1.6).", "Moderate; strong"),
    ("Who is a surgical candidate:", "induction therapy followed by surgery may be offered if complete (R0) resection is deemed possible, N3 nodes are judged uninvolved and expected 90-day mortality is 5% or less (Rec 2.1); selected T4N0 tumours may be resected after MDT review (Rec 2.2).", "Moderate; weak"),
    ("Neoadjuvant therapy:", "patients with stage III NSCLC planned for resection should receive neoadjuvant chemoimmunotherapy, chemotherapy or concurrent chemoradiation (Rec 3.2, 2023).", "High; strong"),
    ("Superior sulcus:", "resectable superior sulcus tumours should receive neoadjuvant concurrent chemoradiation (Rec 3.3).", "Moderate; strong"),
    ("PORT:", "not routinely offered for completely resected N2 without extracapsular extension after platinum chemotherapy (Rec 4.3).", "Moderate; weak"),
], ASCO_SRC)

G_PANASIA_LA = G("after:Practice_Guideline", "ESMO 2025 as adapted by the Pan-Asian panel (2026): resectable stage III", [
    ("N2 disease:", "an experienced multidisciplinary team should decide resectability and selection for neoadjuvant or perioperative systemic therapy versus concurrent definitive chemoradiation.", "V, A"),
    ("Superior sulcus:", "neoadjuvant chemoradiation followed by surgery can be recommended for superior sulcus tumours (T3-4 N0-1) after MDT discussion.", "III, B"),
    ("Neoadjuvant/perioperative chemo-immunotherapy (stage II-III, EGFR/ALK wild type):", "neoadjuvant nivolumab-chemotherapy; neoadjuvant pembrolizumab-chemotherapy then adjuvant pembrolizumab; neoadjuvant durvalumab-chemotherapy then adjuvant durvalumab; neoadjuvant nivolumab-chemotherapy then adjuvant nivolumab; neoadjuvant tislelizumab-chemotherapy then adjuvant tislelizumab (each with its regulatory status).", "I, A"),
    ("PORT:", "after R0 resection PORT cannot be routinely recommended [I, D]; after R1 resection 60 Gy in 30 fractions may be recommended [III, C].", ""),
    ("Unresectable:", "concurrent chemoradiation for stage IIIA-C judged unresectable by an MDT (see " + LAU + ").", "I, A"),
], PANASIA_SRC)

# ======================================================================= pages

EARLY_TOP = HTML("top", (
    "<h4>What's new (NeoRO, December 2026)</h4><ul>"
    "<li><b>PORT:</b> a second modern randomised trial in pIIIA-N2 (PORT-C, 50 Gy, mostly IMRT) confirmed Lung ART: fewer locoregional recurrences, no DFS or overall survival gain; the 2016 Cochrane IPD update (11 trials) and a 2022 meta-analysis of the three modern trials are added.</li>"
    "<li><b>Extent of surgery:</b> JCOG0802/WJOG4607L (segmentectomy) and CALGB 140503 (sublobar resection) for peripheral tumours of 2 cm or less.</li>"
    "<li><b>Systemic context:</b> adjuvant osimertinib (ADAURA overall survival), alectinib (ALINA), atezolizumab (IMpower010, 5 years), pembrolizumab (PEARLS/KEYNOTE-091), and negative trials of adjuvant durvalumab (BR.31) and nivolumab (ANVIL). Preoperative chemotherapy and perioperative immunotherapy trials are on " + LAR + ".</li>"
    "<li><b>Guidelines:</b> ASCO 2022/2023, ESMO 2021 eUpdate and the Pan-Asian adaptation of the ESMO 2025 guideline (orange boxes at Guidelines).</li></ul>"))

LA_TOP = HTML("top", (
    "<h4>What's new (NeoRO, December 2026)</h4><ul>"
    "<li><b>Trimodality:</b> ESPATUE (surgery vs chemoradiation boost after induction chemoradiation) and a meta-analysis of randomised trials of surgery vs RT after induction; SAKK 16/00 and a meta-analysis on adding RT to induction chemotherapy.</li>"
    "<li><b>Preoperative chemotherapy:</b> the 2014 IPD meta-analysis (15 trials).</li>"
    "<li><b>Chemo-immunotherapy:</b> CheckMate 816 overall survival, KEYNOTE-671 overall survival, AEGEAN, CheckMate 77T, Neotorch, RATIONALE-315 and NADIM II.</li>"
    "<li><b>PORT for resected N2</b> (Lung ART, PORT-C and meta-analyses) is on " + ESO + ".</li>"
    "<li><b>Guidelines:</b> ASCO 2022/2023 and the Pan-Asian adaptation of the ESMO 2025 guideline.</li></ul>"))

LA_PORT = HTML("after:Surgery_+_Adjuvant_RT_+/-_Chemo", (
    "<p><b>NeoRO note:</b> the randomised evidence on modern PORT for completely resected pN2 disease (Lung ART, PORT-C, the 2016 Cochrane IPD update and a 2022 meta-analysis of modern trials) is summarised on "
    + ESO + " under Post-operative EBRT. In short: both modern trials reduced mediastinal or locoregional relapse without improving DFS or overall survival.</p>"))

write("NSCLC/Early_Stage_Operable",
      "Added PORT-C and Lung ART figures read at source, the 2016 Cochrane PORT IPD update and a 2022 meta-analysis of modern PORT, JCOG0802 and CALGB 140503 on sublobar resection, adjuvant ADAURA (overall survival), ALINA, IMpower010 (5 years), PEARLS/KEYNOTE-091, BR.31 and ANVIL, and ASCO, ESMO and Pan-Asian ESMO guideline boxes.",
      D, [
          EARLY_TOP,
          S("after:Meta-analysis_2", "Meta-analyses added by NeoRO", [COCHRANE16, WANG22]),
          S("after:Surgery_+/-_EBRT", "Modern randomised trials of PORT in pN2 (NeoRO)", [PORTC, LUNGART]),
          S("after:Sublobar_resection", "Randomised trials of sublobar resection (NeoRO)", [JCOG0802, CALGB140503],
            intro="Both trials enrolled peripheral tumours of 2 cm or less; JCOG0802 required a consolidation-to-tumour ratio over 0.5, CALGB 140503 required node-negative frozen sections. SABR for inoperable patients is on " + ESI + "."),
          S("after:Surgery_+/-_adjuvant_chemotherapy", "Adjuvant targeted therapy and immunotherapy: phase III trials (NeoRO)",
            [ADAURA, ALINA, IMPOWER010, PEARLS, BR31, ANVIL],
            intro="Brief summaries of the systemic trials that define current adjuvant treatment after resection. The 2014 IPD meta-analysis of preoperative chemotherapy and the neoadjuvant/perioperative chemo-immunotherapy trials are on " + LAR + "."),
          G_ASCO_EARLY, G_ESMO21_EARLY, G_PANASIA_EARLY,
      ])

write("NSCLC/Locally_Advanced_Resectable",
      "Added ESPATUE, SAKK 16/00 and meta-analyses on trimodality treatment, the 2014 IPD meta-analysis of preoperative chemotherapy, CheckMate 816 and KEYNOTE-671 overall survival, AEGEAN, CheckMate 77T, Neotorch, RATIONALE-315 and NADIM II, and ASCO and Pan-Asian ESMO guideline boxes.",
      D, [
          LA_TOP,
          S("after:Induction_Chemo/RT_+_Surgery_vs_Definitive_Chemo/XRT", "Surgery vs definitive chemoradiation after induction: further randomised evidence (NeoRO)", [ESPATUE, MCELNAY]),
          S("after:Induction_before_Surgery_vs_Surgery_alone", "Individual patient data meta-analysis (NeoRO)", [NSCLCMCG14]),
          S("after:Induction_Chemo_vs_Induction_Chemo-RT", "Adding RT to induction chemotherapy before surgery (NeoRO)", [SAKK1600, CHEN18]),
          S("after:Neoadjuvant_Chemotherapy_+/-_Neoadjuvant_Immunotherapy", "Neoadjuvant and perioperative chemo-immunotherapy: randomised trials (NeoRO)",
            [CM816, KN671, AEGEAN, CM77T, NEOTORCH, RAT315, NADIM2],
            intro="None of these trials included preoperative RT; patients with EGFR/ALK alterations were excluded or analysed separately in most. Adjuvant-only immunotherapy and targeted therapy trials are on " + ESO + "."),
          LA_PORT,
          G_ASCO_LA, G_PANASIA_LA,
      ])
