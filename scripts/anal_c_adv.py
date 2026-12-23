"""Anal canal C: advanced and metastatic disease (Anal_canal/Randomized), HIV and prevention of anal cancer
(Anal_canal/Overview).

Source notes: /mnt/project-files/neoro-notes/anal/anal_C_advanced_prevention.md (research session 23 December 2026).
Defines BOXES, NAMES and UNREADABLE for scripts/gen_anal.py.
"""
from neoro_lib import E, a, wiki
from anal_common import PL

RND = "Anal_canal/Randomized"
OV = "Anal_canal/Overview"

# ============================================================== advanced / metastatic

INTERAACT = E("InterAACT (International Rare Cancers Initiative; NCT02051868)", "carboplatin + paclitaxel vs cisplatin + 5-FU, first line, inoperable locally recurrent or metastatic anal cancer", [
    "Randomised, open-label phase II, 91 patients (46 cisplatin/5-FU, 45 carboplatin/paclitaxel), December 2013 - November 2017. Cisplatin 60 mg/m2 day 1 with 5-FU 1000 mg/m2 days 1-4 every 21 days, vs carboplatin AUC 5 day 1 with paclitaxel 80 mg/m2 days 1, 8 and 15 every 28 days, for 24 weeks. Primary endpoint: response rate.",
    "Rao S, Sclafani F, Eng C, et al. International Rare Cancers Initiative multicenter randomized phase II trial of cisplatin and fluorouracil versus carboplatin and paclitaxel in advanced anal cancer: InterAAct. J Clin Oncol 2020;38(22):2510-2518. "
    + PL("International Rare Cancers Initiative Multicenter Randomized Phase II Trial of Cisplatin and Fluorouracil Versus Carboplatin and Paclitaxel in Advanced Anal Cancer: InterAAct", "Rao", 2020, pmid=32530769, doi="10.1200/JCO.19.03266") + ".",
    ("Outcomes (cisplatin/5-FU vs carboplatin/paclitaxel), median follow-up 28.6 months:", [
        "Response rate 57% (95% CI 39.4-73.7) vs 59% (42.1-74.4).",
        "Median progression-free survival 5.7 vs 8.1 months, HR 1.27 (0.75-2.14), P=.375.",
        "Median overall survival 12.3 vs 20 months, HR 2.00 (1.15-3.47), P=.014 (adjusted HR 1.78, 0.98-3.23, P=.059).",
    ]),
    "Toxicity: serious adverse events 62% vs 36%, P=.016; more neutropenia and anaemia with carboplatin/paclitaxel, more nausea, vomiting, mucositis and diarrhoea with cisplatin/5-FU; no grade 5 events.",
    "Conclusion: \"carboplatin plus paclitaxel should be considered as a new standard of care.\"",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7406334")], tags=["Randomised phase II"])

POD1UM = E("POD1UM-303 / InterAACT 2 (NCT04472429)", "retifanlimab (anti-PD-1) vs placebo, each with carboplatin + paclitaxel, first line, inoperable locally recurrent or metastatic anal cancer", [
    "Randomised, double-blind phase III, 308 patients (154 per arm) at 70 centres in 12 countries, November 2020 - July 2023; well-controlled HIV allowed. Retifanlimab 500 mg (or placebo) every 4 weeks for up to 1 year; crossover to retifanlimab on progression allowed. Primary endpoint: progression-free survival by independent review.",
    "Rao S, et al. Retifanlimab with carboplatin and paclitaxel for locally recurrent or metastatic squamous cell carcinoma of the anal canal (POD1UM-303/InterAACT-2): a global, phase 3 randomised controlled trial. Lancet 2025;405(10495):2144-2152. "
    + PL("Retifanlimab with carboplatin and paclitaxel for locally recurrent or metastatic squamous cell carcinoma of the anal canal (POD1UM-303/InterAACT-2)", "Rao", 2025, pmid=40517007, doi="10.1016/S0140-6736(25)00631-2")
    + ". Final overall survival: Rao S, Samalin-Scalzi E, Evesque L, et al. Ann Oncol 2026 (online May 2026), doi:10.1016/j.annonc.2026.04.016 (paper not opened).",
    ("Outcomes (retifanlimab vs placebo):", [
        "Median progression-free survival 9.3 months (95% CI 7.5-11.3) vs 7.4 months (7.1-7.7), HR 0.63 (0.47-0.84), one-sided p=0.0006 (median follow-up about 7 months).",
        "Response rate 55.8% vs 44.2%.",
        "Interim overall survival 29.2 vs 23.0 months, HR 0.70 (0.49-1.01). Final overall survival (median follow-up 26.3 vs 20.6 months) 32.8 vs 22.2 months, HR 0.75 (0.55-1.01), p=0.0305; overall survival was a secondary endpoint, and 77 placebo patients later received retifanlimab.",
        "Benefit was smaller in PD-L1-negative, HIV-positive and locally recurrent subgroups (figures not read).",
    ]),
    "Toxicity: grade 3 or higher adverse events 83.1% vs 75.0%; serious adverse events 47.4% vs 38.8%; immune-related events 49% vs 26%, mostly grade 1-2; one treatment-related death (pancytopenia) with retifanlimab.",
    "Conclusion: \"Retifanlimab provides clinical benefit, with a manageable safety profile\", and with carboplatin-paclitaxel it \"should be considered as the new standard of care\" (paraphrased with quotes).",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/40517007/"),
         ("ESMO 2024 abstract", "https://oncologypro.esmo.org/meeting-resources/esmo-congress-2024/pod1um-303-interaact-2-phase-iii-study-of-retifanlimab-with-carboplatin-paclitaxel-c-p-in-patients-pts-with-inoperable-locally-recurrent-or-me"),
         ("ESMO Daily Reporter (final OS)", "https://dailyreporter.esmo.org/esmo-immuno-oncology-congress-2025/news/retifanlimab-prolongs-overall-survival-in-advanced-squamous-cell-anal-cancer"),
         ("ASCO Post", "https://ascopost.com/articles/2025/06-june/addition-of-retifanlimab-to-first-line-chemotherapy-in-advanced-squamous-cell-carcinoma-of-the-anal-canal/")],
   tags=["Abstract only", "Final OS: congress report only"])

NCI9673 = E("NCI9673 Part B (ETCTN, USA; NCT02314169)", "nivolumab vs nivolumab + ipilimumab, refractory metastatic anal cancer", [
    "Randomised phase II, 100 patients (52 vs 48), October 2018 - May 2024; nivolumab 480 mg every 4 weeks, ipilimumab 1 mg/kg every 8 weeks. Primary endpoint: progression-free survival. No patients had HIV.",
    "Morris VK, Ciombor KK, Xiao L, et al. NCI9673 (Part B): ETCTN randomized phase II study of nivolumab with or without ipilimumab in refractory, metastatic squamous cell carcinoma of the anal canal. J Clin Oncol 2026;44(6):497-507. "
    + PL("NCI9673 (Part B): ETCTN Randomized Phase II Study of Nivolumab With or Without Ipilimumab in Refractory, Metastatic Squamous Cell Carcinoma of the Anal Canal", "Morris", 2026, pmid=41499716, doi="10.1200/JCO-25-00929") + ".",
    "Outcomes, median follow-up 31.3 months: median progression-free survival 2.9 vs 3.7 months, HR 0.86 (95% CI 0.60-1.23), P=.25; median overall survival 15.9 vs 20.0 months, HR 0.98; response rate 17.4% vs 21.5%, P=.89.",
    "Toxicity: grade 3 or higher treatment-related events 12% vs 25%; one grade 5 pneumonitis and two cases of new type 1 diabetes with the combination.",
    "Conclusion: \"The addition of ipilimumab to nivolumab did not statistically improve overall response rate, PFS, or OS\".",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12782278/")], tags=["Randomised phase II"])

SCARCE = E("SCARCE C17-02 PRODIGE 60 (France; NCT03519295)", "atezolizumab + modified DCF (docetaxel, cisplatin, 5-FU) vs modified DCF, first line, metastatic or unresectable recurrent anal cancer", [
    "Randomised 2:1, open-label, non-comparative phase II, 97 evaluable patients (64 vs 33), July 2018 - August 2020; atezolizumab 800 mg every 2 weeks for up to 1 year; 8 two-weekly cycles of mDCF. Primary endpoint: 12-month progression-free survival in the atezolizumab arm.",
    "Kim S, et al. Atezolizumab plus modified docetaxel, cisplatin, and fluorouracil as first-line treatment for advanced anal cancer (SCARCE C17-02 PRODIGE 60): a randomised, non-comparative, phase 2 study. Lancet Oncol 2024;25(4):518-528. "
    + PL("Atezolizumab plus modified docetaxel, cisplatin, and fluorouracil as first-line treatment for advanced anal cancer (SCARCE C17-02 PRODIGE 60)", "Kim", 2024, pmid=38547895, doi="10.1016/S1470-2045(24)00081-0") + ".",
    "Outcomes, median follow-up 26.5 months: 12-month progression-free survival 45% (90% CI 35-55) vs 43% (29-58); median progression-free survival 9.4 vs 8.7 months; primary endpoint not met. PD-L1 CPS 5 or more: 70% vs 40% (interaction p=0.051, about 10 patients per group).",
    "Toxicity: grade 3 or higher events 61% vs 42%; serious adverse events 25% vs 12%; no treatment-related deaths.",
    "Conclusion (paraphrased): adding atezolizumab to mDCF is feasible but did not meet the efficacy endpoint; the value of PD-L1 CPS needs confirmation.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/38547895/"),
         ("ASCO Post", "https://ascopost.com/articles/2024/04-april/advanced-anal-cancer-addition-of-atezolizumab-to-first-line-modified-docetaxel-cisplatin-and-fluorouracil/")],
   tags=["Randomised phase II", "Abstract only"])

CARACAS = E("CARACAS (Italy; NCT03944252)", "avelumab vs avelumab + cetuximab, previously treated advanced anal cancer", [
    "Randomised 1:1, non-comparative pick-the-winner phase II, 60 patients (30 per arm), September 2018 - July 2019. Avelumab 10 mg/kg every 2 weeks, with or without cetuximab 500 mg/m2 every 2 weeks. Primary endpoint: response rate.",
    "Lonardi S, Prete AA, et al. Randomized phase II trial of avelumab alone or in combination with cetuximab for patients with previously treated, locally advanced, or metastatic squamous cell anal carcinoma: the CARACAS study. J Immunother Cancer 2021;9(11):e002996. "
    + PL("Randomized phase II trial of avelumab alone or in combination with cetuximab for patients with previously treated, locally advanced, or metastatic squamous cell anal carcinoma: the CARACAS study", "Lonardi", 2021) + ".",
    "Outcomes, median follow-up 26.7 months: response rate 10% (95% CI 2.1-26.5) vs 17% (5.6-34.7); median progression-free survival 2.0 vs 3.9 months; median overall survival 13.9 vs 7.8 months.",
    "Toxicity: no grade 3-4 treatment-related events with avelumab alone; with the combination, skin toxicity, low magnesium and raised transaminases at 6% each; no toxic deaths.",
    "Conclusion: \"CARACAS study met its primary endpoint in arm B, documenting promising activity of dual EGFR and PD-L1 blockade\".",
], read=[("JITC full text", "https://jitc.bmj.com/content/9/11/e002996.full")], tags=["Randomised phase II"])

PALA = E("Checkpoint inhibitors in anal cancer: meta-analysis (Pala 2023)", "pooled activity of checkpoint inhibitors (no comparator)", [
    "6 prospective trials (1 randomised), 7 arms, 347 patients; 5 arms were checkpoint-inhibitor monotherapy. Predates POD1UM-303.",
    "Pala L, De Pas T, Stucchi E, et al. Immune-checkpoint inhibitors in anal squamous cell carcinoma: a systematic review and meta-analysis. Semin Oncol 2023;50(6):140-143. "
    + PL("Immune-checkpoint inhibitors in anal squamous cell carcinoma: a systematic review and meta-analysis", "Pala", 2023, pmid=38065801) + ".",
    "Pooled response rate 13% (95% CI 10-17%); pooled disease control 57% (40-74%).",
    "Conclusion: \"The efficacy of ICIs in SCCAs is low\"; combinations with chemotherapy or targeted drugs may be a better strategy (paraphrased).",
], read=[("BVS abstract", "https://pesquisa.bvsalud.org/oncologiauy/resource/en/mdl-38065801")], tags=["Meta-analysis", "Abstract only"])

ADV_INTRO = ("ECOG-ACRIN EA2176 (carboplatin-paclitaxel with or without nivolumab, phase III, NCT04444921) has no results yet; only its trial-in-progress abstract was found ("
             + a("https://ace.asco.org/content/336751/abstract/201267", "ASCO 2021") + ").")

# ============================================================== HIV

HIV_MA = E("Chemoradiation outcomes by HIV status: meta-analysis (Camandaroba 2019)", "people with vs without HIV treated with chemoradiation for localised anal cancer", [
    "40 studies (1 clinical trial, the rest retrospective cohorts), 3720 patients (1298 with HIV). No randomised trial of chemoradiation in people with HIV was found.",
    "Camandaroba MPG, Cunha de Araujo RL, Souza e Silva V, et al. Treatment outcomes of patients with localized anal squamous cell carcinoma according to HIV infection: systematic review and meta-analysis. J Gastrointest Oncol 2019;10(1):48-60. "
    + PL("Treatment outcomes of patients with localized anal squamous cell carcinoma according to HIV infection: systematic review and meta-analysis", "Camandaroba", 2019, pmid=30788159, doi="10.21037/jgo.2018.10.08") + ".",
    "Risk ratios (HIV-positive vs negative): 3-year overall survival RR 1.77 (95% CI 1.35-2.32), P&lt;0.001; 5-year overall survival RR 1.39 (1.04-1.85), P=0.024; 3-year disease-free survival RR 1.32 (1.01-1.74), P=0.043, described as worse in people with HIV. Grade 3-4 skin toxicity RR 1.34 (1.10-1.64), P=0.004.",
    "Conclusion: people with HIV \"tend to experience higher risk of toxicities\" and \"worse DFS and OS rates\"; future trials should be tailored to them.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6351309")], tags=["Meta-analysis", "Non-randomised studies"])

# ============================================================== prevention

ANCHOR = E("ANCHOR (AIDS Malignancy Consortium / NCI; NCT02135419)", "treatment of anal high-grade squamous intraepithelial lesions (HSIL) vs active monitoring, people with HIV aged 35 or older", [
    "Randomised phase III, 4459 randomised (4446 analysed) at 25 US sites, September 2014 - August 2021. Treatment mostly office-based electrocautery (84% of first treatments), also infrared coagulation, excision under anaesthesia, topical 5-FU or imiquimod. Primary endpoint: progression to anal cancer.",
    "Palefsky JM, Lee JY, Jay N, et al. Treatment of anal high-grade squamous intraepithelial lesions to prevent anal cancer. N Engl J Med 2022;386(24):2273-2282. "
    + PL("Treatment of Anal High-Grade Squamous Intraepithelial Lesions to Prevent Anal Cancer", "Palefsky", 2022, pmid=35704479, doi="10.1056/NEJMoa2201048") + ".",
    "Outcomes, median follow-up 25.8 months: 9 vs 21 anal cancers; 173 vs 402 per 100,000 person-years; 57% lower risk with treatment (95% CI 6-80), P=0.03; cumulative incidence at 48 months 0.9% vs 1.8%.",
    "Toxicity: serious adverse events 586 vs 568 (P=0.61); trial-related serious events 7 vs 1; no deaths related to the interventions.",
    "Conclusion: \"the risk of anal cancer was significantly lower with treatment for anal HSIL than with active monitoring.\"",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9717677")])

IRC = E("Infrared coagulation vs monitoring of anal HSIL (AIDS Malignancy Consortium)", "infrared coagulation ablation vs active monitoring, adults with HIV aged 27 or older", [
    "Randomised open-label trial, 120 patients (60 per arm), May 2011 - June 2014, 7 US sites. Primary endpoint: complete clearance of the index lesion at 12 months (a surrogate, not cancer).",
    "Goldstone SE, Lensing SY, Stier EA, et al. A randomized clinical trial of infrared coagulation ablation versus active monitoring of intra-anal high-grade dysplasia in adults with human immunodeficiency virus infection: an AIDS Malignancy Consortium trial. Clin Infect Dis 2019;68(7). "
    + PL("A Randomized Clinical Trial of Infrared Coagulation Ablation Versus Active Monitoring of Intra-anal High-grade Dysplasia in Adults With Human Immunodeficiency Virus Infection", "Goldstone", 2019, pmid=30060087, doi="10.1093/cid/ciy615") + ".",
    "Complete index-lesion clearance 62% vs 30%, risk difference 32% (95% CI 13-48), P&lt;.001. Treatment-related grade 1-2 events 87% vs 7% (anal pain 80%, bleeding 78%); no study-related serious events.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6588032")], tags=["Surrogate endpoint"])

RICHEL = E("Imiquimod vs topical 5-FU vs electrocautery for anal intraepithelial neoplasia (Amsterdam)", "three treatments in HIV-positive men who have sex with men", [
    "Open-label randomised trial, single centre, 156 randomised (54, 48 and 46 in the arms read). Primary endpoint: histological response 4 weeks after treatment, and recurrence to 72 weeks.",
    "Richel O, et al. Comparison of imiquimod, topical fluorouracil, and electrocautery for the treatment of anal intraepithelial neoplasia in HIV-positive men who have sex with men: an open-label, randomised controlled trial. Lancet Oncol 2013. "
    + PL("Comparison of imiquimod, topical fluorouracil, and electrocautery for the treatment of anal intraepithelial neoplasia in HIV-positive men who have sex with men", "Richel", 2013, pmid=23499546) + ".",
    "Complete response: imiquimod 24% (95% CI 15-37), 5-FU 17% (8-30), electrocautery 39% (26-54), p=0.027. Recurrence among responders 22% at 24 weeks, 46% at 48 weeks, 67% at 72 weeks. Grade 3-4 events 43%, 27% and 18%.",
    "Conclusion: \"Electrocautery is better than imiquimod and fluorouracil in the treatment of AIN\"; recurrence remains common.",
], read=[("QxMD abstract", "https://www.qxmd.com/r/23499546")], tags=["Abstract only", "Surrogate endpoint"])

VACC_MSM = E("Quadrivalent HPV vaccine in men who have sex with men (Palefsky 2011)", "quadrivalent HPV vaccine vs placebo, healthy men aged 16-26", [
    "Randomised, double-blind substudy of a placebo-controlled trial, 602 men; endpoints anal intraepithelial neoplasia (AIN) and persistent anal HPV 6/11/16/18 infection.",
    "Palefsky JM, Giuliano AR, Goldstone S, et al. HPV vaccine against anal HPV infection and anal intraepithelial neoplasia. N Engl J Med 2011. "
    + PL("HPV Vaccine against Anal HPV Infection and Anal Intraepithelial Neoplasia", "Palefsky", 2011, pmid=22029979) + ".",
    "Efficacy against HPV 6/11/16/18-related AIN: per protocol 77.5% (95% CI 39.6-93.3), intention to treat 50.3% (25.7-67.2). Against grade 2-3 AIN: 74.9% (8.8-95.4) and 54.2% (18.0-75.3). No vaccine-related serious adverse events.",
    "Conclusion (paraphrased): the vaccine reduced AIN, including grade 2-3, and may help reduce the risk of anal cancer.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/22029979"), ("NATAP report", "https://natap.org/2011/HIV/102711_01.htm")],
   tags=["Abstract only", "Surrogate endpoint"])

COSTA = E("Costa Rica Vaccine Trial: anal HPV endpoint (Kreimer 2011)", "bivalent HPV 16/18 vaccine vs hepatitis A vaccine, young women", [
    "Nested analysis of a randomised double-blind trial: one anal sample at the 4-year visit, 4210 women (1989 in the HPV-naive three-dose cohort).",
    "Kreimer AR, Gonzalez P, Katki HA, et al. Efficacy of a bivalent HPV 16/18 vaccine against anal HPV 16/18 infection among young women: a nested analysis within the Costa Rica Vaccine Trial. Lancet Oncol 2011;12(9):862-870. "
    + PL("Efficacy of a bivalent HPV 16/18 vaccine against anal HPV 16/18 infection among young women: a nested analysis within the Costa Rica Vaccine Trial", "Kreimer", 2011, pmid=21865087, doi="10.1016/S1470-2045(11)70213-3") + ".",
    "Efficacy against anal HPV 16/18 infection 83.6% (95% CI 66.7-92.8) in the restricted cohort and 62.0% (47.1-73.1) in the full cohort.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3172992")], tags=["Secondary analysis", "Surrogate endpoint"])

A5298 = E("ACTG A5298: quadrivalent HPV vaccine in adults with HIV aged 27 or older", "vaccine vs placebo", [
    "Randomised, double-blind phase III, 575 adults (288 vs 287) at 24 sites in the US and Brazil, 2012-2013; stopped early for futility. Primary endpoint: new persistent anal infection with a vaccine type.",
    "Wilkin TJ, Chen H, Cespedes MS, et al. A randomized, placebo-controlled trial of the quadrivalent human papillomavirus vaccine in human immunodeficiency virus-infected adults aged 27 years or older: AIDS Clinical Trials Group protocol A5298. Clin Infect Dis 2018;67(9):1339-1346. "
    + PL("A Randomized, Placebo-Controlled Trial of the Quadrivalent Human Papillomavirus Vaccine in Human Immunodeficiency Virus-Infected Adults Aged 27 Years or Older: AIDS Clinical Trials Group Protocol A5298", "Wilkin", 2018, pmid=29659751, doi="10.1093/cid/ciy274") + ".",
    "Median follow-up 3.4 years: efficacy against persistent anal infection 21% (95% CI -61% to 61%); biopsy-proven anal HSIL after week 52 16% in each arm (efficacy 0%).",
    "Conclusion: \"These results do not support HPV vaccination of HIV-infected adults aged >=27 years to prevent new anal HPV infections\".",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6186857")])

VACCAIN = E("VACCAIN-P (Amsterdam; NCT02087384)", "quadrivalent HPV vaccine vs placebo after treatment of high-grade AIN, HIV-positive men who have sex with men", [
    "Randomised, double-blind, placebo-controlled phase IV, 126 men (64 vs 62), 2014-2017. Primary endpoint: biopsy-proven high-grade AIN recurrence at 18 months.",
    "Gosens KCM, van der Zee RP, Siegenbeek van Heukelom ML, et al. HPV vaccination to prevent recurrence of anal intraepithelial neoplasia in HIV+ MSM. AIDS 2021;35(11):1753-1764. "
    + PL("HPV vaccination to prevent recurrence of anal intraepithelial neoplasia in HIV+ MSM", "Gosens", 2021, pmid=33966029, doi="10.1097/QAD.0000000000002928") + ".",
    "Recurrence at 18 months 68.8% vs 61.3%, P=0.38; RR 1.12 (95% CI 0.87-1.45).",
    "Conclusion: \"These findings do not support qHPV vaccination as a treatment adjuvant to prevent HGAIN recurrence in HIV+ MSM.\"",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8373452")], tags=["Surrogate endpoint"])

HARDER = E("HPV vaccination in males: systematic review (Harder 2018)", "HPV vaccine vs control in males", [
    "7 studies (4 randomised), 5294 participants, GRADE assessment; not pooled. Anal outcomes rest mainly on the 2011 trial in men who have sex with men.",
    "Harder T, Wichmann O, Klug SJ, et al. Efficacy, effectiveness and safety of vaccination against human papillomavirus in males: a systematic review. 2018. "
    + PL("Efficacy, effectiveness and safety of vaccination against human papillomavirus in males: a systematic review", "Harder", 2018, doi="10.1186/s12916-018-1098-3") + ".",
    "Efficacy against AIN2 61.9% (95% CI 21.4-82.8), moderate certainty; AIN3 46.8% (-20 to 77.9), low certainty; severe adverse events RR 0.73 (0.25-1.99).",
    "Conclusion: the evidence \"is limited ... due to the small number of relevant studies\", and effectiveness \"drops markedly in individuals who are already infected\", which supports early vaccination of boys.",
], read=[("PMC full text", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6050686")], tags=["Systematic review"])

PREV_INTRO = ("ANCHOR is the only randomised trial found with anal cancer as its endpoint. The IANS 2024 screening guideline that followed it is on the "
              + wiki("Anal_canal/Guidelines", "Guidelines page")
              + "; AJCC Version 9 removed Tis (HSIL) from cancer staging, citing ANCHOR.")

BOXES = [
    (RND, "after:Primary_Chemo-RT:_Chemo_comparisons", "Advanced and metastatic disease: randomised trials", ADV_INTRO,
     [POD1UM, INTERAACT, NCI9673, SCARCE, CARACAS, PALA]),
    (OV, "after:HIV_Disease", "HIV: chemoradiation outcomes", "", [HIV_MA]),
    (OV, "after:Epidemiology", "Preventing anal cancer: treatment of precancer and HPV vaccination", PREV_INTRO,
     [ANCHOR, IRC, RICHEL, VACC_MSM, COSTA, A5298, VACCAIN, HARDER]),
]

NAMES = {
    RND: ["POD1UM-303/InterAACT 2", "InterAACT", "NCI9673 Part B", "SCARCE PRODIGE 60", "CARACAS", "Pala 2023 meta-analysis"],
    OV: ["Camandaroba 2019 HIV meta-analysis", "ANCHOR", "AMC infrared coagulation trial", "Richel 2013 AIN trial",
         "Palefsky 2011 HPV vaccine trial", "Costa Rica Vaccine Trial anal analysis", "ACTG A5298", "VACCAIN-P", "Harder 2018 review"],
}

UNREADABLE = [
    "POD1UM-303: Lancet 2025 and Ann Oncol 2026 papers not opened; primary results from the abstract and ESMO 2024 abstract, final overall survival from congress reports; subgroup HRs not read.",
    "EA2176 (carboplatin-paclitaxel with or without nivolumab, phase III): no results found.",
    "No randomised trial of chemoradiation in people with HIV, and no randomised trial or meta-analysis of salvage surgery, was found.",
    "Palefsky 2011 and Richel 2013: abstracts only; volume, pages and DOI not read.",
]
