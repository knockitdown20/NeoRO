#!/usr/bin/env python3
"""NeoRO update files for the small cell lung cancer (SCLC) section of the Thorax chapter
(December 2026): the SCLC parent page, Overview, Limited stage, Extensive stage, PCI, Brain
metastases, Randomized (index), RTOG trials (reported since) and Review.

Adds phase III trials, meta-analyses and randomised phase II trials (tagged) that the wikibook
does not describe: thoracic RT dose and fractionation (CALGB 30610/RTOG 0538, Grønberg 2021,
TRISS/Yu, Qiu 2021, Chinese hypofractionation phase III), timing (IPD meta-analysis, Korean
phase III), immunotherapy with chemoradiotherapy (ADRIATIC, NRG LU005), extensive-stage thoracic
RT in the chemo-immunotherapy era (RTOG 0937, Rathod meta-analysis, TREASURE, TRIPLEX),
first-line chemo-immunotherapy (IMpower133, CASPIAN), PCI vs MRI surveillance (Takahashi,
MAVERICK, meta-analyses), hippocampal-avoidance PCI (Belderbos, PREMER, NRG CC003),
SRS vs WBRT for SCLC brain metastases (ENCEPHALON), and guidelines (ASTRO 2020, ASCO 2021
endorsement, ESMO 2021, ASCO-Ontario Health 2023, ESTRO-ACROP 2020).

Numbers were read at the sources linked in each entry's "Read at" line during the
December 2026 research session (notes: /home/claude/notes/thorax_sclc.md).
Run: cd scripts && python3 gen_thorax_sclc.py
"""
from neoro_lib import E, S, G, HTML, write, write_page, pm, doi, a, wiki

D = "2026-12-23"

LS = wiki("SCLC/Limited_Stage", "Limited stage")
ES = wiki("SCLC/Extensive_Stage", "Extensive stage")
PCI = wiki("SCLC/PCI", "PCI")
BM = wiki("SCLC/Brain_Metastases", "Brain metastases")
OV = wiki("SCLC/Overview", "Overview")
RND = wiki("SCLC/Randomized", "Randomized evidence")
RTOG = wiki("SCLC/RTOG_Lung", "RTOG SCLC protocols")
REV = wiki("SCLC/Review", "Review")
PALL_BM = wiki("Palliation/Brain_Metastases", "Brain metastases (palliation chapter)")
SVC = wiki("Palliation/SVC_Syndrome", "SVC syndrome")

# ====================================================================== LIMITED STAGE: dose

CALGB30610 = E("CALGB 30610 (Alliance) / RTOG 0538 (USA)", "45 Gy in 30 twice-daily fractions vs 70 Gy in 35 once-daily fractions (vs 61.2 Gy concomitant boost, arm dropped), with platinum-etoposide, limited-stage SCLC", [
    "Phase III, March 2008-December 2019; 731 randomised. Stage 1 randomised 1:1:1 to 45 Gy BID (1.5 Gy twice daily over 3 weeks), 70 Gy QD (2 Gy daily over 7 weeks) or 61.2 Gy concomitant boost; the 61.2 Gy arm was dropped in March 2013 after a planned interim toxicity analysis. Four cycles of cisplatin or carboplatin with etoposide. Analysis population 638 (313 BID, 325 QD). Primary endpoint: overall survival (intention to treat).",
    "Bogart J, Wang X, Masters G, et al. High-dose once-daily thoracic radiotherapy in limited-stage small-cell lung cancer: CALGB 30610 (Alliance)/RTOG 0538. J Clin Oncol 2023;41(13):2394-2402. "
    + doi("10.1200/JCO.22.01359") + ", " + pm(36623230) + ".",
    ("Outcomes (median follow-up 4.7 years):", [
        "Median overall survival 28.5 months (95% CI 25.4-34.5) with 45 Gy BID vs 30.1 months (24.4-37.2) with 70 Gy QD; HR for death 0.94 (95% CI 0.76-1.17), p=0.594.",
        "2-year overall survival 58% vs 57%; 5-year 29% vs 33% in the text (32% for QD in the abstract).",
        "Progression-free survival similar (p=0.70). Complete response 27.8% vs 31.1%.",
    ]),
    "Toxicity: grade 3 or worse oesophageal toxicity 16% (BID) vs 17.5% (QD); grade 3 dyspnoea 4% vs 7%; grade 5 adverse events 4 (BID) vs 11 (QD).",
    "Conclusion: 70 Gy once daily did not improve survival over 45 Gy twice daily; the authors state that 45 Gy twice daily remains the standard of care.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10150922/")])

GRONBERG21 = E("Norway, Denmark and Sweden (Grønberg 2021)", "60 Gy in 40 vs 45 Gy in 30 twice-daily fractions, limited-stage SCLC", [
    "Open-label randomised phase II in Norway, Denmark and Sweden, July 2014-June 2018; 170 randomised (60 Gy: 89; 45 Gy: 81). Four cycles of cisplatin or carboplatin with etoposide; twice-daily thoracic RT (10 fractions per week) starting 20-28 days after the first chemotherapy course. Primary endpoint: 2-year overall survival.",
    "Grønberg BH, Killingberg KT, Fløtten Ø, et al. High-dose versus standard-dose twice-daily thoracic radiotherapy for patients with limited stage small-cell lung cancer: an open-label, randomised, phase 2 trial. Lancet Oncol 2021;22(3):321-331. "
    + doi("10.1016/S1470-2045(20)30742-7") + ".",
    ("Outcomes (median follow-up 49 months):", [
        "2-year overall survival 74.2% (60 Gy) vs 48.1% (45 Gy); odds ratio 3.09 (95% CI 1.62-5.89), p=0.0005.",
        "Median overall survival 37.2 vs 22.6 months; HR 0.61 (95% CI 0.41-0.90), p=0.012.",
    ]),
    "Toxicity: grade 3-4 oesophagitis 21% vs 18% (p=0.83); grade 3-4 neutropenia 81% in both arms; three treatment-related deaths in each arm (60 Gy: neutropenic fever, aortic dissection, pneumonitis).",
    "Conclusion: 60 Gy twice daily gave a substantial survival improvement over 45 Gy without more toxicity and was proposed as an alternative to existing schedules.",
], read=[("report (ASCO Post)", "https://www.ascopost.com/articles/2021/03-march/high-vs-standard-dose-thoracic-radiotherapy-for-limited-stage-small-cell-lung-cancer/"),
         ("citation (EM-Consulte)", "https://em-consulte.com/article/1430891/high-dose-versus-standard-dose-twice-daily-thoraci")],
   tags=["Randomised phase II", "Journal report read; paper not read"])

TRISS = E("TRISS (China, 16 hospitals; NCT03214003; Yu 2024)", "54 Gy simultaneous integrated boost vs 45 Gy, both in 30 twice-daily fractions, limited-stage SCLC", [
    "Multicentre open-label phase III, June 2017-April 2021; 224 randomised (54 Gy: 108; 45 Gy: 116), age 18-70, ECOG 0-1. VMAT, both arms twice daily over 3 weeks, starting 0-42 days after the first chemotherapy course. Primary endpoint: overall survival. The data safety monitoring board stopped the trial on 30 April 2021 for sufficient clinical benefit.",
    "Yu J, Jiang L, Zhao L, et al. High-dose hyperfractionated simultaneous integrated boost radiotherapy versus standard-dose radiotherapy for limited-stage small-cell lung cancer in China: a multicentre, open-label, randomised, phase 3 trial. Lancet Respir Med 2024;12:799-809. "
    + doi("10.1016/S2213-2600(24)00189-9") + ". A correction to this article has been published.",
    ("Outcomes (median follow-up 46 months):", [
        "Median overall survival 60.7 months (95% CI 49.2-62.0) with 54 Gy vs 39.5 months (27.5-51.4) with 45 Gy; HR 0.55 (95% CI 0.37-0.72), p=0.003. 2-year overall survival 76% vs 54% (news report).",
        "Progression-free survival 30.5 vs 16.7 months, HR 0.70 (0.49-0.99), p=0.044; local progression-free survival not reached vs 40.6 months, HR 0.51 (0.33-0.78) (news report).",
    ]),
    "Toxicity: grade 3-4 oesophagitis 13% vs 12% (p=0.84); grade 3-4 pneumonitis 5% vs 6% (p=0.663); one treatment-related death (myocardial infarction) with 54 Gy.",
    "Conclusion: 54 Gy improved overall survival without more toxicity and without prolonging overall treatment time.",
], read=[("abstract (INCa Nota Bene)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-614/tra205/high-dose-hyperfractionated-simultaneous-integrated-boost-radiotherapy-versus-standard-dose-radiotherapy-for-limited-stage-small-cell-lung-cancer-i"),
         ("report (CancerNetwork)", "https://www.cancernetwork.com/view/high-dose-radiotherapy-boosts-survival-without-toxicity-increase-in-ls-sclc")],
   tags=["Abstract only", "Closed early for benefit"])

