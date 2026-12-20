"""NeoRO breast chapter, topic F: systemic therapy in early breast cancer, and RT combined with systemic therapy.

Covers chemo-immunotherapy, post-neoadjuvant therapy, HER2-directed agents, PARP and CDK4/6 inhibitors, genomic assays,
endocrine therapy (ovarian suppression, aromatase inhibitors, extended therapy), EBCTCG overviews since 2015 and
randomised data on sequencing RT with chemotherapy and endocrine therapy.

Numbers were read at the sources in each "Read at" line during the December 2026 research session
(notes: /home/claude/work/notes/F_systemic.md). Nothing here comes from outside those notes.
"""
from neoro_lib import E, S, HTML, G, pm, doi, a, wiki, tag
from breast_common import add, GR, refs

CHEMO = "Breast/Breast_chemotherapy"
HORM = "Breast/Breast_hormonal_therapy"
RAND = "Breast/Randomized"

# ---------------------------------------------------------------- read-at URLs
U_KN522_PM = "https://pubmed.ncbi.nlm.nih.gov/?term=39282906+OR+35139274&format=pubmed"
U_KN522_PM2 = "https://pubmed.ncbi.nlm.nih.gov/?term=KEYNOTE-522+overall+survival+Schmid"
U_KN522_HEALIO = "https://www.healio.com/news/hematology-oncology/20240916/pembrolizumab-regimen-extends-os-in-triplenegative-breast-cancer"
U_KN522_ASCOPOST = ("https://ascopost.com/articles/2024/10-october/overall-survival-analysis-confirms-pembrolizumab-regimen-as-"
                    "standard-of-care-for-triple-negative-breast-cancer/")
U_KN522_RT = ("https://aminer.org/pub/648cd931d68f896efa8358d7/abstract-pd-neoadjuvant-pembrolizumab-chemotherapy-vs-placebo-"
              "chemotherapy-followed-by-adjuvant-pembrolizumab")
U_CURIE = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10943515"
U_CREATEX = "https://pubmed.ncbi.nlm.nih.gov/?term=Masuda+capecitabine+residual+breast+cancer+2017+N+Engl+J+Med&format=pubmed"
U_CIBOMA = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6968797"
U_SYSUCC = ("https://pubmed.ncbi.nlm.nih.gov/?term=(SYSUCC-001+capecitabine+maintenance)+OR+(EA1131+platinum+capecitabine+"
            "residual)&format=pubmed")
U_ASTRO_CAPE = ("https://amportal.astro.org/sessions/qp-01-22839/safety-of-postoperative-concurrent-capecitabine-and-intensity-"
                "modulated-radiotherapy-in-tripl-112984")
U_KATH = "https://pubmed.ncbi.nlm.nih.gov/?term=KATHERINE+trastuzumab+emtansine+residual+invasive&format=pubmed"
U_CORBIN = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7369349"
U_DB05 = "https://pubmed.ncbi.nlm.nih.gov/?term=DESTINY-Breast05&format=pubmed"
U_DB05_ONC = ("https://www.onclive.com/view/destiny-breast05-safety-analysis-clarifies-ild-and-radiation-risks-with-t-dxd-in-"
              "her2-breast-cancer")
U_DB05_AP = "https://ascopost.com/articles/2026/08-august/additional-safety-analysis-of-destiny-breast05-what-did-it-show/"
U_OLY1 = "https://pubmed.ncbi.nlm.nih.gov/?term=OlympiA+olaparib+adjuvant+BRCA&format=pubmed"
U_OLY2 = "https://pubmed.ncbi.nlm.nih.gov/?term=36228963+OR+42636977+OR+42754094+OR+42927328&format=pubmed"
U_OLY_AP = ("https://ascopost.com/articles/2025/01-january/olympia-trial-long-term-benefits-of-olaparib-confirmed-in-high-"
            "risk-subgroup-of-breast-cancer/")
U_APH1 = "https://pubmed.ncbi.nlm.nih.gov/?term=von+Minckwitz+pertuzumab+APHINITY+2017&format=pubmed"
U_APH_ONC = ("https://www.onclive.com/view/adjuvant-pertuzumab-plus-trastuzumab-and-chemotherapy-leads-to-os-benefit-in-"
             "early-stage-her2-breast-cancer")
U_MON_PMC = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7768339"
U_MON_PM = ("https://pubmed.ncbi.nlm.nih.gov/?term=monarchE+abemaciclib+early+breast+cancer+(Lancet+Oncol+OR+Ann+Oncol)"
            "&format=pubmed")
U_MON_ONC = "https://www.onclive.com/view/abemaciclib-plus-endocrine-therapy-provides-os-benefit-in-hr-her2-negative-breast-cancer"
U_MON_LILLY = ("https://medical.lilly.com/uk/products/answers/how-should-ild-pneumonitis-with-verzenios-abemaciclib-be-"
               "managed-in-early-breast-cancer-168837")
U_NAT_PM = "https://pubmed.ncbi.nlm.nih.gov/?term=NATALEE+ribociclib+early+breast+cancer&format=pubmed"
U_NAT_PMC = "https://pmc.ncbi.nlm.nih.gov/articles/12684762"
U_NAT_CN = "https://www.cancernetwork.com/view/adjuvant-ribociclib-improves-os-at-6-years-in-hr-her2--early-breast-cancer"
U_PAL = "https://pubmed.ncbi.nlm.nih.gov/?term=(PALLAS+palbociclib+adjuvant)+OR+(PENELOPE-B+palbociclib)&format=pubmed"
U_TX = "https://pubmed.ncbi.nlm.nih.gov/?term=(TAILORx+Sparano)+OR+(RxPONDER+Kalinsky)&format=pubmed"
U_TX12 = ("https://ascopost.com/articles/2022/12-december/tailorx-update-12-year-recurrence-and-survival-outcomes-for-"
          "patients-with-early-stage-breast-cancer/")
U_RXP_TO = ("https://targetedonc.com/view/survival-benefit-for-chemotherapy-addition-demonstrated-for-premenopausal-"
            "patients-with-hr-her2-breast-cancer")
U_MINDACT = "https://pubmed.ncbi.nlm.nih.gov/?term=MINDACT+70-gene+Piccart+OR+Cardoso&format=pubmed"
U_SOFT1 = ("https://pubmed.ncbi.nlm.nih.gov/?term=(SOFT+TEXT+ovarian+function+suppression+exemestane)+AND+(2022:2026[dp])"
           "&format=pubmed")
U_SOFT2 = "https://pubmed.ncbi.nlm.nih.gov/?term=42229584+OR+36493334&format=pubmed"
U_EB_AI = "https://pubmed.ncbi.nlm.nih.gov/?term=EBCTCG+aromatase+inhibitors+versus+tamoxifen&format=pubmed"
U_EB_AI2 = "https://pubmed.ncbi.nlm.nih.gov/?term=40783288+OR+26211827&format=pubmed"
U_EB_OFS = "https://pubmed.ncbi.nlm.nih.gov/?term=EBCTCG+ovarian+ablation+suppression+meta-analysis&format=pubmed"
U_EB_DD = "https://pubmed.ncbi.nlm.nih.gov/?term=EBCTCG+dose-intense+chemotherapy&format=pubmed"
U_EB_TAX = "https://pubmed.ncbi.nlm.nih.gov/?term=37061269+OR+30739743&format=pubmed"
U_EB_BIS = "https://pubmed.ncbi.nlm.nih.gov/?term=EBCTCG+adjuvant+bisphosphonate+treatment&format=pubmed"
U_EB_HER = "https://pubmed.ncbi.nlm.nih.gov/?term=EBCTCG+trastuzumab+chemotherapy+meta-analysis&format=pubmed"
U_SECRAB = "https://pubmed.ncbi.nlm.nih.gov/?term=SECRAB+synchronous+sequential+chemoradiotherapy+breast&format=pubmed"
U_MCGEE = ("https://pubmed.ncbi.nlm.nih.gov/?term=concurrent+sequential+radiotherapy+endocrine+therapy+breast+randomized"
           "&format=pubmed")
U_COHORT = "https://pubmed.ncbi.nlm.nih.gov/?term=CO-HO-RT+letrozole+radiotherapy&format=pubmed"
U_B42 = "https://pubmed.ncbi.nlm.nih.gov/?term=NSABP+B-42+letrozole&format=pubmed"
U_MA17R = "https://pubmed.ncbi.nlm.nih.gov/?term=MA.17R+extending+aromatase+inhibitor+10+years&format=pubmed"
U_KN756 = "https://pubmed.ncbi.nlm.nih.gov/?term=KEYNOTE-756+pembrolizumab+estrogen+receptor-positive&format=pubmed"
U_DB11 = "https://pubmed.ncbi.nlm.nih.gov/?term=DESTINY-Breast11+neoadjuvant+trastuzumab+deruxtecan&format=pubmed"
U_EXTENET = "https://pubmed.ncbi.nlm.nih.gov/?term=ExteNET+neratinib+overall+survival&format=pubmed"
U_ASTRRA = "https://pubmed.ncbi.nlm.nih.gov/?term=ASTRRA+ovarian+function+suppression+tamoxifen&format=pubmed"

PMS = "PubMed search results"

