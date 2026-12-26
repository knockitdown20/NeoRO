"""Nasopharynx (Advanced Stage), module A: concurrent chemoradiotherapy. December 2026.

Covers radiotherapy vs concurrent (with or without adjuvant) chemoradiotherapy with long-term updates, the MAC-NPC and
other meta-analyses, concurrent schedules and drugs, older patients, anti-EGFR and anti-angiogenic drugs, hyperthermia,
radiosensitisers and traditional Chinese medicine. Read on 26 December 2026 (PubMed records, PMC full texts, web pages
named in each entry). _R holds the PubMed citation data of the papers cited in full.
"""
from neoro_lib import E, S, a, wiki
from npc_common import ABS, ADV, META, PL, RETRO, RP2, sp

# pmid: (authors, title, journal year;volume(issue):pages, doi, first author, year)
_R = {
    '15812080': ('Chan AT, Leung SF, Ngan RK, et al', 'Overall survival after concurrent cisplatin-radiotherapy compared with radiotherapy alone in locoregionally advanced nasopharyngeal carcinoma',
        'J Natl Cancer Inst 2005;97(7):536-9', '10.1093/jnci/dji084', 'Chan', '2005'),
    '16170180': ('Wee J, Tan EH, Tai BC, et al', 'Randomized trial of radiotherapy versus concurrent chemoradiotherapy followed by adjuvant chemotherapy in patients with American Joint Committee on Cancer/International Union against cancer stage III and IV nasopharyngeal cancer of the endemic variety',
        'J Clin Oncol 2005;23(27):6730-8', '10.1200/JCO.2005.16.790', 'Wee', '2005'),
    '16230677': ('Zhang L, Zhao C, Peng PJ, et al', 'Phase III study comparing standard radiotherapy with or without weekly oxaliplatin in treatment of locoregionally advanced nasopharyngeal carcinoma: preliminary results',
        'J Clin Oncol 2005;23(33):8461-8', '10.1200/JCO.2004.00.3863', 'Zhang', '2005'),
    '17467265': ('Chitapanarux I, Lorvidhaya V, Kamnerdsupaphon P, et al', 'Chemoradiation comparing cisplatin versus carboplatin in locally advanced nasopharyngeal cancer: randomised, non-inferiority, open trial',
        'Eur J Cancer 2007;43(9):1399-406', '10.1016/j.ejca.2007.03.022', 'Chitapanarux', '2007'),
    '18472356': ('Chen Y, Liu MZ, Liang SB, et al', 'Preliminary results of a prospective randomized trial comparing concurrent chemoradiotherapy plus adjuvant chemotherapy with radiotherapy alone in patients with locoregionally advanced nasopharyngeal carcinoma in endemic regions of china',
        'Int J Radiat Oncol Biol Phys 2008;71(5):1356-64', '10.1016/j.ijrobp.2007.12.028', 'Chen', '2008'),
    '20092962': ('Gao F, Wee J, Wong HB, et al', 'Quality-of-life-adjusted survival analysis of concurrent chemo radiotherapy for locally advanced (nonmetastatic) nasopharyngeal cancer',
        'Int J Radiat Oncol Biol Phys 2010;78(2):454-60', '10.1016/j.ijrobp.2009.07.1702', 'Gao', '2010'),
    '20634482': ('Lee AW, Tung SY, Chua DT, et al', 'Randomized trial of radiotherapy plus concurrent-adjuvant chemotherapy vs radiotherapy alone for regionally advanced nasopharyngeal carcinoma',
        'J Natl Cancer Inst 2010;102(15):1188-98', '10.1093/jnci/djq258', 'Lee', '2010'),
    '20858104': ('Hua Y, Ma S, Fu Z, et al', 'Intracavity hyperthermia in nasopharyngeal cancer: a phase III clinical study',
        'Int J Hyperthermia 2011;27(2):180-6', '10.3109/02656736.2010.503982', 'Hua', '2011'),
    '20971520': ('Lee AW, Tung SY, Chan AT, et al', 'A randomized trial on addition of concurrent-adjuvant chemotherapy and/or accelerated fractionation for locally-advanced nasopharyngeal carcinoma',
        'Radiother Oncol 2011;98(1):15-22', '10.1016/j.radonc.2010.09.023', 'Lee', '2011'),
    '21112774': ('Lee AW, Tung SY, Ngan RK, et al', 'Factors contributing to the efficacy of concurrent-adjuvant chemotherapy for locoregionally advanced nasopharyngeal carcinoma: combined analyses of NPC-9901 and NPC-9902 Trials',
        'Eur J Cancer 2011;47(5):656-66', '10.1016/j.ejca.2010.10.026', 'Lee', '2011'),
    '23576020': ('Chen Y, Sun Y, Liang SB, et al', 'Progress report of a randomized trial comparing long-term survival and late toxicity of concurrent chemoradiotherapy with adjuvant chemotherapy versus radiotherapy alone in patients with stage III to IVB nasopharyngeal carcinoma from endemic regions of China',
        'Cancer 2013;119(12):2230-8', '10.1002/cncr.28049', 'Chen', '2013'),
    '23661293': ('Wu X, Huang PY, Peng PJ, et al', 'Long-term follow-up of a phase III study comparing radiotherapy with or without weekly oxaliplatin for locoregionally advanced nasopharyngeal carcinoma',
        'Ann Oncol 2013;24(8):2131-6', '10.1093/annonc/mdt163', 'Wu', '2013'),
    '25957714': ('Blanchard P, Lee A, Marguet S, et al', 'Chemotherapy and radiotherapy in nasopharyngeal carcinoma: an update of the MAC-NPC meta-analysis',
        'Lancet Oncol 2015;16(6):645-55', '10.1016/S1470-2045(15)70126-9', 'Blanchard', '2015'),
    '26705681': ('Lee JY, Sun JM, Oh DR, et al', 'Comparison of weekly versus triweekly cisplatin delivered concurrently with radiation therapy in patients with locally advanced nasopharyngeal cancer: A multicenter randomized phase II trial (KCSG-HN10-02)',
        'Radiother Oncol 2016;118(2):244-50', '10.1016/j.radonc.2015.11.030', 'Lee', '2016'),
    '27918720': ('Ribassin-Majed L, Marguet S, Lee AWM, et al', 'What Is the Best Treatment of Locally Advanced Nasopharyngeal Carcinoma? An Individual Patient Data Network Meta-Analysis',
        'J Clin Oncol 2017;35(5):498-505', '10.1200/JCO.2016.67.4119', 'Ribassin-Majed', '2017'),
    '28662313': ('Lee AWM, Tung SY, Ng WT, et al', 'A multicenter, phase 3, randomized trial of concurrent chemoradiotherapy plus adjuvant chemotherapy versus radiotherapy alone in patients with regionally advanced nasopharyngeal carcinoma: 10-year outcomes for efficacy and toxicity',
        'Cancer 2017;123(21):4147-4157', '10.1002/cncr.30850', 'Lee', '2017'),
    '29501366': ('Tang LQ, Chen DP, Guo L, et al', 'Concurrent chemoradiotherapy with nedaplatin versus cisplatin in stage II-IVB nasopharyngeal carcinoma: an open-label, non-inferiority, randomised phase 3 trial',
        'Lancet Oncol 2018;19(4):461-473', '10.1016/S1470-2045(18)30104-9', 'Tang', '2018'),
    '29885997': ('Ng WT, Tung SY, Lee V, et al', 'Concurrent-Adjuvant Chemoradiation Therapy for Stage III-IVB Nasopharyngeal Carcinoma-Exploration for Achieving Optimal 10-Year Therapeutic Ratio',
        'Int J Radiat Oncol Biol Phys 2018;101(5):1078-1086', '10.1016/j.ijrobp.2018.04.069', 'Ng', '2018'),
    '30987679': ('Petit C, Blanchard P, Pignon JP, et al', 'Individual patient data network meta-analysis using either restricted mean survival time difference or hazard ratios: is there a difference? A case study on locoregionally advanced nasopharyngeal carcinomas',
        'Syst Rev 2019;8(1):96', '10.1186/s13643-019-0984-x', 'Petit', '2019'),
    '34083231': ('Xia WX, Lv X, Liang H, et al', 'A Randomized Controlled Trial Comparing Two Different Schedules for Cisplatin Treatment in Patients with Locoregionally Advanced Nasopharyngeal Cancer',
        'Clin Cancer Res 2021;27(15):4186-4194', '10.1158/1078-0432.CCR-20-4532', 'Xia', '2021'),
    '34928359': ('Tang QN, Liu LT, Qi B, et al', 'Effect of Concurrent Chemoradiotherapy With Nedaplatin vs Cisplatin on the Long-term Outcomes of Survival and Toxic Effects Among Patients With Stage II to IVB Nasopharyngeal Carcinoma: A 5-Year Follow-up Secondary Analysis of a Randomized Clinical Trial',
        'JAMA Netw Open 2021;4(12):e2138470', '10.1001/jamanetworkopen.2021.38470', 'Tang', '2021'),
    '34935776': ('Blanchard P, Lee AWM, Carmel A, et al', 'Meta-analysis of chemotherapy in nasopharynx carcinoma (MAC-NPC): An update on 26 trials and 7080 patients',
        'Clin Transl Radiat Oncol 2022;32:59-68', '10.1016/j.ctro.2021.11.007', 'Blanchard', '2022'),
    '34990291': ('Li XY, Luo DH, Guo L, et al', 'Deintensified Chemoradiotherapy for Pretreatment Epstein-Barr Virus DNA-Selected Low-Risk Locoregionally Advanced Nasopharyngeal Carcinoma: A Phase II Randomized Noninferiority Trial',
        'J Clin Oncol 2022;40(11):1163-1173', '10.1200/JCO.21.01467', 'Li', '2022'),
    '37269842': ('Petit C, Lee A, Ma J, et al', 'Role of chemotherapy in patients with nasopharynx carcinoma treated with radiotherapy (MAC-NPC): an updated individual patient data network meta-analysis',
        'Lancet Oncol 2023;24(6):611-623', '10.1016/S1470-2045(23)00163-8', 'Petit', '2023'),
    '37586209': ('Al-Sarraf M, LeBlanc M, Giri PG, et al', 'Chemoradiotherapy versus radiotherapy in patients with advanced nasopharyngeal cancer: phase III randomized Intergroup study 0099',
        'J Clin Oncol 2023;41(24):3965-3972', '10.1200/JCO.22.02764', 'Al-Sarraf', '2023'),
    '40378722': ('Cao C, Fang Y, Jiang F, et al', 'Concurrent chemotherapy for older patients with locoregionally advanced nasopharyngeal carcinoma: A randomized clinical trial',
        'J Geriatr Oncol 2025;16(5):102246', '10.1016/j.jgo.2025.102246', 'Cao', '2025'),
    '41245547': ('Li YC, Li XY, Lan KQ, et al', 'Epstein-Barr virus DNA-guided chemoradiotherapy for patients with low-risk locoregionally advanced nasopharyngeal carcinoma: a secondary 5-year follow-up analysis of an open-label, randomised controlled, phase 2 non-inferiority trial',
        'EClinicalMedicine 2025;90:103615', '10.1016/j.eclinm.2025.103615', 'Li', '2025'),
    '41667463': ('Cao X, Zhou JY, Huang HY, et al', 'Final survival analysis of induction chemotherapy with lobaplatin and fluorouracil versus cisplatin and fluorouracil followed by concurrent chemoradiotherapy in nasopharyngeal carcinoma: a multicenter, randomized, phase 3 trial',
        'Nat Commun 2026;17(1)', '10.1038/s41467-026-69315-1', 'Cao', '2026'),
    '41916997': ('Liu LT, Sun XS, Quan TT, et al', 'Concurrent chemoradiotherapy plus nimotuzumab versus chemoradiotherapy alone for locoregionally advanced nasopharyngeal carcinoma with a suboptimal response to induction chemotherapy: a randomized phase 2 trial',
        'Nat Commun 2026;17(1)', '10.1038/s41467-026-71019-5', 'Liu', '2026'),
    '43085179': ('Lu ZJ, Yang Q, Yang ZC, et al', 'Comparing paclitaxel plus cisplatin versus cisplatin in concurrent chemoradiotherapy for stage IV locoregionally advanced nasopharyngeal carcinoma: a phase II randomized trial',
        'ESMO Open 2026;11(12):108610', '10.1016/j.esmoop.2026.108610', 'Lu', '2026'),
}