QIU21 = E("China, multicentre (Qiu 2021; NCT02337712)", "65 Gy in 26 once-daily fractions vs 45 Gy in 30 twice-daily fractions, with etoposide-cisplatin, limited-stage SCLC", [
    "Multicentre randomised phase II; 182 analysed (BID: 94; QD: 88). Primary endpoint: progression-free survival.",
    "A multicenter, phase II, randomized trial comparing moderately hypofractionated once-daily with twice-daily thoracic radiation concurrent with etoposide-cisplatin in limited-stage small cell lung cancer. Int J Radiat Oncol Biol Phys 2021;111(2):424-435. "
    + doi("10.1016/j.ijrobp.2021.05.003") + ", " + pm(33992717) + ".",
    ("Outcomes (median follow-up 24.3 months):", [
        "Median progression-free survival 13.4 months (BID) vs 17.2 months (QD), p=0.031; 2-year 28.4% vs 42.3%.",
        "Estimated median overall survival 33.6 vs 39.3 months, p=0.137. Median locoregional progression-free survival 23.9 months vs not reached, p=0.017.",
    ]),
    "Toxicity: grade 3 or worse acute lymphopenia higher with once-daily RT (71.7% vs 40.2%, p<0.001); grade 3 or worse oesophagitis 17.4% (QD) vs 15.3% (BID) and pneumonitis 3.3% vs 2.4%; treatment-related deaths 2.2% vs 1.2%.",
    "Conclusion: once-daily 65 Gy in 26 fractions improved progression-free survival with similar toxicity; the authors call for a phase III trial.",
], read=[("abstract (PubMed mirror)", "https://api-pubmed-ncbi.laibokeji.com/33992717"),
         ("review (Cancers 2024)", "https://mdpi.com/2072-6694/16/10/1908")],
   tags=["Randomised phase II", "Abstract only"])

BI_HYPO = E("China, 16 hospitals (Bi, WCLC 2025)", "45 Gy in 15 vs 60 Gy in 30 once-daily fractions, limited-stage SCLC", [
    "Multicentre open-label phase III; 530 randomised. Intensity-modulated RT in both arms, starting no later than the third chemotherapy cycle. The final analysis was performed before the planned 324 deaths because of changes in the treatment landscape. Presented by Nan Bi (National Cancer Center of China) at the IASLC 2025 World Conference on Lung Cancer, abstract PL03.07; no journal publication found.",
    ("Outcomes (median follow-up 43.4 months; 45 Gy/15 vs 60 Gy/30):", [
        "Median overall survival 40.2 vs 47.9 months; HR 1.04 (95% CI 0.81-1.33). 2-year 68.9% vs 68.0%; 5-year 42.4% vs 43.9%.",
        "Median progression-free survival 16.5 vs 18.0 months; HR 1.06 (95% CI 0.86-1.32), p=0.75.",
    ]),
    "Toxicity: acute grade 3 or worse treatment-related adverse events 48.7% vs 67.7% (p<0.001), mainly haematological; grade 2 or worse lymphopenia during concurrent chemotherapy 60.5% vs 88.8% (p<0.001); late adverse events no different.",
    "Conclusion (presenters): survival was similar with a more favourable acute safety profile, supporting hypofractionated RT.",
], read=[("congress report (ASCO Post)", "https://ascopost.com/articles/2025/09-september/hypofractionated-vs-conventional-radiotherapy-in-phase-iii-trial-for-ls-sclc/")],
   tags=["Congress report only"])

# ====================================================================== LIMITED STAGE: timing

IPD_TIMING = E("IPD meta-analysis (De Ruysscher 2016)", "earlier or shorter vs later or longer thoracic RT with chemotherapy, limited-stage SCLC", [
    "Individual patient data meta-analysis: 12 randomised trials eligible (2668 patients), 9 analysed (2305 patients); median follow-up 10 years.",
    "De Ruysscher D, Lueza B, Le Péchoux C, et al. Impact of thoracic radiotherapy timing in limited-stage small-cell lung cancer: usefulness of the individual patient data meta-analysis. Ann Oncol 2016;27(10):1818-1828. "
    + doi("10.1093/annonc/mdw263") + ", " + pm(27436850) + ".",
    ("Outcomes:", [
        "All trials: overall survival HR 0.99 (95% CI 0.91-1.08), p=0.78, with heterogeneity (I2 63%).",
        "Trials with similar chemotherapy compliance in both arms: HR 0.79 (0.69-0.91) in favour of earlier or shorter RT; 5-year overall survival +7.7% (95% CI 2.6-12.8%).",
        "Trials with different compliance: HR 1.19 (1.05-1.34) in favour of later or longer RT; 5-year -2.2% (-5.8 to 1.4%). Interaction p<0.0001.",
    ]),
    "Toxicity (earlier or shorter RT): severe acute oesophagitis OR 1.93 (1.45-2.56), neutropenia OR 1.54 (1.19-2.00), cardiac OR 3.12 (1.46-6.68).",
    "Conclusion: earlier or shorter thoracic RT improves 5-year overall survival when the planned chemotherapy can be delivered, at the cost of more acute toxicity.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5035783/")], tags=["Meta-analysis"])

KOREA_TIMING = E("Korea (2013)", "thoracic RT with the first vs the third cycle of etoposide-cisplatin, limited-stage SCLC", [
    "Randomised phase III; 222 patients. Four cycles of etoposide-cisplatin every 21 days; thoracic RT concurrent with cycle 1 (early) or cycle 3 (late). Primary endpoint: complete response rate (non-inferiority).",
    "Phase III trial of concurrent thoracic radiotherapy with either first- or third-cycle chemotherapy for limited-disease small-cell lung cancer. Ann Oncol 2013;24(8):2088-2092. " + pm(23592701) + ".",
    ("Outcomes (early vs late):", [
        "Complete response 36.0% vs 38.0%.",
        "Median overall survival 24.1 vs 26.8 months (HR 0.93, 95% CI 0.67-1.29); median progression-free survival 12.4 vs 11.2 months (HR 1.09, 0.80-1.48).",
    ]),
    "Toxicity: neutropenic fever 21.6% vs 10.2% (p=0.02).",
    "Conclusion: late thoracic RT appeared non-inferior to early RT for complete response, with less neutropenic fever.",
], read=[("abstract (BVS/MEDLINE)", "https://pesquisa.bvsalud.org/bvsecuador/resource/es/mdl-23592701")], tags=["Abstract only"])

# ====================================================================== LIMITED STAGE: immunotherapy

ADRIATIC = E("ADRIATIC (international; NCT03703297)", "consolidation durvalumab vs placebo (vs durvalumab-tremelimumab) after concurrent chemoradiotherapy, limited-stage SCLC", [
    "Double-blind placebo-controlled phase III; 730 randomised (durvalumab 264, durvalumab-tremelimumab 200, placebo 266). Limited-stage SCLC without progression after concurrent platinum-etoposide chemoradiotherapy (once- or twice-daily RT), WHO PS 0-1; PCI permitted (stratification factor). Durvalumab 1500 mg every 4 weeks for up to 24 months; tremelimumab 75 mg for four doses. Dual primary endpoints: overall and progression-free survival (durvalumab vs placebo).",
    "Cheng Y, Spigel DR, Cho BC, et al. Durvalumab after chemoradiotherapy in limited-stage small-cell lung cancer. N Engl J Med 2024. " + doi("10.1056/NEJMoa2404873") + ".",
    ("Outcomes, durvalumab vs placebo (data cut-off 15 January 2024):", [
        "Median overall survival 55.9 months (95% CI 37.3-not reached) vs 33.4 months (25.5-39.9); HR 0.73 (98.321% CI 0.54-0.98), p=0.01.",
        "Median progression-free survival 16.6 months (10.2-28.2) vs 9.2 months (7.4-12.9); HR 0.76 (97.195% CI 0.59-0.98), p=0.02.",
        "ESMO 2024 subgroup report (median follow-up 37.2 months): 3-year overall survival 62.1% vs 56.5% with PCI and 50.2% vs 37.3% without PCI.",
    ]),
    "Toxicity: grade 3-4 adverse events 24.4% vs 24.2%; discontinuation for adverse events 16.4% vs 10.6%; deaths from adverse events 2.7% vs 1.9%; grade 3-4 pneumonitis or radiation pneumonitis 3.1% vs 2.6%.",
    "Conclusion: consolidation durvalumab significantly prolonged overall and progression-free survival. The durvalumab-tremelimumab comparison was not reported here.",
], read=[("abstract (INCa Nota Bene)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-617/durvalumab-after-chemoradiotherapy-in-limited-stage-small-cell-lung-cancer"),
         ("ESMO 2024 report (ASCO Post)", "https://ascopost.com/articles/2024/10-october/adriatic-trial-durvalumab-consolidation-extends-survival-in-limited-stage-small-cell-lung-cancer/")],
   tags=["Abstract only"])