# ================================================================ chemotherapy page
# ---------------------------------------------------------------- chemo-immunotherapy and post-neoadjuvant therapy
KN522 = E("KEYNOTE-522 (international, Merck)",
          "neoadjuvant pembrolizumab or placebo with chemotherapy, then adjuvant pembrolizumab or placebo, stage II-III "
          "triple-negative breast cancer (TNBC)", [
    "Randomised 2:1, double-blind, phase III. 1174 patients (784 pembrolizumab, 390 placebo) with previously untreated stage "
    "II-III TNBC. Pembrolizumab 200 mg or placebo every 3 weeks with paclitaxel-carboplatin for 4 cycles, then doxorubicin- or "
    "epirubicin-cyclophosphamide for 4 cycles; after surgery pembrolizumab or placebo every 3 weeks for up to 9 cycles. Dual "
    "primary endpoints pCR and event-free survival (EFS). Radiotherapy was allowed, concurrent or sequential with adjuvant "
    "pembrolizumab.",
    ("2020 -- pCR, first interim analysis: Schmid P et al. N Engl J Med 2020;382(9):810-821, " + doi("10.1056/NEJMoa1910549")
     + ", " + pm(32101663) + ". Median follow-up 15.5 months.", [
        "pCR 64.8% vs 51.2% (difference 13.6 points, P&lt;0.001), as given in an ASCO Post report.",
    ]),
    ("2022 -- EFS: Schmid P et al. N Engl J Med 2022;386(6):556-567, " + doi("10.1056/NEJMoa2112651") + ", " + pm(35139274)
     + ". Median follow-up 39.1 months.", [
        "36-month EFS 84.5% (95% CI 81.7-86.9) vs 76.8% (72.2-80.7); HR 0.63 (0.48-0.82), P&lt;0.001.",
    ]),
    ("2024 -- overall survival: Schmid P et al. N Engl J Med 2024;391(21):1981-1991 (ESMO 2024 LBA4), "
     + doi("10.1056/NEJMoa2409932") + ", " + pm(39282906) + ". Median follow-up 75.1 months.", [
        "60-month overall survival 86.6% (95% CI 84.0-88.8) vs 81.7% (77.5-85.2), P=0.002; HR 0.66 (95% CI 0.50-0.87; the CI "
        "is from a Healio report). Deaths 115 (14.7%) vs 85 (21.8%).",
        "60-month EFS 81.2% vs 72.2%; HR 0.65 (0.51-0.83).",
        "Overall survival by pCR (ASCO Post report): with pCR 95.1% vs 94.4% (HR 0.69, 0.38-1.26); without pCR 71.8% vs 65.7% "
        "(HR 0.76, 0.56-1.05). Benefit was consistent across subgroups, including PD-L1 status and nodal status.",
        "Toxicity (as reported by Healio): grade 3 or higher treatment-related adverse events 77.1% vs 73.3%; treatment-related "
        "deaths 0.5% vs 0.3%; immune-mediated adverse events of any grade 35% vs 13.1%.",
    ]),
    "Radiotherapy: a post hoc analysis of RT with pembrolizumab is in the box under Sequential Chemo -&gt; RT vs. Concurrent "
    "Chemo-RT, above.",
    "Conclusion: neoadjuvant pembrolizumab with chemotherapy, followed by adjuvant pembrolizumab, gave significantly longer "
    "overall survival than neoadjuvant chemotherapy alone.",
], read=[(PMS, U_KN522_PM), ("PubMed search (OS)", U_KN522_PM2), ("Healio", U_KN522_HEALIO), ("ASCO Post", U_KN522_ASCOPOST)])

KN756 = E("KEYNOTE-756 (international)",
          "neoadjuvant pembrolizumab or placebo with chemotherapy, then adjuvant pembrolizumab or placebo with endocrine therapy, "
          "high-risk ER-positive/HER2-negative breast cancer", [
    "Randomised phase III. 1278 patients (635 pembrolizumab, 643 placebo).",
    "2025 -- pCR, first interim analysis: Cardoso F et al. Nat Med 2025;31(2):442-448, " + doi("10.1038/s41591-024-03415-7")
    + ", " + pm(39838117) + ".",
    "pCR 24.3% (95% CI 21.0-27.8) vs 15.6% (12.8-18.6); difference 8.5 points (4.2-12.8), P=0.00005. EFS immature.",
    "Toxicity: grade 3 or higher treatment-related adverse events in the neoadjuvant phase 52.5% vs 46.4%.",
    "Conclusion: adding pembrolizumab significantly improved pCR. EFS had not been reported in the sources read.",
], read=[(PMS, U_KN756)], tags=["Early results only"])

CREATEX = E("CREATE-X (JBCRG-04, Japan and Korea)",
            "adjuvant capecitabine vs no further chemotherapy for HER2-negative residual invasive disease after neoadjuvant "
            "chemotherapy", [
    "Randomised phase III. 910 patients with HER2-negative breast cancer and residual invasive disease after neoadjuvant "
    "anthracycline and/or taxane chemotherapy. Capecitabine (dose and number of cycles not read here) vs control; endocrine "
    "therapy for hormone receptor-positive disease.",
    "2017 -- Masuda N et al. N Engl J Med 2017;376(22):2147-2159, " + doi("10.1056/NEJMoa1612645") + ", " + pm(28564564)
    + ". Median follow-up not stated in the abstract read.",
    "5-year DFS 74.1% vs 67.6%; HR 0.70 (95% CI 0.53-0.92), P=0.01. 5-year overall survival 89.2% vs 83.6%; HR 0.59 "
    "(0.39-0.90), P=0.01.",
    "TNBC subgroup: DFS 69.8% vs 56.1%, HR 0.58 (0.39-0.87); overall survival 78.8% vs 70.3%, HR 0.52 (0.30-0.90).",
    "Toxicity: hand-foot syndrome in 73.4% with capecitabine.",
    "RT timing in the trial was not read; no RT-specific analysis was found.",
    "Conclusion: adjuvant capecitabine after standard neoadjuvant chemotherapy was safe and prolonged DFS and overall survival "
    "in HER2-negative residual disease.",
], read=[(PMS, U_CREATEX)])

CIBOMA = E("GEICAM/2003-11_CIBOMA/2004-01 (Spain and Latin America)",
           "adjuvant capecitabine vs observation after standard (neo)adjuvant chemotherapy, operable TNBC", [
    "Randomised phase III. 876 patients. Capecitabine 1000 mg/m2 twice daily, days 1-14 every 3 weeks, for 8 cycles. RT per "
    "institutional practice (79.7% received RT).",
    "2020 -- Lluch A et al. J Clin Oncol 2020;38(3):203-213, " + doi("10.1200/JCO.19.00904") + ", " + pm(31804894) + ".",
    "5-year DFS 79.6% vs 76.8%; HR 0.82 (0.63-1.06), P=0.136. 5-year overall survival 86.2% vs 85.9%; HR 0.92 (0.66-1.28).",
    "Exploratory non-basal subgroup: DFS HR 0.53 (0.31-0.91); overall survival HR 0.42 (0.21-0.81).",
    "Toxicity: grade 3 or higher adverse events 40.6% vs 15.5%.",
    "Conclusion: the primary endpoint was not met.",
], read=[("PMC full text", U_CIBOMA)])

SYSUCC = E("SYSUCC-001 (China)", "one year of low-dose capecitabine maintenance vs observation after standard treatment, early TNBC", [
    "Randomised phase III. 443 randomised (434 analysed). Capecitabine 650 mg/m2 twice daily for 1 year.",
    "2021 -- JAMA 2021;325(1):50-58 (first author not read), " + doi("10.1001/jama.2020.23370") + ", " + pm(33300950)
    + ". Median follow-up 61 months.",
    "5-year DFS 82.8% vs 73.0%; HR 0.64 (0.42-0.95), P=0.03. Distant DFS 85.8% vs 75.8%; HR 0.60 (0.38-0.92). Overall "
    "survival 85.5% vs 81.3%; HR 0.75 (0.47-1.19), P=0.22. Locoregional recurrence-free survival 85.0% vs 80.8%; HR 0.72 "
    "(0.46-1.13).",
    "Toxicity: hand-foot syndrome 45.2% (grade 3 7.7%).",
    "Conclusion: one year of low-dose capecitabine significantly improved 5-year DFS.",
], read=[(PMS, U_SYSUCC)])

EA1131 = E("ECOG-ACRIN EA1131 (USA)",
           "platinum vs capecitabine for residual basal-subtype TNBC after neoadjuvant chemotherapy", [
    "Randomised phase III, stopped early: 410 of 775 planned patients randomised, 308 with basal subtype analysed. Platinum for "
    "4 cycles vs capecitabine for 6 cycles.",
    "2021 -- J Clin Oncol 2021;39(23):2539-2551 (first author not read), " + doi("10.1200/JCO.21.00976") + ", "
    + pm(34092112) + ". Median follow-up 20 months.",
    "3-year invasive DFS 42% (95% CI 30-53) with platinum vs 49% (39-59) with capecitabine. More grade 3-4 toxicity with "
    "platinum.",
    "Conclusion: platinum did not improve outcomes and was more toxic.",
], read=[(PMS, U_SYSUCC)], tags=["Stopped early"])

# ---------------------------------------------------------------- PARP inhibitor
OLYMPIA = E("OlympiA (BIG 6-13 / NSABP B-55, international)",
            "adjuvant olaparib for 1 year vs placebo, germline BRCA1/2 pathogenic variant, high-risk HER2-negative early "
            "breast cancer", [
    "Randomised 1:1, double-blind, phase III. 1836 patients after (neo)adjuvant chemotherapy, surgery and RT; olaparib started "
    "after local treatment including RT was complete (per the ASCO Post report). Mean age 42; about 70% BRCA1.",
    ("2021 -- primary (interim) analysis: Tutt ANJ et al. N Engl J Med 2021;384(25):2394-2405, "
     + doi("10.1056/NEJMoa2105215") + ", " + pm(34081848) + ". Median follow-up 2.5 years.", [
        "3-year invasive DFS 85.9% vs 77.1% (difference 8.8 points, 95% CI 4.5-13.0); HR 0.58 (99.5% CI 0.41-0.82), P&lt;0.001.",
        "3-year distant DFS 87.5% vs 80.4%; HR 0.57 (99.5% CI 0.39-0.83).",
    ]),
    ("2022 -- second interim overall survival: Geyer CE Jr et al. Ann Oncol 2022;33(12):1250-1268, "
     + doi("10.1016/j.annonc.2022.09.159") + ", " + pm(36228963) + ". Median follow-up 3.5 years.", [
        "Overall survival HR 0.68 (98.5% CI 0.47-0.97), P=0.009 (threshold P&lt;0.015). 4-year overall survival 89.8% vs 86.4%.",
    ]),
    ("2026 -- longer-term results: Garber JE et al. Ann Oncol 2026;37(11):1467-1479 (SABCS 2024 GS1-09), "
     + doi("10.1016/j.annonc.2026.08.002") + ", " + pm(42636977) + ". Median follow-up 6.1 years.", [
        "Invasive DFS HR 0.65 (95% CI 0.53-0.78); distant DFS HR 0.65 (0.53-0.81); overall survival HR 0.72 (0.56-0.93).",
        "6-year overall survival 87.5% vs 83.2%; 6-year invasive DFS 79.6% vs 70.3% and distant DFS 83.5% vs 75.7% (the last two "
        "from the ASCO Post SABCS report). Benefit consistent, including the hormone receptor-positive subgroup.",
        "Toxicity (ASCO Post): adverse events of special interest 6.3% vs 9.3%; MDS/AML 0.4% vs 0.7%; new primary malignancies "
        "4.9% vs 7.5%.",
    ]),
    "RT: no RT-specific analysis was found.",
    "Conclusion: adjuvant olaparib gave a sustained improvement in invasive DFS, distant DFS and overall survival, with no "
    "excess MDS/AML.",
], read=[(PMS, U_OLY1), ("PubMed search (later reports)", U_OLY2), ("ASCO Post", U_OLY_AP)])

