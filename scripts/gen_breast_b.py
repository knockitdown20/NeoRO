"""NeoRO breast topic B: partial breast irradiation (PBI/APBI) vs whole breast irradiation (December 2026).

Covers external beam PBI (IMPORT LOW, RAPID, NSABP B-39/RTOG 0413, Florence, DBCG PBI, IRMA, HYPAB, Barcelona, OPAR),
multicatheter brachytherapy (GEC-ESTRO) and intraoperative RT (TARGIT-A long-term reports, ELIOT long-term, TARGIT-B).
Numbers were read at the sources in each entry's "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/B_partial_breast.md). Guidelines are left to topic G.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag  # noqa: F401
from breast_common import add, GR, refs  # noqa: F401

PBI = "Breast/Partial_breast_irradiation"
RND = "Breast/Randomized"
BCT = "Breast/Early_breast/BCT"
PBI_LINK = wiki(PBI, "Partial breast irradiation")

NEWS = "Numbers from a news report of the paper"

# ------------------------------------------------------------------ external beam PBI
IMPORT_LOW = E("UK IMPORT LOW (CRUK/06/003)", "partial breast vs reduced-dose vs whole breast RT, all in 15 fractions", [
    "Randomized 1:1:1, open-label, non-inferiority, phase III; 30 UK centres. 2018 women (2016 analysed) recruited 2007-2010: age 50 or more, "
    "breast-conserving surgery, unifocal invasive ductal carcinoma (classical lobular excluded), grade 1-3, pT 3 cm or less, 0-3 positive nodes, margins 2 mm or more. "
    "Control 40 Gy whole breast (n=674); reduced dose 36 Gy whole breast + 40 Gy partial breast (n=673); partial breast 40 Gy to the partial breast only (n=669). "
    "Primary endpoint ipsilateral local relapse.",
    ("2017 -- 5-year results: Coles CE, Griffin CL, Kirby AM, et al. Lancet 2017;390(10099):1048-1060. "
     + doi("10.1016/S0140-6736(17)31145-5") + ", " + pm(28779963) + ". Median follow-up 72.2 months.", [
        "5-year local relapse: whole breast 1.1% (95% CI 0.5-2.3), reduced dose 0.2% (0.02-1.2), partial breast 0.5% (0.2-1.4). "
        "Absolute difference vs control: reduced dose -0.73% (95% CI -0.99 to 0.22), partial breast -0.38% (-0.84 to 0.90).",
        "Toxicity: late effects similar or fewer in the experimental arms; breast harder or firmer less often with reduced dose (p=0.002) and partial breast (p&lt;0.0001); "
        "change in breast appearance less often with partial breast (p=0.007).",
        "Conclusion: partial breast and reduced-dose RT were non-inferior to whole breast RT for local relapse, with equivalent or fewer late normal-tissue effects.",
    ]),
    ("2025 -- 10-year results: Kirby AM, Finneran L, Griffin CL, et al. Lancet Oncol 2025;26(7):898-910. "
     + doi("10.1016/S1470-2045(25)00194-9") + ", " + pm(40516558) + ". Median follow-up about 120 months.", [
        "10-year ipsilateral breast tumour recurrence: whole breast 2.8% (95% CI 1.8-4.5; 17 events), reduced dose 1.9% (1.1-3.5; 11 events), "
        "partial breast 3.0% (1.9-4.8; 17 events). Absolute difference vs whole breast, as printed in news reports: reduced dose -1.02% (95% CI -1.98 to 0.99), "
        "partial breast 0.16% (-1.28 to 2.89).",
        "10-year locoregional recurrence 3.2%, 1.9% and 3.5%; distant recurrence-free survival 86.9%, 85.9% and 89.8%; all-cause mortality 12.3%, 13.1% and 9.8% "
        "(whole breast, reduced dose, partial breast).",
        "Late effects: moderate or marked effects infrequent in all arms; breast shrinkage, the most common, 9%, 9% and 7%. Patient-reported outcomes were not collected at 10 years.",
        "Conclusion: partial breast and reduced-dose RT were as safe and effective as whole breast RT in low-risk early breast cancer.",
    ]),
], read=[("2017 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5594247/"),
         ("10-year report (ASCO Post)", "https://ascopost.com/news/june-2025/partial-breast-radiotherapy-after-breast-conserving-surgery-10-year-outcomes"),
         ("10-year report (Targeted Oncology)", "https://www.targetedonc.com/view/phase-3-study-confirms-long-term-efficacy-of-radiation-in-breast-cancer"),
         ("ICR repository", "https://repository.icr.ac.uk/items/e33b4f59-1b65-49a2-af36-e4aa61c96628")],
   tags=["10-year figures: " + NEWS])

DBCG_PBI = E("DBCG PBI (Danish Breast Cancer Group)", "external beam partial breast 40 Gy/15 vs whole breast 40 Gy/15", [
    "Randomized, open-label, multicentre, non-inferiority, phase III; 2009-2016. 865 evaluable women (whole breast 434, partial breast 431), "
    "aged 60 or more (per ASCO Post), node-negative, relatively low-risk early breast cancer after breast-conserving surgery. "
    "Primary endpoint grade 2-3 breast induration at 3 years.",
    "2022 -- Offersen BV, Alsner J, Nielsen HM, et al. J Clin Oncol 2022;40(36):4189-4197. " + doi("10.1200/JCO.22.00451")
    + ". Median follow-up 5.0 years (morbidity), 7.6 years (locoregional recurrence).",
    "3-year grade 2-3 induration: whole breast 9.7% (95% CI 7.0-12.9) vs partial breast 5.1% (3.2-7.6); risk difference -4.6% (95% CI -8.2 to -0.9), p=0.014, "
    "so non-inferior. 5-year 12% vs 8%. Large breasts: 13% vs 6% at 3 years; small breasts 6% vs 5%.",
    "No increase with partial breast RT in dyspigmentation, telangiectasia, oedema or pain. Excellent or good cosmesis 85% vs 89%.",
    "Locoregional recurrence (whole vs partial breast): 6 vs 10 patients (p=0.28); 9-year 1.7% vs 3.1% (p=0.30). Contralateral breast cancer 7 vs 13; distant failure 5 vs 3.",
    "Conclusion: external beam partial breast RT was non-inferior to whole breast RT for breast induration, with few recurrences.",
], read=[("abstract (Aalborg University)", "https://vbn.aau.dk/en/publications/partial-breast-irradiation-versus-whole-breast-irradiation-for-ea"),
         ("ASCO Post", "https://ascopost.com/articles/2022/08-august/breast-induration-risk-with-partial-vs-whole-breast-irradiation-after-breast-conserving-surgery-for-node-negative-early-disease/")],
   tags=["Abstract and news report"])

FLORENCE = E("APBI-IMRT-Florence (University of Florence, Italy)", "IMRT partial breast 30 Gy/5 vs whole breast 50 Gy/25 + 10 Gy/5 boost", [
    "The book lists this trial as ongoing; it has reported 5-, 10- and 15-year results. Single-centre randomized phase III; 520 women (260 per arm), 2005-2013; "
    "age over 40, pathological tumour 25 mm or less, after breast-conserving surgery. Primary endpoint ipsilateral breast tumour recurrence.",
    "2015 -- 5-year results: Livi L, Meattini I, Marrazzo L, et al. Eur J Cancer 2015;51(4):451-463. " + pm(25605582)
    + ". Median follow-up 5.0 years. 3 recurrences in each arm; 5-year recurrence with partial breast RT 1.5% (95% CI 0.1-3.0), p=0.86. Partial breast RT better for acute toxicity (p=0.0001), "
    "late toxicity (p=0.004) and cosmesis (p=0.045).",
    ("2020 -- 10-year results: Meattini I, Marrazzo L, Saieva C, et al. J Clin Oncol 2020;38(35):4175-4183. " + doi("10.1200/JCO.20.00650")
     + ", " + pm(32840419) + ". Median follow-up 10.7 years.", [
        "10-year ipsilateral recurrence: whole breast 2.5% (n=6) vs partial breast 3.7% (n=9); HR 1.56 (95% CI 0.55-4.37), p=0.40. "
        "10-year overall survival 91.9% in both arms; breast cancer-specific survival 96.7% vs 97.8%.",
        "Acute toxicity grade 2: partial breast 2% vs whole breast 31.2% (grade 3 6.5% with whole breast); late grade 1: 4.5% vs 27.3% (p=0.0001).",
        "Fair or poor cosmesis, patient-rated: 0.8% vs 14.6%; physician-rated 0% vs 1.9% (both p=0.0001).",
    ]),
    ("2026 -- 15-year results (exploratory): Meattini I, Becherini C, Visani L, et al. SABCS 2026, abstract PS4-2; also published in eClinicalMedicine 2026 "
     "(journal paper not read). Median follow-up 16.8 years.", [
        "15-year ipsilateral recurrence: partial breast 9.0% (95% CI 5.9-13.7; 22 events) vs whole breast 4.7% (2.6-8.4; 15 events); HR 1.57 (95% CI 0.82-3.04). "
        "Invasive recurrence 6.5% vs 4.7%, HR 1.20 (0.59-2.47).",
        "15-year overall survival 76.7% vs 79.6%, HR 1.16 (0.83-1.62); breast cancer-specific survival 97.4% vs 96.6%.",
        "Of 31 recurrences within 15 years, 22 (71%) were outside the index quadrant; in 11 of 23 evaluable invasive recurrences the subtype differed from the primary.",
        "Conclusion: the authors see 5-fraction external beam PBI as an established option for selected patients; the analysis was unplanned and underpowered, "
        "so long-term equivalence cannot be established, and many late events may be new primaries.",
    ]),
], read=[("5-year abstract (BVS)", "https://pesquisa.bvsalud.org/portal/resource/pt/mdl-25605582"),
         ("10-year paper (JCO)", "https://ascopubs.org/doi/10.1200/JCO.20.00650"),
         ("10-year report (ASCO Post)", "https://ascopost.com/articles/2020/09-september/long-term-outcomes-with-apbi-vs-wbi-in-patients-with-early-breast-cancer/"),
         ("15-year report (CancerNetwork)", "https://cancernetwork.com/view/5-fraction-partial-breast-irradiation-shows-durable-long-term-control-in-early-breast-cancer"),
         ("15-year report 2 (CancerNetwork)", "https://www.cancernetwork.com/view/partial-breast-irradiation-sustains-control-at-17-years-in-florence-trial")],
   tags=["15-year figures: congress and news reports"])

RAPID = E("RAPID (OCOG; Canada, Australia, New Zealand)", "3D-conformal partial breast 38.5 Gy/10 twice daily vs whole breast RT: efficacy results", [
    "The book has the 2013 interim cosmesis report and lists the trial as ongoing. Randomized, open-label, non-inferiority, phase III; 33 centres, 2006-2011. "
    "2135 women (partial breast 1070, whole breast 1065), age 40 or more, DCIS or node-negative invasive cancer, clear margins. "
    "Whole breast 42.5 Gy/16 or 50 Gy/25 (boost optional). Non-inferiority: upper limit of the 90% CI of the HR below 2.02.",
    "2019 -- Whelan TJ, Julian JA, Berrang TS, et al. Lancet 2019;394(10215):2165-2172. " + doi("10.1016/S0140-6736(19)32515-2") + ". Median follow-up 8.6 years.",
    "8-year ipsilateral breast tumour recurrence: partial breast 3.0% (95% CI 1.9-4.0) vs whole breast 2.8% (1.8-3.9); HR 1.27 (90% CI 0.84-1.91), so non-inferior.",
    "Toxicity (partial vs whole breast): acute grade 2 or worse 28% vs 45% (p&lt;0.0001); late grade 2 or worse 32% vs 13% (p&lt;0.0001).",
    "Adverse (fair or poor) cosmesis, partial minus whole breast: 11.3% (95% CI 7.5-15.0) at 3 years, 16.5% (12.5-20.4) at 5 years, 17.7% (12.9-22.3) at 7 years. "
    "Patient-reported fair or poor cosmesis at 7 years 31% vs 15%.",
    "Conclusion: external beam partial breast RT was non-inferior for recurrence, with less acute but more moderate late toxicity and worse cosmesis, "
    "possibly from twice-daily dosing; the authors suggest studying once-daily schedules.",
], read=[("abstract (UCC repository)", "https://research.ucc.ie/en/publications/external-beam-accelerated-partial-breast-irradiation-versus-whole/"),
         ("ASCO Post", "https://ascopost.com/articles/2020/01-january/external-beam-apbi-vs-wbi-after-breast-conserving-surgery-in-dcis-or-node-negative-breast-cancer/")],
   tags=["Abstract and news report"])

B39 = E("NSABP B-39/RTOG 0413 (NRG Oncology)", "partial breast RT (3D-CRT or brachytherapy, twice daily) vs whole breast RT: results", [
    "The book lists this trial as ongoing. Randomized equivalence phase III; 154 centres. 4216 women (2089 partial breast, 2036 whole breast evaluable), "
    "stage 0-II, tumour 3 cm or less, negative margins, up to 3 positive nodes. Whole breast 50 Gy/25 with or without boost (boost in 80%). "
    "Partial breast 34 Gy/10 brachytherapy or 38.5 Gy/10 3D-CRT, twice daily over 5 treatment days; 3D-CRT in 73%, single-entry brachytherapy 21%, multicatheter 6%. "
    "Equivalence: 90% CI of the HR within 0.667-1.5.",
    ("2019 -- Vicini FA, Cecchini RS, White JR, et al. Lancet 2019;394(10215):2155-2164. " + doi("10.1016/S0140-6736(19)32514-0") + ", " + pm(31813636)
     + ". Median follow-up 10.2 years.", [
        "Ipsilateral recurrence (partial vs whole breast) 90 vs 71 events; HR 1.22 (90% CI 0.94-1.58), so equivalence not shown. 10-year cumulative incidence 4.6% (95% CI 3.7-5.7) vs 3.9% (3.1-5.0); "
        "absolute difference 0.7%.",
        "10-year recurrence-free interval 91.8% vs 93.4% (more events with partial breast RT); distant disease-free interval 96.7% vs 97.1%, overall survival 90.6% vs 91.3% "
        "(both not significant).",
        "Toxicity: grade 2 44% vs 59%, grade 3 10% vs 7%; grade 4-5 under 1% in both arms.",
        "Conclusion: equivalence was not met; with an absolute difference under 1%, partial breast RT may be an acceptable alternative for some women. "
        "The trial was not powered to compare techniques.",
    ]),
    "2025 -- quality of life substudy (950 women): Ganz PA, Cecchini RS, White JR, et al. J Natl Cancer Inst 2025;117(1):103-111. " + doi("10.1093/jnci/djae219")
    + ". Patient-rated cosmesis at 3 years equivalent. End-of-treatment fatigue lower with partial breast RT without chemotherapy (63 vs 59, p=0.011) "
    "and higher with chemotherapy (43 vs 49, p=0.011); differences mostly resolved by about 6 months.",
], read=[("2019 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/7199428"),
         ("QoL paper (JNCI)", "https://academic.oup.com/jnci/article/117/1/103/7754497"),
         ("QoL report (ASCO Post)", "https://ascopost.com/articles/2024/09-september/quality-of-life-outcomes-with-whole-breast-irradiation-vs-accelerated-partial-breast-irradiation-following-breast-conserving-surgery/")])

IRMA = E("IRMA (Italy-led, 35 centres in 5 countries)", "3D-CRT partial breast 38.5 Gy/10 twice daily vs whole breast RT", [
    "Randomized 1:1, open-label, non-inferiority, phase III; 2007-2019. 3309 randomized, 3225 analysed (partial breast 1602, whole breast 1623). "
    "Age 49 or more, stage I-IIA invasive cancer, tumour 3 cm or less, margins 2 mm or more, pN0 or 1-3 nodes. Partial breast RT over 5 days, no boost; "
    "whole breast 50 Gy/25 or a hypofractionated equivalent, boost in 34.9%. Non-inferiority margin HR 1.5.",
    ("2023 -- toxicity and cosmesis: Meduri B, Baldissera A, Iotti C, et al. J Clin Oncol 2023;41(12):2201-2210. " + doi("10.1200/JCO.22.01485") + ", " + pm(36623246)
     + ". Median follow-up 5.6 years.", [
        "Patient-reported adverse cosmesis at 5 years 14% (partial breast) vs 9.8% (whole breast) (p=0.012).",
        "5-year late grade 3-4 soft-tissue toxicity 2.8% vs 0.9% (p&lt;0.001); grade 3 or worse bone toxicity 1.2% vs 0% (p&lt;0.001); skin and lung similar.",
        "Conclusion: twice-daily partial breast RT gave more moderate late soft-tissue and bone toxicity and slightly worse cosmesis; overall toxicity acceptable.",
    ]),
    ("2026 -- primary endpoint: Meduri B, Baldissera A, Iotti C, et al. J Clin Oncol, published online 17 November 2026 (print citation per Europe PMC: 2027;45(1):38-46). "
     + doi("10.1200/JCO-26-00969") + ", " + pm(43044095) + ". Median follow-up 97.5 months.", [
        "5-year ipsilateral recurrence: partial breast 1.0% (95% CI 0.6-1.6) vs whole breast 0.8% (0.5-1.4); 15 vs 13 events; HR 1.18 (90% CI 0.63-2.20). "
        "Non-inferiority not formally shown because the upper bound exceeded 1.5; observed events were about 5-fold fewer than expected.",
        "21 of 28 recurrences (75%) were within 2 cm of the tumour bed.",
        "5-year disease-free survival 95.4% vs 95.2%; overall survival 97.6% vs 97.0%.",
        "Conclusion: 5-year recurrence 1% or less in both arms with a negligible absolute difference; partial breast RT a reasonable alternative for selected low-risk patients. "
        "10-year follow-up continues.",
    ]),
], read=[("2023 report (ASCO Post)", "https://ascopost.com/articles/2023/01-january/accelerated-partial-breast-irradiation-vs-whole-breast-irradiation-long-term-cosmetic-results-and-toxicity/"),
         ("2026 report (ASCO Post)", "https://www.ascopost.com/articles/2026/12-december/partial-breast-irradiation-yields-low-5-year-recurrence-rates-in-patients-with-low-risk-breast-cancer/"),
         ("2026 report (Targeted Oncology)", "https://www.targetedonc.com/view/partial-breast-irradiation-irma-trial-low-risk-breast-cancer"),
         ("Europe PMC records", "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:43044095%20OR%20EXT_ID:36623246&resultType=core&format=json")],
   tags=["Secondary figures: " + NEWS])

HYPAB = E("HYPAB (Humanitas, Milan)", "VMAT partial breast 30 Gy/5 vs hypofractionated whole breast 40.5 Gy/15 with boost to 48 Gy", [
    "Single-institution randomized trial; planned 626, closed early for slow accrual. 172 recruited 2015-2018, 161 analysed (whole breast 86, partial breast 75); postmenopausal women.",
    "2024 -- 5-year results: Lo Faro L, Fogliata A, Franceschini D, et al. Clin Breast Cancer 2024;24(3):253-260. " + doi("10.1016/j.clbc.2023.12.012") + ". Median follow-up 67 months.",
    "Late grade 1 fibrosis (32%) and oedema (28%) more frequent with whole breast RT; no grade 3 toxicity. Relapse in 11 patients (6.8%) overall; the authors report slightly more local relapse with partial breast RT.",
    "Conclusion: lower late toxicity at the cost of slightly more local relapse.",
], read=[("abstract (ScienceDirect)", "https://www.sciencedirect.com/science/article/abs/pii/S1526820923003282")],
   tags=["Abstract only", "Closed early, underpowered"])

BARCELONA = E("Barcelona (Hospital de la Esperanza)", "3D-CRT partial breast 37.5 Gy/10 twice daily vs whole breast 48 Gy/24 with or without boost", [
    "Small randomized trial: 102 patients (51 per arm) with early-stage breast cancer after breast-conserving surgery.",
    "2013 -- 5-year results: Rodriguez N, et al. Int J Radiat Oncol Biol Phys 2013;87(5):1051-1057.",
    "No local recurrences in either arm; no significant survival difference. Less acute toxicity with partial breast RT (p&lt;0.01); late skin toxicity no worse than grade 2 in either arm; "
    "excellent or good physician-rated cosmesis over 75% with partial breast RT, similar to whole breast RT.",
], read=[("abstract (OSTI)", "https://www.osti.gov/biblio/22278288")], tags=["Abstract only"])

OPAR = E("OPAR (Ontario)", "partial breast 30 Gy/5 vs 27.5 Gy/5 once daily (two PBI doses, no whole breast arm)", [
    "Multicentre randomized phase II; 281 women (30 Gy 142, 27.5 Gy 139), age 50 or more, invasive cancer or DCIS 3 cm or less, node-negative; 5 daily fractions over 1 week.",
    "2024 -- Kim et al. (first author as given by ASCO Post), Whelan TJ (corresponding author). J Clin Oncol 2024. " + doi("10.1200/JCO.24.00600") + ".",
    "Photographic adverse cosmesis at 2 years (primary): 12.1% (90% CI 8.2-17.6) vs 15.2% (10.8-21.1), both acceptable. Patient-assessed adverse cosmesis at 3 years 20.1% "
    "(did not meet acceptability) vs 13.0%. Grade 2 or worse late toxicity at 5 years 11.3% vs 5.8%.",
    "Conclusion: both schedules acceptable; 27.5 Gy chosen for the next phase III trial.",
], read=[("ASCO Post", "https://ascopost.com/articles/2024/10-october/cosmetic-outcomes-with-two-schedules-of-partial-breast-irradiation-in-early-breast-cancer/")],
   tags=["Randomised phase II"])

# ------------------------------------------------------------------ brachytherapy
GEC_ESTRO = E("GEC-ESTRO APBI trial (16 centres, 7 European countries)", "multicatheter interstitial brachytherapy partial breast RT vs whole breast 50 Gy/25 + 10 Gy boost", [
    "Not in the book. Randomized, non-inferiority, phase III; 2004-2009. 1328 randomized (whole breast 673, partial breast 655), 1184 as treated. "
    "Age 40 or more, stage 0-IIA, margins 2 mm or more. Partial breast HDR 32.0 Gy/8 or 30.1 Gy/7 over 5 days, or PDR 50 Gy. "
    "Non-inferiority margin 3 percentage points for 5-year local recurrence.",
    "2016 -- 5-year results: Strnad V, Ott OJ, Hildebrandt G, et al. Lancet 2016;387(10015):229-238. " + pm(26494415)
    + ". 5-year local recurrence 1.44% (95% CI 0.51-2.38) with partial breast vs 0.92% (0.12-1.73); difference 0.52% (95% CI -0.72 to 1.75), p=0.42, so non-inferior. "
    "Late grade 2-3 skin toxicity 3.2% vs 5.7% (p=0.08).",
    "2017 -- late toxicity and cosmesis: GEC-ESTRO Breast Cancer Working Group. Lancet Oncol 2017;18(2):259-268. " + doi("10.1016/S1470-2045(17)30011-6")
    + ". 5-year grade 2-3 late skin toxicity 6.9% with partial breast vs 10.7% with whole breast RT (p=0.020); excellent or good cosmesis similar (patient-judged 92% vs 91%).",
    "2018 -- quality of life: GEC-ESTRO group. Lancet Oncol 2018;19(6):834-844. " + doi("10.1016/S1470-2045(18)30195-5") + ", " + pm(29695348)
    + ". Global health status stable and similar at 5 years (66.2 vs 66.0); breast symptoms worse with whole breast RT right after RT and at 3 months.",
    ("2023 -- 10-year results: Strnad V, Polgar C, Ott OJ, et al. Lancet Oncol 2023;24(3):262-272. " + pm(36738756) + ". Median follow-up 10.4 years.", [
        "10-year local recurrence (as treated): partial breast 3.51% (95% CI 1.99-5.03) vs whole breast 1.58% (0.37-2.8); difference 1.93 percentage points (95% CI -0.018 to 3.87), "
        "p=0.074; HR 1.88 (95% CI 0.85-4.12, from ASCO Post). The upper CI exceeds the 3-point margin, which was set for 5 years.",
        "10-year overall survival 90.47% vs 89.52% (p=0.5).",
        "Treatment-related grade 3 late effects 1% (7/470) vs 4% (17/393), p=0.021; no grade 4 and no treatment deaths.",
        "Conclusion: multicatheter brachytherapy partial breast RT is a valuable alternative to whole breast RT, with fewer late side effects.",
    ]),
], read=[("5-year abstract (BVS)", "https://pesquisa.bvsalud.org/bvsecuador/resource/pt/mdl-26494415"),
         ("2017 abstract (Luebeck)", "https://research.uni-luebeck.de/en/publications/late-side-effects-and-cosmetic-results-of-accelerated-partial-bre/"),
         ("2018 paper (Bern repository)", "https://boris-portal.unibe.ch/entities/publication/8c1815b0-2c3d-402b-8307-f084cd424cce/full"),
         ("10-year abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-36738756"),
         ("10-year report (ASCO Post)", "https://ascopost.com/articles/2023/02-february/10-year-outcomes-with-adjuvant-apbi-using-multicatheter-brachytherapy-vs-wbi-after-breast-conserving-surgery-for-early-breast-cancer/")])

# ------------------------------------------------------------------ intraoperative RT
TARGIT_A = E("TARGIT-A (international)", "risk-adapted single-dose 50 kV IORT (20 Gy at the applicator surface) vs whole breast RT: long-term results", [
    "Two parallel randomized non-inferiority trials (margin 2.5% absolute for 5-year local recurrence): IORT during lumpectomy ('prepathology', 2298 patients) "
    "and delayed IORT as a second procedure ('postpathology', 1153 patients). Women 45 or older, invasive ductal carcinoma 3.5 cm or less.",
    ("2020 -- IORT during lumpectomy: Vaidya JS, Bulsara M, Baum M, et al. BMJ 2020;370:m2836. " + doi("10.1136/bmj.m2836") + ", " + pm(32816842)
     + ". Median follow-up 8.6 years.", [
        "5-year local recurrence 2.11% (24/1140) with IORT vs 0.95% (11/1158); difference 1.16% (90% CI 0.32 to 1.99), within the margin. 21.1% of the IORT arm also had whole breast RT.",
        "Long-term HRs (IORT vs whole breast): local recurrence-free survival 1.13 (95% CI 0.91-1.41); mastectomy-free survival 0.96 (0.78-1.19); distant disease-free survival "
        "0.88 (0.69-1.12); overall survival 0.82 (0.63-1.05), p=0.13; non-breast-cancer mortality 0.59 (0.40-0.86), p=0.005; breast cancer mortality 1.12 "
        "(95% CI 0.78-1.60 in the 2021 secondary paper; the BMJ abstract prints a different interval), p=0.54.",
        "Conclusion: risk-adapted single-dose IORT during lumpectomy is an effective alternative to whole breast RT for eligible patients.",
    ]),
    ("2020 -- delayed IORT: Vaidya JS, Bulsara M, Saunders C, et al. JAMA Oncol 2020;6(7):e200249. " + doi("10.1001/jamaoncol.2020.0249") + ", " + pm(32239210)
     + ". Median follow-up 9.0 years.", [
        "5-year local recurrence 3.96% (23/581) with delayed IORT vs 1.05% (6/572); difference 2.9% (upper 90% CI 4.4%), so non-inferiority not met.",
        "No difference in mastectomy-free survival (HR 0.88, 0.65-1.18), distant disease-free survival (HR 1.00, 0.72-1.39) or overall survival (HR 0.96, 0.68-1.35).",
        "Conclusion: delayed IORT was not non-inferior for local control; IORT during lumpectomy remains the preferred timing.",
    ]),
    "2021 -- secondary analyses: Vaidya JS, Bulsara M, Baum M, et al. Br J Cancer 2021. " + doi("10.1038/s41416-021-01440-8")
    + ". Local control similar across tumour subgroups; local recurrence after IORT did not predict distant relapse or death, unlike after whole breast RT.",
    "2026 -- TARGIT-X, extended UK follow-up through patient contact and NHS registries: Vaidya JS, Williams NR, Bulsara M, et al. Health Technol Assess 2026;30(29):1-32. "
    + doi("10.3310/GJJV2820") + ". 366 UK patients, follow-up extended to a median of 14 years; a methods report, with randomised efficacy outcomes not given on the page read "
    "(16-year lung cancer incidence 1.8% vs 7.2%, no test given).",
], read=[("BMJ 2020 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7500441"),
         ("JAMA Oncol 2020 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7348682"),
         ("Br J Cancer 2021 (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8329051"),
         ("TARGIT-X (Oxford NDS)", "https://www.nds.ox.ac.uk/publication_modal/2411774")])

ELIOT = E("ELIOT (European Institute of Oncology, Milan)", "electron IORT 21 Gy x1 vs whole breast 50 Gy/25 + 10 Gy boost: long-term results", [
    "The book's entry here stops at the 2013 5-year report.",
    "2021 -- Orecchia R, et al. Lancet Oncol 2021. " + pm(33845035) + ". 651 vs 654 patients; median follow-up 12.4 years.",
    "Ipsilateral recurrence 70 (11%) with IORT vs 16 (2%); HR 4.62 (95% CI 2.68-7.95), p&lt;0.0001. Cumulative recurrence 4.2% vs 0.5% at 5 years, 8.1% vs 1.1% at 10 years, "
    "12.6% vs 2.4% at 15 years. Overall survival HR 1.03 (0.77-1.36); 15-year 83.4% vs 82.4%.",
    "Conclusion: electron IORT should be offered only to selected patients at low risk of recurrence.",
], read=[("ASCO Post", "https://ascopost.com/articles/2021/04-april/long-term-outcomes-with-electron-intraoperative-irradiation-vs-whole-breast-irradiation-for-early-breast-cancer/")])

TARGIT_B = E("TARGIT-B (international, 35 centres in 12 countries)", "IORT tumour bed boost during lumpectomy vs external beam boost, all with whole breast RT (a boost trial, not PBI)", [
    "Randomized; 1684 patients 2013-2022 (IORT boost 848, external boost 836); age 45 or less, or older with high-risk tumours (544 aged 45 or less).",
    "2026 -- initial results: Vaidya JS, Bulsara MK, Tobias JS, et al. ASTRO 2026, abstract 349. Median follow-up 4.2 years.",
    "4-year local recurrence 2.3% with IORT boost vs 2.1%; 4-year overall survival 94.6% vs 94.1%. Distant relapse, whole cohort: 33 vs 46 patients, HR 0.68 (95% CI 0.43-1.06), p=0.087.",
    "Subgroup aged 45 or less (n=544): 7-year distant relapse 4.3% vs 17.0%, HR 0.33 (0.16-0.68), p=0.0016.",
    "Authors' conclusion: supports the IORT boost for young patients. The distant relapse benefit is a subgroup finding; overall distant relapse did not differ significantly.",
], read=[("ASTRO abstract", "https://amportal.astro.org/sessions/ss-46-22831/initial-outcome-of-the-targit-b-international-randomised-trial-of-targeted-intraoperative-rad-110842"),
         ("CancerNetwork", "https://www.cancernetwork.com/view/targit-b-iort-boost-blunts-distant-relapse-in-young-patients-with-breast-cancer")],
   tags=["Congress report only", "Early results only"])

# ------------------------------------------------------------------ meta-analysis
PAN_2016 = E("Pan 2016 (Oncotarget)", "second cancers after partial vs whole breast RT", [
    "Pan XB, Huang ST, Jiang YM, Ma JL, Zhu XD. Oncotarget 2016. " + doi("10.18632/oncotarget.12442")
    + ". 4 randomized trials (Budapest, ELIOT, Barcelona, Florence), 2185 patients. 5-year contralateral breast cancer OR 0.86 (95% CI 0.31-2.42); "
    "non-breast second cancer OR 0.91 (0.49-1.67). Few studies, high risk of bias.",
], read=[("full text (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5342135/")])

# ------------------------------------------------------------------ short entries for the Randomized page
def short(name, comp, text, read):
    return E(name, comp, [text, "Full entry on the " + PBI_LINK + " page."], read=read)


R_IMPORT = short("UK IMPORT LOW", "partial breast vs reduced-dose vs whole breast RT, 40 Gy/15",
                 "2018 women. 10-year recurrence 3.0% partial breast vs 2.8% whole breast (Kirby AM et al. Lancet Oncol 2025;26(7):898-910, " + pm(40516558)
                 + "); first report Coles CE et al. Lancet 2017, " + pm(28779963) + ".",
                 [("2017 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5594247/"),
                  ("10-year report (ASCO Post)", "https://ascopost.com/news/june-2025/partial-breast-radiotherapy-after-breast-conserving-surgery-10-year-outcomes")])
R_RAPID = short("RAPID", "3D-CRT partial breast 38.5 Gy/10 twice daily vs whole breast RT",
                "2135 women. 8-year recurrence 3.0% vs 2.8%, HR 1.27 (90% CI 0.84-1.91), non-inferior; more late grade 2 or worse toxicity (32% vs 13%) and worse cosmesis "
                "(Whelan TJ et al. Lancet 2019, " + doi("10.1016/S0140-6736(19)32515-2") + ").",
                [("ASCO Post", "https://ascopost.com/articles/2020/01-january/external-beam-apbi-vs-wbi-after-breast-conserving-surgery-in-dcis-or-node-negative-breast-cancer/")])
R_B39 = short("NSABP B-39/RTOG 0413", "partial breast RT (mostly 3D-CRT, twice daily) vs whole breast RT",
              "4216 women. 10-year recurrence 4.6% vs 3.9%, HR 1.22 (90% CI 0.94-1.58), equivalence not shown (Vicini FA et al. Lancet 2019, " + pm(31813636) + ").",
              [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/7199428")])
R_FLOR = short("Florence (later reports)", "IMRT partial breast 30 Gy/5 vs whole breast RT",
               "The book's Florence entry on this page has only the 2009 acute toxicity report. 10-year recurrence 3.7% vs 2.5%, HR 1.56 (95% CI 0.55-4.37), with less toxicity and better cosmesis "
               "(Meattini I et al. J Clin Oncol 2020, " + pm(32840419) + "); exploratory 15-year recurrence 9.0% vs 4.7%, HR 1.57 (0.82-3.04) (SABCS 2026, congress report).",
               [("10-year paper (JCO)", "https://ascopubs.org/doi/10.1200/JCO.20.00650"),
                ("15-year report (CancerNetwork)", "https://cancernetwork.com/view/5-fraction-partial-breast-irradiation-shows-durable-long-term-control-in-early-breast-cancer")])
R_DBCG = short("DBCG PBI", "external beam partial breast vs whole breast RT, both 40 Gy/15",
               "865 women. 3-year grade 2-3 induration 5.1% vs 9.7%, non-inferior; 9-year locoregional recurrence 3.1% vs 1.7% (p=0.30) "
               "(Offersen BV et al. J Clin Oncol 2022, " + doi("10.1200/JCO.22.00451") + ").",
               [("ASCO Post", "https://ascopost.com/articles/2022/08-august/breast-induration-risk-with-partial-vs-whole-breast-irradiation-after-breast-conserving-surgery-for-node-negative-early-disease/")])
R_IRMA = short("IRMA", "3D-CRT partial breast 38.5 Gy/10 twice daily vs whole breast RT",
               "3309 women. 5-year recurrence 1.0% vs 0.8%, HR 1.18 (90% CI 0.63-2.20), non-inferiority not formally shown (Meduri B et al. J Clin Oncol 2026, " + pm(43044095)
               + "); more late soft-tissue and bone toxicity (J Clin Oncol 2023, " + pm(36623246) + ").",
               [("2026 report (ASCO Post)", "https://www.ascopost.com/articles/2026/12-december/partial-breast-irradiation-yields-low-5-year-recurrence-rates-in-patients-with-low-risk-breast-cancer/")])
R_GEC = short("GEC-ESTRO", "multicatheter brachytherapy partial breast RT vs whole breast RT + boost",
              "1328 women. 5-year local recurrence 1.44% vs 0.92%, non-inferior (Strnad V et al. Lancet 2016, " + pm(26494415) + "); 10-year 3.51% vs 1.58%, p=0.074, "
              "with fewer grade 3 late effects (Lancet Oncol 2023, " + pm(36738756) + ").",
              [("10-year abstract (BVS)", "https://pesquisa.bvsalud.org/ses/resource/pt/mdl-36738756")])

# ------------------------------------------------------------------ top box and notes
TOP = HTML("top", "<h3>Where the evidence stands now (December 2026)</h3>\n<ul>\n"
    "<li>The trials this page lists as ongoing (NSABP B-39, RAPID, IMPORT LOW, Florence, ELIOT) have all reported long-term results, "
    "as have GEC-ESTRO, DBCG PBI and IRMA.</li>\n"
    "<li><b>External beam, once daily or 15 fractions:</b> IMPORT LOW (40 Gy/15) gave 10-year recurrence of 3.0% with partial breast vs 2.8% with whole breast RT. "
    "DBCG PBI found less breast induration with partial breast RT. Florence (30 Gy/5 IMRT) found 10-year recurrence 3.7% vs 2.5% (not significant) with less toxicity "
    "and better cosmesis; an exploratory 15-year analysis gave 9.0% vs 4.7%, HR 1.57 (95% CI 0.82-3.04).</li>\n"
    "<li><b>External beam, 38.5 Gy/10 twice daily:</b> RAPID was non-inferior for recurrence but had more late toxicity and worse cosmesis; IRMA gave 5-year recurrence "
    "1.0% vs 0.8% without formally showing non-inferiority, with more late soft-tissue and bone toxicity. NSABP B-39 (mostly this schedule) did not show equivalence "
    "(10-year recurrence 4.6% vs 3.9%).</li>\n"
    "<li><b>Multicatheter brachytherapy:</b> GEC-ESTRO was non-inferior at 5 years (1.44% vs 0.92%); at 10 years recurrence was 3.51% vs 1.58% (p=0.074), "
    "with fewer grade 3 late effects.</li>\n"
    "<li><b>Intraoperative RT:</b> TARGIT-A IORT during lumpectomy stayed within its non-inferiority margin at 5 years (2.11% vs 0.95%); delayed IORT did not. "
    "With electron IORT, ELIOT recurrence was 12.6% vs 2.4% at 15 years.</li>\n"
    "</ul>\n<p>Details are in the green boxes under \"Ongoing\", \"Meta-Analysis\" and each \"Randomized\" heading below. Short versions are on the "
    + wiki(RND, "Breast randomized trials") + " page; IORT long-term results are also on " + wiki(BCT, "Breast conserving therapy") + ".</p>")

ONGOING_NOTE = HTML("after:Ongoing",
    "<p><b>Update (December 2026):</b> these trials are no longer ongoing. NSABP B-39 (Lancet 2019, 10.2 years), RAPID (Lancet 2019, 8.6 years), "
    "IMPORT LOW (Lancet 2017; 10-year results Lancet Oncol 2025), Florence (J Clin Oncol 2020, 10 years; 15-year results at SABCS 2026) and ELIOT "
    "(Lancet Oncol 2021, 12.4 years) have all reported. Their results are in the boxes under the \"Randomized\" headings of the APBI-EBRT and "
    "APBI-Intraoperative RT sections below.</p>")

# ------------------------------------------------------------------ registration
add(PBI, "Partial breast irradiation: IMPORT LOW, RAPID, NSABP B-39, Florence, DBCG PBI, IRMA, HYPAB, Barcelona, OPAR, GEC-ESTRO, "
         "TARGIT-A long-term, ELIOT long-term, TARGIT-B; second-cancer meta-analysis",
    TOP,
    ONGOING_NOTE,
    S("after:Meta-Analysis", "Later meta-analysis", [PAN_2016],
      intro="Other later meta-analyses, not summarised here: Marta 2015 (Radiother Oncol), Xiang 2021 (Radiat Oncol), Shumway 2023 (J Natl Cancer Inst)."),
    S("after:Randomized", "Intraoperative RT: long-term results and a related boost trial", [TARGIT_A, ELIOT, TARGIT_B]),
    S("after:Randomized_2", "Multicatheter brachytherapy: GEC-ESTRO trial", [GEC_ESTRO]),
    S("after:Randomized_3", "External beam PBI, once daily or 15 fractions", [IMPORT_LOW, DBCG_PBI, FLORENCE]),
    S("after:Randomized_3", "External beam PBI, 38.5 Gy in 10 fractions twice daily", [RAPID, B39, IRMA]),
    S("after:Randomized_3", "Smaller trials and a dose comparison", [HYPAB, BARCELONA, OPAR]),
)

add(RND, "APBI vs whole breast RT: IMPORT LOW, RAPID, NSABP B-39, Florence, DBCG PBI, IRMA, GEC-ESTRO (short entries)",
    S("after:APBI_vs._Whole_Breast_RT", "Newer randomized trials of partial vs whole breast RT (short entries)",
      [R_IMPORT, R_RAPID, R_B39, R_FLOR, R_DBCG, R_IRMA, R_GEC],
      intro="Several trials listed as ongoing elsewhere in the book have now reported. Full entries, with toxicity and cosmesis, are on the " + PBI_LINK + " page."),
)

add(BCT, "Intraoperative RT: TARGIT-A long-term results, TARGIT-B",
    S("after:Intraoperative_RT_(Single_fx)", "TARGIT-A long-term results and TARGIT-B", [TARGIT_A, TARGIT_B],
      intro="ELIOT above is the electron IORT trial; TARGIT-A tested 50 kV IORT. More on the " + PBI_LINK + " page."),
)