LU005 = E("NRG Oncology/Alliance LU005 (USA; NCT03811002)", "chemoradiotherapy with or without concurrent and adjuvant atezolizumab, limited-stage SCLC", [
    "Phase III, 218 sites, May 2019-December 2023; 544 randomised (chemoradiotherapy alone 270; with atezolizumab 274). Platinum-etoposide with 45 Gy twice daily or 66 Gy once daily (stratified; 47.2% twice daily); atezolizumab 1200 mg every 3 weeks for up to 1 year. PCI recommended but not required (45% received it). Primary endpoint: overall survival.",
    "Higgins KA, Hu C, Ross HJ, et al. Chemoradiation ± atezolizumab in limited-stage small cell lung cancer: results of NRG Oncology/Alliance LU005. J Clin Oncol 2026;44(8):630-640. "
    + doi("10.1200/JCO-25-01569") + ", " + pm(41529214) + ".",
    ("Outcomes (median follow-up 23.8 months; 32.4 months in survivors), chemoradiotherapy alone vs with atezolizumab:", [
        "Median overall survival 36.1 months (95% CI 28.1-42.5) vs 31.1 months (28.5-44.7); HR 1.03 (0.80-1.32), p=0.58. 2-year 63.0% vs 59.2%; 3-year 50.5% vs 45.8%.",
        "Median progression-free survival 11.4 vs 12.1 months; HR 0.98 (0.79-1.22), p=0.87.",
    ]),
    "Toxicity: grade 3-4 immune-mediated adverse events 6.6% vs 17.8%; grade 3 or worse pneumonitis 3.1% vs 6.1%; grade 3 or worse oesophagitis 7.0% vs 10.6%; grade 5 immune-related events 0% vs 1.5% (four deaths).",
    "Conclusion: concurrent and adjuvant atezolizumab did not improve survival. A patient-reported outcome analysis (J Thorac Oncol 2026) found a more favourable quality-of-life course with twice-daily RT, which was not randomised.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12874332/"),
         ("PRO analysis release (EurekAlert)", "https://www.eurekalert.org/news-releases/1141567")])

# ====================================================================== EXTENSIVE STAGE

RTOG0937 = E("NRG Oncology RTOG 0937 (USA)", "PCI alone vs PCI with consolidative RT to the thorax and extracranial metastases, extensive-stage SCLC with 1-4 extracranial metastases", [
    "Randomised phase II; 97 randomised, 86 eligible (PCI 42; PCI plus consolidation 44). PCI 25 Gy in 10 fractions; consolidation 45 Gy in 15 fractions to the thorax and residual metastases. Primary endpoint: 1-year overall survival. Closed before the target of 154 patients when a planned interim analysis crossed the futility boundary.",
    "Gore EM, Hu C, Sun AY, et al. Randomized phase II study comparing prophylactic cranial irradiation alone to prophylactic cranial irradiation and consolidative extracranial irradiation for extensive-disease small cell lung cancer (ED SCLC): NRG Oncology RTOG 0937. J Thorac Oncol 2017;12(10):1561-1570. "
    + doi("10.1016/j.jtho.2017.06.015") + ", " + pm(28648948) + ".",
    ("Outcomes:", [
        "1-year overall survival 60.1% (PCI) vs 50.8% (PCI plus consolidation), p=0.21.",
        "Time to progression favoured consolidation: HR 0.53 (95% CI 0.32-0.87), p=0.01.",
    ]),
    "Toxicity: grade 3 or worse 9.5% vs 25%; one fatal pneumonitis with consolidation.",
    "Conclusion: consolidative RT delayed progression but did not improve 1-year overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5610652/")], tags=["Randomised phase II", "Closed early for futility"])

RATHOD = E("Meta-analysis (Rathod 2019)", "consolidation thoracic RT vs none after chemotherapy, extensive-stage SCLC", [
    "Systematic review and meta-analysis of 3 RCTs, 690 patients.",
    "Rathod S, Jeremic B, Dubey A, et al. Role of thoracic consolidation radiation in extensive stage small cell lung cancer: a systematic review and meta-analysis of randomised controlled trials. Eur J Cancer 2019;110:110-119. " + pm(30785014) + ".",
    ("Outcomes:", [
        "Progression-free survival HR 0.72 (95% CI 0.61-0.83), p<0.0001, I2 0%.",
        "Overall survival HR 0.88 (0.66-1.18), p=0.36, I2 52%.",
        "Thoracic progression as first site of failure: RR 0.52 (0.44-0.61), p<0.001.",
    ]),
    "Conclusion: consolidation thoracic RT improves progression-free survival and reduces thoracic failure, without a significant overall survival benefit.",
], read=[("abstract (BVS/MEDLINE)", "https://pesquisa.bvsalud.org/perinatal/resource/es/mdl-30785014")], tags=["Meta-analysis", "Abstract only"])

TREASURE = E("TREASURE (AIO-TRK-0320; Germany and Austria)", "maintenance atezolizumab with or without consolidative thoracic RT 30 Gy in 10 fractions, extensive-stage SCLC", [
    "Randomised open-label phase II, September 2020-August 2022; 68 randomised (31 with RT, 33 without) of 96 screened. At least stable disease after induction carboplatin, etoposide and atezolizumab. Primary endpoint: overall survival. Recruitment was halted early for safety concerns, so the analyses are exploratory.",
    "Bozorgmehr F, Chung I, Behnisch R, et al. Consolidative thoracic radiotherapy with atezolizumab maintenance in extensive-stage small cell lung cancer: the phase 2 TREASURE randomized clinical trial (AIO-TRK-0320). JAMA Oncol 2026;12(9):965-972. "
    + doi("10.1001/jamaoncol.2026.2330") + ".",
    ("Outcomes (thoracic RT vs none):", [
        "Median overall survival 6.7 months (95% CI 5.1-9.0) vs 13.4 months (10.7-17.5); HR 1.55 (0.90-2.69), p=0.34.",
        "Median progression-free survival 2.4 vs 2.6 months; HR 0.92 (0.54-1.55), p=0.85.",
    ]),
    "Toxicity: serious adverse events 61.3% vs 18.2% (p<0.001), mainly infections and respiratory disorders; fatal outcomes 6 (19.4%) vs 1 (3.0%), p=0.04; grade 3 or worse treatment-related adverse events 26% with RT. Radiation-induced lymphocyte depletion was proposed as a contributor.",
    "Conclusion: adding consolidative thoracic RT to atezolizumab maintenance increased toxicity without improving survival and cannot currently be recommended outside trials for unselected patients.",
], read=[("journal page (JAMA Oncology)", "https://jamanetwork.com/journals/jamaoncology/fullarticle/2851483"),
         ("report (ASCO Post)", "https://ascopost.com/articles/2026/07-july/can-consolidative-thoracic-radiotherapy-improve-outcomes-during-immunotherapy-maintenance-in-extensive-stage-sclc/")],
   tags=["Randomised phase II", "Closed early for safety"])

TRIPLEX = E("TRIPLEX (Norway-led, 20 European hospitals; NCT05223647)", "carboplatin-etoposide-durvalumab with or without early thoracic RT 30 Gy in 10 fractions, extensive-stage SCLC", [
    "Randomised phase III, January 2022-September 2025; 228 of 302 planned (thoracic RT 115, control 113), stopped early on the data and safety monitoring committee's advice. ECOG 0-1. Four cycles of carboplatin AUC5, etoposide and durvalumab 1500 mg, then durvalumab maintenance; thoracic RT started 21-28 days after the first infusion. Primary endpoint: overall survival. Presented by Bjørn Henning Grønberg at ASCO 2026 (abstract LBA8005); no journal publication found.",
    ("Outcomes (thoracic RT vs none):", [
        "Median overall survival 10.0 vs 11.8 months; HR 1.14 (95% CI 0.84-1.56), p=0.40. A second report gives 10.0 vs 11.1 months, HR 1.12 (0.82-1.54).",
        "Median progression-free survival 5.1 vs 5.0 months; HR 1.10 (0.84-1.45), p=0.49.",
    ]),
    "Toxicity: any adverse event 87.8% vs 69.9% (p=0.007); oesophagitis 47.8% with RT; grade 5 adverse events 14.7% vs 3.5% (p=0.014); non-SCLC deaths 14.8% vs 3.5% (p=0.003), 9.6% vs 3.5% (p=0.067) excluding deaths before the scheduled start of RT.",
    "Conclusion (presenters): early thoracic RT added to chemo-immunotherapy did not improve outcomes and increased fatal adverse events.",
], read=[("congress report (Targeted Oncology)", "https://www.targetedonc.com/view/adding-thoracic-radiotherapy-to-chemo-immunotherapy-fails-in-sclc"),
         ("congress report (OncoDaily)", "https://oncodaily.com/radiotherapy/thoracic-radiotherapy-sclc")],
   tags=["Congress report only", "Closed early"])