# ---------------------------------------------------------------- HER2
EB_HER = E("EBCTCG meta-analysis", "trastuzumab added to chemotherapy vs chemotherapy alone", [
    "Patient-level meta-analysis of 7 trials, 13,864 women enrolled 2000-2005.",
    "2021 -- Early Breast Cancer Trialists' Collaborative Group. Lancet Oncol 2021;22(8):1139-1150, "
    + doi("10.1016/S1470-2045(21)00288-6") + ", " + pm(34339645) + ".",
    "Recurrence RR 0.66 (0.62-0.71); breast cancer mortality RR 0.67 (0.61-0.73). 10-year absolute reductions: recurrence 9.0% "
    "(7.4-10.7), breast cancer mortality 6.4% (4.9-7.8).",
    "Conclusion: trastuzumab with chemotherapy reduced recurrence and breast cancer death by about one-third, with similar "
    "proportional benefit across subgroups.",
], read=[(PMS, U_EB_HER)])

APHINITY = E("APHINITY (BIG 4-11, international)",
             "pertuzumab vs placebo added to trastuzumab and chemotherapy, HER2-positive early breast cancer", [
    "Randomised, double-blind, placebo-controlled phase III. 4805 patients with operable HER2-positive disease, node-positive or "
    "node-negative over 1 cm. Pertuzumab 840 mg loading then 420 mg every 3 weeks for 1 year, with 1 year of trastuzumab and "
    "investigator-choice chemotherapy (78% anthracycline). 63% node-positive.",
    ("2017 -- primary analysis: von Minckwitz G et al. N Engl J Med 2017;377(2):122-131, " + doi("10.1056/NEJMoa1703643")
     + ", " + pm(28581356) + ".", [
        "3-year invasive DFS 94.1% vs 93.2%; HR 0.81 (0.66-1.00), P=0.045.",
        "Node-positive: 92.0% vs 90.2%, HR 0.77 (0.62-0.96), P=0.02. Node-negative: 97.5% vs 98.4%, HR 1.13 (0.68-1.86), P=0.64.",
        "Cardiac events were infrequent in both groups.",
    ]),
    ("2025 -- final overall survival analysis: Loibl S et al., ESMO Breast 2025 abstract LBA1 " + tag("Congress report only")
     + " (journal paper not read). Median follow-up 11.3 years.", [
        "Adjusted overall survival HR 0.83 (95% CI 0.69-1.00), P=0.0441; 10-year overall survival 91.6% vs 89.8%.",
        "Invasive DFS adjusted HR 0.79 (0.68-0.92); 10-year invasive DFS 87.2% vs 83.8%. Locoregional events 1.5% vs 2.5%; "
        "distant 6.3% vs 8.8%.",
        "Node-positive: overall survival HR 0.79 (0.64-0.97), 10-year 89.6% vs 86.9%. Node-negative: overall survival HR 0.99 "
        "(0.66-1.49), 10-year 94.9% vs 94.6%.",
        "Cardiac: primary cardiac event 0.9% vs 0.5%; cardiac death 0.1% vs 0.2%.",
    ]),
    "The 6- and 8-year reports were not read.",
    "Conclusion (final analysis): pertuzumab significantly improved overall survival, driven by node-positive disease.",
], read=[(PMS, U_APH1), ("OncLive (final analysis)", U_APH_ONC)])

KATHERINE = E("KATHERINE (NSABP B-50-I / GBG 77, international)",
              "adjuvant trastuzumab emtansine (T-DM1) vs trastuzumab for HER2-positive residual invasive disease after "
              "neoadjuvant therapy", [
    "Randomised, open-label phase III. 1486 patients (743 per arm) with residual invasive disease in breast or axilla after "
    "neoadjuvant taxane (with or without anthracycline) plus trastuzumab. 14 cycles of T-DM1 or trastuzumab. RT was given "
    "concurrently with study drug where indicated (protocol details not read).",
    ("2019 -- primary analysis: von Minckwitz G et al. N Engl J Med 2019;380(7):617-628, " + doi("10.1056/NEJMoa1814017")
     + ", " + pm(30516102) + ".", [
        "Invasive disease or death 12.2% vs 22.2%; 3-year invasive DFS 88.3% vs 77.0%; HR 0.50 (95% CI 0.39-0.64), P&lt;0.001. "
        "Distant recurrence as first event 10.5% vs 15.9%.",
    ]),
    ("2025 -- final invasive DFS and second interim overall survival: Geyer CE Jr et al. N Engl J Med 2025;392(3):249-257, "
     + doi("10.1056/NEJMoa2406070") + ", " + pm(39813643) + ". Median follow-up 8.4 years.", [
        "7-year invasive DFS 80.8% vs 67.1%; HR 0.54 (0.44-0.66).",
        "7-year overall survival 89.1% vs 84.4%; HR 0.66 (0.51-0.87), P=0.003.",
        "Grade 3 or higher adverse events 26.1% vs 15.7%.",
    ]),
    "RT toxicity: see the box under Sequential Chemo -&gt; RT vs. Concurrent Chemo-RT, above (second-hand figures).",
    "Conclusion: adjuvant T-DM1 significantly improved overall survival and invasive DFS compared with trastuzumab.",
], read=[(PMS, U_KATH)])

DB05 = E("DESTINY-Breast05 (NCT04622319, international)",
         "adjuvant trastuzumab deruxtecan (T-DXd) vs T-DM1 for high-risk HER2-positive residual disease after neoadjuvant "
         "therapy", [
    "Randomised 1:1, open-label phase III. 1635 patients (818 T-DXd 5.4 mg/kg, 817 T-DM1 3.6 mg/kg), 14 cycles. High risk: "
    "inoperable or locally advanced at presentation, or node-positive at surgery. RT allowed before or concurrently with study "
    "drug.",
    "2026 -- Loibl S et al. N Engl J Med 2026;394(9):845-857 (online December 2025), " + doi("10.1056/NEJMoa2514661") + ", "
    + pm(41370739) + ". Median follow-up about 30 months (interim analysis).",
    "Invasive DFS events 51 (6.2%) vs 102 (12.5%); 3-year invasive DFS 92.4% vs 83.7%; HR 0.47 (95% CI 0.34-0.66), P&lt;0.001. "
    "Overall survival immature (18 vs 29 deaths, per OncLive).",
    "Toxicity: adjudicated drug-related interstitial lung disease (ILD) 9.6% vs 1.6%, with 2 ILD deaths in the T-DXd arm. "
    "Common with T-DXd: nausea 71.3%, constipation 32.0%, neutropenia 31.6%, vomiting 31.0%.",
    "RT and ILD: see the box under Sequential Chemo -&gt; RT vs. Concurrent Chemo-RT, above (congress report).",
    "Conclusion: T-DXd roughly halved the risk of invasive disease or death compared with T-DM1, with more ILD.",
], read=[(PMS, U_DB05), ("OncLive", U_DB05_ONC)], tags=["Early results only"])

DB11 = E("DESTINY-Breast11 (international)",
         "neoadjuvant T-DXd alone, or T-DXd then paclitaxel-trastuzumab-pertuzumab (THP), vs dose-dense AC then THP, high-risk "
         "HER2-positive breast cancer", [
    "Randomised, open-label phase III. 927 patients (286 T-DXd for 8 cycles; 321 T-DXd for 4 then THP for 4; 320 ddAC for 4 "
    "then THP for 4). The T-DXd-alone arm enrolled fewer patients (reason not read).",
    "2026 -- Harbeck N et al. Ann Oncol 2026;37(2):166-179 (online October 2025), " + doi("10.1016/j.annonc.2025.10.019")
    + ", " + pm(41130363) + ".",
    "pCR 43.0% (T-DXd), 67.3% (T-DXd then THP), 56.3% (ddAC then THP); T-DXd-THP vs ddAC-THP difference 11.2% (95% CI "
    "4.0-18.3), P=0.003. EFS HR 0.56 (0.26-1.17) at 4.5% maturity.",
    "Toxicity: adjudicated drug-related ILD 4.9%, 4.4%, 5.1%; grade 3 or higher adverse events 22.6%, 37.5%, 55.8%.",
    "Conclusion: T-DXd then THP gave a significant pCR gain with better safety than ddAC then THP. EFS immature.",
], read=[(PMS, U_DB11)], tags=["Early results only"])

EXTENET = E("ExteNET (international)",
            "extended adjuvant neratinib for 1 year vs placebo after trastuzumab-based therapy, HER2-positive", [
    "Randomised, double-blind phase III. 2840 patients (1420 per arm).",
    "2016 -- Chan A et al. Lancet Oncol 2016;17(3):367-377, " + doi("10.1016/S1470-2045(15)00551-3") + ", " + pm(26874901)
    + ". 2-year invasive DFS 93.9% vs 91.6%; HR 0.67 (0.50-0.91).",
    "2017 -- Martin M et al. Lancet Oncol 2017;18(12):1688-1700, " + doi("10.1016/S1470-2045(17)30717-9") + ", "
    + pm(29146401) + ". Median follow-up 5.2 years. 5-year invasive DFS 90.2% vs 87.7%; HR 0.73 (0.57-0.92), p=0.0083. "
    "Grade 3 diarrhoea 40% vs 2% (no mandatory antidiarrhoeal prophylaxis).",
    "2023 -- Holmes FA et al. Eur J Cancer 2023;184:48-59, " + doi("10.1016/j.ejca.2023.02.002") + ", " + pm(36898233)
    + ". Median follow-up 8.1 years. 8-year overall survival 90.1% vs 90.2%; HR 0.95 (0.75-1.21), p=0.69.",
    "Exploratory, hormone receptor-positive and within 1 year of trastuzumab (Chan A et al. Clin Breast Cancer "
    "2021;21(1):80-91.e7, " + pm(33183970) + "): 5-year invasive DFS +5.1% (HR 0.58, 0.41-0.82); 8-year overall survival HR "
    "0.79 (0.55-1.13).",
    "Conclusion: neratinib improved invasive DFS without an overall survival benefit.",
], read=[(PMS, U_EXTENET)])