def c(pmid, au=None):
    """Full citation with DOI and PubMed links, from the PubMed record."""
    authors, title, src, doi, first, year = _R[str(pmid)]
    return f"{authors}. {title}. {src}." + sp(PL(title, first, year, pmid=pmid, doi=doi or None))


def n(pmid, label):
    """Short linked citation for the compact entries."""
    return a(f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", label)


def ab(pmid, label="PubMed abstract"):
    return (label, f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")


def ft(pmc, label="PMC full text"):
    return (label, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/")


SERVAL = ("Author manuscript page, University of Lausanne (full text)", "https://serval.unil.ch/resource/serval:BIB_22AE66170C77.P001/REF")

# ================================================================== MAC-NPC and other meta-analyses

MAC21 = E("MAC-NPC, second update (26 trials)", "chemotherapy added to radiotherapy (with or without another chemotherapy timing in both arms) vs not, non-metastatic NPC", [
    "Individual-patient-data meta-analysis, an update of the 2006 MAC-NPC meta-analysis in the original text below: 26 trials, 7,080 patients; median follow-up 7.4 years. Primary endpoint: overall survival (OS).",
    c(34935776),
    ("OS, HR of death with chemotherapy:", [
        "All timings: 0.79 (95% CI 0.73-0.85); absolute gain 6.1% at 5 years and 8.4% at 10 years.",
        "Concurrent plus adjuvant: 0.68 (0.59-0.79), +12.3% at 5 years. Concurrent alone: 0.81 (0.70-0.92), +5.2%. Induction with concurrent chemotherapy in both arms: 0.73 (0.63-0.86), +6.0%.",
    ]),
    "Other endpoints: PFS HR 0.75 (0.70-0.80) for all timings, 0.64 (0.56-0.75) for concurrent plus adjuvant and 0.83 (0.73-0.94) for concurrent alone; locoregional failure 0.79 (0.70-0.89); distant failure 0.70 (0.62-0.78).",
    "Age (trials with modern regimens): HR of death 0.60 (0.48-0.75) under 40 years, 0.72 (0.61-0.85) at 40-49, 0.79 (0.66-0.95) at 50-59 and 0.89 (0.71-1.12) from 60 years; trend p=0.01.",
    "Toxicity: more acute haematological toxicity, vomiting, weight loss and mucositis; the only late effect that increased was hearing loss (OR 1.30, 1.08-1.55), but late toxicity was poorly recorded.",
    "Conclusion: concurrent and concurrent-adjuvant chemotherapy improve survival, and adding induction or adjuvant chemotherapy to concurrent chemotherapy improves control and survival; the benefit falls with age.",
], read=[ab(34935776), SERVAL], tags=[META, "Individual patient data"])

MAC23 = E("MAC-NPC network meta-analysis 2023 (28 trials)", "seven treatment strategies compared directly and indirectly", [
    "Individual-patient-data network meta-analysis: 28 trials (accrual completed before 31 December 2016), 8,214 patients enrolled 1988-2016; median follow-up 7.6 years. Primary endpoint: OS.",
    c(37269842),
    ("OS compared with concurrent chemoradiotherapy alone (P score: higher is better):", [
        "Induction chemotherapy with a taxane, then chemoradiotherapy: HR 0.75 (95% CI 0.59-0.96), P score 92%.",
        "Induction chemotherapy without a taxane, then chemoradiotherapy: HR 0.81 (0.69-0.95), P score 87%.",
        "Chemoradiotherapy then adjuvant chemotherapy: HR 0.88 (0.75-1.04), P score 72%; chemoradiotherapy alone 46%.",
    ]),
    "It replaces the 2017 network of 20 trials (5,144 patients), which had ranked concurrent-adjuvant treatment first: OS HR vs RT alone 0.65 (0.56-0.75) for concurrent-adjuvant, 0.77 (0.64-0.92) for concurrent alone and 0.81 (0.63-1.04) for induction-concurrent. " + c(27918720),
    "Conclusion: the newer induction trials changed the ranking; adding induction or adjuvant chemotherapy to chemoradiotherapy gives better OS than chemoradiotherapy alone. No trial with a PD-1 inhibitor is in the network.",
], read=[ab(37269842, "PubMed abstract (2023)"), ab(27918720, "PubMed abstract (2017)")], tags=[META, "Individual patient data", ABS])

MAC15 = E("MAC-NPC, first update (19 trials, 2015)", "chemotherapy plus radiotherapy vs radiotherapy, by timing", [
    "Individual-patient-data meta-analysis: 19 trials, 4,806 patients; median follow-up 7.7 years. It was the first to separate concurrent chemotherapy with and without an adjuvant part.",
    c(25957714),
    "OS: HR 0.79 (95% CI 0.73-0.86); absolute gain at 5 years 6.3% (3.5-9.1). By timing (interaction p=0.01): concurrent plus adjuvant 0.65 (0.56-0.76), concurrent 0.80 (0.70-0.93), adjuvant alone 0.87 (0.68-1.12), induction alone 0.96 (0.80-1.16).",
    "PFS HR 0.75 (0.69-0.81), locoregional control 0.73 (0.64-0.83), distant control 0.67 (0.59-0.75), cancer mortality 0.76 (0.69-0.84).",
    "Conclusion: concurrent chemotherapy improves survival; the value of an adjuvant part needed further study.",
], read=[ab(25957714)], tags=[META, "Individual patient data", ABS])

MACTRIALS = E("Long-term OS of the individual trials in the MAC-NPC database", "updated individual patient data, radiotherapy alone as control", [
    "Methods paper on the 20 trials of the 2017 network; it lists an updated HR of death for every trial (median follow-up of the whole set 7.4 years).",
    c(30987679),
    ("Concurrent plus adjuvant chemotherapy vs RT alone, HR of death (95% CI):", [
        "Intergroup 0099: 0.50 (0.36-0.71). Singapore SQNP01: 0.68 (0.48-0.96). NPC-9901: 0.73 (0.54-0.99). Guangzhou 2002-01: 0.69 (0.48-0.99).",
        "NPC-9902: 0.97 (0.52-1.82) with conventional and 0.50 (0.28-0.90) with accelerated fractionation.",
    ]),
    ("Concurrent chemotherapy alone vs RT alone, HR of death:", [
        "PWH/QEH weekly cisplatin: 0.81 (0.61-1.07). QMH uracil-tegafur: 1.00 (0.57-1.75).",
        "Guangzhou 2001 (oxaliplatin): 0.54 (0.31-0.93). Guangzhou 2003 (stage II, weekly cisplatin): 0.34 (0.18-0.66).",
    ]),
], read=[ft("PMC6463649")], tags=[META, "Individual patient data"])

SURROG = E("Surrogate endpoints (MAC-NPC data, 2017)", "progression-free survival (PFS) and distant metastasis-free survival (DMFS) as stand-ins for OS in chemotherapy trials", [
    "Individual-patient-data meta-analysis of 19 MAC-NPC trials plus one more, 5,144 patients.",
    "Rotolo F, Pignon JP, Bourhis J, et al. Surrogate End Points for Overall Survival in Loco-Regionally Advanced Nasopharyngeal Carcinoma: An Individual Patient Data Meta-analysis. J Natl Cancer Inst 2017;109(4)." + sp(PL("Surrogate End Points for Overall Survival in Loco-Regionally Advanced Nasopharyngeal Carcinoma: An Individual Patient Data Meta-analysis", "Rotolo", 2017, pmid=27927756, doi="10.1093/jnci/djw239")),
    "Correlation with OS: PFS 0.93 (95% CI 0.93-0.94) at the level of patients and R2 0.95 (0.47-1.00) at the level of trials; DMFS 0.98 (0.98-0.98) and an unadjusted R2 of 0.96 (0.94-0.99). PFS at 2 years against OS at 5 years: R2 0.85 (0.46-1.00).",
    "Conclusion: both are valid surrogates for OS when chemotherapy is tested; PFS can be measured earlier. The trials predate PD-1 inhibitors.",
], read=[("PubMed abstract", "https://pubmed.ncbi.nlm.nih.gov/27927756/")], tags=[META, ABS])

OTHERMETA = E("Other aggregate-data meta-analyses", "concurrent chemoradiotherapy (CCRT) vs radiotherapy (RT)", [
    ("CCRT vs RT:", [
        n(15542811, "Langendijk, J Clin Oncol 2004") + ": 10 trials of all timings, 2,450 patients; HR of death 0.82 (95% CI 0.71-0.95), with concurrent chemotherapy 0.48 (0.32-0.72).",
        n(18630287, "Yang, Zhonghua Er Bi Yan Hou 2008") + ": 18 trials from mainland China, 1,993 patients; 5-year OS 51.91% vs 41.09%.",
        n(20950416, "Zhang, BMC Cancer 2010") + ": 7 phase III trials in endemic areas, 1,608 patients; risk ratio of death at 5 years 0.74 (0.62-0.89).",
        n(26506874, "Wang, J Cancer Res Ther 2015") + ": 16 trials, 2,576 patients; odds ratio of death at 5 years 0.58 (0.48-0.71).",
        n(29922086, "He, Cancer Manag Res 2018") + ": 15 trials with IMRT in both arms, 1,142 patients; 5-year OS risk ratio 0.64 (0.45-0.91), but from only 2 trials with 154 patients.",
        n(31626318, "Zhang, JAMA Netw Open 2019") + ": 28 trials, 8,036 patients; CCRT better than RT for all endpoints; concurrent-adjuvant vs RT OS HR 0.63 (0.53-0.74); adding adjuvant chemotherapy to CCRT OS HR 0.98 (0.78-1.23).",
    ]),
    ("Toxicity of adding chemotherapy:", [
        n(22981609, "Zhang, Radiother Oncol 2012") + ": 13 trials, 2,829 patients; treatment-related deaths 1.7% vs 0.8% with cisplatin-based chemotherapy vs RT alone.",
        n(25889937, "Du, Radiat Oncol 2015") + ": 5 trials, 1,102 patients; severe late toxicity 30.7% vs 21.7%, RR 1.349 (1.108-1.643); deafness or otitis RR 1.567 (1.192-2.052), clearest with three-weekly high-dose cisplatin.",
        n(31272262, "Wang, J Int Med Res 2019") + ": 11 trials, 2,801 patients; grade 3 or higher mucositis 39.9% vs 30.5%, RR 1.30 (1.16-1.46); severe late hearing loss RR 1.52 (1.03-2.25), read in the full text because the figures in the abstract are garbled.",
    ]),
    "Network meta-analyses that compare chemoradiotherapy with and without induction or adjuvant chemotherapy are listed with induction chemotherapy further down this page.",
    "Endpoints: failure-free and progression-free survival at 3 years correlated closely with 5-year OS (R2 0.80 and 0.85) in 21 trials with 5,212 patients (" + n(26243677, "Chen, Radiother Oncol 2015") + ").",
], read=[ft("PMC5995285", "He 2018, full text"), ft("PMC6813597", "Zhang 2019, full text"), ft("PMC6683919", "Wang 2019, full text"), ("PubMed abstracts of the other papers (links above)", "https://pubmed.ncbi.nlm.nih.gov/15542811/")],
   tags=[META])

# ================================================================== CCRT vs RT

INT = E("Intergroup 0099 / SWOG 8892 (USA) - later data", "RT vs RT plus concurrent cisplatin and adjuvant cisplatin/fluorouracil, stage III-IV", [
    "Update of the 1998 report below. The 2023 paper in the same journal repeats the 1998 title and abstract: 147 eligible patients, 3-year PFS 24% vs 69% and OS 47% vs 78%. Its abstract holds no longer follow-up.",
    c(37586209),
    "5-year results were presented at meetings only; a 2005 review quotes them as disease-free survival 58% vs 29% and OS 67% vs 37% for chemoradiotherapy vs RT.",
    "Updated individual patient data (MAC-NPC): HR of death 0.50 (95% CI 0.36-0.71).",
], read=[ab(37586209), ft("PMC2361911", "Agulnik and Siu, Br J Cancer 2005 (review quoting the 5-year results)"), ft("PMC6463649", "MAC-NPC trial table")])

N9901 = E("NPC-9901 (Hong Kong) - 5- and 10-year results", "RT vs RT with concurrent-adjuvant chemotherapy, T1-4 N2-3 M0", [
    "Final report of the trial whose 3-year results are given below. Randomised phase III, 348 patients (RT 176, chemoradiotherapy 172); median follow-up 10.7 years. Mean RT dose 67.8 vs 68.5 Gy; 3-dimensional conformal technique throughout in about half. Cisplatin 100 mg/m2 every 3 weeks x3 with RT, then cisplatin 80 mg/m2 plus fluorouracil 1,000 mg/m2/day x4 days every 4 weeks x3 (the original text below leaves out this adjuvant part).",
    c(28662313) + " 5-year report: " + c(20634482),
    ("10-year outcomes, chemoradiotherapy vs RT:", [
        "OS 62% vs 49%, HR 0.74 (95% CI 0.56-0.997), p=0.047. At 5 years: 68% vs 64%, HR 0.81 (0.58-1.13), p=0.22.",
        "Failure-free rate 62% vs 50%, HR 0.66 (0.47-0.91); PFS 56% vs 42%, HR 0.68 (0.51-0.90).",
        "Locoregional control 87% vs 74%, HR 0.45 (0.26-0.77); freedom from distant failure 68% vs 65%, p=0.24.",
    ]),
    "Toxicity: any acute toxicity 83% vs 53%; late toxicity at 10 years 52% vs 47% (p=0.20); deaths from treatment toxicity 4.1% vs 2.8%.",
    "Conclusion: concurrent-adjuvant chemotherapy improved OS at 10 years without excess late toxicity; distant control is the remaining problem, above all in stage IVA-B.",
], read=[ab(28662313, "PubMed abstract (10-year)"), ab(20634482, "PubMed abstract (5-year)"), ("Accepted manuscript, University of Hong Kong", "https://repository.hku.hk/bitstream/10722/251703/1/Content.pdf")])

N9902 = E("NPC-9902 (Hong Kong) - 5-year results", "conventional or accelerated RT, each with or without concurrent-adjuvant chemotherapy, T3-4 N0-1 M0", [
    "Update of the 3-year report below. 2x2 randomised trial, 189 patients, 1999-2004; 5 vs 6 fractions a week.",
    c(20971520),
    ("5-year outcomes:", [
        "Failure-free rate: accelerated RT with chemotherapy 88%, conventional RT 63% (p=0.013), accelerated RT 56% (p=0.001), conventional RT with chemotherapy 65% (p=0.027).",
        "OS: accelerated RT with chemotherapy 85% vs conventional RT 66%, p=0.058.",
        "Deaths from cancer 7% vs 33% (p=0.011); incidental deaths 9% vs 2% (p=0.62).",
    ]),
    "Late toxicity 36% vs 20% (p=0.25) for the same comparison.",
    "Conclusion: only chemotherapy combined with accelerated fractionation lowered failure; the arms are small.",
], read=[ab(20971520)], tags=[ABS])

HKPOOL = E("NPC-9901 and NPC-9902 pooled at 10 years (Hong Kong)", "conventional RT vs conventional RT with concurrent-adjuvant chemotherapy, stage III-IVB", [
    "Pooled analysis of the two trials, 441 patients (RT 218, chemoradiotherapy 223), at least 66 Gy; median follow-up 13.9 years. Earlier analysis at 6.1 years in the second reference.",
    c(29885997) + " " + c(21112774),
    "10-year results, chemoradiotherapy vs RT: failure-free rate 62% vs 52% (p=0.016), PFS 56% vs 44% (p=0.008), OS 60% vs 50% (p=0.044); late toxicity 51% vs 48% (p=0.34); non-cancer deaths 19% vs 16% (p=0.52).",
    ("Exploratory, by cycles received:", [
        "2 vs 3 concurrent cisplatin cycles: no difference in disease control, but hearing impairment 24% vs 40% (p=0.017).",
        "2 or more adjuvant cycles: distant control 73% vs 65% (p=0.037).",
        "Earlier analysis, 5-year freedom from locoregional failure with 0-1, 2 and 3 concurrent cycles: 79%, 88% and 88%.",
    ]),
    "Conclusion: both phases contribute; 2 concurrent cycles (200 mg/m2) may be enough, a hypothesis that was later tested in the randomised trials listed under concurrent regimens.",
], read=[ab(29885997, "PubMed abstract (10-year)"), ab(21112774, "PubMed abstract (2011)")], tags=[ABS])

SQNP = E("SQNP01 (Singapore) - later analyses", "RT vs RT with concurrent-adjuvant chemotherapy, stage III-IV", [
    "Adds to the 3-year report below: HR for OS 0.51 (95% CI 0.31-0.81) and for DFS 0.57 (0.38-0.87). Concurrent cisplatin was given as 25 mg/m2 on 4 days in weeks 1, 4 and 7. No separate long-term paper was found.",
    c(16170180),
    "Updated individual patient data (MAC-NPC): HR of death 0.68 (0.48-0.96); mean survival gain up to 10 years 14.3 months (2.9-25.7).",
    "Quality-adjusted survival: 107 vs 111 patients analysed; Q-TWiST favoured chemoradiotherapy from 24 months, by 3.6 months at 48 months (p=0.020). " + c(20092962),
    "Conclusion: after an early cost in toxicity, chemoradiotherapy gave more quality-adjusted survival.",
], read=[ab(16170180, "PubMed abstract (2005)"), ab(20092962, "PubMed abstract (Q-TWiST)"), ft("PMC6463649", "MAC-NPC trial table")])

PWH = E("PWH/QEH (Hong Kong) - adjusted and updated OS", "RT vs RT with weekly cisplatin 40 mg/m2, no adjuvant chemotherapy", [
    "Detail missing from the 5-year report below: 350 patients, 5-year OS 70.3% (95% CI 63.4-77.3) vs 58.6% (50.9-66.2). Adjusted for T stage, age and overall stage the difference was significant: HR 0.71 (0.5-1.0), p=0.049.",
    c(15812080),
    "Updated individual patient data (MAC-NPC): HR of death 0.81 (0.61-1.07).",
], read=[ab(15812080), ft("PMC6463649", "MAC-NPC trial table")])

GZ = E("Guangzhou 2002-01 (Sun Yat-sen University, China)", "RT vs RT with concurrent weekly cisplatin and adjuvant cisplatin/fluorouracil, locoregionally advanced (stage III-IVB)", [
    "Randomised phase III, July 2002 - September 2005, 316 patients (158 per arm). RT 70 Gy in 7 weeks. Cisplatin 40 mg/m2 weekly with RT, then cisplatin 80 mg/m2 plus fluorouracil 800 mg/m2 on days 1-5 every 4 weeks x3. Primary endpoint: OS. All concurrent cycles completed by 68%, all adjuvant cycles by 61%.",
    c(18472356) + " Long-term report: " + c(23576020),
    ("Outcomes, chemoradiotherapy vs RT:", [
        "5-year OS 72% vs 62%, HR 0.69 (95% CI 0.48-0.99), p=0.043; failure-free survival also better (p=0.020); median follow-up 70 months.",
        "At 2 years: OS 89.8% vs 79.7%; freedom from distant failure 86.5% vs 78.7%; from locoregional failure 98.0% vs 91.9%.",
    ]),
    "Toxicity: acute 62.6% vs 32%; late 33% vs 26% (p=0.089), with more cranial neuropathy, peripheral neuropathy and ear damage after chemoradiotherapy.",
    "Conclusion: concurrent-adjuvant chemotherapy improves survival in endemic NPC at the price of some extra late nerve and ear damage.",
], read=[ab(18472356, "PubMed abstract (2008)"), ab(23576020, "PubMed abstract (2013)")], tags=[ABS])

OXA = E("Oxaliplatin trial (Guangzhou, China)", "RT vs RT with weekly oxaliplatin 70 mg/m2 x6, locoregionally advanced", [
    "Randomised phase III, January 2001 - January 2003, 115 patients (56 vs 59); median follow-up of the final report 114 months. RT 70-74 Gy at 2 Gy per fraction; 97% received all planned oxaliplatin.",
    c(16230677) + " Long-term report: " + c(23661293),
    ("Outcomes, chemoradiotherapy vs RT:", [
        "5-year OS 73.2% vs 60.2% (p=0.028); metastasis-free survival 74.7% vs 63.0% (p=0.027); no significant gain in locoregional control.",
        "Subgroup T3-4 N0-1: HR of death 0.394 (p=0.034).",
    ]),
    "Toxicity: grade 3-4 late toxicity similar in both arms.",
    "Conclusion: supports concurrent chemotherapy and oxaliplatin as an alternative drug; the trial is small and tested neither against cisplatin.",
], read=[ab(16230677, "PubMed abstract (2005)"), ab(23661293, "PubMed abstract (2013)"), ft("PMC2970609", "RT dose: table in Zhang, BMC Cancer 2010")])

SMALLRT = E("Smaller randomised trials", "RT alone vs RT with concurrent chemotherapy", [
    ("One line per trial:", [
        n(17430659, "Hu, Ai Zheng 2007") + " (China): 80 patients, stage III-IVa, RT 70 Gy; weekly cisplatin 25 mg/m2 then cisplatin/fluorouracil x3; 5-year OS 64.2% vs 42.3% and DFS 63.5% vs 40.3% (p less than 0.01); grade 3 mucositis 75% vs 25%.",
        n(15201093, "Feng, Di Yi Jun Yi Da Xue Xue Bao 2004") + " (China): 80 patients, stage III-IVa, RT 66-76 Gy; cisplatin/fluorouracil/leucovorin x2; complete response of the primary 92.5% vs 72.5% at 3 months (p less than 0.05); no survival data.",
        n(20427350, "Sharma, Ann Oncol 2010") + " (India, phase II): 153 patients with stage II-IV cancer of the oropharynx or nasopharynx, 70 Gy in 35 fractions; weekly cisplatin 40 mg/m2; 3-year OS 62% vs 42% (p=0.02); grade 3-4 toxicity 40% vs 16%. NPC not reported apart in the abstract.",
        n(12838857, "Chen, Lin Chuang Er Bi Yan Hou Ke Za Zhi 2003") + " (China): 87 patients in three arms; 3-year survival 88.5% with intra-arterial chemotherapy and embolisation plus RT, 69.0% with chemotherapy plus RT and 62.5% with RT alone (p less than 0.05).",
        n(25778317, "Kong F, J BUON 2015") + " (China): 200 patients, stage III-IV, conventional RT; concurrent cisplatin/fluorouracil; 5-year OS 76% vs 51% (p less than 0.05); more haematological and gastrointestinal toxicity.",
        n(11776799, "Liu M, Zhonghua Zhong Liu Za Zhi 1999") + " (China): 64 patients, N2-3; cisplatin/vindesine before and after RT; response at 3 months 84.4% vs 75.0%; no survival data.",
    ]),
    "Stage II and low-risk T3N0 disease: see " + wiki("Head_&_Neck/Nasopharynx/Early_Stage", "Early Stage") + ". Whether concurrent chemotherapy can be left out after induction chemotherapy is covered further down this page.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/17430659/")], tags=["Small trials", ABS])

# ================================================================== concurrent regimens

XIA = E("Weekly vs three-weekly cisplatin (southern China, 3 centres; ChiCTR-TRC-12001979)", "cisplatin 100 mg/m2 every 3 weeks x2 vs 40 mg/m2 weekly x6, both with IMRT, locoregionally advanced", [
    "Randomised phase III non-inferiority trial (margin 10%), 2011-2016, 510 patients (260 vs 250); median follow-up 58.3 months. Primary endpoint: failure-free survival. Chemoradiotherapy alone, without induction or adjuvant chemotherapy.",
    c(34083231),
    ("Outcomes, three-weekly vs weekly:", [
        "3-year failure-free survival 85.4% vs 85.6%, difference -0.2% (95% CI -6.3 to 5.9), p for non-inferiority 0.0016; HR 1.00 (0.66-1.52). OS, distant and locoregional control no different.",
        "Median cumulative cisplatin 200 vs 220 mg/m2; planned cycles given to 99.6% (2 of 2) vs 53.6% (6 of 6).",
    ]),
    "Toxicity: grade 3 or higher acute 55.8% vs 66.3% (p=0.015), leucopenia 16% vs 27%, thrombocytopenia 1% vs 5%; late grade 3-4 hearing loss 6% vs 13% (p=0.0039).",
    "Conclusion: two cycles of 100 mg/m2 are non-inferior to six weekly doses and less toxic. The control arm was weekly, not the classical three cycles.",
], read=[ab(34083231), ft("PMC8974421")])

TWO3 = E("Two vs three cycles of cisplatin (Sun Yat-sen University; NCT02871518)", "cisplatin 100 mg/m2 x2 vs x3 with IMRT, stage III-IVB with pretreatment EBV DNA below 4,000 copies/mL", [
    "Randomised phase II non-inferiority trial (margin 10%), September 2016 - October 2018, single centre, 332 patients (166 per arm); median follow-up 79.7 months. No adjuvant or consolidation treatment allowed.",
    c(34990291) + " 5-year report: " + c(41245547),
    ("Outcomes, two vs three cycles:", [
        "5-year PFS 85.0% vs 87.3%, difference 2.4% (95% CI -5.0 to 9.8), p for non-inferiority 0.016. At 3 years 88.0% vs 90.4%.",
        "5-year OS 95.2% vs 97.6%, HR 2.02 (0.61-6.72); locoregional relapse 6.1% vs 6.0%; distant metastasis 6.8% vs 7.3%.",
    ]),
    "Toxicity, two vs three cycles: grade 3-4 mucositis 15.1% vs 24.8%; late hearing impairment or otitis 44.0% vs 55.8% (p=0.042), xerostomia 72.9% vs 83.0%, trismus 12.7% vs 22.4%; grade 3-4 late toxicity 3.6% vs 9.1%.",
    "Conclusion: two cycles are an alternative for low-risk patients selected by EBV DNA. Limits: single centre, margin of 10% and few events.",
], read=[ab(34990291, "PubMed abstract (2022)"), ab(41245547, "PubMed abstract (2025)"), ft("PMC12615317", "PMC full text (2025)")], tags=[RP2])

KCSG = E("KCSG HN10-02 (Korea)", "cisplatin 40 mg/m2 weekly x7 vs 100 mg/m2 every 3 weeks x3 with RT, stage II-IVB", [
    "Randomised phase II, 109 patients (53 vs 56); mean RT dose 68.3 vs 67.3 Gy and mean cisplatin dose 248.9 vs 256.6 mg/m2. Adjuvant chemotherapy followed in the trial. Primary endpoint: 3-year PFS.",
    c(26705681),
    "3-year PFS 64.9% vs 63.8% with weekly vs three-weekly cisplatin (p=0.074 as printed); grade 3-4 toxicity 47.2% vs 39.3% (p=0.443); functional quality of life 3 weeks after treatment better with the weekly schedule.",
    "Conclusion: similar efficacy and toxicity, but the authors draw no definitive conclusion.",
], read=[ab(26705681), ft("PMC8974421", "Description in Xia 2021 (adjuvant part)")], tags=[RP2, ABS])

CUMDOSE = E("Cisplatin dose per cycle and cumulative dose", "randomised comparisons and the largest observational data", [
    ("Randomised (80 vs 100 mg/m2 every 3 weeks):", [
        n(25567311, "Liu, Zhonghua Zhong Liu Za Zhi 2014") + " (China, phase II): 88 patients, stage II-III, IMRT; complete response at 3 months 40 of 44 in each arm; grade 3-4 toxicity 59.1% vs 72.7% (p=0.18), with less upper gastrointestinal toxicity and anaemia at 80 mg/m2.",
        n(41904463, "Zhu, BMC Cancer 2026") + " (Guangxi): 140 patients treated in 2010, two concurrent cycles, IMRT in only 50; 10-year OS 66.5% vs 64.6% and PFS 84.5% vs 83.4%, no significant difference; less marrow and renal toxicity at 80 mg/m2. The abstract says randomised, but the full text calls it a retrospective secondary analysis and gives conflicting accounts of how the dose was chosen.",
    ]),
    ("Observational:", [
        n(27496040, "Peng, Oncologist 2016") + ": 298 patients of the chemoradiotherapy arm of a phase III trial; 240 mg/m2 or more vs less: 5-year OS 83.2% vs 76.2% (p=0.403); not an independent factor.",
        n(32493288, "Ngamphaiboon, BMC Cancer 2020") + " (Thailand): 779 patients; median OS 49.8, 64 and 53.2 months with up to 150, 151-250 and more than 250 mg/m2 (p=0.015); not significant in multivariable analysis.",
        n(42318424, "Lin, Front Med 2026") + " (meta-analysis): 10 retrospective cohorts, 11,220 patients treated with IMRT; 200 mg/m2 or more vs less: OS HR 0.65 (95% CI 0.51-0.82), distant metastasis-free survival 0.54 (0.40-0.74), PFS 0.81 (0.54-1.22); less hearing loss with the lower dose. Not randomised, so patients too frail for full dose weigh on the result.",
    ]),
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/25567311/"), ft("PMC13154424", "Zhu 2026, full text"), ft("PMC13271873", "Lin 2026, full text")])

WEEKMETA = E("Meta-analyses of weekly vs three-weekly cisplatin", "mostly retrospective studies plus the two randomised trials above", [
    ("Results, weekly vs three-weekly:", [
        n(37794519, "Li, Eur J Med Res 2023") + ": 7 studies (2 randomised), 2,151 patients; OS HR 1.00 (95% CI 0.73-1.38), distant metastasis-free survival 0.84 (0.58-1.22), DFS 0.93 (0.56-1.56).",
        n(36686714, "Tian, Front Pharmacol 2022") + ": 8 studies (2 randomised), 2,305 patients; no difference in OS, PFS or control.",
        n(36596073, "Chen, Medicine 2022") + ": 7 studies, 1,795 patients; no difference in 5-year OS; grade 3 or higher haematological toxicity 1.55 (1.22-1.98) with weekly cisplatin.",
        n(34539894, "Tang, J Cancer 2021") + ": 4 studies pooled, 1,515 patients; 5-year OS odds ratio 0.95 (0.51-1.79); weekly gave more anaemia and thrombocytopenia, less vomiting (RR 0.34, 0.18-0.63).",
    ]),
    "All four agree: same efficacy, more marrow toxicity with the weekly schedule.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/37794519/"), ft("PMC10552251", "Li 2023, full text"), ft("PMC9849582", "Tian 2022, full text")], tags=[META])

NEDA = E("Nedaplatin vs cisplatin (Guangzhou, 2 centres; NCT01540136)", "nedaplatin 100 mg/m2 vs cisplatin 100 mg/m2, days 1, 22 and 43 with IMRT, stage II-IVB", [
    "Randomised phase III non-inferiority trial (margin 10%), January 2012 - July 2014, 402 patients (201 per arm); median follow-up 78 months. IMRT 66-70 Gy to the primary in 30-33 fractions. Primary endpoint: PFS.",
    c(29501366) + " 5-year report: " + c(34928359),
    ("Outcomes, nedaplatin vs cisplatin:", [
        "2-year PFS 88.0% vs 89.9%, difference 1.9% (95% CI -4.2 to 8.0), p for non-inferiority 0.0048.",
        "5-year PFS 79.8% vs 81.4%, difference 1.6% (-6.3 to 9.5), HR 1.13 (0.74-1.73); OS 88.8% vs 89.4%.",
    ]),
    "Toxicity, nedaplatin vs cisplatin: grade 3-4 vomiting 6% vs 18%, nausea 2% vs 9%, anorexia 13% vs 27%, thrombocytopenia 6% vs 2% (p=0.065); late grade 3-4 hearing toxicity 10.5% vs 17.7% (p=0.04). All 3 cycles given to 57.2% vs 65.2%.",
    "Conclusion: nedaplatin is a non-inferior alternative with less vomiting and hearing loss.",
], read=[ab(29501366, "PubMed abstract (2018)"), ab(34928359, "PubMed abstract (2021)"), ft("PMC8689390", "PMC full text (2021)")])

LOBA = E("Lobaplatin vs cisplatin (China, 5 centres; ChiCTR-TRC-13003285)", "lobaplatin 30 mg/m2 vs cisplatin 100 mg/m2, both for induction and concurrently, stage III-IVB", [
    "Randomised phase III, 502 patients; the full entry is with the induction regimens further down this page. The platinum differed in both phases (two concurrent cycles in each arm), so the concurrent part cannot be judged alone.",
    c(41667463),
    "10-year PFS 70.7% vs 71.9%, HR 1.02 (95% CI 0.72-1.43), p for non-inferiority 0.015; late grade 1-2 hearing loss 34.9% vs 46%.",
    "Conclusion: lobaplatin-based treatment is a non-inferior, less toxic alternative.",
], read=[ab(41667463), ft("PMC13002903")])

CARBO = E("Carboplatin vs cisplatin (Thailand, single centre)", "RT with concurrent carboplatin vs cisplatin, each followed by adjuvant chemotherapy, locally advanced", [
    "Randomised non-inferiority trial, single centre, August 1999 - December 2004, 206 patients (cisplatin 101, carboplatin 105); median follow-up 26.3 months; analysed as treated.",
    c(17467265),
    "3-year DFS 60.9% with carboplatin vs 63.4% with cisplatin (p=0.9613); 3-year OS 79.2% vs 77.7% (p=0.9884). The HRs printed in the abstract (0.70 for DFS, 95% CI 0.50-0.98) do not fit these p values.",
    "Completed concurrent treatment 73% vs 59%, three adjuvant cycles 70% vs 42%. Less renal toxicity, leucopenia and anaemia with carboplatin, more thrombocytopenia.",
    "Conclusion: better tolerated and not different in efficacy; small trial with short follow-up. Adjuvant chemotherapy after concurrent carboplatin was tested later by the same group and is covered with adjuvant chemotherapy.",
], read=[ab(17467265)], tags=[ABS])

TP26 = E("Paclitaxel plus cisplatin vs cisplatin in stage IV (Sun Yat-sen University, 2026)", "paclitaxel 135 mg/m2 days 1 and 29 plus cisplatin 80 mg/m2 per cycle x2 vs cisplatin 100 mg/m2 x3, both with IMRT", [
    "Randomised open-label phase II superiority trial, February 2017 - September 2019, 184 patients (92 per arm), stage IVA-IVB; median follow-up 47.6 months. RT 70 Gy in 33 fractions. Previous chemotherapy was an exclusion criterion. Primary endpoint: 3-year PFS.",
    c(43085179),
    "3-year PFS 68.2% vs 72.8%, HR 1.16 (95% CI 0.71-1.90), p=0.56. OS HR 0.38 (0.13-1.09), p=0.07, on only 5 and 12 deaths.",
    "Toxicity, paclitaxel-cisplatin vs cisplatin: less nausea, vomiting and thrombocytopenia; grade 3-4 neutropenia 22.0% vs 13.5% (p=0.14); temporal lobe injury 15.4% vs 7.9% (p=0.12).",
    "Conclusion: no gain; the planned cisplatin dose was lower in the paclitaxel arm (160 vs 300 mg/m2), so the trial does not rule out a benefit of paclitaxel added to full-dose cisplatin.",
], read=[ab(43085179), ft("PMC13839070")], tags=[RP2])

SMALLREG = E("Smaller randomised trials of concurrent regimens", "other drugs and combinations", [
    ("One line per trial:", [
        "Gemcitabine/cisplatin vs fluorouracil/cisplatin (" + n(31087135, "Kong 2019") + ", phase II, 76 patients, median follow-up 41 months): 3-year DFS 73.7% vs 60.5%, HR 0.66 (95% CI 0.30-1.44); distant metastasis-free survival 89.5% vs 71.1% (p=0.045); more marrow toxicity, less gastrointestinal toxicity.",
        "Raltitrexed/cisplatin vs fluorouracil/cisplatin (" + n(32657029, "Yan 2020") + ", multicentre, 135 patients, IMRT): 3-year PFS 70.1% vs 66.6%, OS 84.0% vs 73.7%, not significant; grade 3-4 mucositis 11.8% vs 47.8%.",
        "S-1 vs weekly cisplatin (" + n(26137288, "Wen 2015") + ", 105 patients): PFS and OS not different; less grade 3-4 leucopenia, mucositis, dermatitis and nausea with S-1.",
        "Docetaxel/cisplatin vs docetaxel vs cisplatin after induction docetaxel/cisplatin (" + n(35770295, "Luo 2022") + ", phase II, NCT03177174, 25, 50 and 50 patients, tomotherapy): 3-year PFS 92.0%, 79.7% and 76.9% (not significant); grade 3-4 toxicity 88%, 72% and 56%.",
        "Docetaxel/nedaplatin induction then weekly nedaplatin vs docetaxel/cisplatin then weekly cisplatin (" + n(27725911, "Tang 2016") + ", phase II, NCT01479504, 223 patients): 3-year survival endpoints not different; less vomiting and anaemia, more neutropenia and thrombocytopenia with nedaplatin.",
        "Cisplatin 100 mg/m2 x2 as chronomodulated vs flat infusion, both after induction (" + n(29215933, "Zhang PX 2018") + ", phase II, 148 patients, median follow-up 20 months): mucositis 73.9% vs 87.7%, vomiting 47.9% vs 71.2%; no difference in 2-year OS, PFS or distant control.",
    ]),
    "Together: no concurrent combination has been shown to be more effective than cisplatin alone.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/31087135/"), ft("PMC7476844", "Yan 2020, full text"), ft("PMC9251964", "Luo 2022, full text")], tags=["Small trials"])

REGMETA = E("Meta-analyses of concurrent drugs", "alternatives to cisplatin alone", [
    ("One line per paper:", [
        n(35668431, "Li, BMC Cancer 2022") + ": carboplatin, nedaplatin or lobaplatin vs cisplatin, 8 studies (6 randomised), 1,907 patients: no difference in OS, PFS, distant or locoregional control at 3 and 5 years; more anaemia, less vomiting and weight loss with the alternatives.",
        n(24384440, "Chen, Chin Med J 2014") + ": taxane/platinum vs fluorouracil/platinum, 6 trials, 514 patients: more complete responses, survival no different.",
        n(28730169, "Fengtong, Open Med 2017") + ": S-1 plus RT vs RT, 8 trials, 599 patients: complete response RR 1.52 (95% CI 1.33-1.74), 2-year survival RR 1.14 (1.01-1.28) from 2 studies; publication bias.",
    ]),
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/35668431/"), ft("PMC9169397", "Li 2022, full text")], tags=[META])

ELD = E("Randomised phase II trial in patients aged 65 or older (Cao, 2025)", "IMRT alone vs IMRT with concurrent chemotherapy, stage III-IVA", [
    "June 2017 - June 2019, only 41 patients (RT 22, chemoradiotherapy 19), with geriatric assessment; median follow-up 60.4 months. Primary endpoint: therapeutic success.",
    c(40378722),
    "Therapeutic success 81.8% with RT vs 57.9% with chemoradiotherapy. 5-year OS 56.8% vs 78.9% (p=0.09); distant metastasis-free survival 76.6% vs 100% (p=0.002); locoregional relapse-free survival 85.7% vs 93.8% (p=0.77).",
    "Toxicity: less vomiting, nausea, anaemia and leucopenia with RT alone (p less than 0.05).",
    "Conclusion: the authors keep chemoradiotherapy for selected older patients. With 41 patients, the lower distant control and OS after RT alone leave the question open.",
], read=[ab(40378722)], tags=[RP2, ABS])

ELDRET = E("Other data in older patients", "chemoradiotherapy vs radiotherapy alone or adapted treatment", [
    "MAC-NPC: HR of death with chemotherapy 0.89 (95% CI 0.71-1.12) from 60 years, compared with 0.60 (0.48-0.75) under 40 years; few patients were older than 70 (" + n(34935776, "Blanchard 2022") + ").",
    n(30210624, "Yang, J Cancer 2018") + ": 198 patients aged 60 or older treated with IMRT, 103 with concurrent chemotherapy; HR of death without chemotherapy 2.143 (1.180-3.890) in multivariable analysis; the benefit was confined to high EBV DNA; more severe acute toxicity.",
    n(42106762, "Zhao, Radiat Oncol 2026") + ": 393 patients aged 65 or older at two centres, 141 matched pairs; platinum chemoradiotherapy vs individualised treatment: survival no different, grade 3 or higher leucopenia 23.4% vs 8.5%; within the individualised group RT alone did worse than RT with some systemic treatment.",
], read=[ab(34935776, "PubMed abstract (MAC-NPC)"), SERVAL, ab(30210624, "PubMed abstract (Yang)"), ab(42106762, "PubMed abstract (Zhao)")], tags=[RETRO])

# ================================================================== biologics

NIMO26 = E("Nimotuzumab after a poor response to induction (Sun Yat-sen University; NCT04223024)", "chemoradiotherapy with vs without weekly nimotuzumab 200 mg, detectable EBV DNA and/or stable or progressive disease after 2 induction cycles", [
    "Randomised open-label phase II, January 2020 - March 2021, 246 patients (121 vs 125), stage II-IVA, EGFR-positive; median follow-up 47 months. Induction with paclitaxel liposome, cisplatin and fluorouracil x2; IMRT with cisplatin 100 mg/m2 x3. Primary endpoint: 2-year PFS.",
    c(41916997),
    ("Outcomes, with vs without nimotuzumab:", [
        "2-year PFS 81.0% vs 80.8%, HR 0.93 (90% CI 0.63-1.37), p=0.70.",
        "2-year OS 99.2% vs 97.6%, HR 0.67 (95% CI 0.29-1.57); distant metastasis HR 0.83 (0.44-1.57); locoregional relapse HR 1.05 (0.55-2.01).",
    ]),
    "Toxicity: grade 3 or higher 56.3% vs 51.6%; grade 1-2 rash 12.6% vs 4.9%.",
    "Conclusion: adding nimotuzumab did not improve survival. This is the largest randomised trial of an anti-EGFR antibody with chemoradiotherapy in NPC that was found.",
], read=[ab(41916997), ft("PMC13199518")], tags=[RP2])

EGFRSMALL = E("Smaller randomised trials of anti-EGFR antibodies", "nimotuzumab (h-R3) or cetuximab with radiotherapy", [
    ("One line per trial:", [
        "Cetuximab vs weekly cisplatin 30 mg/m2 with IMRT after induction docetaxel/cisplatin (" + n(26163437, "Xu 2015") + ", phase II, NCT01614938): closed early with 44 patients because of severe mucositis with cetuximab; 3-year DFS 85.7% vs 78.3% (p=0.547).",
        "Cetuximab added to cisplatin chemoradiotherapy (Yang P, " + a("https://jbuon.com/archive/26-1-138.pdf", "JBUON 2021;26(1):138-144") + ", 126 patients, 2013-2016): higher response rate; 3-year OS 92.1% vs 81.0% (p=0.411), PFS 77.8% vs 68.3% (p=0.114).",
        "Nimotuzumab 100 mg weekly added to RT 70-76 Gy without chemotherapy (" + n(17649636, "Huang 2007") + ", phase II, 7 centres, 137 patients): complete response 17 weeks after treatment 90.63% vs 51.52%; survival not in this report.",
        "Nimotuzumab added to RT (" + n(25536598, "Wu 2014") + ", phase II, 35 patients): more complete responses, no difference in OS or in 3-year local or distant control.",
    ]),
    "Nimotuzumab as part of induction chemotherapy is covered further down this page.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/26163437/"), ("Yang 2021, journal PDF", "https://jbuon.com/archive/26-1-138.pdf")], tags=[RP2, "Small trials"])

EGFROBS = E("Anti-EGFR antibodies: matched comparisons", "large retrospective series, all from China", [
    ("Antibody added to chemoradiotherapy:", [
        n(28740554, "You, Theranostics 2017") + ": 878 matched patients; 3-year OS 96.6% vs 92.9% (p=0.015), distant metastasis-free survival 94.6% vs 89.3% (p=0.030).",
        n(28351572, "Xia, Oral Oncol 2017") + ": cetuximab, 96 matched pairs; distant metastasis HR 0.38 (95% CI 0.15-0.99); OS, DFS and local control no different.",
        n(28836950, "Li, BMC Cancer 2017") + ": cetuximab, 62 vs 124 patients; 5-year OS 89.7% vs 90.7% (p=0.386); grade 3-4 mucositis 51.6% vs 23.4%.",
        n(36289067, "Cai, J Cancer Res Clin Oncol 2023") + ": nimotuzumab, 213 matched pairs; 5-year OS 76.1% vs 72.3% (p=0.004).",
    ]),
    ("Antibody instead of cisplatin, or alone:", [
        n(28577306, "You, Int J Cancer 2017") + ": 715 matched patients; 3-year DFS 86.7% with an antibody vs 86.2% with cisplatin; more locoregional relapse with an antibody in N3 disease.",
        n(34976847, "Yu, Front Oncol 2021") + ": 302 matched patients treated with an antibody; adding cisplatin raised 5-year OS from 84.3% to 94.7% (p=0.012).",
    ]),
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/28740554/")], tags=[RETRO])

EGFRMETA = E("Meta-analyses of anti-EGFR antibodies", "aggregate data; most of the pooled studies are retrospective or small", [
    ("One line per paper:", [
        n(42745624, "Bao, Asia Pac J Clin Oncol 2026") + ": nimotuzumab plus chemoradiotherapy; 9 NPC studies, 2,846 patients, mostly retrospective: a suggested survival benefit, called exploratory by the authors.",
        n(30519357, "Peng, J Cancer 2018") + ": 4 randomised and 13 observational studies; antibody added: OS HR 0.51 (95% CI 0.39-0.66) with more rash and mucositis; antibody in place of chemotherapy: OS HR 1.17 (0.81-1.70).",
        n(31626102, "Wang, Medicine 2019") + ": cetuximab plus chemoradiotherapy, 5 studies, 1,744 patients: OS HR 0.70 (0.44-1.09), DFS 0.59 (0.41-0.86).",
        n(31040691, "Shen, Onco Targets Ther 2019") + ": cetuximab, 23 studies; with chemoradiotherapy OS HR 0.64 (0.49-0.84).",
        n(29802706, "Liang, Asian Pac J Cancer Prev 2018") + ": cetuximab or nimotuzumab vs cisplatin with RT, 6 studies, 1,239 patients: OS HR 1.01 (0.63-1.64); less marrow toxicity and vomiting, more rash.",
        n(30604736, "Wang, Indian J Cancer 2018") + ": cetuximab, 10 papers, 783 patients: more complete responses, 3-year OS no different.",
        n(36053358, "Sun, Eur Arch Otorhinolaryngol 2023") + ": nimotuzumab, 11 randomised trials, 655 patients: response RR 1.32 (1.20-1.45); no survival data.",
        n(29180878, "Li, Onco Targets Ther 2017") + ": nimotuzumab, 9 randomised and 6 cohort studies, 1,015 patients: response RR 1.11 (1.01-1.22).",
        n(28952220, "Yuan, J BUON 2017") + ": cetuximab vs nimotuzumab, 19 trials, 1,201 patients: 1- and 2-year OS no different. " + n(26854448, "Yuan, J BUON 2015") + ": 12 trials, 821 patients: more complete responses, metastasis-free survival better at 1 year but not at 2 and 3 years.",
        n(39838362, "Htet, BMC Cancer 2025") + ": network of 10 randomised trials of EGFR and VEGF drugs in all settings; certainty of evidence low to very low.",
    ]),
    "The favourable pooled results rest on retrospective series and have not been confirmed by the 2026 randomised trial above. Two of these meta-analyses on cetuximab or anti-EGFR drugs published in 2022-2023 were retracted and are left out.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/42745624/"), ft("PMC11748561", "Htet 2025, full text")], tags=[META])

ANGIO = E("Endostar and anlotinib", "anti-angiogenic drugs with chemoradiotherapy; no phase III trial read out", [
    ("Randomised phase II trials:", [
        n(32035692, "Li 2020") + " (Guizhou, 3 centres, 114 patients, stage III-IVB, induction docetaxel/cisplatin then IMRT with cisplatin, with vs without Endostar): median follow-up 67.1 months; 5-year OS 69.6% vs 73.2% and PFS 67.8% vs 80.1%, no significant difference; more complete nodal responses (91.1% vs 72.4%, p=0.048).",
        n(36381335, "Xu 2022") + " (83 patients, stage III-IVA, sequential cisplatin/fluorouracil and IMRT with vs without Endostar): median follow-up 69.7 months; PFS HR 0.64 (95% CI 0.41-0.99); OS no different (p=0.374); grade 3-4 mucositis 29.3% vs 54.8%.",
        n(29924009, "Kang 2018") + " (23 patients, Endostar vs cisplatin with IMRT): 2-year OS 100% vs 69.6% (p=0.299); too small to judge.",
        n(37600344, "Chen 2023") + " (Guangxi, 4 centres, interim analysis, 73 patients, cisplatin and IMRT with vs without anlotinib 12 mg on days 1-14 every 3 weeks): complete response at 6 months 97.1% vs 91.9% (p=0.65); no grade 3-4 bleeding; no survival data yet.",
    ]),
    "Meta-analysis (" + n(38625559, "Sun, Eur Arch Otorhinolaryngol 2024") + "): 8 studies (4 randomised), 642 patients; complete response RR 1.35 (1.05-1.74), but more arrhythmia (RR 3.63) and hypertension (RR 1.85); no survival result in the abstract.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/32035692/"), ft("PMC10435931", "Chen 2023, full text")], tags=[RP2, "Small trials"])

HYPER = E("Hyperthermia", "added to radiotherapy or chemoradiotherapy", [
    ("Intracavitary hyperthermia, phase III (China, 180 patients, August 2001 - July 2006):", [
        "Conventional RT with vs without intracavitary hyperthermia (T90 42.5-43 degrees C for 50 minutes, twice a week for 7 weeks). " + c(20858104),
        "Complete response 95.6% vs 81.1% (p=0.003); 5-year local control 91.1% vs 78.9% (p=0.022); PFS 72.7% vs 63.1% (p=0.039); OS 78.2% vs 70.3% (p=0.14). Mucosal toxicity similar.",
    ]),
    ("Other randomised trials:", [
        n(24460309, "Kang 2013") + " (154 patients, N2-3, chemoradiotherapy with vs without microwave hyperthermia of the neck nodes): better 5-year nodal control, DFS and OS (figures not in the abstract); best with T90 of 43 degrees C or more and 4-10 sessions.",
        n(24758521, "Zhao 2014") + " (83 patients, chemoradiotherapy with vs without extracorporeal radiofrequency heating at 41-43 degrees C): 3-year survival 73.0% vs 53.5% (p=0.041) and better quality of life.",
    ]),
    "Conclusion: consistent gains in local control, but from the era before IMRT with small trials and without EBV DNA or modern systemic treatment.",
], read=[ab(20858104), ab(24460309, "PubMed abstract (Kang)"), ab(24758521, "PubMed abstract (Zhao)")], tags=[ABS])

SENS = E("Glycididazole, p53 gene therapy and other radiosensitisers", "small randomised trials", [
    ("Glycididazole sodium, a hypoxic sensitiser (800 mg/m2 before RT, 3 times a week in the last two trials):", [
        n(17533747, "Liu 2006") + ": 211 patients, RT with vs without the drug, median follow-up 52 months: 5-year OS 77.7% vs 62.4% (p=0.010), recurrence-free survival 75.8% vs 63.0% (p=0.013); no more nerve or heart toxicity.",
        n(24761877, "Li 2014") + ": 91 patients with chemoradiotherapy: 5-year OS 70.4% vs 48.4% (p=0.011), DFS 54.5% vs 38.6% (p=0.015).",
        n(19033122, "He 2008") + ": 60 patients with weekly cisplatin and RT: complete response 93.3% vs 73.33% (p=0.038).",
        "Meta-analysis of the same drug under the name metronidazole amino acidum natrium (" + n(26506881, "Wei 2015") + "): 16 trials of poor quality by the authors' own rating; 5-year survival RR 1.27 (95% CI 1.05-1.53).",
    ]),
    ("Recombinant adenovirus-p53 (see the Beijing trial below):", [
        n(14703410, "Chen 2003") + ": 29 patients, first randomised phase II trial: complete regression at 12 weeks 75% vs 15%.",
        "Meta-analysis (" + n(27843742, "Yuan, Springerplus 2016") + "): 12 studies, 566 patients; complete response RR 2.03 (95% CI 1.66-2.48), 2-year OS RR 1.12 (1.00-1.26), 3-year OS RR 1.28 (1.00-1.62), p=0.05.",
    ]),
    ("Other drugs:", [
        "Arsenic trioxide (" + n(17879533, "Lin 2007") + "): 74 patients; complete regression of the primary at 40 Gy 43.6% vs 20.0%; no survival data.",
        "Zinc 75 mg/day for 2 months (" + n(19402154, "Lin 2009") + "): survival follow-up of 34 patients from a double-blind trial; better 5-year OS (p=0.044) and DFS (p=0.033), too few patients to act on.",
        "Transfer factor, an immunotherapy (" + n(2990711, "Goldenberg 1985") + "): double-blind, 100 patients with stage III disease, RT with vs without 18 months of transfer factor; no difference in disease-free or overall survival after at least 5 years.",
    ]),
    "None of these has been tested in a large multicentre trial with IMRT.",
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/17533747/")], tags=["Small trials", ABS])

TCM = E("Traditional Chinese medicine with (chemo)radiotherapy", "no phase III trial with survival as endpoint was found; randomised trials and meta-analyses", [
    ("Randomised trials:", [
        "Destagnation herbs (" + n(2646252, "Xu 1989") + ", 188 patients, RT with vs without): 5-year success rate 53% vs 37% (p less than 0.05); local recurrence 14% vs 29%; metastases 21% in both.",
        "Fuchunpian tablets (" + n(8732135, "Han 1995") + ", 60 patients, prospective): no gain in response and more metastases, 36.7% vs 10.0%; the authors advise against it.",
        "Selaginella (" + n(16503545, "Zheng 2006") + ", 180 patients, 3 arms): more complete responses; no survival data.",
        "Yanshu injection (" + n(21875474, "Wei 2011") + ", 60 patients, stage III): 4-year OS 80.0% vs 76.7% (p=0.565); less mucositis and marrow toxicity.",
        "Sarcandra glabra (" + n(23841261, "Huang 2013") + ", 100 patients): survival at 2 years no different; less mucositis and dry mouth.",
        "Danggui Buxue Tang (" + n(41158262, "Hsieh 2025") + ", NCT03578575, double-blind, only 24 patients): fewer adverse effects, not significant.",
    ]),
    ("Meta-analyses (trials of low quality):", [
        n(37560248, "Cai 2023") + ": 15 trials, 1,324 patients; response RR 1.15 (95% CI 1.09-1.20); survival not analysed in the abstract.",
        n(34177576, "Wu 2021") + ": herbal injections, network of 37 trials, 2,581 patients; response and toxicity only. " + n(40950668, "Gu 2025") + ": injections, 11 trials, 983 patients; immune cell counts only.",
        n(19212827, "Cho 2009") + ": 18 controlled trials, 1,732 patients; more survivors at 1, 3 and 5 years, to be confirmed by rigorous trials according to the authors.",
    ]),
], read=[("PubMed abstracts (links above)", "https://pubmed.ncbi.nlm.nih.gov/2646252/")], tags=["Small trials", ABS])

# ================================================================== boxes

BOXES = [
    (ADV, S("after:Chemotherapy_with_radiation", "Meta-analyses of chemotherapy with radiotherapy (2004-2025)", [MAC23, MAC21, MAC15, MACTRIALS, SURROG, OTHERMETA],
            intro="Chemotherapy added to radiotherapy lowers the risk of death by about a fifth (8.4% more survivors at 10 years). The benefit comes from treatment that includes concurrent chemotherapy, grows when induction or adjuvant chemotherapy is added, and shrinks with age. The statement in the original text that induction chemotherapy is not indicated dates from before these data.")),
    (ADV, S("after:Concurrent_chemo-RT_vs_RT_alone", "Radiotherapy vs concurrent chemoradiotherapy: long-term results and later trials", [HKPOOL, N9901, N9902, INT, SQNP, PWH, GZ, OXA, SMALLRT],
            intro="With follow-up beyond 10 years the Hong Kong trials show better overall survival with concurrent-adjuvant chemotherapy (60% vs 50%) without more late toxicity or non-cancer deaths overall. Almost all of this evidence comes from the era before IMRT.")),
    (ADV, S("after:Concurrent_chemo-RT_vs_RT_alone", "Concurrent chemotherapy: schedule, dose and drug", [XIA, TWO3, KCSG, CUMDOSE, WEEKMETA, NEDA, LOBA, CARBO, TP26, SMALLREG, REGMETA],
            intro="Two cycles of cisplatin 100 mg/m2 were non-inferior to six weekly doses, and to three cycles in low-risk patients, with less hearing loss. Nedaplatin and lobaplatin were non-inferior to cisplatin. No drug combination has beaten cisplatin alone.")),
    (ADV, S("after:Concurrent_chemo-RT_vs_RT_alone", "Older patients", [ELD, ELDRET],
            intro="The survival gain from chemotherapy falls with age and is not significant from 60 years in the individual patient data; the only randomised trial in older patients has 41 patients.")),
    (ADV, S("after:Concurrent_RT_with_biologics", "Anti-EGFR antibodies", [NIMO26, EGFRSMALL, EGFROBS, EGFRMETA],
            intro="Retrospective series and their meta-analyses suggested a benefit; the largest randomised trial found (nimotuzumab, 2026) showed none.")),
    (ADV, S("after:Concurrent_RT_with_biologics", "Anti-angiogenic drugs, hyperthermia, radiosensitisers and traditional Chinese medicine", [ANGIO, HYPER, SENS, TCM],
            intro="Small randomised trials, mostly from China: higher response rates are common, proof of better survival with modern treatment is lacking. PD-1 inhibitors are covered separately on this page.")),
]

NAMES = {ADV: ["MAC-NPC meta-analyses 2015, 2017, 2022 and 2023", "Intergroup 0099 (5-year data, 2023 reprint)", "NPC-9901 (10-year)", "NPC-9902 (5-year)", "NPC-9901/9902 pooled (10-year)", "SQNP01 (later analyses)", "PWH/QEH", "Guangzhou 2002-01", "Oxaliplatin phase III (final)", "Weekly vs three-weekly cisplatin (phase III 2021)", "KCSG HN10-02", "NCT02871518 (two vs three cisplatin cycles)", "Nedaplatin (NCT01540136)", "Lobaplatin (10-year)", "Carboplatin vs cisplatin", "Paclitaxel-cisplatin stage IV (2026)", "Older patients (phase II 2025)", "Nimotuzumab (NCT04223024)", "Cetuximab trials", "Endostar and anlotinib", "Intracavitary hyperthermia phase III", "Glycididazole"]}

UNREADABLE = [
    "Nimotuzumab combined with induction chemotherapy and concurrent chemoradiotherapy, multicentre randomised trial, preliminary analysis (ASCO 2026, J Clin Oncol 44, 19_suppl, abstract 238; https://ascopubs.org/doi/10.1200/JCO.2026.44.19_suppl.238): the page failed to load, so no figures are given.",
    "Intergroup 0099: the 5-year results (ASCO 2001, Proc ASCO 20:227a) are not online as an original; quoted from a 2005 review. The 2023 J Clin Oncol paper was read as an abstract only.",
    "Phase II trial of concurrent nimotuzumab with IMRT in elderly patients (Cao, Cancer Sci 2024, PMC11309944): the full text could not be opened (site limit), and it is not in the PubMed records on disk.",
    "MAC-NPC 2023 and 2017: only the abstracts were read.",
]

NO_RESULTS = [
    "NCT04456322 (phase III, 381 patients, China): RT plus nimotuzumab vs RT plus cisplatin after a good response to induction chemotherapy, EBV DNA below 1,500 copies/mL; active, not recruiting, estimated completion May 2027 (read at https://www.centerwatch.com/clinical-trials/listings/NCT04456322/radiotherapy-plus-nimotuzumab-or-cisplatin-in-nasopharyngeal-carcinoma).",
    "NCT03503136 (phase III, 632 planned): nedaplatin vs cisplatin and capecitabine vs fluorouracil, factorial, induction plus concurrent; listed as not yet enrolling (read at ctv.veeva.com).",
    "NCT02301208 (phase III, 120 planned): weekly cisplatin or nedaplatin 20 or 30 mg/m2 with IMRT; status unknown (read at ctv.veeva.com).",
]

ERRORS = [
    (ADV, "Queen Mary Hospital trial (here and again under Adjuvant chemo after RT): arm 4 is given as 'concurrent chemo-RT + adjuvant RT'; it was concurrent chemoradiotherapy plus adjuvant chemotherapy.", "https://pubmed.ncbi.nlm.nih.gov/15226332/"),
    (ADV, "NPC-9901: arm 2 is given as RT plus concurrent cisplatin only; patients also received adjuvant cisplatin 80 mg/m2 and fluorouracil x3.", "https://pubmed.ncbi.nlm.nih.gov/16192584/"),
    (ADV, "PWH/QEH 5-year report: OS difference given as p=0.07 and 'trend'; the abstract gives an adjusted HR of 0.71 with p=0.049, called statistically significant.", "https://pubmed.ncbi.nlm.nih.gov/15812080/"),
    (ADV, "NPC-9902: late toxicity given as 17% (conventional RT) vs 32% (accelerated RT with chemotherapy); the abstract gives 14% vs 34% at 3 years (p=0.05). The original may be quoting crude rates from the full text.", "https://pubmed.ncbi.nlm.nih.gov/16904519/"),
    (ADV, "Beijing rAd-p53 trial: 5-year DFS given as 57% vs 67% (10 points); the abstract gives a gain of 11.7 points (and 7.5 points for OS, 25.3 for locoregional control).", "https://pubmed.ncbi.nlm.nih.gov/19103729/"),
    (ADV, "Introduction: 'induction chemotherapy is currently not indicated' and adjuvant chemotherapy 'no benefit' are out of date (MAC-NPC 2022 and 2023).", "https://pubmed.ncbi.nlm.nih.gov/37269842/"),
]

EXCLUDED = {
    "36060662": "retracted meta-analysis (cetuximab, Comput Math Methods Med 2022); 37416222 is the retraction notice",
    "36794258": "retracted meta-analysis (anti-EGFR drugs, Biomed Res Int 2023); 37829053 is the retraction notice",
    "17054200": "Cochrane version of the 2006 MAC-NPC meta-analysis already on the page (same 8 trials, 1,753 patients)",
    "22056739": "stage II phase III trial (and its 10-year update 30739837): npc_e, Early Stage",
    "30739837": "stage II, 10-year update: npc_e",
    "32850414": "stage II, IMRT with or without cisplatin, phase II: npc_e",
    "35997729": "low-risk stage II / T3N0 (JAMA 2022): npc_e",
    "38324078": "intermediate-risk, IMRT alone vs with chemotherapy: npc_e",
    "24315404": "induction vs concurrent chemotherapy, both with adjuvant (also 21279704): npc_b",
    "26093812": "concurrent carboplatin after induction chemotherapy, 10 years (also 22591726): npc_b",
    "42436536": "RT vs chemoradiotherapy after response to induction, phase III 2026: npc_b",
    "32713518": "carboplatin chemoradiotherapy with or without adjuvant carboplatin/fluorouracil: npc_b",
    "31888551": "nimotuzumab in induction chemotherapy: npc_b",
    "12969534": "three-arm trial of accelerated RT with or without chemotherapy: npc_d",
    "26879049": "IMRT with or without weekly cisplatin in local recurrence: npc_e",
    "21575465": "nedaplatin/fluorouracil vs cisplatin/fluorouracil: response after chemotherapy alone, no RT comparison",
    "17697552": "not a randomised comparison (historical controls)",
    "28533474": "weekly vs three-weekly cisplatin in non-nasopharyngeal head and neck cancer",
    "33582249": "network of induction regimens only: npc_b",
    "29277447": "registry comparison of low- vs high-dose cisplatin (Taiwan); trials and larger pooled data given instead",
    "42706851": "retrospective weekly vs three-weekly comparison (205 patients); randomised trials exist",
    "23192700": "single-arm multicentre study of the FNCA (121 patients, 2D RT); randomised trials exist",
    "33859690": "S-1 in any setting (25 trials): npc_b",
    "19619443": "induction docetaxel/cisplatin then concurrent docetaxel/cisplatin vs cisplatin (57 patients): npc_b",
    "32135648": "chronomodulated induction chemotherapy: npc_b",
    "25355717": "network of all timings: npc_b",
    "26044925": "network of all timings: npc_b",
    "28418901": "network of all timings: npc_b",
    "29187906": "network of all timings: npc_b",
    "30619740": "network of all timings: npc_b",
    "30655701": "network of all timings: npc_b",
    "33598731": "network of all timings: npc_b",
    "33517538": "network of all timings: npc_b",
    "40578185": "network of all timings with anti-EGFR arms: npc_b",
    "9873102": "narrative review indexed as meta-analysis",
}