IMPOWER133 = E("IMpower133 (international)", "atezolizumab vs placebo with carboplatin-etoposide, first-line extensive-stage SCLC", [
    "Double-blind phase III; 403 randomised (201 vs 202); four 21-day induction cycles then maintenance atezolizumab or placebo. Original report: Horn L et al., N Engl J Med 2018.",
    "Updated overall survival analysis: Liu SV, Reck M, Mansfield AS, et al. J Clin Oncol 2021;39(6):619-630. "
    + doi("10.1200/JCO.20.01055") + ", " + pm(33439693) + ".",
    "Outcomes (median follow-up 22.9 months): median overall survival 12.3 vs 10.3 months, HR 0.76 (95% CI 0.60-0.95), descriptive p=0.0154; 18-month overall survival 34.0% vs 21.0%; median progression-free survival 5.2 vs 4.3 months, HR 0.77 (0.63-0.95). 22 patients per arm received PCI.",
    "Conclusion: atezolizumab with carboplatin-etoposide continued to improve overall survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8078320/")])

CASPIAN = E("CASPIAN (international)", "durvalumab (with or without tremelimumab) plus platinum-etoposide vs platinum-etoposide, first-line extensive-stage SCLC", [
    "Open-label phase III; 805 randomised 1:1:1 (durvalumab plus etoposide-platinum 268; etoposide-platinum alone 269). Planned consolidation thoracic RT was an exclusion criterion; PCI was optional in the chemotherapy-alone arm only.",
    "Paz-Ares L, et al. Lancet 2019;394(10212):1929-1939. " + doi("10.1016/S0140-6736(19)32222-6") + ", " + pm(31590988)
    + ". Updated: Goldman JW, et al. Lancet Oncol 2021;22(1):51-65. " + doi("10.1016/S1470-2045(20)30539-8") + ", " + pm(33285097) + ".",
    "Outcomes (durvalumab plus chemotherapy vs chemotherapy): interim median overall survival 13.0 vs 10.3 months, HR 0.73 (95% CI 0.59-0.91), p=0.0047; updated (median follow-up 25.1 months) 12.9 vs 10.5 months, HR 0.75 (0.62-0.91), nominal p=0.0032; 24-month overall survival 22.2% vs 14.4%. Grade 3 or worse adverse events 65% in both groups.",
], read=[("review with the trial figures (Al-Salama 2021, PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8648650/")],
   tags=["Figures from a review; papers not read"])

# ====================================================================== PCI

TAKAHASHI = E("Japan, 47 institutions (Takahashi 2017)", "PCI 25 Gy in 10 fractions vs observation with MRI surveillance, extensive-stage SCLC responding to chemotherapy with no brain metastases on MRI", [
    "Randomised open-label phase III, April 2009-July 2013; 224 randomised (PCI 113, observation 111). Brain MRI every 3 months to 12 months, then at 18 and 24 months, in both arms. Primary endpoint: overall survival. Stopped for futility at the planned interim analysis of the first 163 patients (Bayesian predictive probability of PCI superiority 0.011%).",
    "Takahashi T, Yamanaka T, Seto T, et al. Prophylactic cranial irradiation versus observation in patients with extensive-disease small-cell lung cancer: a multicentre, randomised, open-label, phase 3 trial. Lancet Oncol 2017;18(5):663-671. "
    + doi("10.1016/S1470-2045(17)30230-9") + ".",
    "Outcomes: median overall survival 11.6 months (95% CI 9.5-13.3) with PCI vs 13.7 months (10.2-16.4) with observation; HR 1.27 (0.96-1.68), p=0.094.",
    "Toxicity at 3 months, grade 3 or worse: anorexia 6/106 vs 2/111, malaise 3% vs under 1%, lower-limb weakness under 1% vs 5%; no treatment-related deaths.",
    "Conclusion: PCI did not prolong overall survival and is not essential for patients with any response to initial chemotherapy and no brain metastases on MRI, provided MRI follow-up is done.",
], read=[("abstract (INCa Nota Bene)", "https://www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-336/tra301/prophylactic-cranial-irradiation-versus-observation-in-patients-with-extensive-disease-small-cell-lung-cancer-a-multicentre-randomised-open-labe"),
         ("citation (EM-Consulte)", "https://www.em-consulte.com/article/1124818/prophylactic-cranial-irradiation-versus-observatio")],
   tags=["Abstract only", "Closed early for futility"])

MAVERICK = E("SWOG S1827 MAVERICK (international; NCT04155034)", "MRI surveillance alone vs MRI surveillance plus PCI 25 Gy in 10 fractions, limited- or extensive-stage SCLC without brain metastases after initial therapy", [
    "Randomised phase III, January 2020-December 2025; 304 patients (68% limited stage). MRI and cognitive testing every 3 months in year 1 and every 6 months in year 2; 77% of PCI patients received hippocampal-avoidance PCI. Primary endpoint: cognitive failure-free survival (failure on any of HVLT-R, COWAT or Trail Making Test, or death). Overall survival is assessed for non-inferiority (margin HR 1.25; final analysis at 190 deaths pending). Presented at the IASLC 2026 World Conference on Lung Cancer (Rusthoven, PL02.01) and ASTRO 2026 (Brown, LBA-03); no journal publication found.",
    ("Outcomes (median follow-up 22 months), MRI alone vs MRI plus PCI:", [
        "Cognitive failure-free survival HR 0.60 (90% CI 0.46-0.78), p=0.001; protocol-defined cognitive failure subdistribution HR 0.62 (0.48-0.79). Benefit similar in limited and extensive stage and with or without immunotherapy.",
        "Overall survival, interim analysis at 128 of 190 deaths: HR 0.90 (90% CI 0.67-1.20), upper bound below the non-inferiority margin.",
        "Brain metastasis-free survival HR 1.25 (90% CI 0.95-1.66), not significant.",
    ]),
    "Toxicity: grade 3-5 adverse events 0.8% vs 7.9% (p=0.004); one grade 5 encephalopathy with PCI.",
    "Conclusion (presenters): the results support MRI surveillance alone as the standard of care; final survival data are awaited.",
], read=[("congress report (ASCO Post)", "https://ascopost.com/articles/2026/09-september/maverick-trial-supports-brain-mri-surveillance-alone-as-standard-of-care-for-sclc/"),
         ("ASTRO 2026 daily news (LBA-03)", "https://www.astro.org/meetings-and-education/micro-sites/2026/annual-meeting/daily-news/monday/abstract-lba-03")],
   tags=["Congress report only", "Early results only"])

GAEBE = E("Meta-analysis (Gaebe 2024)", "PCI vs no PCI in SCLC, all study types, with an MRI-staged subgroup", [
    "Systematic review and meta-analysis of 223 studies (13 RCTs; mostly retrospective cohorts), 73,777 patients.",
    "Gaebe K, Erickson AW, Li AY, et al. Re-examining prophylactic cranial irradiation in small cell lung cancer: a systematic review and meta-analysis. eClinicalMedicine 2024;67:102396. "
    + doi("10.1016/j.eclinm.2023.102396") + ", " + pm(38261885) + ".",
    ("Outcomes:", [
        "Overall survival HR 0.59 (95% CI 0.55-0.63) across 109 studies; limited stage HR 0.60 (0.55-0.65); extensive stage HR 0.59 (0.51-0.70).",
        "Studies in which MRI excluded brain metastases (9 studies, 1384 patients, one RCT): HR 0.74 (0.52-1.05), p=0.08.",
        "Brain metastases RR 0.45 (0.39-0.52); in MRI-staged studies RR 0.51 (0.28-0.99).",
    ]),
    "Conclusion: PCI was associated with longer survival overall but not when MRI confirmed the absence of brain metastases; the authors suggest the benefit may be therapeutic rather than prophylactic and call for prospective trials.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10796984/")], tags=["Meta-analysis", "Mostly non-randomised studies"])