# ---------------------------------------------------------------- CDK4/6
MONARCHE = E("monarchE (NCT03155997, international)",
             "abemaciclib for 2 years plus endocrine therapy vs endocrine therapy alone, high-risk node-positive "
             "HR-positive/HER2-negative early breast cancer", [
    "Randomised 1:1, open-label phase III. 5637 patients. Cohort 1: 4 or more positive nodes, or 1-3 nodes with tumour 5 cm or "
    "more or grade 3; cohort 2: 1-3 nodes with Ki-67 20% or more. Abemaciclib 150 mg twice daily for 2 years; endocrine therapy "
    "for 5-10 years. RT and chemotherapy allowed but not required; randomisation within 16 months of surgery, after local "
    "therapy.",
    ("2020 -- primary analysis: Johnston SRD et al. J Clin Oncol 2020;38(34):3987-3998, " + doi("10.1200/JCO.20.02514")
     + ", " + pm(32954927) + ".", [
        "Invasive DFS HR 0.75 (0.60-0.93), P=0.01; 2-year invasive DFS 92.2% vs 88.7%.",
        "Toxicity: grade 3 or higher diarrhoea 7.6%; venous thromboembolism 2.3% vs 0.5%; ILD 2.7% (grade 3 0.3%) vs 1.2%.",
    ]),
    ("2023 -- interim analysis: Johnston SRD et al. Lancet Oncol 2023;24(1):77-90, " + doi("10.1016/S1470-2045(22)00694-5")
     + ", " + pm(36493792) + ". Median follow-up 42 months.", [
        "Invasive DFS HR 0.664 (0.578-0.762); 4-year invasive DFS 85.8% vs 79.4%.",
        "Grade 3-4 neutropenia 19.6% vs 0.9%; diarrhoea 7.8% vs 0.2%; serious adverse events 15.5% vs 9.1%; 2 treatment-related "
        "deaths (diarrhoea, pneumonitis).",
    ]),
    ("2026 -- final overall survival: Johnston S et al. Ann Oncol 2026;37(2):155-165 (ESMO 2025), "
     + doi("10.1016/j.annonc.2025.10.005") + ", " + pm(41110697) + ". Median follow-up 76.2 months.", [
        "Overall survival HR 0.842 (95% CI 0.722-0.981), P=0.027; 7-year overall survival 86.8% vs 85.0%.",
        "Invasive DFS HR 0.734 (0.657-0.820), 7-year 77.4% vs 70.9%. Distant relapse-free survival HR 0.746 (0.662-0.840), "
        "7-year 80.0% vs 74.9%. No late-toxicity concerns.",
    ]),
    "RT: no peer-reviewed RT analysis was found; manufacturer data on ILD and radiation pneumonitis are in the box under "
    "Sequential Chemo -&gt; RT vs. Concurrent Chemo-RT, above.",
    "Conclusion: abemaciclib with endocrine therapy significantly improved overall survival, with persistent invasive DFS and "
    "distant relapse-free survival benefit.",
], read=[("PMC full text (2020)", U_MON_PMC), (PMS, U_MON_PM), ("OncLive (OS)", U_MON_ONC)])

NATALEE = E("NATALEE (NCT03701334, international)",
            "ribociclib for 3 years plus a non-steroidal aromatase inhibitor (NSAI) vs NSAI alone, stage II-III "
            "HR-positive/HER2-negative", [
    "Randomised 1:1, open-label phase III. 5101 patients (2549 ribociclib, 2552 NSAI). Stage IIA N1; N0 grade 2 with Ki-67 20% "
    "or more or high genomic risk, or grade 3; stage IIB; stage III. Ribociclib 400 mg daily, 3 weeks on and 1 off, for 3 years, "
    "with letrozole or anastrozole for at least 5 years.",
    ("2024 -- primary (interim) analysis: Slamon D et al. N Engl J Med 2024;390(12):1080-1091, "
     + doi("10.1056/NEJMoa2305488") + ", " + pm(38507751) + ".", [
        "3-year invasive DFS 90.4% vs 87.1%; HR 0.75 (0.62-0.91), P=0.003.",
    ]),
    ("2025 -- final invasive DFS: Hortobagyi GN et al. Ann Oncol 2025;36(2):149-157, " + doi("10.1016/j.annonc.2024.10.015")
     + ", " + pm(39442617) + ". Median follow-up 33.3 months.", [
        "3-year invasive DFS 90.7% vs 87.6%; HR 0.749 (0.628-0.892), P=0.0012.",
    ]),
    ("2025 -- 5-year analysis: Crown J et al. ESMO Open 2025;10(11):105858, " + doi("10.1016/j.esmoop.2025.105858") + ", "
     + pm(41320342) + ". Median follow-up 55.4 months.", [
        "Invasive DFS HR 0.716 (0.618-0.829); absolute difference 4.5% at 5 years. Distant DFS HR 0.709 (0.608-0.827). N0 "
        "invasive DFS HR 0.606 (0.372-0.986). Overall survival HR 0.800 (0.637-1.003).",
        "Second primary malignancies 2.7% vs 3.0%.",
    ]),
    ("2026 -- 6-year overall survival: Slamon DJ et al., ESMO 2026 LBA25 " + tag("Congress report only")
     + ". Median follow-up 66.5 months.", [
        "6-year overall survival 91.9% vs 89.7%; HR 0.809 (0.661-0.989), nominal one-sided P=0.019.",
        "6-year invasive DFS 83.2% vs 77.9%, HR 0.741 (0.646-0.849); 6-year distant DFS 84.5% vs 79.6%, HR 0.744 (0.646-0.858).",
    ]),
    "Grade 3 or higher toxicity figures are not reported here (not in the abstracts read). No RT-specific analysis was found.",
    "Conclusion: ribociclib with an NSAI reduced recurrence and, at 6 years, improved overall survival.",
], read=[(PMS, U_NAT_PM), ("PMC (5-year)", U_NAT_PMC), ("CancerNetwork (6-year OS)", U_NAT_CN)])

PALLAS = E("PALLAS (ABCSG-42 / AFT-05 / BIG-14-03, international)",
           "palbociclib for 2 years plus endocrine therapy vs endocrine therapy alone, stage II-III HR-positive/HER2-negative", [
    "Randomised, open-label phase III. 5761 patients.",
    "2021 -- interim: Mayer EL et al. Lancet Oncol 2021;22(2):212-222, " + doi("10.1016/S1470-2045(20)30642-2") + ", "
    + pm(33460574) + ". Median follow-up 23.7 months. 3-year invasive DFS 88.2% vs 88.5%; HR 0.93 (0.76-1.15), P=0.51; "
    "futility boundary crossed.",
    "2022 -- final: Gnant M et al. J Clin Oncol 2022;40(3):282-293, " + doi("10.1200/JCO.21.02554") + ", " + pm(34874182)
    + ". Median follow-up 31 months. 4-year invasive DFS 84.2% vs 84.5%; HR 0.96 (0.81-1.14), P=0.65.",
    "2026 -- 5-year: Mayer EL et al. Ann Oncol 2026;37(2):271-277, " + doi("10.1016/j.annonc.2025.10.003") + ", "
    + pm(41110701) + ". Median follow-up 59.8 months. 5-year invasive DFS 84.2% vs 82.4%; HR 0.88 (0.77-1.01), P=0.0614; no "
    "subgroup benefit.",
    "Conclusion: adding palbociclib did not improve invasive DFS.",
], read=[(PMS, U_PAL)])

PENELOPE = E("PENELOPE-B (GBG, international)",
             "palbociclib for 1 year vs placebo with endocrine therapy, HR-positive/HER2-negative residual disease at high "
             "risk after neoadjuvant chemotherapy", [
    "Randomised, double-blind phase III. 1250 patients.",
    "2021 -- primary report: J Clin Oncol 2021;39(14):1518-1530, " + doi("10.1200/JCO.20.03639") + ", " + pm(33793299)
    + " (numbers not reported here).",
    "2025 -- final survival: Loibl S et al. Ann Oncol 2025;36(7):832-837, " + doi("10.1016/j.annonc.2025.03.010") + ", "
    + pm(40139460) + ". Median follow-up 77.8 months. 6-year overall survival 82.4% vs 80.3%; HR 0.87 (0.67-1.14), P=0.31.",
    "Premenopausal subgroup (Marme F et al. ESMO Open 2024;9(6):103466, " + pm(38838498) + "): 616 patients; 3-year invasive "
    "DFS 80.6% vs 78.3%, HR 0.95 (0.69-1.30).",
    "Conclusion: palbociclib did not improve survival.",
], read=[(PMS, U_PAL)])

# ---------------------------------------------------------------- genomic assays
TAILORX = E("TAILORx (ECOG-ACRIN E2197 / PACCT-1, US-led)",
            "endocrine therapy alone vs chemotherapy plus endocrine therapy for 21-gene recurrence score (RS) 11-25, "
            "HR-positive/HER2-negative node-negative", [
    "Prospective randomised non-inferiority phase III. 10,273 enrolled; 6711 with RS 11-25 randomised. RS below 11 received "
    "endocrine therapy alone; RS 26 or more received chemotherapy plus endocrine therapy.",
    ("2018 -- Sparano JA et al. N Engl J Med 2018;379(2):111-121, " + doi("10.1056/NEJMoa1804710") + ", " + pm(29860917)
     + ".", [
        "At 9 years (RS 11-25, endocrine vs chemo-endocrine): invasive DFS 83.3% vs 84.3%; distant recurrence-free 94.5% vs "
        "95.0%; overall survival 93.9% vs 93.8%. Invasive DFS HR 1.08 (0.94-1.24), P=0.26: non-inferior.",
        "Some chemotherapy benefit in women aged 50 or younger with RS 16-25 (interaction P=0.004).",
    ]),
    ("2022 -- 12-year update: Sparano JA, SABCS 2022 GS1-05 " + tag("Congress report only") + ".", [
        "12-year invasive DFS: RS below 11 75.9%; RS 11-25 endocrine 76.8%; RS 11-25 chemo-endocrine 77.4%; RS 26 or more "
        "65.9%. Overall survival 89.8%, 89.8%, 89.8%, 87.0%.",
        "With endocrine therapy alone, recurrence was below 1% per year, and more after year 5 than before. Chemotherapy "
        "benefit persisted in women under 51 with RS 21-25, or RS 16-25 with high clinical risk (about 7% of participants).",
    ]),
    "Conclusion: endocrine therapy alone was non-inferior for RS 11-25 overall, with some chemotherapy benefit in younger women "
    "with RS 16-25.",
], read=[(PMS, U_TX), ("ASCO Post (12-year)", U_TX12)])

