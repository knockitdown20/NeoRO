"""Breast topic A: whole-breast RT after breast-conserving surgery for invasive cancer (December 2026).

Covers moderate hypofractionation, 5-fraction whole-breast RT, tumour-bed boost and simultaneous integrated
or concurrent boost, and omission of RT in older women (RT vs endocrine therapy). Numbers were read at the
sources in each entry's "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/A_whole_breast.md). The FAST-Forward nodal substudy and guidelines are
handled by other topic modules.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs  # noqa: F401

BCT = "Breast/Early_breast/BCT"
RTBCT = "Breast/Early_breast/BCT/RT_in_BCT"
RAND = "Breast/Randomized"
TECH = "Breast/RT_technique"

# ---------------------------------------------------------------- moderate hypofractionation
START10 = E("UK START-A and START-B (START Trialists' Group)", "10-year results: 50 Gy in 25 fractions vs 41.6 Gy or 39 Gy in 13 (START-A); 50 Gy in 25 vs 40 Gy in 15 (START-B)", [
    "Two randomised phase III trials. Women after primary surgery (breast-conserving surgery or mastectomy) for early invasive breast cancer, pT1-3a N0-1. START-A n=2236; START-B n=2215.",
    "2013 -- Haviland JS, Owen JR, Dewar JA, et al. Lancet Oncol 2013;14(11):1086-1094. " + doi("10.1016/S1470-2045(13)70386-3") + ", " + pm(24055415) + ".",
    ("START-A (median follow-up 9.3 years, 139 locoregional relapses):", [
        "10-year locoregional relapse 41.6 Gy 6.3% (95% CI 4.7-8.5) vs 50 Gy 7.4% (5.5-10.0); HR 0.91 (0.59-1.38), p=0.65.",
        "39 Gy 8.8% (6.7-11.4); HR vs 50 Gy 1.18 (0.79-1.76), p=0.41.",
        "Moderate or marked breast induration, telangiectasia and breast oedema were significantly less common with 39 Gy than 50 Gy; no significant difference between 41.6 Gy and 50 Gy.",
    ]),
    ("START-B (median follow-up 9.9 years, 95 locoregional relapses):", [
        "10-year locoregional relapse 40 Gy 4.3% (3.2-5.9) vs 50 Gy 5.5% (4.2-7.2); HR 0.77 (0.51-1.16), p=0.21.",
        "Breast shrinkage, telangiectasia and breast oedema were significantly less common with 40 Gy.",
    ]),
    "Distant relapse and overall survival at 10 years: not reported here (not in the abstract).",
    "Conclusion: appropriately dosed hypofractionated RT is safe and effective for early breast cancer; the results support continued use of 40 Gy in 15 fractions.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/24055415/")], tags=["Numbers from the abstract"])

CHINA = E("China (Chinese Academy of Medical Sciences, Wang SL)", "43.5 Gy in 15 fractions + boost 8.7 Gy in 3 vs 50 Gy in 25 + boost 10 Gy in 5 after breast-conserving surgery", [
    "Multicentre randomised phase III non-inferiority trial (NCT01413269), 2010-2015. 734 patients (368 hypofractionated, 366 conventional) with T1-2 N0-3 invasive cancer; whole-breast RT with or without nodal RT, sequential tumour-bed boost in both arms. Primary endpoint 5-year local recurrence, non-inferiority margin 5%.",
    "2020 -- Wang SL, Fang H, Hu C, et al. J Clin Oncol 2020;38(31):3604-3614. " + doi("10.1200/JCO.20.01024") + ", " + pm(32780661) + ". Median follow-up 73.5 months.",
    ("Outcomes:", [
        "5-year local recurrence 1.2% (hypofractionated) vs 2.0% (conventional); HR 0.62 (95% CI 0.20-1.88); p=0.017 for non-inferiority.",
        "5-year locoregional recurrence 3.1% vs 3.8% (HR 1.15, p=0.725); DFS 93.0% vs 94.1% (HR 1.24, p=0.422); overall survival 97.5% vs 98.0% (HR 1.20, p=0.680).",
    ]),
    "Toxicity: acute grade 2-3 skin toxicity 3.0% vs 7.5% (p=0.019); no significant differences in other acute or late toxicity (lymphoedema, shoulder mobility, lung fibrosis, ischaemic heart disease). At 3 years (688 assessed): excellent or good cosmesis 89.0% vs 88.7%; breast pain 5.5% vs 5.8%; induration 6.1% vs 6.4%.",
    "Conclusion: conventional and hypofractionated RT with a tumour-bed boost may give similarly low local recurrence and toxicity.",
], read=[("ASCO Post (figures)", "https://ascopost.com/news/august-2020/hypofractionated-vs-conventionally-fractionated-radiotherapy-after-breast-conserving-surgery-in-women-with-breast-cancer"),
         ("BVS record (citation)", "https://pesquisa.bvsalud.org/bvsvs/resource/pt/mdl-32780661")],
   tags=["Numbers from a news report of the paper"])

DBCG = E("DBCG HYPO (Danish Breast Cancer Group)", "40 Gy in 15 fractions vs 50 Gy in 25, node-negative invasive cancer or DCIS", [
    "Randomised phase III non-inferiority trial (NCT00909818), 8 centres, 2009-2014. Age over 40, breast-conserving surgery for node-negative breast cancer or DCIS. 1882 randomised, 1854 consenting (50 Gy 937, 40 Gy 917); 1608 invasive adenocarcinoma, 246 DCIS. Primary endpoint grade 2-3 breast induration at 3 years.",
    "2020 -- Offersen BV, Alsner J, Nielsen HM, et al. J Clin Oncol 2020;38(31) (pages not read). " + doi("10.1200/JCO.20.01363") + ", " + pm(32910709) + ".",
    ("Outcomes:", [
        "3-year grade 2-3 induration: 50 Gy 11.8% (95% CI 9.7-14.1) vs 40 Gy 9.0% (7.2-11.1); risk difference -2.7% (-5.6 to 0.2), p=0.07. At 5 years 13% vs 11% (ASCO Post).",
        "9-year locoregional recurrence 3.3% (2.0-5.0) vs 3.0% (1.9-4.5); risk difference -0.3% (-2.3 to 1.7).",
        "9-year overall survival 93.4% (91.1-95.1) vs 93.4% (91.0-95.2).",
    ]),
    "Toxicity: telangiectasia, dyspigmentation, scar appearance, oedema and pain were low and similar or less frequent with 40 Gy. Cardiac and lung disease were rare and not influenced by fractionation.",
    "Conclusion: moderately hypofractionated breast RT did not increase breast induration compared with standard fractionation; other normal tissue effects were minimal and 9-year locoregional recurrence was low.",
], read=[("PubMed abstract", "https://www.pubmed.gov/32910709/"),
         ("ASCO Post", "https://ascopost.com/news/september-2020/breast-induration-with-hypofractionated-vs-standard-fractionated-radiotherapy-in-patients-with-early-breast-cancer-or-dcis")],
   tags=["Numbers from the abstract"])

MDA = E("MD Anderson (Shaitelman)", "42.56 Gy in 16 fractions + boost vs 50 Gy in 25 + boost", [
    "Randomised phase III, unblinded (NCT01266642). 287 women aged 40 or more with Tis-T2 N0-N1a disease after lumpectomy with negative margins (conventional 149, hypofractionated 138). "
    "Conventional: 50 Gy in 25 + boost 10 Gy in 5 (margin over 2 mm) or 14 Gy in 7 (margin under 2 mm). Hypofractionated: 42.56 Gy in 16 + boost 10 Gy in 4 or 12.5 Gy in 5. Primary endpoint long-term patient-reported toxicity; acute toxicity secondary.",
    ("2015 -- acute toxicity: Shaitelman SF, Schlembach PJ, Arzu I, et al. JAMA Oncol 2015;1(7):931-941. " + doi("10.1001/jamaoncol.2015.2666") + ", " + pm(26247543) + ".", [
        "Physician-reported acute grade 2 or worse toxicity (during RT or within 42 days): hypofractionated 47% vs conventional 78% (p&lt;0.001). Grade 2 or worse dermatitis 36% vs 69%; grade 1 or worse pruritus 54% vs 81%; grade 1 or worse breast pain 55% vs 74%; grade 2 or worse hyperpigmentation 9% vs 20%; grade 2 or worse fatigue 9% vs 17%; grade 3 or worse toxicity 0% vs 5% (p=0.007).",
        "At 6 months: grade 2 or worse fatigue 0% vs 6%; no difference in FACT-B total score (p=0.20); lack of energy favoured hypofractionation (OR 0.39, 95% CI 0.24-0.63).",
        "Conclusion: hypofractionated whole-breast RT appears to give less acute toxicity; findings are secondary and hypothesis-generating.",
    ]),
    ("2021 -- 5-year patient-reported outcomes and cosmesis: Weng JK, Lei X, Schlembach P, et al. Int J Radiat Oncol Biol Phys 2021;111(2):360-370. " + doi("10.1016/j.ijrobp.2021.05.004") + ", " + pm(33992718) + ". Median follow-up 48.3 months; 173 (60.3%) assessed at 5 years.", [
        "No difference between arms in patient-reported cosmesis (BCTOS, p=0.31; adverse cosmesis at 5 years 18.9% conventional vs 17.9% hypofractionated, p=0.86), pain (p=0.87), function (p=0.21), FACT-B TOI (p=0.23), body image (p=0.58) or physician-rated cosmesis (p=0.10).",
        "In women with cup size D or larger, hypofractionation gave better patient-reported cosmesis (interaction p=0.02).",
        "Local recurrence and survival were not reported in this paper.",
        "Conclusion: fractionation was not associated with differences in patient-reported outcomes or physician-rated cosmesis to 5 years.",
    ]),
], read=[("2015 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4635441"), ("2021 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9057640")])

# ---------------------------------------------------------------- meta-analyses
COCHRANE = E("Cochrane review (Hickey 2016)", "hypofractionated (over 2 Gy per fraction) vs conventional whole-breast RT after breast-conserving surgery", [
    "Meta-analysis. 9 studies, 8228 women.",
    "2016 -- Hickey BE, James ML, Lehman M, et al. Cochrane Database Syst Rev 2016;(7):CD003860. " + doi("10.1002/14651858.CD003860.pub4") + ", " + pm(27425588) + ".",
    ("Outcomes:", [
        "Local recurrence-free survival HR 0.94 (95% CI 0.77-1.15); 4 studies, 7095 women; high-quality evidence.",
        "Overall survival HR 0.91 (0.80-1.03); breast cancer-specific survival HR 0.91 (0.78-1.06) (3 studies, 5685 women); relapse-free survival HR 0.93 (0.82-1.05), moderate quality.",
        "Cosmetic outcome RR 0.90 (0.81-1.01); 4 studies, 2103 women.",
        "Acute skin toxicity RR 0.32 (0.22-0.45); 2 studies, 357 women. Late subcutaneous toxicity RR 0.93 (0.83-1.05); 4 studies, 5130 women.",
        "Fatigue at 6 months was lower with hypofractionation (1 study, 287 women).",
    ]),
    "Conclusion: fraction size over 2 Gy had no clinically meaningful effect on local recurrence, reduced acute toxicity, and did not appear to affect breast appearance, late toxicity or quality of life in selected women (mostly node-negative, tumours under 3 cm, clear margins).",
], read=[("Cochrane abstract", "https://cochranelibrary.com/cdsr/doi/10.1002/14651858.CD003860.pub4/pdf/CDSR/CD003860/CD003860_abstract.pdf")], tags=["Meta-analysis"])

VA2026 = E("US VA Evidence Synthesis Program review (Sowerby 2026)", "moderate hypofractionation, ultra-hypofractionation and external-beam partial breast RT vs conventional whole-breast RT", [
    "Systematic review and meta-analysis. Searched to March 2024; 39 randomised trials (25 moderate hypofractionation vs conventional; 8 ultra-hypofractionation vs moderate or conventional; 6 partial breast vs whole breast). GRADE ratings from 20 trials at low risk or some concerns of bias.",
    "2026 -- Sowerby C, Lemu K, Landsteiner A, et al. BMC Cancer 2026, published 25 June 2026 (volume and article number not read). " + doi("10.1186/s12885-026-16129-5") + ", " + pm(42343211, "PubMed (ID from a search listing)") + ".",
    ("Moderate hypofractionation vs conventional:", [
        "Overall survival RR 1.00 (95% CI 0.99-1.02), 7 trials, 9436 patients, high certainty. DFS RR 1.01 (0.97-1.04), 6 trials, 7574 patients, high certainty.",
        "Locoregional recurrence RR 0.98 (0.81-1.17), 6 trials, 7948 patients, high certainty (10-year absolute local recurrence 4.7% vs 4.8%).",
        "Acute grade 2 or worse skin toxicity RR 0.56 (0.31-1.00), low certainty; late grade 2 or worse skin toxicity at 5 years RR 0.94 (0.46-1.96), low certainty; acute grade 2 or worse pneumonitis RR 0.63 (0.25-1.61).",
    ]),
    ("Ultra-hypofractionation vs moderate hypofractionation or conventional:", [
        "Overall survival RR 0.996 (0.98-1.01), 2 trials, 5004 patients, high certainty. 5-year locoregional recurrence RR 0.74 (0.51-1.08), 1 trial (FAST-Forward), 4096 patients.",
        "Acute grade 2 or worse skin toxicity RR 0.71 (0.17-2.95), 5 trials, 1015 patients, very low certainty.",
    ]),
    "Conclusion: all approaches gave similar survival and recurrence, especially in early-stage disease; moderate hypofractionation and partial breast RT lowered acute toxicity; evidence on late toxicity and subgroups with ultra-hypofractionation is very uncertain.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13579765/")], tags=["Meta-analysis"])

GU2021 = E("Gu 2021 meta-analysis", "hypofractionated vs conventional RT after breast-conserving surgery", [
    "Meta-analysis of 14 randomised trials; 6072 hypofractionated and 4869 conventional patients.",
    "2021 -- Gu L, Dai W, Fu R, et al. Front Oncol 2021 (volume and article number not read). " + doi("10.3389/fonc.2021.753209") + ".",
    "Local recurrence HR 0.99 (95% CI 0.97-1.02), p=0.476 (4 trials); relapse-free survival HR 0.99 (0.97-1.02); overall survival HR 1.00 (0.97-1.03) (7 trials); excellent or good cosmesis RR 1.03 (0.95-1.12).",
    "Toxicity: acute skin toxicity RR 0.76 (0.61-0.94), moderate or marked RR 0.32 (0.15-0.69); induration RR 0.88 (0.79-0.97); atrophy RR 0.87 (0.80-0.95).",
    "Conclusion: no difference in local recurrence, relapse-free survival, overall survival or cosmesis; fewer toxicities with hypofractionation.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8518530/")], tags=["Meta-analysis"])

UHFMA = E("BMC Cancer 2026 meta-analysis", "ultra-hypofractionated post-operative RT for breast cancer", [
    "Systematic review and meta-analysis. Literature to 30 June 2025; 35 studies (7 randomised, 28 cohort), 9474 patients (4926 in randomised trials).",
    "2026 -- authors not read. BMC Cancer 2026. " + doi("10.1186/s12885-026-16020-3") + ".",
    "Randomised trials, ultra-hypofractionation vs moderate hypofractionation: grade 2 or worse acute dermatitis RR 0.84 (95% CI 0.48-1.47); late breast oedema RR 1.37 (0.50-3.75); breast shrinkage RR 1.02 (0.55-1.92); telangiectasia RR 0.79 (0.20-3.02).",
    "Regimens of 30 Gy or more vs under 30 Gy: acute dermatitis 28.85% vs 2.73%; late fibrosis 12.94% vs 1.90% (p&lt;0.01).",
    "Conclusion: ultra-hypofractionation is a safe and effective alternative in the short to mid term; larger randomised trials with longer follow-up are needed.",
], read=[("INCa Nota bene cancer summary", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-682-du-24-avril-2026/efficacy-and-safety-of-ultra-hypofractionated-post-operative-radiation-therapy-for-breast-cancer-a-systematic-review-and-meta-analysis")],
   tags=["Meta-analysis", "Numbers from a summary of the paper"])

# ---------------------------------------------------------------- five fractions
FAST10 = E("UK FAST", "50 Gy in 25 fractions vs 30 Gy or 28.5 Gy in 5 once-weekly fractions: 10-year results", [
    "Randomised phase III. 915 women, 18 UK centres, 2004-2007; age 50 or more, pT1-2 pN0 invasive cancer after breast-conserving surgery; no nodal RT, no boost, no cytotoxic chemotherapy. "
    "1:1:1 to 50 Gy in 25 (5 weeks), 30 Gy in 5 once weekly (6.0 Gy) or 28.5 Gy in 5 once weekly (5.7 Gy). Primary endpoint change in photographic breast appearance at 2 and 5 years.",
    "2020 -- Brunt AM, Haviland JS, Sydenham M, et al. J Clin Oncol 2020;38(28):3261-3272. " + doi("10.1200/JCO.19.02750") + ", " + pm(32663119) + ". Median follow-up 9.9 years.",
    ("Outcomes:", [
        "Photographic change at 2 or 5 years vs 50 Gy: 30 Gy OR 1.64 (95% CI 1.08-2.49), p=0.019; 28.5 Gy OR 1.10 (0.70-1.71), p=0.686.",
        "Physician-assessed moderate or marked breast normal tissue effects (all annual assessments): 30 Gy OR 2.12 (1.55-2.89), p&lt;0.001; 28.5 Gy OR 1.22 (0.87-1.72), p=0.248. Absolute difference vs 50 Gy at 10 years: 30 Gy +9% (1 to 18%), p=0.032; 28.5 Gy +5% (-2 to +13%), p=0.184. Any moderate or marked effect at 10 years in 14.0% (55/392).",
        "Alpha/beta for photographic change 2.7 Gy (1.5-3.9); 28 Gy in 5 fractions (95% CI 26-30) estimated to be isoeffective with 50 Gy in 25.",
        "Ipsilateral breast tumour recurrence: 11 events (50 Gy 3, 30 Gy 4, 28.5 Gy 4); cumulative incidence 0.7% (0.3-1.6) at 5 years and 1.3% (0.7-2.3) at 10 years. 96 deaths (30, 33, 33).",
    ]),
    "Conclusion: at 10 years normal tissue effects did not differ significantly between 28.5 Gy in 5 and 50 Gy in 25, but were higher after 30 Gy in 5; 28.5 Gy once weekly is radiobiologically comparable to 50 Gy in 25 for normal tissue effects.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7526720")])

FF10 = E("UK FAST-Forward", "40 Gy in 15 fractions vs 27 Gy or 26 Gy in 5 fractions over 1 week: 10-year results", [
    "Randomised phase III non-inferiority trial. 4110 patients enrolled 2011-2014 at 97 UK hospitals; intention-to-treat 4087 (40 Gy 1358, 27 Gy 1362, 26 Gy 1367); pT1-3 pN0-1 after breast-conserving surgery or mastectomy. Primary endpoint ipsilateral breast tumour recurrence. The 5-year report (Lancet 2020) is in the book above.",
    "2026 -- Brunt AM, et al. Lancet Oncol 2026, published online 20 May 2026 (volume, pages and DOI not read), " + pm(42134381, "PubMed (ID from a search listing)") + ". First presented at ESTRO 2025. Median follow-up 10.1 years.",
    ("Outcomes:", [
        "10-year ipsilateral breast tumour recurrence: 40 Gy 3.6% (95% CI 2.7-4.9; 45 events) vs 27 Gy 2.9% (2.1-4.0; 41 events) vs 26 Gy 2.1% (1.5-3.1; 30 events). Absolute differences vs 40 Gy: 27 Gy -0.4%, 26 Gy -1.2% (confidence intervals not read). Reported as estimates, without a new formal non-inferiority test.",
        "10-year locoregional recurrence 4.5%, 4.0% and 3.4%.",
        "Clinician-assessed moderate or marked breast or chest wall normal tissue effects at 10 years: 40 Gy 13.1% (100/765), 27 Gy 19.3% (157/814), 26 Gy 14.4% (111/770). Breast shrinkage and induration were more frequent with 27 Gy.",
        "Overall survival, distant relapse and hazard ratios: not read.",
    ]),
    "The randomised axillary (nodal) substudy reported in the same paper is not summarised here.",
    "Conclusion: long-term follow-up supports 26 Gy in 5 fractions over 1 week as safe and effective for breast or chest wall RT; 27 Gy gives more late effects.",
], read=[("ASCO Post", "https://ascopost.com/news/june-2026/long-term-outcomes-of-adjuvant-hypofractionated-radiotherapy-for-breast-cancer/"),
         ("OncoDaily", "https://oncodaily.com/oncolibrary/breast-oncology/fast-forward-26"),
         ("ICR news", "https://www.icr.ac.uk/about-us/icr-news/detail/one-week-radiotherapy-course-shown-to-be-safe-and-effective-in-the-long-term-for-early-stage-breast-cancer")],
   tags=["Numbers from a news report of the paper"])

HYPORT = E("HYPORT-Adjuvant (India, Tata Memorial and others)", "26 Gy in 5 fractions vs 40 Gy in 15, after breast-conserving surgery or mastectomy, with or without nodal RT", [
    "Multicentre randomised phase III non-inferiority trial (NCT03788213), about 2200 patients. Primary endpoint locoregional control.",
    "Efficacy: the locoregional control results had not been published as of July 2026; no efficacy report was found from the 2026 ASTRO, ESMO or SABCS meetings.",
    "2026 -- ESTRO 2026 proffered paper 3286: Chatterjee S, Chakraborty S, Ahmed R, et al. Radiother Oncol (ESTRO 2026 abstract book part I, p. S296). First 500 patients; 365 (73%) had regional nodal RT. Global quality of life at 12 months 72.3 (95% CI 69.1-75.4) with 5 fractions vs 72.1 (67.4-76.8) with 15. Arm swelling or tenderness rated quite a bit or very much at 18 months: 12.8% (15 fractions) vs 5.5% (5 fractions).",
    "2026 -- full quality-of-life paper: Radiother Oncol 2026, article ID S0167-8140(26)00415-9 (authors and volume not read). 2173 evaluable, 1508 (69.4%) with nodal RT. Global quality of life at 18 months 71.75 (15 fractions) vs 71.80 (5 fractions), no significant difference; no interaction between nodal RT and fractionation. Moderate or severe arm swelling or tenderness at 18 months 7.6% vs 5.7%. Fewer than 50% completed the 18-month questionnaire.",
    "Conclusion (quality-of-life reports): RT in 5 fractions, including nodal RT, did not cause a clinically meaningful decline in quality of life. Efficacy results are awaited.",
], read=[("ESTRO 2026 abstract book", "https://online.flippingbook.com/view/701322381/304/"), ("OncoDaily", "https://oncodaily.com/radiotherapy/hyport-adjuvant-trial")],
   tags=["Congress report only", "Early results only"])

YOHAI5 = E("YO-HAI5 (Belgium, Ghent and 2 other centres)", "28.5 Gy in 5 fractions over 12 days (boost 31 Gy) vs 40.05 Gy in 15 (boost 46.8 Gy), simultaneous integrated boost", [
    "Randomised phase III multicentre non-inferiority trial (NCT03677427). 488 women, 2017-2023, after breast-conserving surgery; whole-breast RT with or without simultaneous integrated boost (about 90% had one) and with or without nodal RT (5 x 5.4 Gy in the 5-fraction arm). Primary endpoint photographic breast retraction at 2 years; non-inferiority margin 10%.",
    ("2020 -- acute toxicity, first 200 patients (single institution): Van Hulle H, Vakaet V, Monten C, et al. The Breast 2020;55:105-111. " + doi("10.1016/j.breast.2020.12.009") + ", " + pm(33401157) + ". Assessed 2-4 weeks after RT.", [
        "Physician-assessed, 5 fractions (n=105) vs 15 fractions (n=94): breast pain 27.6% vs 50.0% (p=0.002); fatigue 11.4% vs 39.4% (p&lt;0.0001); oedema 23.8% vs 46.8% (p=0.001); dermatitis 58.1% vs 77.7% (p=0.003); desquamation 14.3% vs 23.4% (p=0.1); grade 2 dermatitis 16.2% vs 20.2%; no grade 3 or worse.",
        "Decline of 10 points or more in global health status 15% vs 32% (p=0.005); decline in breast symptoms 30% vs 60% (p=0.0002).",
    ]),
    ("2026 -- primary endpoint, ESTRO 2026 digital poster: Van Greveling A, Post G, Donnay L, ..., De Caluw&eacute; A. Radiother Oncol (ESTRO 2026 abstract book part I, p. S250). Median follow-up 35.5 months.", [
        "2-year photographs available for 303 patients (62%, because of COVID-19).",
        "Breast retraction: 15 fractions 24.7% (37/150) vs 5 fractions 27.6% (40/145); difference 2.9% (90% CI -5.4 to 11.2). Non-inferiority was not shown (upper bound above the 10% margin).",
        "Grade 1 fibrosis more frequent with 5 fractions but already imbalanced at baseline (45% vs 31%); grade 3 fibrosis about 1% in each arm.",
        "22 breast cancer events (15 fractions 6, 5 fractions 16); DFS difference p=0.055.",
        "Conclusion: non-inferiority of 5 fractions could not be shown; grade 2-3 fibrosis was not increased and the 5-fraction regimen with integrated boost appeared safe and well tolerated.",
    ]),
], read=[("2020 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7785945"), ("ESTRO 2026 abstract book", "https://online.flippingbook.com/view/701322381/258/")],
   tags=["Congress report only", "Early results only"])

MC1635 = E("Mayo Clinic MC1635 (USA)", "25 Gy in 5 fractions (boost 30 Gy) vs 40 Gy in 15 (boost 48 Gy), with protons or photons", [
    "Randomised phase III (NCT03324802), 107 patients (hypofractionated 54, ultra-hypofractionated 53); pT0-3 pN0-1 after breast-conserving surgery, whole-breast RT without nodal RT. Protons or 3D photons were chosen, not randomised; randomisation was stratified by modality. Primary endpoint complication rate (grade 3 or worse late adverse event or decline in cosmesis). Small trial, not powered for efficacy.",
    "2025 -- Vargas C, Corbin K, McGee L, et al. Front Oncol 2025;15:1557207. " + doi("10.3389/fonc.2025.1557207") + ". Median follow-up 51 months.",
    ("Outcomes:", [
        "No grade 3 or worse events. Grade 2 or worse events: photons 5 fractions 0/26, photons 15 fractions 0/28, protons 5 fractions 1/27 (3.7%), protons 15 fractions 4/26 (15.4%) (p=0.01). Grade 2 dermatitis at end of RT 7.4% (15 fractions) vs 1.9% (5 fractions) (p=0.36).",
        "No invasive local failures at 5 years (local control, breast cancer-specific and overall survival 100%); 4 breast cancer events (2 DCIS, 1 nodal, 1 distant); DFS 96% (95% CI 91-100).",
        "Patient-reported outcomes at the end of RT favoured 5 fractions (skin burns p=0.002; itching p=0.017; colour change p&lt;0.001).",
    ]),
    "Conclusion: 5 fractions gave excellent local control, little grade 2 toxicity and fewer patient-reported events; comparisons of protons and photons are exploratory.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1557207/full")])

# ---------------------------------------------------------------- boost and integrated boost
EORTC20 = E("EORTC 22881-10882 (boost vs no boost)", "16 Gy boost vs no boost after 50 Gy whole-breast RT: 20-year results", [
    "Randomised phase III (NCT02295033). 5318 patients, 1989-1996 (no boost 2657, boost 2661).",
    "2015 -- Bartelink H, Maingon P, Poortmans P, et al. Lancet Oncol 2015;16(1):47-56. " + doi("10.1016/S1470-2045(14)71156-8") + ", " + pm(25500422) + ". Median follow-up 17.2 years.",
    ("Outcomes:", [
        "20-year overall survival 59.7% (99% CI 56.3-63.0) with boost vs 61.1% (57.6-64.3) without; HR 1.05 (99% CI 0.92-1.19), p=0.323.",
        "Ipsilateral breast tumour recurrence as first failure: 354 (13%) without boost vs 237 (9%) with boost; HR 0.65 (99% CI 0.52-0.81), p&lt;0.0001. 20-year cumulative incidence 16.4% (14.1-18.8) vs 12.0% (9.8-14.4).",
        "Mastectomy as first salvage: 79% (279/354) without boost vs 75% (178/237) with boost.",
    ]),
    "Toxicity: 20-year severe fibrosis 1.8% (1.1-2.5) without boost vs 5.2% (3.9-6.4) with boost, p&lt;0.0001.",
    "Conclusion: the boost did not affect long-term overall survival but improved local control, with the largest absolute benefit in young patients, at the cost of more moderate to severe fibrosis; the authors suggest most patients over 60 may be able to avoid the boost.",
], read=[("abstract (Folia, Fribourg)", "https://folia.unifr.ch/global/documents/21280"), ("citation (Archive ouverte UNIGE)", "https://archive-ouverte.unige.ch/unige:74124")],
   tags=["Numbers from the abstract"])

YOUNG = E("Young Boost Trial (Netherlands, France, Germany; NKI)", "16 Gy vs 26 Gy boost after 50 Gy in 25 fractions, age 50 or under", [
    "Randomised phase III. 2421 patients, 2004-2011, 32 centres; age 50 or under, pT1-2 N0-2 invasive cancer, wide local excision with microscopically free margins. Boost 16 Gy (n=1211) vs 26 Gy (n=1210); simultaneous integrated boost in 35% of each arm. Most also had chemotherapy. Primary endpoint 10-year local control.",
    "2024 -- Bosma S, et al. EBCC 2024 (abstract 4LBA) and ESTRO 2024; published at the same time in Eur J Cancer 2024 (citation not read). Median follow-up 11.7 years.",
    ("Outcomes:", [
        "10-year local recurrence 16 Gy 4.2% (95% CI 3.4-5.8) vs 26 Gy 2.8% (1.9-3.9); competing-risk HR 0.61 (0.39-0.96), p=0.032; 109 events (61 vs 48). ASCO Post and the press release give 4.4% for the 16 Gy arm; the journal paper was not read.",
        "Moderate or severe fibrosis 27% (16 Gy) vs 48% (26 Gy) (press release; time point not stated).",
        "Satisfactory cosmesis at 4 years: physician 65% vs 52% (p&lt;0.0001); patient 63% vs 53% (p=0.0007); BCCT.core 67% vs 55% (p=0.009).",
        "No difference in 10-year overall survival was reported (figures not read).",
    ]),
    "Conclusion: local recurrence was very low in both arms; the small absolute gain with 26 Gy must be weighed against more fibrosis and worse cosmesis.",
], read=[("Maastro slides", "https://maastro.nl/media/MaastroScienceDay2024-YoungBoostPrimaryEndpoint10-yr-LiesbethBoersma.pdf"),
         ("ASCO Post", "https://ascopost.com/news/march-2024/low-dose-radiotherapy-boost-in-young-patients-with-breast-cancer/"),
         ("EurekAlert press release", "https://www.eurekalert.org/news-releases/1038057")],
   tags=["Congress report only"])

IMPORTHIGH = E("UK IMPORT HIGH", "sequential boost vs simultaneous integrated boost to 48 Gy or 53 Gy in 15 fractions", [
    "Multicentre phase III non-inferiority open-label trial. 2617 women, 2009-2015; pT1-3 pN0-3a M0 after breast-conserving surgery, higher risk of local recurrence. "
    "Control (n=871): 40 Gy in 15 whole breast + 16 Gy in 8 sequential boost. Test 1 (n=874): 36 Gy whole breast, 40 Gy partial breast and 48 Gy integrated boost, all in 15 fractions. Test 2 (n=872): 36, 40 and 53 Gy in 15. Primary endpoint ipsilateral breast tumour recurrence; non-inferiority margin 3% absolute excess.",
    "2023 -- Coles CE, Haviland JS, Kirby AM, et al. Lancet 2023, published 24 June 2023 (volume and pages not read). " + doi("10.1016/S0140-6736(23)00619-0", "doi:10.1016/S0140-6736(23)00619-0 (derived from the article ID, not checked)") + ". Median follow-up 74 months.",
    ("Outcomes:", [
        "Recurrence events 20, 21 and 35. 5-year ipsilateral breast tumour recurrence: control 1.9% (95% CI 1.2-3.1); 48 Gy 2.0% (1.2-3.2); 53 Gy 3.2% (2.2-4.7).",
        "Absolute differences vs control: 48 Gy 0.1% (-0.8 to 1.7), non-inferior; 53 Gy 1.4% (0.03 to 3.8).",
    ]),
    "Toxicity: 5-year clinician-reported moderate or marked breast induration 11.5% (control), 10.6% (48 Gy, p=0.40), 15.5% (53 Gy, p=0.015).",
    "Conclusion: 5-year recurrence was below the expected 5% in all groups whatever the boost sequence; the 48 Gy integrated boost was non-inferior, dose escalation to 53 Gy gave no advantage and more induration, and the integrated boost reduces hospital visits.",
], read=[("ICR repository", "https://repository.icr.ac.uk/items/e111c85c-668c-40e9-87b4-12d164f53db5"),
         ("ASCO Post", "https://ascopost.com/news/june-2023/dose-escalated-simultaneous-integrated-boost-radiotherapy-for-early-stage-breast-cancer/")])

RTOG1005 = E("NRG Oncology/RTOG 1005", "40 Gy in 15 fractions with concurrent boost (48 Gy in 15) vs whole-breast RT (50 Gy in 25 or 42.7 Gy in 16) + sequential boost", [
    "Phase III open-label non-inferiority trial (NCT01349322), 2011-2014. 2255 higher-risk patients after lumpectomy and axillary surgery. Sequential arm (n=1118): whole breast 50 Gy in 25 or 42.7 Gy in 16 + boost 12 Gy in 6 or 14 Gy in 7. Concurrent arm (n=1137): whole breast 40 Gy in 15 + concurrent boost 8 Gy in 15 fractions (tumour bed 48 Gy in 15). 3D-CRT or IMRT. First presented at ASTRO 2022.",
    "2026 -- Vicini F, et al. J Clin Oncol 2026. " + doi("10.1200/JCO-25-02465") + " (volume and pages not read). Median follow-up 7.3 years.",
    ("Outcomes:", [
        "56 ipsilateral breast recurrences. 5-year recurrence 2.1% (sequential) vs 1.9% (concurrent); 7-year 2.2% vs 2.6%; HR 1.31 (95% CI 0.84-2.04; reference arm not stated in the source); p=0.037 for non-inferiority (criterion met).",
        "Overall survival 95.6% vs 95.1% at 5 years; 93.5% vs 93.6% at 7 years.",
    ]),
    "Toxicity: grade 2 or worse treatment-related adverse events infrequent; no difference in grade 3-4 events (p=0.81). Physician-rated excellent or good cosmesis at 3 years 85.9% vs 82.4% (p=0.34).",
    "Conclusion: a concurrent boost during whole-breast RT gave non-inferior in-breast recurrence compared with a sequential boost, without worse toxicity or cosmesis, and shortens treatment.",
], read=[("ASCO Post", "https://ascopost.com/articles/2026/05-may/recurrence-with-concurrent-or-sequential-radiation-dose-escalation-to-the-surgical-cavity-in-high-risk-early-breast-cancer/")],
   tags=["Numbers from a news report of the paper"])

HYPOSIB = E("HYPOSIB (ARO, Germany-led, international)", "40 Gy in 16 fractions with integrated boost to 48 Gy vs standard whole-breast RT with boost (conventional or hypofractionated, integrated or sequential)", [
    "International randomised non-inferiority trial (NCT02474641). 2310 randomised; 2179 in the per-protocol non-inferiority analysis. Primary endpoint DFS; after a blinded interim analysis showed few events, the non-inferiority margin was set at HR 1.757. Control doses were not given in the source.",
    "2024 -- Krug D, et al. DEGRO 2024 congress report. Median follow-up 52.9 months.",
    ("Outcomes:", [
        "141 DFS events (75 vs 66). 5-year DFS 92.0% vs 92.2%; HR 1.10 (95% CI 0.78-1.54), within the non-inferiority margin.",
        "31 local recurrences (16 in the experimental arm). 5-year local control 98.2% vs 98.0% (HR 1.08, p=0.84). 5-year overall survival 98.2% vs 97.9% (HR 0.78, p=0.48).",
        "Toxicity and cosmesis: not reported in the source.",
    ]),
    "Conclusion (lead investigator): non-inferiority of hypofractionated whole-breast RT with integrated boost against standard approaches was shown. No journal paper was found.",
], read=[("DEGRO 2024 newsletter", "https://www.degro.org/wp-content/uploads/2024/06/DEGRO24-NL-3-Krug-1.pdf")],
   tags=["Congress report only"])

# ---------------------------------------------------------------- omission and older patients
PRIME10 = E("PRIME II (UK, Greece, Australia, Serbia)", "breast-conserving surgery and endocrine therapy with or without whole-breast RT, age 65 or over: 10-year results", [
    "Randomised phase III. 1326 women aged 65 or more, hormone receptor-positive, pN0, T1-T2 up to 3 cm, clear margins (grade 3 or lymphovascular invasion allowed, but not both), on adjuvant endocrine therapy. Whole-breast RT 40-50 Gy (n=658) vs no RT (n=668). The 5-year report (Lancet Oncol 2015) is in the book.",
    "2023 -- Kunkler IH, Williams LJ, Jack WJL, Cameron DA, Dixon JM. N Engl J Med 2023;388(7):585-594. " + doi("10.1056/NEJMoa2207586") + ", " + pm(36791159) + ". Median follow-up 9.1 years.",
    ("Outcomes:", [
        "10-year local recurrence: no RT 9.5% (95% CI 6.8-12.3) vs RT 0.9% (0.1-1.7); HR 10.4 (4.1-26.1), p&lt;0.001.",
        "By oestrogen receptor level: ER-high, no RT 8.6% (5.7-11.4) vs RT 1.0% (0.1-1.9), HR 8.23 (3.24-20.85); ER-low, no RT 19.1% (8.2-29.9) vs no local recurrences with RT.",
        "Regional recurrence did not differ substantially (figures not read). 10-year distant recurrence as first event 1.6% (0.4-2.8) no RT vs 3.0% (1.4-4.5) RT.",
        "10-year overall survival 80.8% (77.2-84.3) vs 80.7% (76.9-84.3); breast cancer-specific survival 97.4% (96.0-98.8) vs 97.9% (96.5-99.2); DFS 68.9% (64.7-73.0) vs 76.3% (72.5-80.2). Breast cancer deaths 16 vs 15.",
    ]),
    "Conclusion: omitting RT was associated with more local recurrence but no detriment to overall survival, distant recurrence or breast cancer-specific survival in women aged 65 or more with low-risk hormone receptor-positive early breast cancer.",
], read=[("ASCO Post", "https://ascopost.com/articles/2023/02-february/prime-ii-trial-breast-conserving-surgery-with-or-without-radiotherapy-in-early-breast-cancer/"),
         ("ESMO news", "https://esmo.org/oncology-news/radiotherapy-can-be-safely-omitted-in-older-women-with-low-risk-hr-positive-early-breast-cancer-treated-with-adjuvant-endocrine-therapy"),
         ("Sperk commentary (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10133080/"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/post-surgical-radiation-omission-did-not-raise-breast-cancer-distant-recurrence")],
   tags=["Numbers from a news report of the paper"])

EUROPA = E("EUROPA (Italy and Slovenia)", "RT alone vs endocrine therapy alone after breast-conserving surgery, age 70 or over, luminal A-like cancer", [
    "Phase III non-inferiority randomised trial (NCT04134598). 731 women aged 70 or more randomised 2021-2024 at 17 Italian sites and 1 Slovenian site; low-risk luminal A-like early breast cancer after breast-conserving surgery. "
    "Endocrine therapy (aromatase inhibitor or tamoxifen, 5-10 years; n=366) vs RT (whole or partial breast, 26-40 Gy in 5-15 fractions; n=365). Co-primary endpoints: change in global health status (EORTC QLQ-C30) at 24 months, and 5-year ipsilateral breast tumour recurrence.",
    "2024/2025 -- preplanned interim analysis: Meattini I, et al. Lancet Oncol 2025;26(1):37-50 (online 12 December 2024). " + doi("10.1016/S1470-2045(24)00661-2") + ", " + pm(39675376) + ". Presented at SABCS 2024. 207 patients analysed (RT 104, endocrine therapy 103); median follow-up 23.9 months.",
    ("Outcomes:", [
        "Age-adjusted mean change in global health status at 24 months: RT -3.40 (95% CI -7.82 to 1.03; p=0.13) vs endocrine therapy -9.79 (-14.45 to -5.13; p&lt;0.0001); difference 6.39 (0.14-12.65), p=0.045, in favour of RT.",
        "Treatment-related adverse events 67% (RT) vs 85% (endocrine therapy); grade 3-4 events only with endocrine therapy (arthralgia 7%, pelvic organ prolapse 3%, others 2% each). Serious adverse events 15% in each arm; no treatment-related deaths.",
        "Ipsilateral breast tumour recurrence (co-primary endpoint): not yet reported.",
    ]),
    "Conclusion: endocrine therapy was associated with a greater decline in quality of life than RT at 24 months; disease-control data and full accrual are needed.",
], read=[("ASCO Post", "https://ascopost.com/news/january-2025/hrqol-with-endocrine-therapy-vs-radiotherapy-after-breast-conserving-surgery-in-older-women-with-luminal-a-like-early-breast-cancer"),
         ("PubMed (citation)", "https://pubmed.ncbi.nlm.nih.gov/39675376/")],
   tags=["Early results only"])

# ---------------------------------------------------------------- Breast/Early_breast/BCT
TOP_BCT = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3>\n"
    "<p>Newer level-1 evidence on whole-breast RT after breast-conserving surgery:</p>\n<ul>\n"
    "<li><b>Moderate hypofractionation</b> (40 Gy in 15 fractions or similar): 10-year START-A and START-B, 9-year DBCG HYPO and the Chinese trial with a boost found no worse locoregional control than 50 Gy in 25. "
    "A Cochrane review (2016) and a 2026 review of 25 trials found no difference in local recurrence or survival and less acute skin toxicity.</li>\n"
    "<li><b>Five fractions</b>: in FAST-Forward at 10 years, recurrence in the breast was 2.1% with 26 Gy in 5 fractions vs 3.6% with 40 Gy in 15, with similar late effects for 26 Gy and more for 27 Gy. "
    "In FAST, 28.5 Gy in 5 once-weekly fractions gave late effects similar to 50 Gy in 25 at 10 years. YO-HAI5 (congress abstract) did not show non-inferiority for breast retraction at 2 years; HYPORT-Adjuvant efficacy results are awaited.</li>\n"
    "<li><b>Boost</b>: at 20 years in EORTC 22881 the 16 Gy boost lowered recurrence in the breast (12.0% vs 16.4%) without changing overall survival, with more severe fibrosis. "
    "In the Young Boost Trial (age 50 or under), 26 Gy vs 16 Gy lowered 10-year local recurrence from about 4.2% to 2.8%, with more fibrosis and worse cosmesis.</li>\n"
    "<li><b>Integrated or concurrent boost</b>: a 48 Gy integrated boost in 15 fractions was non-inferior to a sequential boost in IMPORT HIGH (53 Gy gave more induration), as was a concurrent boost in RTOG 1005 and, in a congress report, in HYPOSIB.</li>\n"
    "<li><b>Omitting RT in older women</b>: at 10 years in PRIME II (age 65 or over, on endocrine therapy) local recurrence was 9.5% without RT vs 0.9% with RT, with no difference in overall survival. "
    "In EUROPA (age 70 or over), quality of life at 24 months fell less with RT alone than with endocrine therapy alone; recurrence results are awaited.</li>\n"
    "</ul>\n"
    "<p>Details are in the green boxes under Tumor bed boost, Hypofractionation (and its two subheadings) and Older Age below. "
    "See also " + wiki("Breast/Randomized", "Randomized trials") + ", " + wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation") + " and "
    + wiki("Breast/DCIS", "DCIS") + ". Grey tags mark results seen only in congress or news reports.</p>"))

NOTE_BOOST = HTML("after:Tumor_bed_boost", (
    "<p><b>Update:</b> the trial listed below as \"Netherlands - Ongoing\" (16 Gy vs 26 Gy boost in young women) is the Young Boost Trial. "
    "Its primary 10-year results were presented in 2024 and are summarised in the box below.</p>"))

NOTE_HYPO = HTML("after:Hypofractionation", (
    "<p><b>Update and correction:</b> the two trials listed below as ONGOING have reported. "
    "MRC FAST gave 30 Gy or 28.5 Gy in 5 <i>once-weekly</i> fractions over 5 weeks (only the 50 Gy arm had 25 daily fractions); its 10-year results (Brunt, J Clin Oncol 2020) are under Ultrahypofractionation below. "
    "MRC IMPORT HIGH enrolled 2617 women, had ipsilateral breast tumour recurrence as its primary endpoint, and reported in 2023 (Coles, Lancet 2023); see the box under Tumor bed boost above.</p>"))

add(BCT, "BCT: START 10-year, DBCG HYPO, China (Wang), MD Anderson, FAST 10-year, FAST-Forward 10-year, HYPORT-Adjuvant, YO-HAI5, MC1635, "
         "EORTC boost 20-year, Young Boost, IMPORT HIGH, RTOG 1005, HYPOSIB, PRIME II 10-year, EUROPA; Cochrane, VA, Gu and ultra-hypofractionation meta-analyses",
    TOP_BCT,
    NOTE_BOOST,
    S("after:Tumor_bed_boost", "Newer randomised trials: boost dose and integrated or concurrent boost", [EORTC20, YOUNG, IMPORTHIGH, RTOG1005, HYPOSIB]),
    NOTE_HYPO,
    S("after:Hypofractionation", "Meta-analyses of hypofractionated whole-breast RT", [COCHRANE, GU2021, VA2026, UHFMA]),
    S("after:Moderate_Hypofractionation_(&lt;=3_Gy/fx)", "Newer randomised trials and long-term results", [START10, DBCG, CHINA, MDA]),
    S("after:Ultrahypofractionation_(&gt;3_Gy/fx)", "Newer randomised trials and long-term results: 5 fractions", [FF10, FAST10, HYPORT, YOHAI5, MC1635]),
    S("after:Older_Age", "Newer randomised trials in older women", [PRIME10, EUROPA]),
    )

# ---------------------------------------------------------------- Breast/Early_breast/BCT/RT_in_BCT
TOP_RTBCT = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3>\n<ul>\n"
    "<li>The table below lists older trials of breast-conserving surgery with or without RT. The most recent large randomised report is the 10-year PRIME II result (2023): in women aged 65 or over with low-risk "
    "hormone receptor-positive cancer on endocrine therapy, local recurrence was 9.5% without RT vs 0.9% with RT, and overall survival was the same (80.8% vs 80.7%).</li>\n"
    "</ul>\n"
    "<p>Details are in the box below. Other trials of RT omission and of RT vs endocrine therapy (EUROPA) are on the "
    + wiki("Breast/Early_breast/BCT", "BCT") + " page under Older Age.</p>"))

add(RTBCT, "RT in BCT: PRIME II 10-year results",
    TOP_RTBCT,
    S("after:BCS_+/-_RT", "Newer long-term results", [PRIME10]),
    )

# ---------------------------------------------------------------- Breast/Randomized
NOTE_ABCSG = HTML("after:BCS_+_Tamoxifen_+/-_RT", (
    "<p><b>Correction:</b> in the ABCSG 8A 5-year line below, the local recurrence figures are the wrong way round. "
    "They should read RT 0.4% vs no RT 5.1%, as on the " + wiki("Breast/Early_breast/BCT", "BCT") + " page, which matches the trial's conclusion that RT reduces local relapse.</p>"))

NOTE_START = HTML("after:RT:_Hypofractionation_vs._standard_fractionation", (
    "<p><b>Update:</b> the bare link below to the 10-year follow-up of START-A and START-B (Haviland, Lancet Oncol 2013) is summarised in the box that follows.</p>"))

add(RAND, "Randomized: ABCSG 8A correction; PRIME II 10-year, EUROPA; START 10-year, DBCG HYPO, China, MD Anderson, FAST, FAST-Forward 10-year, YO-HAI5 and meta-analyses; "
          "EORTC boost 20-year, Young Boost; IMPORT HIGH, RTOG 1005, HYPOSIB",
    NOTE_ABCSG,
    S("after:BCS_+_Tamoxifen_+/-_RT", "Newer randomised trials in older women", [PRIME10, EUROPA]),
    NOTE_START,
    S("after:RT:_Hypofractionation_vs._standard_fractionation", "Newer randomised trials and long-term results", [START10, DBCG, CHINA, MDA, FAST10, FF10, YOHAI5]),
    S("after:RT:_Hypofractionation_vs._standard_fractionation", "Meta-analyses", [COCHRANE, GU2021, VA2026, UHFMA]),
    S("after:RT_Boost_vs._no_boost", "Newer long-term results and boost dose", [EORTC20, YOUNG]),
    S("after:Whole_Breast_2D/3D_vs._IMRT_(including_SIB)", "Integrated or concurrent boost vs sequential boost", [IMPORTHIGH, RTOG1005, HYPOSIB]),
    )

# ---------------------------------------------------------------- Breast/RT_technique
add(TECH, "RT technique: MC1635 (protons or photons, 5 vs 15 fractions)",
    S("after:Clinical", "Randomised trial including proton whole-breast RT", [MC1635],
      intro="Modality was chosen, not randomised; the randomisation was of fractionation, stratified by modality."),
    )