WANG23 = E("Meta-analysis (Wang 2023)", "PCI vs no PCI, extensive-stage SCLC, randomised trials only", [
    "Meta-analysis of 15 RCTs, 1623 patients.",
    "Wang Z, Chen L, Sun L, et al. Prophylactic cranial irradiation for extensive stage small cell lung cancer: a meta-analysis of randomized controlled trials. Front Oncol 2023;13:1086290. "
    + doi("10.3389/fonc.2023.1086290") + ", " + pm(37265787) + ".",
    "Outcomes: overall survival HR 0.87 (95% CI 0.70-1.08), p=0.417; brain metastases RR 0.57 (0.45-0.74), p<0.001 (11 trials); more adverse events with PCI.",
    "Conclusion: PCI reduces brain metastases in extensive-stage SCLC without a significant overall survival effect.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10229841/")], tags=["Meta-analysis"])

BELDERBOS = E("Netherlands and Belgium (Belderbos 2021; NCT01780675)", "PCI vs hippocampus-avoidance PCI, 25 Gy in 10 fractions, SCLC", [
    "Multicentre randomised phase III; 168 patients (84 per arm). Primary endpoint: decline of 5 points or more on HVLT-R total recall at 4 months.",
    "Belderbos JSA, De Ruysscher DKM, De Jaeger K, et al. Phase 3 randomized trial of prophylactic cranial irradiation with or without hippocampus avoidance in SCLC (NCT01780675). J Thorac Oncol 2021;16(5):840-849. "
    + doi("10.1016/j.jtho.2020.12.024") + ".",
    ("Outcomes (hippocampus avoidance vs standard PCI):", [
        "HVLT-R total recall decline at 4 months 28% vs 29% (p=1.000).",
        "2-year cumulative incidence of brain metastases 16% vs 20% (HR 0.83, p=0.60).",
        "Median overall survival 18.5 vs 19.9 months (HR 0.93, p=0.70 in the text; the abstract gives p=0.43).",
    ]),
    "Conclusion: hippocampus avoidance did not reduce cognitive decline and did not increase brain metastases; the authors did not recommend it outside trials.",
], read=[("full text (CORE PDF)", "https://core.ac.uk/download/519048127.pdf")])

PREMER = E("PREMER (Spain, GICOR-GOECP-SEOR; NCT02397733)", "PCI vs hippocampal-avoidance PCI, 25 Gy in 10 fractions, SCLC", [
    "Randomised phase III, 13 institutions; 150 randomised (75 per arm), 137 evaluable. Primary endpoint: decline in delayed free recall on the Free and Cued Selective Reminding Test (FCSRT) at 3 months.",
    "Rodríguez de Dios N, Couñago F, Murcia-Mejía M, et al. Randomized phase III trial of prophylactic cranial irradiation with or without hippocampal avoidance for small-cell lung cancer (PREMER): a GICOR-GOECP-SEOR study. J Clin Oncol 2021;39(28):3118-3127. "
    + doi("10.1200/JCO.21.00639") + ".",
    ("Outcomes (hippocampal avoidance vs standard PCI):", [
        "Delayed free recall decline at 3 months 5.8% vs 23.5%; OR 5.0 (95% CI 1.57-15.86), p=0.003. Total recall decline at 24 months 14.2% vs 47.6% (commentary).",
        "2-year incidence of brain metastases 22.8% vs 17.7% (p=0.43).",
        "Median overall survival 23.4 vs 24.9 months (p=0.556).",
    ]),
    "Conclusion: sparing the hippocampus better preserved cognitive function, with no difference in brain failure, survival or quality of life.",
], read=[("report (ASCO Post)", "https://ascopost.com/articles/2021/08-august/does-sparing-the-hippocampus-during-prophylactic-cranial-irradiation-for-sclc-help-to-preserve-cognitive-function/"),
         ("commentary (Strahlenther Onkol 2022)", "https://link.springer.com/content/pdf/10.1007/s00066-021-01899-7.pdf")],
   tags=["Paper not read; figures from a journal report and a commentary"])

CC003 = E("NRG Oncology CC003 (USA; NCT02635009)", "PCI vs hippocampal-avoidance PCI, SCLC", [
    "Randomised phase II/III, 147 institutions; 393 patients (hippocampal avoidance 197, standard PCI 196) without brain metastases who had responded to chemotherapy. Primary endpoints: 12-month intracranial relapse (phase II, non-inferiority) and HVLT-R delayed recall failure at 6 months (phase III). Memantine was allowed.",
    "Gondi V, Pugh SL, Mehta MP, et al. Hippocampal avoidance during prophylactic cranial irradiation for patients with small cell lung cancer: randomized phase II/III trial NRG-CC003. J Clin Oncol 2025 (published online 11 August 2025). "
    + doi("10.1200/JCO-25-00221") + ".",
    ("Outcomes (median follow-up 17.0 months; 30.8 months in survivors), hippocampal avoidance vs standard PCI:", [
        "12-month intracranial relapse 14.7% vs 14.8%; non-inferiority established (p<0.0001).",
        "HVLT-R delayed recall deterioration at 6 months 25.5% vs 30.0%, p=0.28 (primary phase III endpoint not met).",
        "Failure on any neurocognitive test: adjusted HR 0.78 (95% CI 0.61-0.99), p=0.039.",
        "Overall survival adjusted HR 0.88 (0.67-1.14), p=0.33.",
    ]),
    "Conclusion: hippocampal avoidance did not prevent delayed memory impairment but reduced overall neurocognitive toxicity, with non-inferior intracranial relapse and similar survival.",
], read=[("report (ASCO Post)", "https://ascopost.com/articles/2025/08-august/effect-of-hippocampal-avoidance-in-prophylactic-cranial-irradiation-in-sclc/"),
         ("study summary (NRG Oncology)", "https://www.nrgoncology.org/wp-content/uploads/2025/11/NRG-CC003-Study-Summary-Results_11.5.25-FINAL.pdf")],
   tags=["Paper not read; figures from a journal report"])

# ====================================================================== BRAIN METASTASES

ENCEPHALON = E("ENCEPHALON (ARO 2018-9; Germany; NCT03297788)", "SRS vs WBRT 30 Gy in 10 fractions, SCLC with 1-10 brain metastases", [
    "Randomised phase II; 56 patients with extensive-stage SCLC, 1-10 brain metastases and no previous brain irradiation, stratified by synchronous vs metachronous disease (WBRT treated 25, SRS 26). SRS 20 or 18 Gy, or 30 Gy in 5 fractions for lesions over 3 cm. Primary endpoint: decline of 5 points or more on HVLT-R total recall at 3 months. Presented by Denise Bernhardt at ASTRO 2023; protocol: Trials 2018 (PMC6048892).",
    ("Outcomes:", [
        "Significant HVLT-R decline 2/26 (7%) with SRS vs 6/25 (24%) with WBRT; not significant, largely because of missing data (6 patients per arm).",
        "Survival at 6 months no different (p=0.36); median time to death 124 days (SRS) vs 131 days (WBRT).",
    ]),
], read=[("congress report (MDedge)", "https://mdedge.com/content/reducing-cognitive-impairment-sclc-brain-metastases"),
         ("protocol (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6048892/")],
   tags=["Randomised phase II", "Congress report only"])

AIZER = E("Brigham and Women's / Dana-Farber (Aizer 2025; NCT03391362)", "SRS for SCLC brain metastases, single arm, compared with historical WBRT", [
    "Prospective multi-institutional single-arm phase II; 100 patients. Primary endpoint: neurological death (historical WBRT rates 17.5% at 1 year and 35.2% at 2 years).",
    "Aizer AA, Tanguturi SK, Shi DD, et al. Stereotactic radiosurgery in patients with small cell lung cancer and 1-10 brain metastases: a multi-institutional, phase II, prospective clinical trial. J Clin Oncol 2025 (published online 11 July 2025). "
    + doi("10.1200/JCO-25-00056") + ".",
    "Outcomes: neurological death 11.0% (95% CI 5.8-18.1%) at 1 year and 20.3% (12.7-29.1%) at 2 years; median overall survival 10.2 months; new brain metastases 61.0%, salvage SRS 39.0%, salvage WBRT 22.0%; symptomatic necrosis 5.0%.",
    "Not level-1 evidence (no randomised control); the randomised comparison is NRG CC009, on this page.",
], read=[("report (CancerNetwork)", "https://www.cancernetwork.com/view/srs-lessens-rate-of-neurologic-death-vs-wbrt-in-sclc-and-brain-metastases")],
   tags=["Single-arm phase II", "Not randomised"])

# ====================================================================== GUIDELINES