RXPONDER = E("RxPONDER (SWOG S1007, international)",
             "endocrine therapy alone vs chemotherapy plus endocrine therapy, HR-positive/HER2-negative with 1-3 positive nodes "
             "and RS 25 or less", [
    "Randomised phase III. 5083 randomised (5018 analysed; 33.2% premenopausal).",
    ("2021 -- Kalinsky K et al. N Engl J Med 2021;385(25):2336-2347, " + doi("10.1056/NEJMoa2108873") + ", " + pm(34914339)
     + ". Third interim analysis.", [
        "Premenopausal: 5-year invasive DFS 89.0% (endocrine) vs 93.9% (chemo-endocrine); HR 0.60 (0.43-0.83), P=0.002.",
        "Postmenopausal: 5-year invasive DFS 91.9% vs 91.3%; HR 1.02 (0.82-1.26), P=0.89.",
        "Relative chemotherapy benefit did not increase with RS.",
    ]),
    ("2021 -- update: SABCS 2021 GS2-07 " + tag("Congress report only") + ". Median follow-up 6.1 years.", [
        "Premenopausal (n=1654): invasive DFS HR 0.64 (0.47-0.87), 5-year absolute benefit 4.9%; distant relapse-free survival "
        "HR 0.66 (0.45-0.97), absolute 2.5%.",
        "Postmenopausal (n=3329): 5-year invasive DFS 91.2% vs 91.9%, HR 1.06 (0.87-1.30).",
    ]),
    "Later overall survival updates were not found.",
    "Conclusion: chemotherapy benefit was seen in premenopausal but not postmenopausal women; whether ovarian suppression "
    "could replace chemotherapy is unresolved.",
], read=[(PMS, U_TX), ("Targeted Oncology (SABCS 2021)", U_RXP_TO)])

MINDACT = E("MINDACT (EORTC 10041 / BIG 3-04, Europe)",
            "70-gene signature (MammaPrint) vs clinical risk to select adjuvant chemotherapy", [
    "Randomised phase III. 6693 women with 0-3 positive nodes; those with discordant genomic and clinical risk were randomised "
    "to chemotherapy or no chemotherapy.",
    "2016 -- Cardoso F et al. N Engl J Med 2016;375(8):717-729, " + doi("10.1056/NEJMoa1602253") + ", " + pm(27557300)
    + ". High clinical, low genomic risk (1550, 23.2%): 5-year distant metastasis-free survival (DMFS) without chemotherapy "
    "94.7% (92.5-96.2), 1.5 points lower than with chemotherapy.",
    ("2021 -- Piccart M et al. Lancet Oncol 2021;22(4):476-488, " + doi("10.1016/S1470-2045(21)00007-3") + ", "
     + pm(33721561) + ". Median follow-up 8.7 years.", [
        "High clinical, low genomic risk (749 chemotherapy vs 748 none): 8-year DMFS 92.0% (89.6-93.8) vs 89.4% (86.8-91.5); "
        "HR 0.66 (0.48-0.92).",
        "Exploratory, HR-positive/HER2-negative by age: 50 or younger (n=464) 93.6% vs 88.6% (difference 5.0, -0.5 to 10.4); "
        "over 50 (n=894) 90.2% vs 90.0%.",
    ]),
    "2026 -- women over 50 with high-risk features: Gielen RCAM et al. Eur J Cancer 2026;247:117044, "
    + doi("10.1016/j.ejca.2026.117044") + ", " + pm(42762561) + ". 868 women; absolute chemotherapy benefit 1.2 (tumour over "
    "2 cm), -2.2 (grade 3) and 0.7 (node-positive) points. Exploratory.",
    "Conclusion: the 70-gene signature identifies clinically high-risk women with low genomic risk who do well without "
    "chemotherapy; the chemotherapy benefit was larger in women 50 or younger (exploratory).",
], read=[(PMS, U_MINDACT)])

# ---------------------------------------------------------------- EBCTCG overviews
EB_DD = E("EBCTCG meta-analysis", "dose-intense (2-weekly or sequential) vs standard-schedule chemotherapy", [
    "Patient-level meta-analysis: 26 of 33 trials, 37,298 women (93% of 40,070).",
    "2019 -- Early Breast Cancer Trialists' Collaborative Group. Lancet 2019;393(10179):1440-1452, "
    + doi("10.1016/S0140-6736(18)33137-4") + ", " + pm(30739743) + ".",
    "Recurrence RR 0.86 (0.82-0.89), p&lt;0.0001; 10-year recurrence 28.0% vs 31.4%. 10-year breast cancer mortality 18.9% vs "
    "21.3%, RR 0.87 (0.83-0.92). 10-year all-cause mortality 22.1% vs 24.8%, RR 0.87 (0.83-0.91).",
    "Conclusion: dose-intense chemotherapy moderately reduced 10-year recurrence and breast cancer death without increasing "
    "other deaths.",
], read=[(PMS, U_EB_DD)])

EB_TAX = E("EBCTCG meta-analysis", "anthracycline- and taxane-containing chemotherapy", [
    "Patient-level meta-analysis of 86 trials, about 100,000 women.",
    "2023 -- Early Breast Cancer Trialists' Collaborative Group. Lancet 2023;401(10384):1277-1292, "
    + doi("10.1016/S0140-6736(23)00285-4") + ", " + pm(37061269) + ".",
    "Taxane with vs without anthracycline (15 trials, 18,103 women): recurrence RR 0.86 (0.79-0.93), p=0.0004. Adding a "
    "concurrent anthracycline to docetaxel-cyclophosphamide: RR 0.58 (0.47-0.73), 10-year recurrence 12.3% vs 21.0%. "
    "Sequential taxane-anthracycline vs docetaxel-cyclophosphamide: RR 0.94 (0.83-1.06), p=0.30.",
    "Anthracycline plus taxane vs anthracycline (35 trials, 52,976 women): equal cumulative anthracycline dose RR 0.87 "
    "(0.82-0.93); vs a control with twice the cumulative non-taxane dose RR 0.96 (0.90-1.03).",
    "Similar proportional reductions by ER status, age, nodes, size and grade. About 1 extra AML per 700 women treated; no "
    "increase in non-breast-cancer deaths.",
    "Conclusion: anthracycline plus taxane regimens were most effective at reducing recurrence and death.",
], read=[(PMS, U_EB_TAX)])

EB_BIS = E("EBCTCG meta-analysis", "adjuvant bisphosphonates", [
    "Patient-level meta-analysis, 18,766 women (97% in trials of 2-5 years of bisphosphonate). Median follow-up 5.6 woman-years.",
    "2015 -- Early Breast Cancer Trialists' Collaborative Group. Lancet 2015;386(10001):1353-1361, "
    + doi("10.1016/S0140-6736(15)60908-4") + ", " + pm(26211824) + ".",
    "All women: recurrence RR 0.94 (0.87-1.01), 2p=0.08; bone recurrence RR 0.83 (0.73-0.94), 2p=0.004; breast cancer "
    "mortality RR 0.91 (0.83-0.99), 2p=0.04.",
    "Postmenopausal (n=11,767): recurrence RR 0.86 (0.78-0.94); bone recurrence 0.72 (0.60-0.86); breast cancer mortality 0.82 "
    "(0.73-0.93). Premenopausal: no apparent effect.",
    "Conclusion: bisphosphonates reduced bone recurrence and improved survival, with definite benefit only in women who were "
    "postmenopausal when treatment began.",
], read=[(PMS, U_EB_BIS)])

# ---------------------------------------------------------------- RT sequencing with chemotherapy and RT safety
SECRAB = E("SECRAB (UK, NCT00003893)", "synchronous vs sequential chemotherapy and radiotherapy after breast surgery", [
    "Randomised, open-label phase III in 48 UK centres. 2297 patients (1150 synchronous, 1146 sequential) having adjuvant CMF "
    "or anthracycline-CMF. Synchronous: RT between cycles 2 and 3 (CMF) or 5 and 6 (anthracycline-CMF); sequential: RT after "
    "chemotherapy. RT 40 Gy in 15 fractions over 3 weeks or 50 Gy in 25 fractions over 5 weeks.",
    ("2020 -- Fernando IN et al. Radiother Oncol 2020;142:52-61, " + doi("10.1016/j.radonc.2019.10.014") + ", "
     + pm(31785830) + ". Median follow-up 10.2 years.", [
        "10-year local recurrence 4.6% synchronous vs 7.1% sequential; HR 0.62 (0.43-0.90), P=0.012. Anthracycline-CMF "
        "(planned subgroup): 3.5% vs 6.7%, HR 0.48 (0.26-0.88), P=0.018.",
        "No significant difference in DFS or overall survival.",
        "Toxicity: acute moderate or severe skin reaction 24% vs 15% (P&lt;0.0001); late effects no different except "
        "telangiectasia (P=0.03).",
    ]),
    "2023 -- quality of life and cosmesis: Fernando IN et al. Clin Oncol (R Coll Radiol) 2023;35(6):397-407, "
    + doi("10.1016/j.clon.2023.03.007") + ", " + pm(37012180) + ". No difference in 2-year quality of life (global health "
    "status difference -0.05, 95% CI -2.16 to 2.06) or 5-year cosmesis; chemotherapy dose intensity of 85% or more in 88% vs "
    "90%. Exploratory.",
    "Conclusion: synchronous chemoradiotherapy significantly reduced local recurrence with acceptable extra acute toxicity, "
    "with the greatest benefit after anthracycline-CMF. CMF-based regimens are no longer standard, and the result was not "
    "tested with anthracycline-taxane regimens.",
], read=[(PMS, U_SECRAB)])

