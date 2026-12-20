"""NeoRO breast chapter, topic D: DCIS and the smaller breast pages (Prevention, LCIS, Inflammatory, Phyllodes,
Male breast cancer, Occult, Pregnancy), December 2026.

Numbers were read at the sources in each entry's "Read at" line during the December 2026 research session
(notes: D_dcis_other.md). PubMed and Europe PMC pages could not be read in that session, so citations come from
PMC full text, journal or repository records, catalogues and congress or news reports, as each entry says.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag
from breast_common import add, GR, refs

DCIS = "Breast/DCIS"

# ============================================================== DCIS: RT after excision, long-term reports
EORTC10853_15 = E("EORTC 10853 (EORTC, Europe)", "local excision alone vs local excision + whole-breast RT 50 Gy: 15-year results", [
    "Randomised phase III, 1986-1996. 1,010 women with completely excised DCIS under 5 cm; excision alone n = 503 vs excision + RT n = 507. "
    "The 4-year (2000) and 10-year (2006) reports are in the box above this one.",
    "2013 -- 15-year report: \"Breast-conserving treatment with or without radiotherapy in ductal carcinoma in situ: 15-year recurrence rates "
    "and outcome after a recurrence, from the EORTC 10853 randomized phase III trial.\" J Clin Oncol 2013;31(32):4054-9, " + pm(24043739) +
    ". First author not confirmed in this session; DOI not read. Median follow-up 15.8 years.",
    ("Outcomes:", [
        "Any local recurrence: RT reduced the risk by 48%, HR 0.52 (95% CI 0.40-0.68), p &lt; .001. 15-year local recurrence-free rate 69% (excision alone) vs 82% (excision + RT).",
        "15-year invasive local recurrence-free rate 84% vs 90%, HR 0.61 (95% CI 0.42-0.87).",
        "Breast cancer-specific survival HR 1.07 (0.60-1.91); overall survival HR 1.02 (0.71-1.44): no difference.",
        "An invasive local recurrence was linked to worse breast cancer-specific survival (HR 17.66, 8.86-35.18) and overall survival (HR 5.17, 3.09-8.66).",
        "Salvage mastectomy after a local recurrence: 13% (excision + RT) vs 19% (excision alone).",
    ]),
    "Conclusion: at 15 years almost one in three women treated without RT had a local recurrence, and RT roughly halved this. "
    "Invasive recurrence worsened survival, but long-term outlook was good whatever the treatment.",
], read=[("abstract record (BVS)", "https://pesquisa.bvsalud.org/bolivia/resource/es/mdl-24043739")], tags=["Abstract only"])

SWEDCIS_20 = E("SweDCIS (Sweden)", "sector resection alone vs sector resection + RT 50 Gy in 25 fractions: 20-year results", [
    "Randomised, 1987-1999, 1,046 women (design and the 2008 report are in the box above this one).",
    "2014 -- 20-year report: Wärnberg F, Garmo H, Emdin S, et al. \"Effect of radiotherapy after breast-conserving surgery for ductal carcinoma "
    "in situ: 20 years follow-up in the randomized SweDCIS trial.\" J Clin Oncol 2014;32(32):3613- (end page not read), " +
    doi("10.1200/JCO.2014.56.2595") + ", " + pm(25311220) + ".",
    ("Outcomes:", [
        "Ipsilateral breast events: 129 in situ and 129 invasive in total.",
        "Absolute risk reduction with RT at 20 years 12.0% (95% CI 6.5-17.7); relative reduction 37.5%.",
        "Absolute reduction for in situ events 10.0% (6.0-14.0); for invasive events 2.0% (-3.0 to 7.0).",
        "Contralateral breast events 67 (RT) vs 48 (no RT), HR 1.38 (0.95-2.00), not significant.",
        "Breast cancer-specific death and overall survival were not affected by RT (figures not read). Younger women had a relatively higher risk of an invasive ipsilateral event and a smaller RT benefit (figures not read).",
    ]),
    "Conclusion: the 20-year data support adjuvant RT, with modest protection against invasive recurrence and a possible rise in contralateral "
    "cancer; women who could safely omit RT, or who would do better with mastectomy and reconstruction, still need to be identified.",
], read=[("citation (Lund University)", "https://lup.lub.lu.se/record/4736994"),
         ("summary with figures (cancer.fr)", "https://en-www.cancer.fr/professionnels-de-sante/veille/nota-bene-cancer/bulletin-n-247/tra301/effect-of-radiotherapy-after-breast-conserving-surgery-for-ductal-carcinoma-in-situ-20-years-follow-up-in-the-randomized-swedcis-trial")],
   tags=["Abstract only"])

UKANZ_CIT = ("Cuzick J, Sestak I, Pinder SE, et al. \"Effect of tamoxifen and radiotherapy in women with locally excised ductal carcinoma in "
             "situ: long-term results from the UK/ANZ DCIS trial.\" Lancet Oncol 2011;12(1):21-29 (online 8 December 2010), " +
             doi("10.1016/S1470-2045(10)70266-7") + ", " + pm(21145284) + ". Median follow-up 12.7 years (IQR 10.9-14.7).")
UKANZ_READ = [("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3018565")]

UKANZ_RT = E("UK/ANZ DCIS (UKCCCR; UK, Australia, New Zealand)", "RT 50 Gy in 25 fractions vs no RT after complete local excision (2x2 factorial with tamoxifen): long-term figures for the RT comparison", [
    "Randomised partial 2x2 factorial; 1,701 randomised, 1,694 analysed. The book lists this 2011 paper under \"BCS+RT +/- Tamoxifen\" with its conclusion only; the journal is Lancet Oncology.",
    "2011 -- " + UKANZ_CIT,
    "Events: 376 new breast events -- 163 invasive (122 ipsilateral, 39 contralateral), 197 DCIS (174 ipsilateral, 17 contralateral), 16 unknown.",
    ("Effect of RT (HR, 95% CI):", [
        "Ipsilateral invasive 0.32 (0.19-0.56), p &lt; 0.0001; ipsilateral DCIS 0.38 (0.22-0.63), p &lt; 0.0001; contralateral 0.84 (0.45-1.58), p = 0.6; all new breast events 0.41 (0.30-0.56), p &lt; 0.0001.",
        "10-year incidence, RT vs no RT: ipsilateral invasive 3.3% vs 9.1%; ipsilateral DCIS 3.8% vs 9.7%; contralateral 3.3% vs 4.1%; all new breast events 10.6% vs 23.2%.",
        "RT was more effective in women over 50.",
    ]),
    "Mortality: no significant difference overall; possible excess of cardiovascular deaths with RT (p = 0.008) on small numbers. No adverse-event data were collected apart from cause of death.",
    "Conclusion: confirms the long-term benefit of RT. The tamoxifen comparison is in the box under \"BCS+RT +/- Tamoxifen\".",
], read=UKANZ_READ)

RTOG9804_15 = E("NRG/RTOG 9804 (USA)", "whole-breast RT vs observation for \"good-risk\" DCIS: long-term report", [
    "Randomised phase III; 636 randomised (1,790 planned, closed for poor accrual), 629 analysed. Mammographically detected, unifocal DCIS "
    "2.5 cm or less, margins 3 mm or more, low or intermediate nuclear grade. RT 50 Gy in 25 or 50.4 Gy in 28 fractions (42.5 Gy in 16 allowed "
    "from 2001), no boost. Tamoxifen optional: received by 58% (RT) vs 66% (observation), p = .05. The 2012 abstract and 7-year report are in the box above.",
    "2021 -- McCormick B, Winter KA, Woodward W, et al. \"Randomized phase III trial evaluating radiation following surgical excision for good-risk "
    "ductal carcinoma in situ: long-term report from NRG Oncology/RTOG 9804.\" J Clin Oncol 2021;39(32):3574-3582, " + doi("10.1200/JCO.21.01083") +
    ", " + pm(34406870) + ". Median follow-up 13.9 years.",
    ("Outcomes:", [
        "15-year ipsilateral breast recurrence: RT 7.1% (95% CI 4.0-11.5) vs observation 15.1% (10.8-20.2); HR 0.36 (0.20-0.66), p = .0007.",
        "15-year invasive ipsilateral recurrence: 5.4% (2.7-9.5) vs 9.5% (6.0-13.9); HR 0.44 (0.21-0.91), p = .027.",
        "Contralateral breast events: 44 in total, no difference between arms. 15-year distant metastasis 2.3% vs 4.0% (HR 0.76, 0.25-2.38, p = .65); no difference in overall or disease-free survival.",
        "Tamoxifen use on multivariable analysis: HR 0.45 (0.25-0.78), p = .0047, for ipsilateral recurrence.",
    ]),
    "Toxicity (RT arm only): late grade 3 in 3 patients (1.0%), all right-sided; no late grade 4-5.",
    "Conclusion: RT significantly reduced all and invasive ipsilateral recurrence in good-risk DCIS, with durable results at 15 years. The authors "
    "say the results are not an absolute indication for RT and should inform shared decision-making.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8577682")])

COCHRANE_RT = E("Cochrane review (Goodwin 2013)", "post-operative RT after breast-conserving surgery for DCIS", [
    "Meta-analysis of 4 randomised trials (NSABP B-17, EORTC 10853, UK/ANZ, SweDCIS), 3,925 women.",
    "2013 -- Goodwin A, Parker S, Ghersi D, Wilcken N. \"Post-operative radiotherapy for ductal carcinoma in situ of the breast.\" Cochrane "
    "Database Syst Rev 2013, Issue 11, CD000563, " + doi("10.1002/14651858.CD000563.pub7") + ". PMID not read.",
    "Outcomes, RT + BCS vs BCS alone: all ipsilateral breast events HR 0.49 (95% CI 0.41-0.58), p &lt; 0.00001; ipsilateral invasive recurrence "
    "HR 0.50 (0.32-0.76), p = 0.001; ipsilateral DCIS recurrence HR 0.61 (0.39-0.95), p = 0.03. Overall survival high and similar (no HR read).",
    "Toxicity: no significant long-term toxicity identified, but data were not enough to pool.",
    "Conclusion: confirms the benefit of adding RT to BCS for DCIS; longer follow-up is needed for toxicity.",
], read=[("Cochrane summary", "https://www.cochrane.org/evidence/CD000563_post-operative-radiotherapy-ductal-carcinoma-situ")])

CHEN2024 = E("Chen 2024 meta-analysis (New Zealand)", "outcomes of low-risk DCIS, mostly observational studies", [
    "Systematic review and meta-analysis: 33 studies, 47,696 women with low-risk DCIS -- 1 randomised trial (RTOG 9804, 629), the EBCTCG "
    "low-risk subset (291) and 31 observational cohorts (46,776).",
    "2024 -- Chen Q, Campbell I, Elwood M, Cavadino A, Aye PS, Tin Tin S. \"Outcomes from low-risk ductal carcinoma in situ: a systematic review "
    "and meta-analysis.\" Breast Cancer Res Treat 2024;208(2):237-251, " + doi("10.1007/s10549-024-07473-w") + ".",
    "Pooled: invasive ipsilateral event 3.3% at 5 years (1.3-8.1) and 5.9% at 10 years (3.8-9.0); any ipsilateral event 5.7% and 8.7%. "
    "10-year invasive ipsilateral event 3.9% with BCS + RT vs 6.9% with BCS alone (p = 0.004); 6.4% with surgery vs 22.7% without (p = 0.008).",
    "Conclusion: surgery plus RT was associated with less progression; the evidence is mainly observational and should be confirmed by the ongoing trials.",
], read=[("record (ResearchGate)", "https://www.researchgate.net/publication/383384271_Outcomes_from_low-risk_ductal_carcinoma_in_situ_a_systematic_review_and_meta-analysis")],
   tags=["Not randomised"])

# ============================================================== DCIS: boost and fractionation
BIG307_CIT = ("Chua BH, et al. \"Radiation doses and fractionation schedules in non-low-risk ductal carcinoma in situ in the breast "
              "(BIG 3-07/TROG 07.01): a randomised, factorial, multicentre, open-label, phase 3 study.\" Lancet 2022;400(10350):431-440, " +
              doi("10.1016/S0140-6736(22)01246-6") + ", " + pm(35934006) +
              " (DOI and PMID taken from the Lancet record and a library catalogue; neither page itself was read). Median follow-up 6.6 years.")
BIG307_READ = [("ASCO Post report of the paper", "https://ascopost.com/articles/2022/08-august/wbi-with-boost-after-breast-conserving-surgery-in-non-low-risk-dcis/"),
               ("citation (British Library)", "https://eld.bl.uk/catalog/100184402695_0x000001/citation"),
               ("Dunst and Krug commentary, eligibility (PMC)", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9700622/"),
               ("breastcancer.org report", "https://www.breastcancer.org/research-news/boost-dose-after-radiation-for-moderate-or-high-grade-dcis-reduces-recurrence-risk"),
               ("patient-reported outcomes (ESMO news)", "https://oncologypro.esmo.org/oncology-news/daily-news/oncologynews-archives-2020/tumour-bed-boost-may-reduce-qol-after-breast-conserving-therapy"),
               ("trial status (TROG)", "https://trog.com.au/major-milestone-for-dcis-study/")]

BIG307 = E("BIG 3-07/TROG 07.01 (international, 11 countries)", "tumour-bed boost vs no boost, and 50 Gy in 25 vs 42.5 Gy in 16 fractions, non-low-risk DCIS", [
    "Randomised, factorial, multicentre, open-label phase III, June 2007-June 2014. 1,608 women with non-low-risk DCIS after BCS with radial "
    "margins of at least 1 mm. Non-low-risk: age under 50, or age 50 or more with at least one of symptomatic or palpable disease, size 15 mm or "
    "more, multifocality, intermediate or high nuclear grade, central necrosis, comedo histology or margin under 10 mm. Boost 16 Gy in 8 fractions "
    "(n = 803) vs no boost (n = 805). Whole breast 50 Gy in 25 (n = 831) vs 42.5 Gy in 16 (n = 777); 503 patients had the full 2x2 randomisation, "
    "the rest boost vs no boost with fractionation set by centre. Endocrine therapy about 13% in each group.",
    "2022 -- " + BIG307_CIT,
    ("Outcomes:", [
        "5-year freedom from local recurrence: boost 97.1% (95% CI 95.6-98.1) vs no boost 92.7% (90.6-94.4); HR 0.47 (0.31-0.72), p &lt; .001.",
        "5-year freedom from any recurrence 93.7% vs 89.6%; HR 0.63 (0.46-0.87), p = .0042. 5-year overall survival 99.0% vs 98.2%; HR 0.81 (0.45-1.45), p = .47.",
        "Fractionation: in the full-factorial group, 5-year freedom from local recurrence 94.4% (50 Gy in 25) vs 93.7% (42.5 Gy in 16), HR 0.94 "
        "(0.51-1.73), p = .84; all patients 94.9% vs 94.9%. No boost-fractionation interaction (p = .89).",
    ]),
    "Toxicity, boost vs no boost: acute adverse events of any grade 58% vs 43% (grade 3 in 45 vs 23 patients, grade 4 in 2 vs 0); late adverse "
    "events of any grade 35% vs 24% (grade 3 in 36 vs 32, grade 4 in 5 vs 2). Grade 2 or worse breast pain 14% vs 10% (p = .003) and induration "
    "14% vs 6% (p &lt; .001). No significant increase in pneumonitis, cardiac disease or RT-related second cancer.",
    "Patient-reported outcomes at 2 years: King MT, Link EK, Whelan TJ, et al. Lancet Oncol 2020 (online 20 March 2020), " +
    doi("10.1016/S1470-2045(20)30085-1") + ". The boost was linked to worse cosmetic status and arm and shoulder function persisting at 24 months, "
    "with no effect on breast symptoms, body image, fatigue or worry about cancer. With 42.5 Gy in 16, body image and sexuality were worse at the "
    "end of treatment and the difference lessened later (numbers not read).",
    "Conclusion: a tumour-bed boost after whole-breast RT reduced local recurrence at the cost of more grade 2 or worse toxicity, the first "
    "randomised evidence on the boost in non-low-risk DCIS; 42.5 Gy in 16 fractions gave the same local control as 50 Gy in 25.",
    "Later reports: TROG reports database lock on 1 July 2025 and a funded 10-year analysis; no 10-year results were found as of December 2026.",
], read=BIG307_READ, tags=["Numbers from a news report of the paper"])

BIG307_FX = E("BIG 3-07/TROG 07.01 (international)", "whole breast 50 Gy in 25 vs 42.5 Gy in 16 fractions, non-low-risk DCIS", [
    "Randomised phase III, factorial with the boost question; 50 Gy in 25 (n = 831) vs 42.5 Gy in 16 (n = 777). Full design, toxicity and "
    "patient-reported outcomes are in the box under \"Boost\" above.",
    "2022 -- Chua BH, et al. Lancet 2022;400(10350):431-440, " + doi("10.1016/S0140-6736(22)01246-6") + ". Median follow-up 6.6 years.",
    "Outcome: 5-year freedom from local recurrence 94.9% vs 94.9% in all patients, HR 0.94 (0.51-1.74), p = .85; in the 503 patients with the "
    "full 2x2 randomisation 94.4% vs 93.7%, HR 0.94 (0.51-1.73), p = .84.",
    "Conclusion: moderate hypofractionation gave the same local control as 50 Gy in 25 fractions.",
], read=BIG307_READ[:1], tags=["Numbers from a news report of the paper"])

DBCG_HYPO = E("DBCG HYPO (Denmark)", "whole breast 40 Gy in 15 vs 50 Gy in 25 fractions, node-negative invasive cancer or DCIS", [
    "Randomised phase III (NCT00909818). 1,854 eligible patients (917 vs 937), of whom 246 had DCIS.",
    "2020 -- Offersen BV, et al. J Clin Oncol 2020 (volume and pages not read), " + doi("10.1200/JCO.20.01363") + ", " + pm(32910709) + ".",
    "Whole trial: 3-year grade 2-3 induration 9.0% (40 Gy) vs 11.8% (50 Gy), p = .07; 9-year locoregional recurrence 3.0% vs 3.3%.",
    "DCIS subgroup: 14 patients (7.7%) had a locoregional recurrence, 8 (40 Gy) vs 6 (50 Gy); HR 1.40 (0.49-4.05), p = .53. Small subgroup.",
    "Conclusion: moderate hypofractionation did not increase induration, and 9-year locoregional recurrence was low.",
], read=[("ASCO Post report", "https://ascopost.com/articles/2020/09-september/breast-induration-with-hypofractionated-vs-standard-fractionated-radiotherapy-in-patients-with-early-breast-cancer-or-dcis/"),
         ("record (pubmed.gov)", "https://www.pubmed.gov/32910709/")],
   tags=["Numbers from a news report of the paper"])

B39_DCIS = E("NSABP B-39/RTOG 0413 (USA)", "partial-breast vs whole-breast RT; 24% of patients had DCIS", [
    "Randomised phase III. 1,031 of the enrolled patients (24%) had DCIS (513 whole breast, 518 partial breast).",
    "2019 -- Vicini FA et al. Lancet 2019;394(10215):2155-2164, " + doi("10.1016/S0140-6736(19)32514-0") + ", " + pm(31813636) + ".",
    "Whole trial: 10-year ipsilateral breast tumour recurrence 3.9% (whole breast) vs 4.6% (partial breast), HR 1.22 (90% CI 0.94-1.58). "
    "DCIS results appear only in an exploratory subgroup plot (numbers not read); the authors found no difference in treatment effect across "
    "subgroups except invasive tumours of 10 mm or less.",
    "The full trial is on the " + wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation") + " page.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/7199428")])

# ============================================================== DCIS: endocrine therapy
UKANZ_TAM = E("UK/ANZ DCIS (UKCCCR; UK, Australia, New Zealand)", "tamoxifen 20 mg for 5 years vs none after local excision (2x2 factorial with RT): long-term figures", [
    "Randomised partial 2x2 factorial; 1,701 randomised, 1,694 analysed. The book gives this paper's conclusion only.",
    "2011 -- " + UKANZ_CIT,
    ("Effect of tamoxifen (HR, 95% CI):", [
        "Ipsilateral invasive 0.95 (0.66-1.38), p = 0.8; ipsilateral DCIS 0.70 (CI printed as 0.51-0.86), p = 0.03; contralateral 0.44 (0.25-0.77), p = 0.005; all new breast events 0.71 (0.58-0.88), p = 0.002.",
        "10-year incidence, tamoxifen vs none: ipsilateral invasive 6.8% vs 6.9%; ipsilateral DCIS 8.6% vs 12.1%; contralateral 1.9% vs 4.2%; all events 18.1% vs 24.6%.",
        "Tamoxifen appeared more effective in low or intermediate grade DCIS.",
    ]),
    "Conclusion: tamoxifen reduces local and contralateral new breast events but has no significant effect on ipsilateral invasive disease. "
    "The RT comparison is in the box under \"BCS +/- RT\".",
], read=UKANZ_READ)

COCHRANE_TAM = E("Cochrane review (Staley 2012)", "postoperative tamoxifen vs none for DCIS", [
    "Meta-analysis of 2 randomised trials (NSABP B-24, UK/ANZ), 3,375 women.",
    "2012 -- Staley H, McCallum I, Bruce J. \"Postoperative tamoxifen for ductal carcinoma in situ.\" Cochrane Database Syst Rev 2012, Issue 10, "
    "CD007847, " + doi("10.1002/14651858.CD007847.pub2") + ", " + pm(23076938) + ".",
    "Outcomes: ipsilateral DCIS HR 0.75 (95% CI 0.61-0.92); ipsilateral invasive HR 0.79 (0.62-1.01), a non-significant trend; contralateral "
    "DCIS RR 0.50 (0.28-0.87); contralateral invasive RR 0.57 (0.39-0.83); all-cause mortality RR 1.11 (0.89-1.39). Number needed to treat 15 to "
    "prevent one breast event.",
    "Toxicity: reported in one trial only; no significant difference, with a non-significant trend to more endometrial cancer.",
    "Conclusion: tamoxifen after local excision, with or without RT, reduces recurrent DCIS in both breasts but does not reduce overall mortality.",
], read=[("abstract record (BVS)", "https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-23076938")], tags=["Abstract only"])

B35 = E("NSABP B-35/NRG Oncology (USA, Canada)", "anastrozole 1 mg vs tamoxifen 20 mg for 5 years after lumpectomy + whole-breast RT", [
    "Randomised, double-blind phase III. 3,104 postmenopausal women (1,552 per arm) with ER- or PgR-positive DCIS, no invasive component, "
    "lumpectomy with clear margins; all had whole-breast RT. The book lists B-35 only as \"2003-\" on the NSABP trials page.",
    "2016 -- Margolese RG, Cecchini RS, Julian TB, et al. \"Anastrozole versus tamoxifen in postmenopausal women with ductal carcinoma in situ "
    "undergoing lumpectomy plus radiotherapy (NSABP B-35): a randomised, double-blind, phase 3 clinical trial.\" Lancet 2016;387(10021):849-856 "
    "(online 2015), " + doi("10.1016/S0140-6736(15)01168-X") + ", " + pm(26686957) + ". Median follow-up 9 years.",
    ("Outcomes:", [
        "Breast cancer-free interval events 122 (tamoxifen) vs 90 (anastrozole). 10-year breast cancer-free interval 89.1% (86.8-91.0) vs 93.1% (91.5-94.5); HR 0.73 (0.56-0.96), p = 0.0234.",
        "Age interaction p = 0.0379: under 60 HR 0.53 (0.35-0.80), p = 0.0026; 60 or older HR 0.95 (0.66-1.37), p = 0.78.",
        "Invasive breast cancer 69 vs 43, HR 0.62 (0.42-0.90), p = 0.0123. Contralateral breast cancer HR 0.64 (0.43-0.96), p = 0.0322. No difference in overall survival; disease-free survival difference not significant.",
    ]),
    "Toxicity (tamoxifen vs anastrozole): endometrial or uterine cancer 17 vs 8, RR 0.47 (0.18-1.15); grade 2-5 thromboembolic events about 2.7% vs 0.8%; fractures 50 vs 69, RR 1.38 (0.95-2.03).",
    "Conclusion: anastrozole gave a better breast cancer-free interval than tamoxifen, mainly in women under 60; in women 60 and older the choice can rest on the toxicity profile.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4792688")])

IBIS2_DCIS = E("IBIS-II DCIS (international)", "anastrozole 1 mg vs tamoxifen 20 mg for 5 years after local excision (RT per local practice)", [
    "Randomised, double-blind, placebo-matched. 2,980 postmenopausal women aged 40-70 with locally excised ER- or PgR-positive DCIS; anastrozole "
    "n = 1,471 vs tamoxifen n = 1,509; 71% had RT. Primary (modified intention-to-treat) analysis 1,449 vs 1,489.",
    ("2016 -- Forbes JF, Sestak I, Howell A, et al. \"Anastrozole versus tamoxifen for the prevention of locoregional and contralateral breast "
     "cancer in postmenopausal women with locally excised ductal carcinoma in situ (IBIS-II DCIS): a double-blind, randomised controlled trial.\" "
     "Lancet 2016;387:866-73, " + doi("10.1016/S0140-6736(15)01129-0") + ". PMID not read. Median follow-up 7.2 years.", [
        "All recurrences 67 (anastrozole) vs 77 (tamoxifen): HR 0.89 (0.64-1.23), p = 0.49; non-inferiority shown, superiority not. Invasive 37 vs 47, "
        "HR 0.80 (0.52-1.24); DCIS 29 vs 30, HR 0.99 (0.60-1.65); contralateral 17 vs 25, HR 0.69 (0.37-1.28). Post hoc ER-positive recurrences 30 vs 56, HR 0.55 (0.35-0.86), p = 0.008.",
        "Toxicity (anastrozole vs tamoxifen): fractures 129 vs 100 (p = 0.027); arthralgia 832 vs 729; hypercholesterolaemia 43 vs 11; stroke 13 vs 4; "
        "muscle spasm 25 vs 106; hot flushes 818 vs 899; major thromboembolic events 7 vs 24; gynaecological cancers 1 vs 17 (endometrial 1 vs 11).",
        "Conclusion: no clear difference in efficacy; anastrozole is another option, and the choice should rest mainly on comorbidity and tolerability.",
    ]),
    ("2020 -- long-term: Sestak I, San Antonio Breast Cancer Symposium 2020, abstract GS2-02 " + tag("Congress report only") + ". Median follow-up 11.6 years.", [
        "Recurrences 103 vs 118, not significant (no HR given in the report read); invasive 66 vs 76. ER-positive recurrences during treatment 18 vs 33, "
        "HR 0.56 (0.31-0.99); after treatment 40 vs 49, HR 0.83 (0.55-1.27). Deaths 61 vs 66, HR 0.94 (0.67-1.33); breast cancer deaths 3 vs 3.",
        "Toxicity: endometrial cancer 2 vs 12 (p = .0086); fractures 34% more with anastrozole (p = .013); stroke or TIA 15 vs 5 (p = .021).",
        "Conclusion: recurrence similar; the choice may rest on side effects and preference. No journal paper found.",
    ]),
], read=[("2016 paper (UCL repository)", "https://discovery-pp.ucl.ac.uk/id/eprint/1493474/1/IBIS-II%20DCIS%20trial%20PIIS0140673615011290.pdf"),
         ("2020 congress report (ASCO Post)", "https://ascopost.com/articles/2021/01-january/anastrozole-vs-tamoxifen-to-prevent-dcis-recurrence-key-difference-may-be-side-effect-profile/")])

TAM01_READ = [("2019 full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6601429"),
              ("2023 abstract record (BVS)", "https://pesquisa.bvsalud.org/fiocruz/resource/pt/mdl-36917758")]
TAM01 = E("TAM-01 (Italy)", "low-dose tamoxifen 5 mg daily for 3 years vs placebo after surgery (with or without RT) for breast intraepithelial neoplasia", [
    "Randomised, placebo-controlled phase III. 500 women (253 tamoxifen, 247 placebo) with ADH (20%), LCIS (11%) or hormone-sensitive or unknown "
    "DCIS (69%). Primary endpoint invasive cancer or DCIS.",
    ("2019 -- DeCensi A, Puntoni M, Guerrieri-Gonzaga A, et al. \"Randomized placebo controlled trial of low-dose tamoxifen to prevent local and "
     "contralateral recurrence in breast intraepithelial neoplasia.\" J Clin Oncol 2019;37(19):1629-1637, " + doi("10.1200/JCO.18.01779") + ", " +
     pm(30973790) + ". Median follow-up 5.1 years.", [
        "Breast events 14 vs 28 (11.6 vs 23.9 per 1,000 person-years); HR 0.48 (0.26-0.92), p = .02. Contralateral 3 vs 12, HR 0.25 (0.07-0.88). Number needed to treat 22 at 5 years.",
        "Toxicity: hot flashes more frequent (IRR 1.46, 1.05-2.00) but symptom score not different; DVT 1 vs 0; PE 0 vs 1; stage I endometrial cancer 1 vs 0; serious adverse events 12 vs 16. Adherence 62.8%.",
    ]),
    ("2023 -- 10-year: Lazzeroni M, Puntoni M, Guerrieri-Gonzaga A, et al. \"Randomized placebo controlled trial of low-dose tamoxifen to prevent "
     "recurrence in breast noninvasive neoplasia: a 10-year follow-up of TAM-01 study.\" J Clin Oncol 2023;41(17):3116-3121, " + pm(36917758) +
     ". DOI not read. Median follow-up 9.7 years.", [
        "66 breast cancers (15 in situ, 51 invasive): 25 vs 41 (11.3 vs 19.5 per 1,000 person-years); HR 0.58 (0.35-0.95), p = .03. Contralateral 6 vs 16, HR 0.36 (0.14-0.92). Number needed to treat 14 at 10 years.",
        "DCIS cohort (about 70%): HR 0.50 (0.28-0.91), p = .02. No difference in serious adverse events.",
    ]),
    "Conclusion: 3 years of tamoxifen 5 mg daily reduces recurrence of non-invasive breast neoplasia for at least 7 years after stopping, without long-term adverse events.",
], read=TAM01_READ)

# ============================================================== DCIS: active monitoring
COMET = E("COMET (AFT-25, USA)", "active monitoring vs guideline-concordant care (surgery with or without RT), endocrine therapy optional: final citation and patient-reported outcomes", [
    "The book cites the 2-year results as online ahead of print (JAMA, December 2024). The paper is now in print:",
    "2025 -- Hwang ES, Hyslop T, Lynch T, et al. \"Active monitoring with or without endocrine therapy for low-risk ductal carcinoma in situ: the "
    "COMET randomized clinical trial.\" JAMA 2025;333(11):972-980, " + doi("10.1001/jama.2024.26698") + ", " + pm(39665585) +
    ". Median follow-up 36.9 months. 2-year ipsilateral invasive cancer 4.2% (active monitoring) vs 5.9% (guideline-concordant care); difference "
    "-1.7%, upper 95% confidence limit 0.95% (non-inferior). Per protocol (673 adherent patients) 3.1% vs 8.7%, not significant. Endocrine therapy "
    "71.3% vs 65.5%. 46% of the guideline-concordant care group declined surgery (congress report).",
    ("2024 -- patient-reported outcomes: Partridge AH, Hyslop T, Rosenberg SM, et al. \"Patient-reported outcomes for low-risk ductal carcinoma in "
     "situ: a secondary analysis of the COMET randomized clinical trial.\" JAMA Oncol 2024 (online 12 December 2024), " +
     doi("10.1001/jamaoncol.2024.6556") + ". 953 analysed (471 vs 482).", [
        "No substantial difference between arms in quality of life (SF-36, EQ-5D-5L), anxiety, worry about DCIS, symptoms or pain. Physical functioning "
        "trajectories differed (p = .01) but by little. Depression (CES-D 10 or more) at 24 months 0.25 (guideline care) vs 0.16 (active monitoring), p = .08.",
        "Conclusion: over the first 2 years, life with active monitoring was similar to guideline-concordant care.",
    ]),
    "No later (3- or 5-year) COMET report was found as of December 2026.",
], read=[("JAMA citation (Duke)", "https://scholars.duke.edu/publication/1656639"),
         ("congress report (ASCO Post)", "https://ascopost.com/articles/2024/12-december/active-monitoring-may-be-a-viable-option-for-some-patients-with-low-risk-dcis/"),
         ("patient-reported outcomes paper (PDF)", "https://chai-prod-comet.bioinf.unc.edu/pdfs/JAMA%20Oncology%20AFT-25%20COMET.pdf")])

LORD = E("LORD (Netherlands)", "active surveillance vs surgery for low-risk (grade 1-2, screen-detected) DCIS", [
    "Started in 2017 as a randomised non-inferiority trial (NCT02492607); after the first 73 patients it changed to a patient-preference design, "
    "and about three-quarters chose surveillance. So for most patients it is a non-randomised preference cohort.",
    "2026 -- Wesseling J, European Breast Cancer Conference (EBCC15, Barcelona) 2026, abstract 2LBA. 1,423 patients from about 60 Dutch hospitals; "
    "363 surgery vs 1,060 surveillance (the reports also give 330 vs 1,025). Mean follow-up about 2 years. Stopped per protocol after 60 invasive cancers.",
    "Outcome: invasive cancer in 33/363 (9%) of the surgery group (29 found in the excision specimen, 4 later) vs 63/1,060 (6%) of the surveillance "
    "group. Tumours in the surveillance group were slightly larger on average but not more aggressive.",
    "Conclusion: reassuring early results; longer follow-up is needed.",
], read=[("ASCO Post report", "https://ascopost.com/articles/2026/04-april/early-results-from-a-trial-of-active-surveillance-for-low-risk-dcis-are-reassuring-say-researchers/"),
         ("ecancer report", "https://ecancer.org/en/news/27967-ebcc-2026-early-results-from-a-trial-of-active-surveillance-for-low-risk-dcis-are-reassuring")],
   tags=["Congress report only", "Not randomised", "Early results only"])

LORIS = E("LORIS (UK)", "surgery vs active monitoring (annual mammography), phase III", [
    "Recruited 4 July 2014 to 31 March 2020 and closed. Cancer Research UK says results are not yet available; none were found as of December 2026.",
], read=[("Cancer Research UK trial page", "https://www.cancerresearchuk.org/about-cancer/find-a-clinical-trial/a-trial-comparing-surgery-with-active-monitoring-for-low-risk-dcis-loris")])

# ============================================================== DCIS: margin guideline
MARGIN_SRC = ("Morrow M, Van Zee KJ, Solin LJ, et al. Society of Surgical Oncology-American Society for Radiation Oncology-American Society of "
              "Clinical Oncology consensus guideline on margins for breast-conserving surgery with whole-breast irradiation in DCIS. "
              "J Clin Oncol 2016;34(33):4040-4046, " + doi("10.1200/JCO.2016.68.3573") + ", " + pm(27528719) +
              ". Also published in Ann Surg Oncol and Pract Radiat Oncol. No formal strength grading was read. Read at: " +
              a("https://pmc.ncbi.nlm.nih.gov/articles/PMC5477830/", "full text (PMC)"))
MARINOVICH = GR("Marinovich 2016, Ann Surg Oncol (margin meta-analysis)",
                "Meta-analysis of margin width and ipsilateral breast tumour recurrence in DCIS treated with breast-conserving surgery and whole-breast RT",
                "Marinovich", 2016, pmid="27527715", doi="10.1245/s10434-016-5446-2")
MARGIN_G = G("after:Surgical_Margin_2", "SSO-ASTRO-ASCO 2016: margins in DCIS treated with breast-conserving surgery", [
    ("Positive margins", "A positive margin (ink on DCIS) is linked to a higher risk of ipsilateral breast tumour recurrence, and whole-breast RT does not cancel this.", ""),
    ("2 mm standard", "A 2 mm margin is the standard for an adequate margin in DCIS treated with whole-breast RT; routinely obtaining margins wider than 2 mm is not supported."
     + refs(MARINOVICH) + "<div class=\"gl-refs\">Evidence: meta-analysis of 20 studies, 7,883 patients, 865 recurrences, median follow-up 78.3 months; 2 mm vs more than 0 or 1 mm "
     "OR 0.51 (0.31-0.85), p = .01; wider margins (3, 5, 10 mm) gave no significant further reduction. Almost all studies retrospective.</div>", ""),
    ("Margins under 2 mm", "Margins under 2 mm alone are not an indication for mastectomy; re-excision is a clinical judgement (residual calcifications, "
     "extent of disease near the margin, which margin, cosmesis, life expectancy).", ""),
    ("Excision alone", "Without RT the optimal margin is unknown but should be at least 2 mm, and recurrence is substantially higher than with excision plus whole-breast RT.", ""),
    ("Other treatment", "The benefit of endocrine therapy is not related to margin width. RT technique, fractionation and boost should not depend on margin "
     "width. Evidence is insufficient for partial-breast RT. DCIS with microinvasion (1 mm or less) follows the DCIS guideline.", ""),
], MARGIN_SRC)

# ============================================================== DCIS page
TOP_DCIS = HTML("top", "<h3>Where the evidence stands now (December 2026)</h3>\n<ul>\n"
    "<li><b>RT after excision:</b> long-term reports of EORTC 10853 (15 years), SweDCIS (20 years), UK/ANZ (12.7 years) and RTOG 9804 (15 years), "
    "and the 2013 Cochrane review of 3,925 women (HR 0.49 for any ipsilateral event), show that RT roughly halves ipsilateral recurrence, invasive "
    "recurrence included, even in good-risk DCIS. No trial has shown a difference in breast cancer-specific or overall survival.</li>\n"
    "<li><b>Boost and fractionation:</b> BIG 3-07/TROG 07.01 is the first randomised trial of a boost in DCIS. In non-low-risk DCIS a 16 Gy boost "
    "raised 5-year freedom from local recurrence from 92.7% to 97.1%, with more grade 2 or worse pain and induration; 42.5 Gy in 16 fractions gave "
    "the same local control as 50 Gy in 25.</li>\n"
    "<li><b>Endocrine therapy:</b> tamoxifen reduces DCIS and contralateral events but not mortality (Cochrane 2012). Anastrozole vs tamoxifen: better "
    "breast cancer-free interval with anastrozole in NSABP B-35, mainly under age 60, and no clear difference in IBIS-II DCIS. Low-dose tamoxifen "
    "(5 mg for 3 years) roughly halved recurrence in TAM-01.</li>\n"
    "<li><b>Active monitoring:</b> COMET found 2-year invasive cancer rates no worse with active monitoring in low-risk DCIS. LORD (congress report, "
    "mostly a preference cohort) is reassuring at about 2 years; LORIS has not reported.</li>\n"
    "<li><b>Margins:</b> the 2016 SSO-ASTRO-ASCO guideline sets 2 mm as the standard margin with whole-breast RT (orange box under the second \"Surgical Margin\" heading).</li>\n"
    "</ul>\n<p>Details are in the green boxes below. See also " + wiki("Breast/Randomized", "Randomized trials") + ", " +
    wiki("Breast/Partial_breast_irradiation", "Partial breast irradiation") + ", " + wiki("Breast/LCIS", "LCIS") + " and " +
    wiki("Breast/Prevention", "Prevention") + ". A grey tag marks congress-only, abstract-only, non-randomised or news-reported results.</p>")

add(DCIS, "DCIS: EORTC 10853 15-year, SweDCIS 20-year, UK/ANZ long-term, RTOG 9804 15-year, Cochrane 2013; BIG 3-07/TROG 07.01 boost and "
          "fractionation; DBCG HYPO DCIS subgroup; NSABP B-35, IBIS-II DCIS, TAM-01, Cochrane 2012 tamoxifen; COMET, LORD, LORIS; "
          "SSO-ASTRO-ASCO 2016 margin guideline (orange box)",
    TOP_DCIS,
    S("after:Active_Monitoring", "Active monitoring: COMET in print, patient-reported outcomes, LORD and LORIS",
      [COMET, LORD, LORIS]),
    MARGIN_G,
    S("after:BCS_+/-_RT", "RT after excision: long-term reports and meta-analyses",
      [EORTC10853_15, SWEDCIS_20, UKANZ_RT, RTOG9804_15, COCHRANE_RT, CHEN2024],
      intro="These reports update the trials listed below. NSABP B-17 and B-24 have no efficacy report newer than the joint 2011 analysis already in the book."),
    S("after:Boost", "Boost: the first randomised trial (BIG 3-07/TROG 07.01)", [BIG307],
      intro="The line below saying that no randomised trials have been published is out of date: BIG 3-07/TROG 07.01 reported in the Lancet in 2022 "
            "(read in a news report of the paper). The status of the French BONBIS trial was not found in this search."),
    S("after:Hypofractionation", "Hypofractionation: randomised evidence", [BIG307_FX, DBCG_HYPO],
      intro="The series listed below are retrospective. Randomised data now exist; no meta-analysis of hypofractionation specific to DCIS was searched for."),
    S("after:APBI", "Partial-breast RT trials that included DCIS", [B39_DCIS]),
    S("after:BCS+RT_+/-_Tamoxifen", "Endocrine therapy: long-term tamoxifen data, aromatase inhibitors and low-dose tamoxifen",
      [UKANZ_TAM, COCHRANE_TAM, B35, IBIS2_DCIS, TAM01],
      intro="NSABP B-43 (trastuzumab, below) has no report newer than the 2021 paper already in the book."),
)

# ============================================================== Breast/Randomized [DCIS]: short pointers
DETAILS = "Details: " + wiki("Breast/DCIS", "DCIS page") + "."
R_RT = [
    E("EORTC 10853", "excision alone vs excision + RT: 15-year report", [
        "J Clin Oncol 2013;31(32):4054-9, " + pm(24043739) + ". Median follow-up 15.8 years. 15-year local recurrence-free rate 69% vs 82%, HR 0.52 "
        "(0.40-0.68); invasive HR 0.61 (0.42-0.87); no difference in breast cancer-specific or overall survival. " + DETAILS,
    ], read=[("abstract record (BVS)", "https://pesquisa.bvsalud.org/bolivia/resource/es/mdl-24043739")], tags=["Abstract only"]),
    E("SweDCIS", "sector resection alone vs + RT: 20-year report", [
        "Wärnberg F et al. J Clin Oncol 2014;32(32):3613-, " + doi("10.1200/JCO.2014.56.2595") + ", " + pm(25311220) +
        ". Absolute reduction in ipsilateral events 12.0% (6.5-17.7) at 20 years; in situ 10.0%, invasive 2.0% (-3.0 to 7.0). " + DETAILS,
    ], read=[("citation (Lund University)", "https://lup.lub.lu.se/record/4736994")], tags=["Abstract only"]),
    E("UK/ANZ DCIS", "RT and tamoxifen, 2x2 factorial: long-term results", [
        "Cuzick J et al. Lancet Oncol 2011;12(1):21-29, " + doi("10.1016/S1470-2045(10)70266-7") + ", " + pm(21145284) +
        ". Median follow-up 12.7 years. RT: all new breast events HR 0.41 (0.30-0.56), ipsilateral invasive HR 0.32 (0.19-0.56); 10-year new breast events 10.6% vs 23.2%. " + DETAILS,
    ], read=UKANZ_READ),
    E("NRG/RTOG 9804", "RT vs observation for good-risk DCIS: 15-year report", [
        "McCormick B et al. J Clin Oncol 2021;39(32):3574-3582, " + doi("10.1200/JCO.21.01083") + ", " + pm(34406870) +
        ". 15-year ipsilateral recurrence 7.1% vs 15.1%, HR 0.36 (0.20-0.66); invasive 5.4% vs 9.5%, HR 0.44 (0.21-0.91). " + DETAILS,
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8577682")]),
]
R_DOSE = [E("BIG 3-07/TROG 07.01", "boost vs no boost, and 50 Gy in 25 vs 42.5 Gy in 16, non-low-risk DCIS", [
    "Randomised factorial phase III, 1,608 women. Chua BH et al. Lancet 2022;400(10350):431-440, " + doi("10.1016/S0140-6736(22)01246-6") +
    ". 5-year freedom from local recurrence 97.1% (boost) vs 92.7%, HR 0.47 (0.31-0.72), with more grade 2 or worse toxicity; 94.9% vs 94.9% "
    "for the two fractionation schedules. " + DETAILS,
], read=BIG307_READ[:1], tags=["Numbers from a news report of the paper"])]
R_TAM = [
    E("UK/ANZ DCIS", "tamoxifen vs none: long-term results", [
        "Lancet Oncol 2011;12(1):21-29, " + pm(21145284) + ". All new breast events HR 0.71 (0.58-0.88); ipsilateral invasive HR 0.95 (0.66-1.38); contralateral HR 0.44 (0.25-0.77). " + DETAILS,
    ], read=UKANZ_READ),
    E("NSABP B-35", "anastrozole vs tamoxifen after lumpectomy + RT", [
        "Margolese RG et al. Lancet 2016;387(10021):849-856, " + doi("10.1016/S0140-6736(15)01168-X") + ", " + pm(26686957) +
        ". 3,104 women. 10-year breast cancer-free interval 93.1% (anastrozole) vs 89.1%, HR 0.73 (0.56-0.96); benefit limited to women under 60. " + DETAILS,
    ], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4792688")]),
    E("IBIS-II DCIS", "anastrozole vs tamoxifen after local excision (RT per local practice)", [
        "Forbes JF et al. Lancet 2016;387:866-73, " + doi("10.1016/S0140-6736(15)01129-0") +
        ". 2,980 women. All recurrences HR 0.89 (0.64-1.23): non-inferior, not superior; similar at 11.6 years (congress report). " + DETAILS,
    ], read=[("2016 paper (UCL repository)", "https://discovery-pp.ucl.ac.uk/id/eprint/1493474/1/IBIS-II%20DCIS%20trial%20PIIS0140673615011290.pdf")]),
    E("TAM-01", "tamoxifen 5 mg daily for 3 years vs placebo, intraepithelial neoplasia (69% DCIS)", [
        "Lazzeroni M et al. J Clin Oncol 2023;41(17):3116-3121, " + pm(36917758) +
        ". 500 women, median follow-up 9.7 years. Breast cancer HR 0.58 (0.35-0.95); DCIS cohort HR 0.50 (0.28-0.91). " + DETAILS,
    ], read=TAM01_READ),
]
add("Breast/Randomized", "DCIS: pointers to EORTC 10853 15-year, SweDCIS 20-year, UK/ANZ long-term, RTOG 9804 15-year, BIG 3-07, NSABP B-35, IBIS-II DCIS, TAM-01",
    S("after:DCIS", "DCIS: RT boost and fractionation", R_DOSE),
    S("after:Surgery_+/-_RT", "DCIS: newer long-term reports", R_RT),
    S("after:Surgery_+_RT_+/-_Tamoxifen", "DCIS: newer endocrine therapy trials", R_TAM),
)

# ============================================================== small pages
def small_top(intro, entries, outro=""):
    body = "<h3>Where the evidence stands now (December 2026)</h3>\n<p>" + intro + "</p>"
    if entries:
        body += "\n<ul>\n" + "\n".join(entries) + "\n</ul>"
    if outro:
        body += "\n<p>" + outro + "</p>"
    return HTML("top", body)


# ---- Prevention
IBIS1 = E("IBIS-I (international)", "tamoxifen 20 mg for 5 years vs placebo: extended long-term follow-up", [
    "Randomised, 7,154 women aged 35-70 (3,579 vs 3,575). The first results (2002) are on this page.",
    "2015 -- Cuzick J, Sestak I, Cawthorn S, et al. \"Tamoxifen for prevention of breast cancer: extended long-term follow-up of the IBIS-I breast "
    "cancer prevention trial.\" Lancet Oncol 2015;16(1):67-75, " + doi("10.1016/S1470-2045(14)71171-4") + ", " + pm(25497694) + ". Median follow-up 16.0 years.",
    "Outcomes: breast cancer 251 (7.0%) vs 350 (9.8%), HR 0.71 (0.60-0.83); years 0-10 HR 0.72 (0.59-0.88), after 10 years HR 0.69 (0.53-0.91). "
    "ER-positive invasive HR 0.66 (0.54-0.81); ER-negative invasive HR 1.05; DCIS HR 0.65 (0.43-1.00). 20-year risk 12.3% (placebo) vs 7.8%; number needed to treat 22 over 20 years.",
    "Deaths 182 vs 166, OR 1.10 (0.88-1.37); breast cancer deaths 31 vs 26. Endometrial cancer 29 vs 20 (excess only during treatment); DVT 50 vs 29, OR 1.73 (1.07-2.85), confined to the first 10 years.",
    "Conclusion: 5 years of tamoxifen gives a very long period of protection after stopping.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4772450")])
IBIS2_PREV = E("IBIS-II prevention (international)", "anastrozole 1 mg for 5 years vs placebo, postmenopausal women at high risk: long-term results", [
    "Randomised, 3,864 women aged 40-70 (1,920 vs 1,944).",
    "2020 -- Cuzick J, Sestak I, Forbes JF, et al. \"Use of anastrozole for breast cancer prevention (IBIS-II): long-term results of a randomised "
    "controlled trial.\" Lancet 2020;395(10218):117-122, " + doi("10.1016/S0140-6736(19)32955-1") + ", " + pm(31839281) + ". Median follow-up 131 months.",
    "Outcomes: breast cancer 85 vs 165, HR 0.51 (0.39-0.66); years 0-5 HR 0.39 (0.27-0.58), after 5 years HR 0.64 (0.45-0.91). ER-positive invasive "
    "HR 0.46 (0.33-0.65); DCIS 13 vs 31, HR 0.41 (0.22-0.79). Deaths 69 vs 70; breast cancer deaths 2 vs 3. Number needed to treat 29 over 12 years.",
    "Toxicity: no excess of fractures (380 vs 373) or cardiovascular events; non-breast cancers 147 vs 200.",
    "Conclusion: the reduction in breast cancer continues after stopping, with no new late side effects.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6961114")])
MAP3 = E("NCIC CTG MAP.3 (international)", "exemestane 25 mg vs placebo, postmenopausal women at moderately increased risk", [
    "Randomised, 4,560 women, median age 62.5.",
    "2011 -- Goss PE, Ingle JN, Alés-Martínez JE, et al. \"Exemestane for breast-cancer prevention in postmenopausal women.\" N Engl J Med "
    "2011;364(25) (pages not read), " + doi("10.1056/NEJMoa1103507") + ". Median follow-up 35 months.",
    "Outcomes: invasive cancer 11 vs 32 (annual 0.19% vs 0.55%), HR 0.35 (0.18-0.70), p = 0.002; invasive cancer plus DCIS HR 0.47 (0.27-0.79).",
    "Toxicity: adverse events 88% vs 85% (p = 0.003); no significant difference in fractures, cardiovascular events or other cancers.",
], read=[("abstract (GWU repository)", "https://hsrc.himmelfarb.gwu.edu/smhs_medicine_facpubs/4806")], tags=["Abstract only"])
add("Breast/Prevention", "Prevention: IBIS-I 16-year, IBIS-II long-term, MAP.3",
    small_top("Randomised evidence on endocrine prevention has grown since the book's last entries: long-term IBIS-I and IBIS-II data show "
              "protection lasting well beyond the 5 years of treatment, and MAP.3 tested exemestane. For prophylactic breast irradiation no "
              "randomised trial was found beyond the Israeli BRCA study already listed below.",
              [IBIS1, IBIS2_PREV, MAP3],
              "Low-dose tamoxifen after DCIS, LCIS or ADH (TAM-01) is on the " + wiki("Breast/DCIS", "DCIS page") + "."))

# ---- LCIS
add("Breast/LCIS", "LCIS: TAM-01 low-dose tamoxifen (11% LCIS); pointer to IBIS-I long-term",
    small_top("No randomised radiotherapy trial for LCIS was found. The best available randomised evidence is from prevention trials that included "
              "women with LCIS: NSABP P-1 (below), IBIS-I and STAR (on the " + wiki("Breast/Prevention", "Prevention page") + ", where the IBIS-I "
              "16-year results have been added), and TAM-01, in which 11% of the 500 women had LCIS. LCIS-specific results of TAM-01 were not read.",
              [TAM01]))

# ---- Inflammatory
GOODMAN = E("Goodman 2025 review", "radiotherapy in inflammatory breast cancer (narrative review)", [
    "Narrative review: Goodman CR, Sun SX, Lucci A, et al. Curr Breast Cancer Rep 2025;17:37, " + doi("10.1007/s12609-025-00601-5") + ".",
    "Confirms there are no randomised trials of RT in inflammatory breast cancer. It mentions a Chinese randomised trial of hypofractionated "
    "post-mastectomy RT (820 patients, 14% inflammatory) with 5-year locoregional recurrence 8.3% (43.5 Gy in 15) vs 8.1% (50 Gy in 25); "
    "results for the inflammatory subgroup were not given.",
], read=[("review (Springer)", "https://link.springer.com/article/10.1007/s12609-025-00601-5")], tags=["Not randomised"])
add("Breast/Inflammatory", "Inflammatory: no randomised RT trials (Goodman 2025 review)",
    small_top("No randomised trial of radiotherapy specific to inflammatory breast cancer was found. The best available evidence remains the "
              "retrospective series and consensus statements on this page.", [GOODMAN]))

# ---- Phyllodes
ZENG = E("Zeng 2015 meta-analysis (China)", "adjuvant RT vs none for borderline or malignant phyllodes tumours", [
    "Meta-analysis of 8 retrospective studies, 2,708 patients.",
    "2015 -- Zeng S, Zhang X, Yang D, Wang X, Ren G. Mol Clin Oncol 2015;3(3):663-671, " + doi("10.3892/mco.2015.503") + ", " + pm(26137284) + ".",
    "Outcome: adjuvant RT associated with less local recurrence, HR 0.43 (95% CI 0.23-0.64), I2 = 0%; no effect on overall or disease-free survival. "
    "The authors rate the evidence as very low quality.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4471537")], tags=["Not randomised"])
CHAO = E("Chao 2019 meta-analysis (China)", "RT vs surgery alone for phyllodes tumours", [
    "Meta-analysis of 17 observational studies of RT, 696 patients.",
    "2019 -- Chao X, Chen K, Zeng J, et al. BMC Cancer 2019 (published 23 April 2019), " + doi("10.1186/s12885-019-5585-5") + ".",
    "Outcome: pooled local recurrence 8% (1-22%) with RT vs 19% with surgery alone (12% in the abstract; the paper is inconsistent).",
    "Conclusion: RT improves local control without prolonging survival.",
], read=[("full text (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6480723")], tags=["Not randomised"])
add("Breast/Phyllodes", "Phyllodes: no randomised RT trial; Zeng 2015 and Chao 2019 observational meta-analyses",
    small_top("No randomised trial of adjuvant RT for phyllodes tumours exists, as both meta-analyses below state. They pool observational "
              "studies only and are the best available evidence.", [ZENG, CHAO]))

# ---- Male breast cancer
LIN = E("Lin 2021 meta-analysis (Taiwan)", "treatment of male breast cancer, real-world evidence", [
    "Meta-analysis of 40 observational studies.",
    "2021 -- Lin AP, Huang T-W, Tam K-W. \"Treatment of male breast cancer: meta-analysis of real-world evidence.\" Br J Surg 2021;108(9):1034-1042, " +
    doi("10.1093/bjs/znab279") + ".",
    "Outcome: post-mastectomy RT to the chest wall associated with better overall survival, HR 0.67 (0.54-0.84).",
    "Conclusion: breast-conserving surgery was effective and safe; chest wall post-mastectomy RT and 5 years of tamoxifen were associated with better survival.",
], read=[("abstract (BJS)", "https://academic.oup.com/bjs/article/108/9/1034/6363087")], tags=["Not randomised", "Abstract only"])
add("Breast/Male_breast_cancer", "Male breast cancer: no randomised trial; Lin 2021 observational meta-analysis",
    small_top("No randomised trial in male breast cancer was found. The best available evidence is a meta-analysis of observational studies.", [LIN]))

# ---- Occult
WANG = E("Wang 2023 meta-analysis (China)", "treatment options for occult breast cancer", [
    "Meta-analysis of 13 retrospective cohorts, 3,476 patients.",
    "2023 -- Wang R, Yang H, Chen J, Huang J, Lv Q. \"Best treatment options for occult breast cancer: a meta-analysis.\" Front Oncol 2023;13:1051232, " +
    doi("10.3389/fonc.2023.1051232") + ".",
    "Mortality: axillary dissection alone 30.7% vs axillary dissection + RT 14.7% (p &lt; 0.00001); axillary dissection alone vs axillary dissection + "
    "breast surgery 30.7% vs 19.4%; axillary dissection + breast surgery vs the same plus RT 25.1% vs 18.6% (19.6% in the results text), p = 0.007.",
    "Locoregional recurrence 12.3% vs 6.5% (p = 0.26) and distant recurrence 21.0% vs 9.7% (p = 0.06) without vs with RT: not significant.",
    "Conclusion: breast surgery (mastectomy or BCS) combined with RT may be the best option; the evidence is of poor quality.",
], read=[("full text (Frontiers)", "https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2023.1051232/full")], tags=["Not randomised"])
add("Breast/Occult", "Occult: no randomised trial; Wang 2023 observational meta-analysis",
    small_top("No randomised trial in occult breast cancer was found. The best available evidence is a meta-analysis of retrospective cohorts.", [WANG]))

# ---- Pregnancy
add("Breast/Pregnancy", "Pregnancy: no randomised evidence",
    small_top("No randomised evidence on radiotherapy for breast cancer in pregnancy exists. "
              "The best available evidence remains the case series, reviews and guidelines on this page; no newer level-1 evidence was found "
              "in the December 2026 search.", []))