ASTRO_SRC = ("ASTRO: Simone CB II, Bogart JA, Cabrera AR, et al. Radiation therapy for small cell lung cancer: an ASTRO clinical practice guideline. Pract Radiat Oncol 2020;10(3):158-173. "
             + doi("10.1016/j.prro.2020.02.009") + ". Read at: " + a("https://escholarship.org/content/qt5649q2x6/qt5649q2x6.pdf", "full text (eScholarship)")
             + ". ASTRO's guideline page lists no update as of December 2026 (" + a("https://www.astro.org/provider-resources/guidelines/small-cell-lung-cancer-guideline", "ASTRO") + ").")
ASCO_END_SRC = ("ASCO endorsement: Daly M, Ismaila N, Decker RH. Radiation therapy for small cell lung cancer: ASCO guideline endorsement of an ASTRO guideline. J Clin Oncol 2021;39:931-939. Read at: "
                + a("https://ascopost.com/articles/2021/03-march/asco-publishes-guideline-endorsement-of-astro-guideline-for-radiation-therapy-in-sclc/", "ASCO Post report") + ".")
ESMO_SRC = ("ESMO: Dingemans AMC, Früh M, Ardizzoni A, et al. Small-cell lung cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and follow-up. Ann Oncol 2021;32(7):839-853. "
            + doi("10.1016/j.annonc.2021.03.207") + ", " + pm(33864941) + ". Read at: " + a("https://pmc.ncbi.nlm.nih.gov/articles/PMC9464246/", "full text (PMC)")
            + ". ESMO's guideline page shows no later update (" + a("https://esmo.org/guidelines/lung-and-chest-tumours/small-cell-lung-cancer", "ESMO") + ").")
ASCO_OH_SRC = ("ASCO-Ontario Health: Khurshid H, Kalemkerian GP, et al. Systemic therapy for small-cell lung cancer: ASCO-Ontario Health (Cancer Care Ontario) guideline. J Clin Oncol 2023. "
               + doi("10.1200/JCO.23.01435") + ". Read at: " + a("https://old-prod.asco.org/sites/new-www.asco.org/files/content-files/practice-and-guidelines/documents/2023-SCLC-Summary-Table.pdf", "ASCO summary table")
               + "; " + a("https://ascopost.com/articles/2023/12-december/asco-and-ontario-health-publish-new-recommendations-for-systemic-therapy-in-sclc/", "ASCO Post") + ".")
ESTRO_SRC = ("ESTRO-ACROP: Le Péchoux C, Faivre-Finn C, Ramella S, et al. ESTRO ACROP guidelines for target volume definition in the thoracic radiation treatment of small cell lung cancer. Radiother Oncol 2020. "
             + doi("10.1016/j.radonc.2020.07.012") + ", " + pm(32673777) + ". Read at: " + a("https://boris.unibe.ch/145258/1/1-s2.0-S0167814020304059-main.pdf", "accepted manuscript (BORIS)") + ".")

G_LS = G("after:Consensus_guidelines", "Guidelines: limited-stage SCLC (ASTRO 2020, ASCO 2021, ESMO 2021, ASCO-Ontario Health 2023, ESTRO-ACROP 2020)", [
    ("ASTRO 2020, thoracic RT:", "thoracic RT for patients who can tolerate definitive therapy (strong, high quality); start with chemotherapy cycle 1 or 2 (strong, moderate); 45 Gy in 1.5 Gy twice-daily fractions (strong, high); once-daily 60-70 Gy in 2 Gy fractions as an alternative (conditional, moderate); involved-field RT treating all nodal stations involved at diagnosis plus the post-chemotherapy tumour (strong, moderate); highly conformal techniques (strong, low).", "ASTRO"),
    ("ASTRO 2020, stage I-II node-negative:", "for medically inoperable patients either SBRT or conventional fractionation (strong, moderate), with chemotherapy when tolerated (strong, moderate); confirm node-negative status invasively where possible; ultracentral tumours may be better treated with conventional fractionation.", "ASTRO"),
    ("ASCO 2021 endorsement of ASTRO:", "concurrent thoracic RT should use twice-daily hyperfractionation; patients considered for SBRT need extensive evaluation for nodal and distant spread.", "ASCO"),
    ("ESMO 2021:", "concurrent chemotherapy and thoracic RT for T1-4 N0-3 M0 and PS 0-1 [I, A]; start RT as early as possible, from cycle 1 or 2 [II, A], postponed to cycle 3 if PS or organ-at-risk doses require [II, B]; 45 Gy in 30 twice-daily fractions [I, A], or once-daily 66 Gy in 33 fractions if twice daily is not feasible; post-chemotherapy primary tumour and pre-chemotherapy nodal stations, selective rather than elective nodal irradiation; after R1-R2 resection or N2 disease, adjuvant chemotherapy with RT, preferably concurrent [IV, A].", "ESMO"),
    ("ASCO-Ontario Health 2023 (systemic therapy):", "cisplatin-etoposide with concurrent RT (evidence-based, high quality, strong); carboplatin-etoposide if cisplatin is contraindicated (low, strong); start chemotherapy as soon as possible rather than deferring it until RT can begin (consensus, strong); standard concurrent chemoradiotherapy for older patients with ECOG 0-1 (moderate, strong) and for ECOG 2 due to SCLC (low, weak); adjuvant chemotherapy after resection (low, strong). Published before ADRIATIC, so consolidation durvalumab is not addressed.", "ASCO"),
    ("ESTRO-ACROP 2020 (target volumes):", "FDG-PET-CT recommended for delineation; nodal GTV from nodes involved before chemotherapy; primary GTV from the post-chemotherapy tumour (pre-chemotherapy mediastinal interface where it infiltrated the mediastinum); CTV = GTV + 5 mm; elective nodal irradiation in general not recommended; 4D-CT or breath-hold preferred; 45 Gy in 30 twice-daily fractions, with 66 Gy in 33 fractions when twice daily is not possible.", "ESTRO-ACROP"),
], ASTRO_SRC + "<br>" + ASCO_END_SRC + "<br>" + ESMO_SRC + "<br>" + ASCO_OH_SRC + "<br>" + ESTRO_SRC)

G_ES = G("after:Consensus_guidelines", "Guidelines: extensive-stage SCLC (ASTRO 2020, ASCO 2021, ESMO 2021, ASCO-Ontario Health 2023, ESTRO-ACROP 2020)", [
    ("ASTRO 2020, thoracic consolidation:", "thoracic RT for patients with a response to chemotherapy and residual thoracic disease (strong, high); 30 Gy in 10 fractions (conditional, moderate); given after chemotherapy is complete (strong, high); after chemo-immunotherapy with residual thoracic disease, 30 Gy in 10 fractions within 6-8 weeks (conditional, expert opinion).", "ASTRO"),
    ("ASTRO 2020, PCI:", "responders should see a radiation oncologist to discuss PCI vs MRI surveillance (strong, moderate); if PCI is given, 25 Gy in 10 or 20 Gy in 5 fractions (strong, moderate).", "ASTRO"),
    ("ASCO 2021 endorsement:", "30 Gy in 10 fractions should start within 6-8 weeks of completing chemotherapy and before maintenance immunotherapy; shared decision-making on PCI.", "ASCO"),
    ("ESMO 2021:", "atezolizumab or durvalumab with four cycles of platinum-etoposide for PS 0-1 [I, A; ESMO-MCBS 3]; thoracic RT 30 Gy in 10 fractions to residual primary and nodes for PS 0-2 responders is an option [II, C]; PCI for patients under 75, PS 0-2, without progression [II, B], which may be omitted if brain MRI is clear and regular MRI follow-up is possible [II, B]; MRI every 3 months in year 1 then every 6 months [II, C].", "ESMO"),
    ("ASCO-Ontario Health 2023:", "carboplatin or cisplatin, etoposide and atezolizumab or durvalumab followed by maintenance immunotherapy (evidence-based, high quality, strong); RT is not addressed.", "ASCO"),
    ("ESTRO-ACROP 2020:", "consolidation thoracic RT for residual intrathoracic disease after first-line systemic therapy; primary GTV from the post-chemotherapy volume, nodal CTV covering initially involved nodes; limited safety data with immunotherapy.", "ESTRO-ACROP"),
], ASTRO_SRC + "<br>" + ASCO_END_SRC + "<br>" + ESMO_SRC + "<br>" + ASCO_OH_SRC + "<br>" + ESTRO_SRC)