KN522_RT = E("KEYNOTE-522, radiotherapy analysis", "adjuvant pembrolizumab with and without RT, concurrent or sequential",
             [
    "Post hoc analysis. McArthur H et al., SABCS 2022 PD3-01 (Cancer Res 2023;83(5 Suppl):PD3-01). 715 of 1174 patients "
    "(60.9%) received adjuvant RT (454 pembrolizumab, 261 placebo). Median follow-up about 38 months.",
    "The EFS benefit of pembrolizumab was seen both with RT (concurrent or sequential) and without RT; EFS figures were in a "
    "table not read.",
    "Grade 3-5 treatment-related adverse events, pembrolizumab vs placebo (presumably adjuvant phase): with RT 5.9% vs 2.7% "
    "(concurrent RT 4.9% vs 2.2%; sequential RT 6.8% vs 3.1%); without RT 7.5% vs 2.9%. Immune-mediated adverse events: with RT "
    "10.6% vs 5.0%; without RT 9.0% vs 10.0%. Two treatment-related deaths (0.4%), both in the pembrolizumab arm and both in RT "
    "recipients.",
    "Authors: the EFS benefit was independent of RT; the concurrent and sequential subgroups were modest in size (numbers not "
    "given).",
], read=[("Abstract (AMiner)", U_KN522_RT)], tags=["Congress report only", "Post hoc"])

CURIE = E("Institut Curie series (France)", "concurrent RT with pembrolizumab vs RT alone", [
    "Ambispective, non-randomised: 28 patients RT plus pembrolizumab vs 27 RT alone. One grade 3 event in each group; no grade "
    "4-5. Tison T et al. Adv Radiat Oncol 2024;9(3):101384, " + doi("10.1016/j.adro.2023.101384") + ", " + pm(38495034) + ".",
], read=[("PMC full text", U_CURIE)], tags=["Not randomised"])

DB05_RT = E("DESTINY-Breast05, radiotherapy safety analysis", "T-DXd vs T-DM1 with concurrent or sequential RT", [
    "Secondary safety analysis. Untch M et al., ASCO 2026 abstract 516 (J Clin Oncol 2026;44(16 suppl):516, "
    + doi("10.1200/JCO.2026.44.16_suppl.516") + "). Sequential RT means RT before study drug.",
    "Adjudicated drug-related ILD (first event): T-DXd 10.7% with sequential RT (n=319) vs 9.6% with concurrent RT (n=438); "
    "T-DM1 2.6% vs 1.0%. One grade 5 ILD in each T-DXd RT-timing group.",
    "Investigator-reported radiation pneumonitis (first event; all grade 1-2 per the ASCO Post report): sequential RT 34.5% "
    "(T-DXd) vs 37.4% (T-DM1); concurrent RT 29.2% vs 26.7%.",
    "Invasive DFS HR (T-DXd vs T-DM1): concurrent RT 0.35 (0.19-0.64), sequential RT 0.55 (0.35-0.85); confidence intervals "
    "overlap.",
    "Authors: no additional safety concerns. Note: the ASCO Post report gives overall ILD in this analysis as 8.9% vs 1.2%, the "
    "NEJM paper 9.6% vs 1.6%; the difference (data cut or denominator) was not resolved.",
], read=[("OncLive", U_DB05_ONC), ("ASCO Post", U_DB05_AP)], tags=["Congress report only"])

KATH_RT = E("KATHERINE, RT toxicity", "T-DM1 vs trastuzumab with RT", [
    "Figures from the primary report as cited by Corbin KS et al. Clin Transl Radiat Oncol 2020;24:99-101, "
    + doi("10.1016/j.ctro.2020.06.013") + ", " + pm(32715108) + "; the trial's supplementary data were not read.",
    "Radiation pneumonitis 1.5% (T-DM1) vs 0.7% (trastuzumab); radiation skin injury of any grade 25.4% vs 27.6%; grade 3 skin "
    "toxicity 10 patients (1.4%) vs 7 (1%). Corbin et al. suspect under-reporting of acute dermatitis.",
], read=[("PMC full text (Corbin 2020)", U_CORBIN)], tags=["Second-hand figures"])

MON_RT = E("monarchE, ILD and radiation pneumonitis", "abemaciclib plus endocrine therapy vs endocrine therapy alone", [
    "Manufacturer medical-information page (not peer reviewed). About 95% of patients had prior adjuvant RT. All patients with "
    "serious ILD had prior RT: 14 (0.5%) with abemaciclib vs 1 (below 0.1%) with endocrine therapy alone (primary analysis). "
    "Radiation pneumonitis of any grade 25 (0.9%) vs 15 (0.5%); grade 3 or higher 2 (0.1%) vs 1. No protocol rule on RT "
    "timing was stated.",
], read=[("Lilly medical information (UK)", U_MON_LILLY)], tags=["Company page, not peer reviewed"])

CAPE_RT = E("CAMS Beijing (China, NCT06197581)", "concurrent capecitabine with IMRT or VMAT after surgery, TNBC", [
    "Single-arm phase II, 40 patients. Li J et al., ASTRO 2026 abstract 1000. Grade 3 or higher adverse events 12.5% "
    "(dermatitis 3, hand-foot syndrome 1, leukopenia 1); no grade 4-5.",
], read=[("ASTRO abstract", U_ASTRO_CAPE)], tags=["Not randomised", "Abstract only"])

# ================================================================ hormonal therapy page
SOFTTEXT = E("SOFT and TEXT (IBCSG 24-02 / 25-02, BIG, international)",
             "ovarian function suppression (OFS) and exemestane vs tamoxifen, premenopausal HR-positive breast cancer", [
    "Two randomised phase III trials. SOFT (3047 patients): tamoxifen vs tamoxifen plus OFS vs exemestane plus OFS for 5 years. "
    "TEXT (2660 patients): exemestane plus OFS vs tamoxifen plus OFS. Combined analysis of exemestane plus OFS vs tamoxifen plus "
    "OFS in 4690. Earlier reports (2014, 2015, 2018) were not re-read.",
    ("2023 -- SOFT 12-year: Francis PA et al. J Clin Oncol 2023;41(7):1370-1375, " + doi("10.1200/JCO.22.01065") + ", "
     + pm(36493334) + ". Median follow-up 12 years.", [
        "12-year DFS 71.9% (tamoxifen), 76.1% (tamoxifen plus OFS), 79.0% (exemestane plus OFS); tamoxifen plus OFS vs tamoxifen "
        "HR 0.82 (0.69-0.98).",
        "12-year overall survival 86.8%, 89.0%, 89.4%; tamoxifen plus OFS vs tamoxifen HR 0.78 (0.60-1.01). After prior "
        "chemotherapy, HER2-negative: 78.8%, 81.1%, 84.4%.",
    ]),
    ("2023 -- TEXT and SOFT combined, about 13 years: Pagani O et al. J Clin Oncol 2023;41(7):1376-1382, "
     + doi("10.1200/JCO.22.01064") + ", " + pm(36521078) + ". Median follow-up 13 years.", [
        "Exemestane plus OFS vs tamoxifen plus OFS: DFS HR 0.79 (0.70-0.90), P&lt;0.001 (12-year absolute +4.6%); distant "
        "recurrence-free interval HR 0.83 (0.70-0.98) (+1.8%); overall survival 90.1% vs 89.1%, HR 0.93 (0.78-1.11).",
        "Overall survival gain larger in high-risk groups: after chemotherapy +3.3%, age under 35 +4.0%, tumour over 2 cm "
        "+4.5%, grade 3 +5.5%.",
    ]),
    ("2026 -- final (15-year) outcomes: Francis PA et al. Ann Oncol 2026;37(10):1367-1385, "
     + doi("10.1016/j.annonc.2026.05.704") + ", " + pm(42229584) + ".", [
        "SOFT 15-year breast-cancer-free interval: exemestane plus OFS 78.6%, tamoxifen plus OFS 75.7%, tamoxifen 72.1%; "
        "tamoxifen plus OFS vs tamoxifen HR 0.82 (0.69-0.98), P=0.03.",
        "15-year overall survival, prior chemotherapy and HER2-negative (n=1257): 81.0%, 77.1%, 76.8%; age under 35 and "
        "HER2-negative (n=241): 82.5%, 77.9%, 68.1%.",
        "Combined HER2-negative (n=4035), exemestane plus OFS vs tamoxifen plus OFS: distant recurrence HR 0.75 (0.63-0.90); "
        "death HR 0.89 (0.74-1.06). Women who did not need chemotherapy did well whatever their assigned treatment.",
    ]),
    "Conclusion (2026): the overall survival benefit of exemestane and/or OFS over tamoxifen alone appears confined to "
    "high-risk subgroups; tamoxifen alone may be suboptimal for high-grade HER2-negative tumours.",
], read=[(PMS, U_SOFT1), ("PubMed search (12- and 15-year)", U_SOFT2)])

ASTRRA = E("ASTRRA (KBCSG-005, Korea)",
           "tamoxifen for 5 years with or without 2 years of OFS in women who remain or become again premenopausal after "
           "chemotherapy", [
    "Randomised phase III. 1483 premenopausal women under 45, with ovarian function confirmed after (neo)adjuvant chemotherapy.",
    "2023 -- long-term: Baek SY et al. J Clin Oncol 2023;41(31):4864-4871, " + doi("10.1200/JCO.23.00557") + ", "
    + pm(37607321) + ". Median follow-up 106.4 months.",
    "8-year DFS 85.4% (tamoxifen plus OFS) vs 80.2% (tamoxifen); HR 0.67 (0.51-0.87). Overall survival 96.5% vs 95.3%; HR 0.78 "
    "(0.49-1.25), not significant.",
    "Conclusion: adding OFS to tamoxifen should be considered in women who remain premenopausal after chemotherapy. The 2020 "
    "primary report was not read.",
], read=[(PMS, U_ASTRRA)])