G_PCI = G("after:Treatment_Overview", "Guidelines: PCI and MRI surveillance (ASTRO 2020, ASCO 2021, ESMO 2021)", [
    ("ASTRO 2020:", "restaging brain MRI for responders (strong, low); stage I: PCI conditionally not recommended, MRI surveillance an alternative (conditional, low); stage II-III limited stage, under 70, ECOG 0-2, responding to chemoradiotherapy: PCI (strong, high), 25 Gy in 10 fractions (strong, moderate); older, frail or comorbid patients: shared decision-making (strong, low); extensive stage: discuss PCI vs MRI surveillance (strong, moderate), 25 Gy in 10 or 20 Gy in 5 fractions. Hippocampal avoidance was noted as under study, without a recommendation.", "ASTRO"),
    ("ASCO 2021 endorsement:", "in limited stage, PCI should remain standard until data show that MRI surveillance does not compromise overall survival.", "ASCO"),
    ("ESMO 2021:", "limited stage: PCI 25 Gy in 10 fractions for stage III responders with PS 0-1 [I, A], considered for PS 2 [III, B]; shared decision-making for stage I-II, over 70 or frail [V, C]. Extensive stage: PCI for patients under 75, PS 0-2, without progression [II, B]; may be omitted with a clear brain MRI and regular MRI follow-up [II, B]. No formal recommendation on hippocampal avoidance.", "ESMO"),
], ASTRO_SRC + "<br>" + ASCO_END_SRC + "<br>" + ESMO_SRC
   + "<br>All three predate the published hippocampal-avoidance trials and MAVERICK (below).")

# ====================================================================== PAGES

LS_TOP = HTML("top", "<h4>What's new (NeoRO, December 2026)</h4><ul>"
    "<li>CALGB 30610/RTOG 0538 has reported: 70 Gy once daily was not better than 45 Gy twice daily (HR 0.94); see Hyperfractionation below.</li>"
    "<li>Higher twice-daily doses improved survival in a Nordic randomised phase II (60 vs 45 Gy) and a Chinese phase III (54 vs 45 Gy, TRISS); a Chinese phase III found 45 Gy in 15 once-daily fractions similar to 60 Gy in 30 (congress report).</li>"
    "<li>ADRIATIC: consolidation durvalumab after chemoradiotherapy prolonged overall survival (median 55.9 vs 33.4 months); NRG LU005: concurrent atezolizumab did not.</li>"
    "<li>Timing: an IPD meta-analysis links the benefit of early RT to delivery of the planned chemotherapy.</li>"
    "<li>Guidelines: ASTRO 2020, ASCO 2021 endorsement, ESMO 2021, ASCO-Ontario Health 2023, ESTRO-ACROP 2020 target volumes and, new, ESTRO-EORTC 2026 (stage I-III). PCI and MRI surveillance: see " + PCI + ".</li></ul>")

LS_PAGE = [
    LS_TOP,
    G_LS,
    S("after:Randomized_evidence", "Timing of thoracic RT: newer meta-analysis and phase III trial", [IPD_TIMING, KOREA_TIMING]),
    S("after:Hyperfractionation", "Dose and fractionation: phase III and randomised phase II trials reported since CONVERT", [CALGB30610, TRISS, BI_HYPO, GRONBERG21, QIU21],
      intro="CONVERT and its long-term report are described above. Entries are ordered phase III first."),
    S("after:Current_trials", "Results of the trials listed here, and immunotherapy with chemoradiotherapy",
      [ADRIATIC, LU005],
      intro="CALGB 30610/RTOG 0538 has been published (see the Hyperfractionation box above: no survival gain with 70 Gy once daily). Two phase III trials have tested immune checkpoint inhibitors with chemoradiotherapy:"),
]

ES_TOP = HTML("top", "<h4>What's new (NeoRO, December 2026)</h4><ul>"
    "<li>First-line chemo-immunotherapy (IMpower133, CASPIAN) is the systemic standard; CASPIAN excluded planned consolidation thoracic RT.</li>"
    "<li>In the chemo-immunotherapy era two randomised trials of adding thoracic RT were stopped early with more deaths in the RT arm and no survival gain: TREASURE (randomised phase II, consolidation with atezolizumab maintenance) and TRIPLEX (phase III, early RT with durvalumab; congress report). NRG LU007 (RAPTOR) has not reported; it has been temporarily closed to accrual since September 2026.</li>"
    "<li>Since then: maintenance lurbinectedin plus atezolizumab (IMforte) and maintenance tarlatamab plus durvalumab (DeLLphi-305) prolonged overall survival.</li>"
    "<li>A meta-analysis of the three pre-immunotherapy RCTs: thoracic RT improved progression-free but not overall survival.</li>"
    "<li>PCI vs MRI surveillance: see " + PCI + ". Guidelines below.</li></ul>")

ES_PAGE = [
    ES_TOP,
    S("top", "Systemic context: first-line chemo-immunotherapy (phase III)", [IMPOWER133, CASPIAN]),
    G_ES,
    S("after:Consolidation_Thoracic_Radiotherapy", "Consolidation RT: newer randomised trials and meta-analysis", [RATHOD, TRIPLEX, TREASURE, RTOG0937],
      intro="NRG LU007 (RAPTOR; consolidative RT to up to 5 sites before atezolizumab maintenance) has not reported; NRG Oncology lists it as temporarily closed to accrual since 1 September 2026 ("
      + a("https://www.nrgoncology.org/Clinical-Trials/Protocol/nrg-lu007/", "NRG Oncology") + ")."),
]

PCI_TOP = HTML("top", "<h4>What's new (NeoRO, December 2026)</h4><ul>"
    "<li>Extensive stage: the Japanese phase III (Takahashi 2017) with MRI staging and MRI follow-up found no survival benefit from PCI (HR 1.27, stopped for futility).</li>"
    "<li>MAVERICK (SWOG S1827, limited and extensive stage, congress report 2026): MRI surveillance alone reduced cognitive failure (HR 0.60) with no survival detriment at interim analysis.</li>"
    "<li>Hippocampal-avoidance PCI: three randomised trials with mixed cognitive results and no excess brain relapse (Belderbos 2021, PREMER 2021, NRG CC003 2025).</li>"
    "<li>Meta-analyses: in MRI-staged studies PCI was not associated with longer survival.</li></ul>")

PCI_PAGE = [
    PCI_TOP,
    S("after:Treatment_Overview", "PCI vs observation in the MRI era: randomised trials and meta-analyses", [TAKAHASHI, MAVERICK, WANG23, GAEBE],
      intro="EORTC 1901 PRIMALung (PCI vs MRI surveillance) had not reported as of December 2026 (" + a("https://clinicaltrials.gov/study/NCT04790253", "NCT04790253") + ")."),
    G_PCI,
    S("after:Neuro-toxicity", "Hippocampal-avoidance PCI: randomised trials", [CC003, PREMER, BELDERBOS]),
]

BM_PAGE = [
    S("after:Stereotactic_Radiosurgery", "SRS vs WBRT in SCLC: prospective data", [ENCEPHALON, AIZER],
      intro="The first phase III trial of SRS vs WBRT in SCLC, NRG CC009, was presented in September 2026 and has its own box on this page. Before it, the only randomised data came from a small phase II trial reported at a congress. For brain metastases in general see " + PALL_BM + "."),
]

RND_PAGE = [
    HTML("top", "<h4>Randomised evidence added by NeoRO (December 2026)</h4><p>Newer phase III trials, meta-analyses and randomised phase II trials are described with full figures on the topic pages:</p><ul>"
         "<li>" + LS + ": CALGB 30610/RTOG 0538 (70 Gy QD vs 45 Gy BID), TRISS (54 vs 45 Gy BID), Chinese phase III (45 Gy/15 vs 60 Gy/30), Grønberg 2021 (60 vs 45 Gy BID; randomised phase II), Qiu 2021 (65 Gy/26 QD vs 45 Gy BID; randomised phase II); timing IPD meta-analysis (De Ruysscher 2016) and Korean phase III (cycle 1 vs cycle 3); ADRIATIC (durvalumab consolidation) and NRG LU005 (atezolizumab).</li>"
         "<li>" + ES + ": IMpower133, CASPIAN, IMforte, DeLLphi-305, DeLLphi-304; thoracic RT: RTOG 0937 (randomised phase II), Rathod 2019 meta-analysis, TREASURE (randomised phase II), TRIPLEX (phase III, congress report).</li>"
         "<li>" + PCI + ": Takahashi 2017 (PCI vs MRI surveillance, extensive stage), MAVERICK (congress report), meta-analyses (Wang 2023, Gaebe 2024); hippocampal avoidance: Belderbos 2021, PREMER, NRG CC003.</li>"
         "<li>" + BM + ": NRG CC009 (SRS vs hippocampal-avoidance WBRT; phase III, congress report), ENCEPHALON (SRS vs WBRT; randomised phase II, congress report).</li></ul>"),
]