EB_AIPRE = E("EBCTCG meta-analysis", "aromatase inhibitor vs tamoxifen in premenopausal women receiving ovarian suppression", [
    "Patient-level meta-analysis of 4 trials (ABCSG XII, SOFT, TEXT, HOBOE), 7030 women.",
    "2022 -- Early Breast Cancer Trialists' Collaborative Group. Lancet Oncol 2022;23(3):382-392, "
    + doi("10.1016/S1470-2045(21)00758-0") + ", " + pm(35123662) + ".",
    "Recurrence RR 0.79 (0.69-0.90); years 0-4 RR 0.68 (99% CI 0.55-0.85). 5-year recurrence 6.9% vs 10.1% (absolute 3.2%, "
    "95% CI 1.8-4.5). Breast cancer mortality RR 1.01 (0.82-1.24), not significant.",
    "Conclusion: an aromatase inhibitor rather than tamoxifen reduced recurrence in premenopausal women on ovarian suppression; "
    "longer follow-up is needed for mortality.",
], read=[(PMS, U_EB_AI)])

EB_OFS = E("EBCTCG meta-analysis", "ovarian ablation or suppression vs none, premenopausal women", [
    "Patient-level meta-analysis of 23 of 25 eligible trials (18,851 of 19,053 women); analysis of 15,075 premenopausal women "
    "with ER-positive or ER-unknown tumours.",
    "2026 -- Early Breast Cancer Trialists' Collaborative Group. Lancet 2026;407(10540):1699-1711, "
    + doi("10.1016/S0140-6736(26)00313-2") + ", " + pm(42070572) + ".",
    "Recurrence RR 0.82 (0.77-0.87), p&lt;0.00001.",
    "Recent trials of OFS plus tamoxifen in confirmed premenopausal women: recurrence RR 0.73 (0.63-0.86) at age under 45 vs "
    "0.95 (0.75-1.21) at 45-54 (p=0.072); breast cancer mortality RR 0.74 (0.58-0.94) under 45. No increase in deaths without "
    "recurrence. 15-year absolute differences are not reported here.",
    "Conclusion: ovarian suppression significantly reduced the 15-year risk of recurrence and death.",
], read=[(PMS, U_EB_OFS)])

EB_AI = E("EBCTCG meta-analysis", "aromatase inhibitors vs tamoxifen, postmenopausal women", [
    "Patient-level meta-analysis, 31,920 postmenopausal women with ER-positive early breast cancer.",
    "2015 -- Early Breast Cancer Trialists' Collaborative Group. Lancet 2015;386(10001):1341-1352, "
    + doi("10.1016/S0140-6736(15)61074-1") + ", " + pm(26211827) + ".",
    "5 years of AI vs 5 years of tamoxifen: recurrence RR 0.64 (0.52-0.78) in years 0-1, 0.80 (0.68-0.93) in years 2-4, not "
    "significant thereafter. 10-year breast cancer mortality 12.1% vs 14.2%, RR 0.85 (0.75-0.96).",
    "Tamoxifen then AI vs continued tamoxifen: 10-year breast cancer mortality 8.7% vs 10.1%.",
    "Conclusion: AIs reduced recurrence compared with tamoxifen only while the treatments differed; 5 years of AI lowered "
    "10-year breast cancer mortality by about 15% relative to 5 years of tamoxifen.",
], read=[(PMS, U_EB_AI), ("PubMed search (2015 and 2025)", U_EB_AI2)])

BIG198 = E("BIG 1-98, long-term update", "letrozole vs tamoxifen (the book has the 2011 report)", [
    "2019 -- Ruhstaller T et al. J Clin Oncol 2019;37(2):105-114, " + doi("10.1200/JCO.18.00440") + ", " + pm(30475668)
    + ". Median follow-up 12.6 years.",
    "Letrozole vs tamoxifen DFS HR 0.91 (0.81-1.01). Contralateral breast cancer HR 0.62 (years 0-5), 0.47 (years 5-10), 1.35 "
    "(after 10 years), interaction P=0.005.",
], read=[(PMS, U_MA17R)])

MA17R = E("NCIC CTG MA.17R (Canada and USA)",
          "letrozole for 5 more years vs placebo after 4.5-6 years of AI (preceded by tamoxifen in most)", [
    "Randomised, double-blind phase III. 1918 patients.",
    "2016 -- Goss PE et al. N Engl J Med 2016;375(3):209-219, " + doi("10.1056/NEJMoa1604700") + ", " + pm(27264120)
    + ". Median follow-up 6.3 years.",
    "5-year DFS 95% (93-96) vs 91% (89-93); HR 0.66, P=0.01. Contralateral breast cancer 0.21% vs 0.49% per year, HR 0.42, "
    "P=0.007. 5-year overall survival 93% vs 94%, HR 0.97, P=0.83.",
    "Toxicity: more bone pain, fractures and new osteoporosis with letrozole.",
    "Conclusion: extending AI therapy to 10 years improved DFS, largely through fewer contralateral cancers, but not overall "
    "survival.",
], read=[(PMS, U_MA17R)])

B42 = E("NRG Oncology / NSABP B-42 (USA)", "letrozole for 5 years vs placebo after 5 years of AI-based therapy, postmenopausal", [
    "Randomised, double-blind phase III. 3966 patients (1983 per arm).",
    "2019 -- Mamounas EP et al. Lancet Oncol 2019;20(1):88-99, " + doi("10.1016/S1470-2045(18)30621-1") + ", " + pm(30509771)
    + ". Median follow-up 6.9 years. 7-year DFS 84.7% vs 81.3%; HR 0.85 (0.73-0.999), P=0.048, judged by the authors not "
    "significant against the trial's prespecified threshold.",
    "2023 -- 10-year update: Mamounas EP et al. J Natl Cancer Inst 2023;115(11):1302-1309, " + doi("10.1093/jnci/djad078")
    + ", " + pm(37184928) + ". Median follow-up 10.3 years. 10-year DFS 75.9% vs 72.6%; HR 0.85 (0.74-0.96), P=0.01. Breast "
    "cancer-free interval HR 0.75 (0.62-0.91); distant recurrence HR 0.72 (0.55-0.92), absolute 1.8%; overall survival HR 0.97 "
    "(0.82-1.15), P=0.74.",
    "Conclusion (2023): the DFS benefit persisted at 10 years, with less distant recurrence but no overall survival benefit.",
], read=[(PMS, U_B42)])

ABCSG16 = E("ABCSG-16 / SALSA (Austria)", "anastrozole for 2 vs 5 additional years after 5 years of endocrine therapy", [
    "Randomised phase III. 3484 enrolled (3208 free of progression after 2 years).",
    "2021 -- Gnant M et al. N Engl J Med 2021;385(5):395-405, " + doi("10.1056/NEJMoa2104162") + ", " + pm(34320285)
    + ". 8-year primary analysis.",
    "Disease progression or death HR 0.99 (0.85-1.15), P=0.90. Clinical fracture HR 1.35 (1.00-1.84) with 5 additional years.",
    "Conclusion: a 5-year extension was no better than a 2-year extension and caused more fractures.",
], read=[(PMS, U_MA17R)])

EB_EXT = E("EBCTCG meta-analysis", "extended AI therapy after 5 or more years of endocrine therapy, postmenopausal women", [
    "Patient-level meta-analysis of 12 randomised trials, 22,031 women; further AI (5 years or 2-3 years) vs none.",
    "2025 -- Early Breast Cancer Trialists' Collaborative Group. Lancet 2025;406(10503):603-614, "
    + doi("10.1016/S0140-6736(25)01013-X") + ", " + pm(40783288) + ".",
    "Overall recurrence RR 0.73 (0.67-0.80), p&lt;0.0001; the reduction was larger after prior tamoxifen alone than after prior "
    "AI. After prior AI, 5 further years: recurrence RR 0.71 (0.61-0.81), distant recurrence RR 0.73 (0.61-0.88).",
    "10 vs 5 years of AI, recurrence in years 5-15: node-positive 16.3% vs 20.1%; node-negative 9.1% vs 11.8%. Breast cancer "
    "mortality RR 0.90 (0.70-1.15), p=0.40.",
    "Fracture with 5 further years of AI: 5-year risk 4.6% vs 3.4%, RR 1.35 (1.13-1.61).",
    "Conclusion: 5 further years of AI reduced distant recurrence by about a quarter despite substantial non-adherence; the "
    "effect on mortality needs longer follow-up.",
], read=[("PubMed search (2015 and 2025)", U_EB_AI2)])

# ---------------------------------------------------------------- RT sequencing with endocrine therapy
COHORT = E("CO-HO-RT, final results (France and Switzerland)",
           "concurrent vs sequential letrozole with whole-breast RT (the book has the 2010 report)", [
    "Randomised phase II. 150 postmenopausal women (75 per arm) after breast-conserving surgery.",
    "2016 -- Bourgier C et al. Ann Oncol 2016;27(3):474-480, " + doi("10.1093/annonc/mdv602") + ", " + pm(26681684)
    + ". Median follow-up 74 months.",
    "5 patients developed grade 2 or higher radiation-induced subcutaneous fibrosis, with no significant difference between "
    "arms; no grade 2 or higher lung toxicity and no symptomatic cardiac toxicity. Oncological outcomes were not given in the "
    "abstract read.",
    "Translational: median radiation-induced lymphocyte apoptosis 6.9% with grade 2 or higher fibrosis vs 13% with grade 1 or "
    "less (P=0.02).",
    "Conclusion: with long follow-up, letrozole can safely be given concurrently with adjuvant breast RT.",
], read=[(PMS, U_COHORT)], tags=["Randomised phase II"])

MCGEE = E("Ottawa pragmatic trial (Canada)", "concurrent vs sequential RT and adjuvant endocrine therapy", [
    "Pragmatic multicentre randomised trial (phase not given in the abstract). 260 patients (133 concurrent, 127 sequential) "
    "with early-stage hormone-responsive breast cancer, enrolled 2019-2021. Primary endpoint: change in endocrine-therapy "
    "symptoms (FACT-ES) from baseline to 3 months after RT.",
    "2024 -- McGee SF et al. Curr Oncol 2024;31(8):4531-4545, " + doi("10.3390/curroncol31080338") + ", " + pm(39195321) + ".",
    "Median FACT-ES change -4.9 (range -82 to 38.8) concurrent vs -5.1 (-42 to 40) sequential, p=0.87. Toxicity event rates "
    "were not in the abstract.",
    "The same group's 2018 systematic review found only one earlier randomised trial on this question (McGee SF et al. Cancer "
    "Treat Rev 2018;69:132-142, " + pm(30014951) + ").",
    "Conclusion: no significant difference; timing can be individualised. Small trial with a short-term patient-reported "
    "endpoint, not efficacy.",
], read=[(PMS, U_MCGEE)], tags=["Numbers from the paper's abstract only"])