RTOG_PAGE = [
    HTML("top", "<h4>NRG/RTOG, Alliance (CALGB) and SWOG SCLC trials reported since this table (NeoRO, December 2026)</h4><ul>"
         "<li><b>CALGB 30610 / RTOG 0538</b> (listed above as open): 638 patients analysed; 70 Gy once daily vs 45 Gy twice daily, median overall survival 30.1 vs 28.5 months, HR 0.94 (95% CI 0.76-1.17). Bogart J et al., J Clin Oncol 2023;41:2394-2402, " + pm(36623230) + ". Details: " + LS + ".</li>"
         "<li><b>RTOG 0937</b> (listed above as open): closed for futility; 1-year overall survival 60.1% (PCI) vs 50.8% (PCI plus consolidative RT), p=0.21. Gore EM et al., J Thorac Oncol 2017;12:1561-1570, " + pm(28648948) + ". Details: " + ES + ".</li>"
         "<li><b>NRG/Alliance LU005</b>: chemoradiotherapy with or without atezolizumab, 544 patients; overall survival HR 1.03 (0.80-1.32). Higgins KA et al., J Clin Oncol 2026;44:630-640, " + pm(41529214) + ". Details: " + LS + ".</li>"
         "<li><b>NRG CC003</b>: hippocampal-avoidance vs standard PCI, 393 patients; intracranial relapse non-inferior, delayed recall endpoint not met, fewer neurocognitive failures (HR 0.78). Gondi V et al., J Clin Oncol 2025, " + doi("10.1200/JCO-25-00221") + ". Details: " + PCI + ".</li>"
         "<li><b>SWOG S1827 (MAVERICK)</b>: MRI surveillance with or without PCI, 304 patients; cognitive failure-free survival HR 0.60 favouring MRI alone (congress report, 2026). Details: " + PCI + ".</li>"
         "<li><b>NRG LU007 (RAPTOR)</b>: consolidative RT with atezolizumab maintenance in extensive stage; temporarily closed to accrual since September 2026, no results.</li>"
         "<li><b>NRG CC009</b>: SRS vs hippocampal-avoidance WBRT for SCLC brain metastases, 151 patients; no difference in time to neurocognitive failure, longer overall survival with SRS as a secondary endpoint (congress report, 2026). Details: " + BM + ".</li></ul>"),
]

REVIEW_PAGE = [
    HTML("after:Limited_Stage_Therapy", "<h4>Update (NeoRO, December 2026)</h4><ul>"
         "<li>45 Gy twice daily remains the reference: 70 Gy once daily was not better (CALGB 30610/RTOG 0538, HR 0.94); higher twice-daily doses (54 or 60 Gy) improved survival in one phase III and one randomised phase II trial.</li>"
         "<li>Consolidation durvalumab after chemoradiotherapy improved overall survival in ADRIATIC (HR 0.73); concurrent atezolizumab did not (NRG LU005).</li>"
         "<li>Details and other trials: " + LS + ".</li></ul>"),
    HTML("after:Extensive_Stage_Therapy", "<h4>Update (NeoRO, December 2026)</h4><ul>"
         "<li>First-line platinum-etoposide with atezolizumab or durvalumab is standard (IMpower133, CASPIAN; median overall survival about 12-13 months).</li>"
         "<li>Adding thoracic RT to chemo-immunotherapy increased deaths without survival benefit in TREASURE and TRIPLEX. Details: " + ES + ".</li></ul>"),
    HTML("after:Prophylactic_Cranial_Irradiation", "<h4>Update (NeoRO, December 2026)</h4><ul>"
         "<li>With MRI staging and MRI follow-up, PCI did not improve survival in extensive stage (Takahashi 2017); MAVERICK (2026 congress report) found less cognitive failure with MRI surveillance alone in limited and extensive stage.</li>"
         "<li>Hippocampal-avoidance PCI: see " + PCI + ".</li></ul>"),
]

OV_PAGE = [
    HTML("after:Survival", "<h4>Survival in recent phase III trials (NeoRO, December 2026)</h4><ul>"
         "<li>Limited stage with concurrent chemoradiotherapy: median overall survival 28.5-30.1 months and 5-year survival 29-33% in CALGB 30610/RTOG 0538; 33.4 months with placebo vs 55.9 months with consolidation durvalumab in ADRIATIC (patients without progression after chemoradiotherapy). See " + LS + ".</li>"
         "<li>Extensive stage: median overall survival 12.3 months with atezolizumab (IMpower133) and 12.9-13.0 months with durvalumab (CASPIAN) added to platinum-etoposide, vs about 10.3-10.5 months with chemotherapy alone. See " + ES + ".</li></ul>"),
    HTML("top", "<h4>Current guidelines (NeoRO, December 2026)</h4><p>Radiotherapy: ASTRO 2020 clinical practice guideline (endorsed by ASCO in 2021) and the ESTRO-EORTC 2026 guideline on target delineation and radiotherapy for stage I-III disease, more recent than ESTRO-ACROP 2020. Overall management: ESMO 2021 Clinical Practice Guidelines; ASCO-Ontario Health 2023 guideline on systemic therapy. The recommendations are summarised on the " + LS + ", " + ES + " and " + PCI + " pages. NCCN guidelines were not read.</p>"),
]

PARENT_PAGE = [
    HTML("top", "<h3>NeoRO updates in this section (December 2026)</h3><p>Newer trials, meta-analyses and guidelines have been added to these pages:</p><ul>"
         "<li>" + LS + ": CALGB 30610/RTOG 0538, TRISS, Grønberg 2021, Qiu 2021, Chinese hypofractionation phase III, timing IPD meta-analysis, ADRIATIC, NRG LU005, immunotherapy meta-analysis; guidelines, including ESTRO-EORTC 2026.</li>"
         "<li>" + ES + ": IMpower133, CASPIAN, IMforte, DeLLphi-305 and -304, TREASURE, TRIPLEX, RTOG 0937, meta-analyses; guidelines.</li>"
         "<li>" + PCI + ": Takahashi 2017, MAVERICK, hippocampal-avoidance trials (Belderbos, PREMER, NRG CC003), meta-analyses; guidelines.</li>"
         "<li>" + BM + ": NRG CC009 (phase III), ENCEPHALON (randomised phase II) and a prospective SRS trial.</li>"
         "<li>" + OV + ", " + RND + ", " + RTOG + ", " + REV + ": summaries and pointers.</li></ul>"),
]

from ne_merge import extra  # noqa: E402  (boxes added on 25 December 2026 with the neuroendocrine section)

D = "2026-12-25"


def main():
    write("SCLC", "SCLC section: list of NeoRO-updated pages", D, PARENT_PAGE)
    write("SCLC/Overview", "Current SCLC guidelines and survival in recent phase III trials", D, extra("SCLC/Overview", OV_PAGE))
    write("SCLC/Limited_Stage", "Added CALGB 30610/RTOG 0538, TRISS, Grønberg 2021, Qiu 2021, Chinese hypofractionation phase III, timing IPD meta-analysis and Korean phase III, ADRIATIC, NRG LU005, and ASTRO, ASCO, ESMO, ASCO-OH and ESTRO-ACROP guidelines; 25 December 2026: ESTRO-EORTC 2026 guideline and a meta-analysis of immunotherapy with chemoradiotherapy", D, extra("SCLC/Limited_Stage", LS_PAGE))
    write("SCLC/Extensive_Stage", "Added IMpower133, CASPIAN, RTOG 0937, Rathod meta-analysis, TREASURE, TRIPLEX, and ASTRO, ASCO, ESMO, ASCO-OH and ESTRO-ACROP guidelines; 25 December 2026: IMforte, DeLLphi-305, DeLLphi-304 and two meta-analyses of consolidation RT", D, extra("SCLC/Extensive_Stage", ES_PAGE))
    write("SCLC/PCI", "Added Takahashi 2017, MAVERICK, Wang and Gaebe meta-analyses, hippocampal-avoidance PCI trials (Belderbos, PREMER, NRG CC003), and ASTRO, ASCO and ESMO guidelines; 25 December 2026: two meta-analyses in MRI-staged limited disease", D, extra("SCLC/PCI", PCI_PAGE))
    write("SCLC/Brain_Metastases", "Added ENCEPHALON (SRS vs WBRT, randomised phase II) and the Aizer 2025 prospective SRS trial; 25 December 2026: NRG CC009 (phase III)", D, extra("SCLC/Brain_Metastases", BM_PAGE))
    write("SCLC/Randomized", "Index of randomised trials added by NeoRO to the SCLC pages", D, RND_PAGE)
    write("SCLC/RTOG_Lung", "SCLC trials of NRG/RTOG, Alliance and SWOG reported since the table", D, RTOG_PAGE)
    write("SCLC/Review", "Short updates on limited stage, extensive stage and PCI", "2026-12-23", REVIEW_PAGE)


if __name__ == "__main__":
    main()