# ================================================================ top boxes and notes
CHEMO_TOP = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3>"
    "<p>The green boxes on this page and on the hormonal therapy page now list the phase III trials and meta-analyses that "
    "changed early-breast-cancer standards since about 2015, not every systemic trial.</p><ul>"
    "<li>Triple-negative disease: neoadjuvant pembrolizumab with chemotherapy, then adjuvant pembrolizumab, improved 5-year "
    "overall survival from 81.7% to 86.6% (KEYNOTE-522). For HER2-negative residual disease after neoadjuvant chemotherapy, "
    "capecitabine improved DFS and overall survival (CREATE-X).</li>"
    "<li>HER2-positive residual disease: T-DM1 improved 7-year overall survival over trastuzumab, 89.1% vs 84.4% (KATHERINE); "
    "trastuzumab deruxtecan improved 3-year invasive DFS over T-DM1, 92.4% vs 83.7%, with more lung toxicity (DESTINY-Breast05, "
    "interim).</li>"
    "<li>Germline BRCA1/2: one year of olaparib improved 6-year overall survival, 87.5% vs 83.2% (OlympiA).</li>"
    "<li>High-risk HR-positive/HER2-negative disease: abemaciclib (monarchE) and ribociclib (NATALEE) reduced recurrence, and "
    "monarchE showed an overall survival benefit (HR 0.842); palbociclib did not help (PALLAS, PENELOPE-B).</li>"
    "<li>Genomic assays (TAILORx, RxPONDER, MINDACT) identified many women with HR-positive disease who did as well without "
    "chemotherapy; the benefit of chemotherapy was concentrated in premenopausal or younger women.</li>"
    "<li>RT and systemic therapy: SECRAB (CMF-based chemotherapy) is the only phase III trial found on chemotherapy-RT "
    "sequencing since 2010. For the newer drugs, RT safety data come from post hoc, congress or second-hand reports; no "
    "randomised data on concurrent RT with capecitabine, olaparib, CDK4/6 inhibitors or pertuzumab were found.</li>"
    "</ul><p>Details are in the green boxes under each heading below. See also "
    + wiki("Breast/Breast_hormonal_therapy", "Breast hormonal therapy") + ", "
    + wiki("Breast/Neoadjuvant_chemotherapy", "Neoadjuvant chemotherapy") + " and "
    + wiki("Breast/Randomized", "Randomized trials") + ".</p>"))

CDK_NOTE = HTML("after:CDK4/6_Inhibitors", (
    "<p><b>Note (December 2026):</b> the drug list below describes use in advanced or metastatic disease. Since 2020, phase "
    "III trials in early breast cancer have reported: abemaciclib (monarchE) and ribociclib (NATALEE) improved invasive "
    "disease-free survival, and palbociclib did not (PALLAS, PENELOPE-B). See the box below.</p>"))

HORM_TOP = HTML("top", (
    "<h3>Where the evidence stands now (December 2026)</h3>"
    "<p>The green boxes on this page list the phase III trials and meta-analyses that changed endocrine therapy for early "
    "breast cancer since about 2015, not every trial.</p><ul>"
    "<li>Premenopausal women: in SOFT, adding ovarian function suppression (OFS) to tamoxifen improved the 15-year "
    "breast-cancer-free interval (HR 0.82); exemestane plus OFS reduced distant recurrence compared with tamoxifen plus OFS in "
    "HER2-negative disease (HR 0.75). The overall survival benefit appears confined to high-risk subgroups.</li>"
    "<li>EBCTCG 2026: OFS reduced recurrence (RR 0.82) and, in women under 45, breast cancer mortality (RR 0.74).</li>"
    "<li>EBCTCG 2022: with OFS, an aromatase inhibitor reduced recurrence compared with tamoxifen (RR 0.79), without a "
    "difference in breast cancer mortality so far.</li>"
    "<li>Postmenopausal women: 5 years of AI lowered 10-year breast cancer mortality compared with 5 years of tamoxifen, 12.1% "
    "vs 14.2% (EBCTCG 2015).</li>"
    "<li>Extended AI therapy reduced recurrence (EBCTCG 2025, RR 0.73) but not significantly breast cancer mortality, and "
    "increased fractures; 2 extra years were as good as 5 (ABCSG-16).</li>"
    "<li>RT timing: concurrent and sequential endocrine therapy with RT gave similar toxicity (CO-HO-RT final results, "
    "randomised phase II; Ottawa pragmatic trial 2024).</li>"
    "</ul><p>Details are in the green boxes under Aromatase inhibitors and Sequencing RT with Letrozole below. CDK4/6 inhibitors "
    "with endocrine therapy are on " + wiki("Breast/Breast_chemotherapy", "Breast chemotherapy") + "; see also "
    + wiki("Breast/Randomized", "Randomized trials") + ".</p>"))

AI_NOTE = HTML("after:Aromatase_inhibitors", (
    "<p><b>Note (December 2026):</b> the statement below that aromatase inhibitors have been ineffective in premenopausal "
    "women is out of date for women who also receive ovarian function suppression. In the EBCTCG 2022 meta-analysis of 7030 "
    "such women, an aromatase inhibitor reduced recurrence compared with tamoxifen (RR 0.79, 95% CI 0.69-0.90; Lancet Oncol "
    "2022, " + pm(35123662) + "; read at " + a(U_EB_AI, "PubMed search results") + "). See the boxes below.</p>"))

# ================================================================ register
add(CHEMO,
    "Systemic therapy since 2015: KEYNOTE-522, KEYNOTE-756, CREATE-X, CIBOMA, SYSUCC-001, EA1131, OlympiA, APHINITY, "
    "KATHERINE, DESTINY-Breast05/11, ExteNET, monarchE, NATALEE, PALLAS, PENELOPE-B, TAILORx, RxPONDER, MINDACT, EBCTCG "
    "overviews; SECRAB and RT safety data with newer agents",
    CHEMO_TOP,
    S("after:Sequential_Chemo_-&gt;_RT_vs._Concurrent_Chemo-RT",
      "Chemotherapy-RT sequencing since 2010, and RT safety with newer systemic agents",
      [SECRAB, KN522_RT, DB05_RT, KATH_RT, MON_RT, CURIE, CAPE_RT],
      intro="SECRAB is the only randomised phase III trial found. The other items are post hoc, congress, second-hand, company "
            "or non-randomised data, tagged as such. No randomised data on concurrent RT with capecitabine, olaparib, CDK4/6 "
            "inhibitors or pertuzumab were found."),
    S("after:Adjuvant_chemotherapy", "Adjuvant PARP inhibitor (germline BRCA1/2)", [OLYMPIA]),
    S("after:Neoadjuvant_chemotherapy", "Chemo-immunotherapy, and treatment of residual disease after neoadjuvant chemotherapy",
      [KN522, KN756, CREATEX, CIBOMA, SYSUCC, EA1131],
      intro="HER2-positive residual disease (KATHERINE, DESTINY-Breast05) is under Herceptin (trastuzumab) below."),
    S("after:Taxane-based_chemotherapy", "EBCTCG overview of anthracycline and taxane regimens (2023)", [EB_TAX]),
    S("after:Dose-dense_chemotherapy", "EBCTCG overview of dose-intense chemotherapy (2019)", [EB_DD]),
    S("after:Meta-analysis", "EBCTCG overviews since 2015", [EB_BIS],
      intro="Other EBCTCG overviews are under the matching headings: dose-intense chemotherapy (2019), anthracycline and taxane "
            "regimens (2023) and trastuzumab (2021) on this page; aromatase inhibitors, ovarian suppression and extended "
            "therapy on " + wiki("Breast/Breast_hormonal_therapy", "Breast hormonal therapy") + "."),
    S("after:Herceptin_(trastuzumab)", "HER2-directed therapy: phase III trials since 2015",
      [EB_HER, APHINITY, KATHERINE, DB05, DB11, EXTENET]),
    # gen_breast.py writes boxes for one heading in reverse, so they display in the order listed here
    CDK_NOTE,
    S("after:CDK4/6_Inhibitors", "Adjuvant CDK4/6 inhibitors: phase III trials", [MONARCHE, NATALEE, PALLAS, PENELOPE]),
    S("after:Multigene_assays_for_risk_assessment", "Genomic assays to select chemotherapy: randomised trials",
      [TAILORX, RXPONDER, MINDACT]),
)

add(HORM,
    "Endocrine therapy since 2015: SOFT/TEXT, ASTRRA, EBCTCG (AI, ovarian suppression, extended AI), BIG 1-98 long-term, "
    "MA.17R, NSABP B-42, ABCSG-16; CO-HO-RT final and Ottawa trial on RT sequencing",
    HORM_TOP,
    # gen_breast.py writes boxes for one heading in reverse, so they display in the order listed here
    AI_NOTE,
    S("after:Aromatase_inhibitors", "Premenopausal women: ovarian function suppression and aromatase inhibitors",
      [SOFTTEXT, ASTRRA, EB_OFS, EB_AIPRE]),
    S("after:Aromatase_inhibitors", "Postmenopausal women: aromatase inhibitors and extended therapy",
      [EB_AI, BIG198, MA17R, B42, ABCSG16, EB_EXT],
      intro="Individual extended-therapy trials not read here (ATLAS, aTTom, IDEAL, SOLE, GIM4, DATA) are pooled in the EBCTCG "
            "2025 overview where they used an AI."),
    S("after:Sequencing_RT_with_Letrozole", "Sequencing RT with endocrine therapy: newer randomised data", [COHORT, MCGEE]),
)

add(RAND,
    "RT and endocrine therapy sequencing: CO-HO-RT final results and Ottawa pragmatic trial",
    S("after:Sequencing_RT_with_hormonal_therapy", "Sequencing RT with endocrine therapy: newer randomised data",
      [COHORT, MCGEE]),
)
